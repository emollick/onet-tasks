# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WinterCap\_Model\_Specification\_v1.0.docx

[Open the file](output/WinterCap_Model_Specification_v1.0.docx) · Word document, 521 KB

Model specification v1.0, Tier 2. For the Model Risk Committee, 26 March 2026.

Owner: Dana Vargas. Builder: Noah Okafor. Replaces draft v0.3. Data to 28 February 2026.

#### 1. What the Committee is asked to approve

1.  **The model in Sections 3 to 5**, with eleven parameters estimated from Company data (MS-07 allows twelve).

2.  **Three run dates:** 15 June, to set the fee and premium; each Friday to 30 September, to direct hedge purchases; and the first business day of each month from October to April, to refresh the Board figure. Draft v0.3 ran once, on 1 October, after the cap and fee had been fixed for fifteen weeks.

3.  **A hedge rule for Albert Brown:** buy average price calls (AT) from 15 June against the expected final book, top up weekly, and cover 100% of expected gallons. The draft’s 75.5% came from a date mismatch in the rack file.

4.  **The method for the 1-in-20 figure Wanda signs**, and the rule that she signs only when its 95% upper bound is within \$1.5 million (Section 7).

5.  **Nine acceptance tests** with pass marks (Section 9).

6.  **A data plan of \$53,000 and 33 developer days**, from \$115,000 and 45 days. Five requests are funded and six are not. \$62,000 stays unspent. The closed-account extract (DR-10) must start straight after the meeting, because the old billing system is switched off on 30 June and its backups are then destroyed. Tank monitors (DR-01) are not funded from this budget (Section 11).

**One question for the Chair.** The Board’s limit counts cap credits less hedge proceeds. It does not count what the options cost. If prices climb over the summer, an October purchase still passes the limit, but the options are by then expensive. In our test season that purchase shows \$0.7 million on the Board’s measure in a 1-in-20 winter and \$7.3 million once premium is included. The proposed rule brings the second figure to \$3.5 million. We recommend asking the Board for a second limit on the all-in cost. The model reports both, so the build need not wait.

(picture)

*Left: final enrolment against the rise in winter futures over the offer period, 2015-16 to 2025-26. Right: 40,000 simulated winters, before fees. The test season uses 27 February quotes and 46,600 eligible accounts. It is there to compare designs and is not a forecast, fee or hedge quantity for 2026-27.*

#### 2. Decisions, quantity and run dates

The model estimates the distribution of one season’s cap credits, hedge proceeds and option premium, for deliveries from 1 October to 30 April.

| **Run** | **When**                                                                | **Known**                                                | **Decides**                                                          |
|---------|-------------------------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------------------|
| A       | 15 June, after the futures settlement (dry run the business day before) | Futures curve, broker quotes, margins, eligible accounts | Fee and premium over the expected winter price; first hedge purchase |
| B       | Each Friday from 19 June to 25 September, then 30 September             | Enrolment to date, new curve and quotes                  | Lots to add, by contract month                                       |
| C       | First business day of each month, October to April                      | Final book, credits and gallons to date                  | Board figure; top-up if its upper bound passes \$1.5 million         |

#### 3. The model

Indices: z zone; p product; t calendar delivery day; m delivery month; w enrolment week; d trade date; c(m) the HO contract **one month after** delivery month m, so January gallons price from HOG. Prices are in \$/gal, temperatures in °F.

**Cap.** Expected price is the mean of the November to May contracts at the 15 June settlement, plus basis and margin.

(picture) (1)

D is 0 for No. 2, 0.25 for blend and 0.50 for K-1; b_(z) = b₂ + d_(z). The announced cap is rounded to end in 4 or 9 tenths of a cent, as every cap has since 2015. Equation 1 gives the past 33 caps to within \$0.014.

**Enrolment.** New accounts in week w depend on accounts not yet enrolled, the mailing and the deadline, and how far the winter strip has moved since the offer.

![Equation 2: n_w = (A - sum\_{j\<w} n_j) min{1, exp\[g0 + g1 x_w + beta (S_w - S_0 - (pi - 0.25)) + e_w\]} ; x_w = exp(-i_w/3) + exp(-T_w/21)](media/image3.png) (2)

(picture: Equation 3: N = sum n_w ; N_z,p = N s_z q_z,p) (3)

A is eligible accounts; i_(w) counts weeks from 0; T_(w) is days from week-end to 30 September. The premium enters as if a dearer cap were a lower market; this is an assumption (Section 10).

**Gallons per enrolled account.** An oil-only home burns in proportion to degree days H plus a steady base load r. Nearly half of automatic-delivery homes now behave as if they had a second heat source, most likely a heat pump. Above 25 °F they burn about a fifth of their old degree-day oil, rising to all of it at 0 °F.

![Equation 4: g_z,t = k \[r + (1-h) H + h {phi0 + (1-phi0) a} H\] (1+eps) ; a = min{1, max(0, (25 - theta)/25)}](media/image5.png) (4)

H = max(0, 65 − θ), where θ is the mean of the day’s high and low. Tanks are filled on every automatic visit, and total weekly deliveries follow the same week’s burn. Earlier weeks add nothing measurable, so no delivery lag is needed.

**Rack and posted price, and credit.** No. 2 and K-1 racks each follow HO one for one. K-1 also rises after sustained cold.

(picture: Equation 5: R2 = F_c(m),tau(t) + b2 + d_z + u_t ; RK = F_c(m),tau(t) + bK + d_z + gK C_t + v_t) (5)

(picture) (6)

(picture: Equation 7: L_m = sum over days t in m, zones, products of N_z,p g_z,t max(0, P - K)) (7)

τ(t) is the publication date of the price in force on day t: take the last rack business day on or before t, then the business day before it (Section 5). C_(t) is the ten-day mean of max(0, 15 − θ) at Bangor. Blend customers take blend from 10 November to 31 March and No. 2 otherwise. Gallons per account are the same for every product.

**Futures.** One random factor moves all seven contracts; volatility rises toward expiry and is set from broker quotes.

(picture) (8)

J_(c) is OH option expiry and v_(c) the quoted OH volatility at the +10% strike, which is where the cap sits. After J_(c), volatility stays at σ_(c). λ = 0.65 a year is fixed from exchange settlements (fitted 0.645). The first factor explains 99.5% of daily moves in the seven contracts.

**Hedge, Board figure and fee.**

(picture) (9)

(picture: Equation 10: Y = sum 42000 Q_m max(0, Fbar_m - X) ; X = S_0 + pi) (10)

![Equation 11: U_m,w = 42000 (Q_m,w - Q_m,w-1) \[F N(d1) - X N(d1 - sqrt V)\] ; d1 = (ln(F/X) + V/2)/sqrt V](media/image12.png) (11)

![Equation 12: B = P95\[sum L_m - Y\] ; G = sum L_m - Y + sum U_m,w ; f\* = E\[G\]/E\[N\]](media/image13.png) (12)

Q is lots held and κ is coverage. N̂_(w) is enrolment to date plus Equation 2 run to 30 September with e = 0 and the strip held at its current level. ḡ_(m) is normal gallons per account in month m over 20 past winters. F̄_(m) is the average settlement of contract c(m) over the business days of month m, which is what AT options pay. For OH, use the settlement of c(m) on J_(c). The strike is X = S₀ + π, the No. 2 cap in futures terms. P₉₅ is the 95th percentile. B is the Board figure, G the all-in cost and f\* the break-even fee per account.

In Equation 11, for a purchase on the run date V = v²T, with the AT volatility quoted at strike X and T the years to the last averaging day (OH: its own quote, to J_(c)). For later purchases inside the simulation, V is the mean, over all pairs of averaging days i and j, of the smaller of V_(i) and V_(j), where V_(i) is the Equation 8 variance from purchase to day i. Premiums are not discounted.

**Table 1. Symbols, units and sources, other than the estimated parameters**

| **Symbol**                             | **Unit**                                     | **Source**                                                                                                                       |
|----------------------------------------|----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| F, v_(c)                               | \$/gal; annual                               | Exchange settlements; Penhallow quotes on the run date                                                                           |
| M_(z), D_(p), 0.04                     | \$/gal                                       | Program terms, Sections 3 and 5                                                                                                  |
| θ, H, C                                | °F; degree days                              | Branch stations: Madawaska for Valley, Houlton, Bangor for Penobscot                                                             |
| s_(z), q_(z,p)                         | share                                        | Zone and product shares of the enrolled book, counted in billing (run A: last season’s)                                          |
| π, fee, κ                              | \$/gal; \$; ratio                            | Decisions. π is tried from 0.15 to 0.50 in steps of 0.05; κ starts at 1.00                                                       |
| e, ε, u, v                             | as equation                                  | Past residuals, drawn as whole seasons (workbook, Resid_seasons)                                                                 |
| Constants 65, 25, 15, 10 days, 3 weeks | —                                            | Fixed in advance: standard 65 °F base; fit is flat for cold thresholds of 15–25 °F, windows of 10–21 days and decay of 3–4 weeks |
| A, i, T, x                             | accounts; weeks; days; none                  | Mailing file; calendar; Equation 2                                                                                               |
| n, N, N̂, N_(z,p)                       | accounts                                     | Weekly enrolment count (runs B and C); Equations 2 and 3                                                                         |
| g, ḡ; a                                | gallons per account per day, per month; none | Equation 4; ḡ from 20 winters of station data                                                                                    |
| S, K, R, P, X, F̄                       | \$/gal                                       | Equations 1, 5, 6 and 10                                                                                                         |
| σ_(c), λ, J_(c), V                     | per √year; per year; date; none              | Equation 8 from quotes; 0.65; broker sheet; note to Equation 11                                                                  |
| Q; L, Y, U, B, G, f\*                  | lots of 42,000 gal; \$                       | Equations 7 and 9 to 12                                                                                                          |
| W, Φ, d₁                               | none                                         | Standard Brownian motion; normal distribution; Equation 11                                                                       |

#### 4. Parameters

**Table 2. Eleven parameters estimated from Company data**

|       | **Meaning**                            | **Start** | **Std error** | **Window**              | **Observations**               | **Reason for window**                                                                      |
|-------|----------------------------------------|-----------|---------------|-------------------------|--------------------------------|--------------------------------------------------------------------------------------------|
| γ₀    | Enrolment level, ln per week           | −4.409    | 0.038         | 2015-16 to 2025-26      | 173 weeks, 11 seasons          | All seasons had the same terms; rising and falling years are both needed                   |
| γ₁    | Mailing and deadline shape             | 1.366     | 0.042         | same                    | same                           | same                                                                                       |
| β     | Response to strip, per \$/gal          | 1.311     | 0.151         | same                    | same                           | same                                                                                       |
| k     | Gallons per equivalent degree day      | 0.0803    | 0.0035        | 2025-26 to 28 Feb       | Ledger, 1 season; error from 8 | Level drifts with heating habits; the ledger has no closed-account gap. Refresh on 15 June |
| r     | Base load, degree days per day         | 7.21      | 1.14          | 2019-20 to Feb 2026     | 261 zone-months, 7 seasons     | Second heat first appears in 2019                                                          |
| φ₀    | Oil share kept above 25 °F             | 0.198     | 0.026         | same                    | same                           | same                                                                                       |
| h     | Share with second heat                 | 0.496     | 0.026         | Status, Feb 2026        | 430 accounts                   | Current status, weighted to the enrolled book                                              |
| b₂    | No. 2 rack at Bangor less HO           | 0.059     | 0.003         | Oct–Apr from 1 Jul 2018 | 1,122 days, 8 seasons          | Level rose \$0.11 on 2 July 2018                                                           |
| d_(z) | Searsport less Bangor (Penobscot only) | −0.018    | \<0.001       | Jun 2015 to Feb 2026    | 2,703 days                     | No break                                                                                   |
| b_(K) | K-1 rack at Bangor less HO             | 0.541     | 0.007         | Oct–Apr from Oct 2015   | 1,557 days, 11 winters         | K-1 did not move in July 2018; early winters hold the big spikes                           |
| γ_(K) | K-1 response to cold, \$/gal per °F    | 0.0509    | 0.0028        | same                    | same                           | same                                                                                       |

Standard errors are clustered by season, except h (binomial, by zone) and k (the one-season-ahead error of 4.3%). γ: least squares on Equation 2 in logs. r, φ₀: monthly gallons per capped account regressed on days and the two parts of degree days, weighted by accounts (workbook, Volume_months). k: ledger gallons over the equivalent degree days in Equation 4. The July 2018 move fits the state’s change to ultra-low-sulfur heating oil; that cause is our inference, the move is in the data.

**Upkeep.** Refresh k and h each June. Re-estimate the rest each spring. Any parameter that moves by more than two standard errors comes back to the Committee before use.

#### 5. Data rules

- **Rack dates.** Until 31 August 2020 the file’s date is the day the price took effect, and the publication date is the previous row. From 1 September 2020 the date is the publication date, and the price takes effect on the next row. Posted prices confirm both: rebuilt this way, 99.9% of No. 2 days match. After DR-04, read the two dates directly.

- **Rack gaps.** The price published on 31 August 2020 and 14 Searsport K-1 prices are missing. Recover them from posted price less margin (and less 0.04 for K-1).

- **Join and roll.** Join rack to the settlement on its publication date. Use the front contract, except on its last trading day, when the rack already follows the next one. Never take a price change across two contracts.

- **Weather.** Seven days per station are missing; interpolate between neighbors. Winters are drawn whole, 2005-06 to 2024-25, without 29 February.

- **Gallons.** Use capped, automatic-delivery accounts. Leave out will-call tickets: those customers order by price and quantity, and move to automatic if they enrol.

- **Second heat.** For each automatic account, scale expected burn since the last fill to the gallons, with and without a change date after which Equation 4’s second-heat term applies. Score = fall in squared error ÷ the larger of 60 and the better fit’s squared error ÷ (fills − 1). A score above 16 counts. Today 205 of 430 do, and 192 of them score above 100.

- **Ledger.** Credits before 2019-20 used monthly average prices. Restate them at the price on the day of delivery before any comparison.

- **Enrolment weeks.** Week 0 ends on the first Friday on or after the announcement. The last, short week ends 30 September. Use the last settlement on or before each week-end.

- **Quotes.** Take Penhallow’s close on the run date, save every sheet, and interpolate volatility in strike over settlement.

#### 6. Running the model and the hedge rule

**Paths.** Draw 40,000, with the futures factor in antithetic pairs on exchange business days. For each path draw, independently and with equal chance, one weather winter (20), one season of u and v together (10), one of e (11) and one of ε (8). Local cold and HO moves showed no useful link over 54 winter months (correlation −0.15).

**Residuals.** e is the log residual of Equation 2. u is the No. 2 basis less b₂, or less −0.052 for winters before July 2018. v is the K-1 basis less b_(K) and γ_(K)C. ε is the test 4 error (forecast over actual gallons less 1) with its sign reversed, about its mean.

**Runs B and C.** Start from enrolment to date and the current curve and quotes. In run C the book is final, months gone by take actual credits, gallons and proceeds, and only the rest is simulated.

**Outputs.** Run A prints the break-even fee for each premium. Every run prints lots by delivery and contract month, the Board figure with its upper bound, the all-in cost, and cost by zone. Valley costs about 14% more per account than average and Penobscot 9% less. This specification keeps one fee.

**Rule for Albert.** On 15 June, buy Equation 9 lots for every month from October to April with κ = 1.00. Each Friday, recompute and buy any shortfall. Never sell. Round to whole lots by month. Strikes go to the nearest cent. If AT is not offered in size, use OH on the same contract at the same coverage. Raise κ by 0.05 until the upper bound in Section 7 is within \$1.5 million, at run A or at any later run. If κ = 1.30 is not enough, stop and refer to the Chair.

**Table 3. Hedge rules compared, \$ million (test season; replays of 2015-16 to 2025-26)**

| **Rule (coverage, instrument)**                  | **Mean premium** | **Board figure, 1-in-20** | **Chance above \$1.5M** | **All-in cost, 1-in-20** | **Worst replay, Board / all-in** |
|--------------------------------------------------|------------------|---------------------------|-------------------------|--------------------------|----------------------------------|
| v0.3: October, 0.755, same-month contract, OH    | 1.2              | 2.9                       | 11%                     | 7.5                      | 2.5 / 5.6                        |
| October, 1.00, OH                                | 1.8              | 0.7                       | 1.4%                    | 7.3                      | not run                          |
| October, 1.00, AT                                | 1.7              | 0.7                       | 1.6%                    | 7.3                      | 0.6 / 7.2                        |
| Weekly on accounts enrolled so far, 1.00, AT     | 1.7              | 0.7                       | 1.6%                    | 5.2                      | not run                          |
| **Weekly on expected book, 1.00, AT (proposed)** | **1.8**          | **0.5**                   | **1.1%**                | **3.5**                  | **0.6 / 3.9**                    |
| Weekly on expected book, 1.10, AT                | 2.0              | 0.3                       | 0.2%                    | 3.4                      | 0.5 / 4.2                        |
| Weekly on expected book, 1.00, OH                | 1.9              | 0.5                       | 1.1%                    | 3.7                      | 0.5 / 4.7                        |

The proposed rule has a price. It buys in June, before fees come in, and it pays for calls in years when prices then fall. Over the eleven replayed seasons (the last to February) it would have cost \$15.7 million all-in, against \$13.2 million for buying the full book in October. What it buys is a worst season of \$3.9 million instead of \$7.2 million. Replays assume strikes at the cap and today’s volatility, because past strikes and premiums are not on file.

#### 7. How far the Board figure can be relied on

**How it is produced.** B is the 95th percentile of credits less proceeds. It is then recomputed 200 times, 4,000 paths each, with all eleven parameters drawn as independent normals from Table 2. The hedge is still bought on the starting values. The 95th percentile of those 200 results is the upper bound. In the test season B is \$0.53 million and its upper bound \$1.10 million at κ = 1.00. At κ = 0.90 they are \$1.01 million and \$1.82 million, which would fail.

**What history can confirm.** Eleven seasons cannot prove a 1-in-20 figure. The draft’s check, accepting none or one exceedance in eleven, would pass a model whose true rate is 1 in 5 about 32% of the time. The figure therefore rests on parts that can be tested: prices, enrolment, gallons and credit arithmetic. As one check on the price part, the quotes imply a 23% standard deviation for the June-to-winter price move, and the eleven past moves also give 23%.

**What Wanda can say.** With the upper bound within \$1.5 million, she can say that credits less proceeds should stay under the limit in at least 19 winters of 20, given conditions like those since 2005. The figure is a good guide for choosing between hedge rules. She should not read it as a cap on total cost, or as covering a failure by the broker, a rack that stops following HO, or cold beyond the last twenty winters. Replayed under this rule, 2021-22 ends with proceeds \$1.0 million above credits. The hardest replay is 2017-18, at \$0.6 million, because the K-1 spike that winter cannot be hedged with HO.

#### 8. Changes from draft v0.3, and alternatives set aside

**Table 4. Departures from the draft**

| **Draft v0.3**                                              | **This specification**        | **Reason and evidence**                                                                                                                            |
|-------------------------------------------------------------|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Run once, 1 October, enrolment known                        | Runs A, B and C               | Fee and cap are set on 15 June. Enrolment stays open and ranged from 10,033 to 23,406 accounts; the mean past rate misses by 25%, Equation 2 by 9% |
| Gallons × call value, estimated apart                       | Simulated together            | More accounts enrol when prices rise. Ignoring this lowers mean credits by \$0.46M, and the 1-in-20 credits by \$2.4M                              |
| January gallons priced from HOF                             | One month later, HOG          | HOF stops trading in December. The terms and the AT quotes both use the next contract                                                              |
| Hedge slope 0.755                                           | Pass-through fixed at 1.00    | The rack file changed from effective to publication date in September 2020. With dates aligned the slope is 1.003 (se 0.004), R-squared 0.96       |
| Ten-year average basis                                      | From July 2018 only           | Average 0.024 mixes −0.052 and 0.059. Mean credits \$0.11M too low                                                                                 |
| K-1 and blend at No. 2 par                                  | Own basis and cold response   | About a quarter of gallons. \$0.37M of the \$1.84M credits in 2017-18 arose above par                                                              |
| 33.3% volatility for all months                             | Quotes by contract and strike | Quotes fall from 33.8% to 30.2% over the winter; one past average cannot follow the market                                                         |
| 18-term gallons regression; R-squared 0.95 on random months | Equation 4, level from ledger | With basis and slope the draft had 20 parameters. One season ahead it misses gallons by 9.9%, all errors high; Equation 4 misses by 4.3%           |
| Trend and posted-price terms                                | Second-heat share; price paid | The sample omits closed accounts, so its trend is too steep. Capped customers respond to the price they pay                                        |
| Tank monitors and option history, \$100,000                 | Five other requests, \$53,000 | Section 11                                                                                                                                         |

**Also tried.** Degree days alone miss by 21% one season ahead, as they ignore second heat. Last season’s gallons per degree day miss by 6.3%. Month dummies would cost eleven parameters and move no month by more than 2%. OH options expire a few days before month-end and pay on one day’s price; for similar premium, AT gives the lower all-in tail (Table 3). A second futures factor would add 0.5% of variance. On the draft’s open points: no wind data are held, so no wind term is proposed; fee by zone and lots by month are in Section 6.

#### 9. Acceptance tests

**Table 5. Tests and what they can show**

|     | **Test**                                                                    | **Pass mark**                                        | **Prototype**      | **Independent observations**          | **Can and cannot detect**                              |
|-----|-----------------------------------------------------------------------------|------------------------------------------------------|--------------------|---------------------------------------|--------------------------------------------------------|
| 1   | Posted price rebuilt from rack, margin and dates                            | 99.5% of days within \$0.0015, each zone and product | 99.9%, gaps filled | 2,700 publications                    | Finds 14 wrong days; misses a single one               |
| 2   | Credits from tickets against ledger, 2019-20 on                             | Within 0.5% or \$1,000 each season                   | Worst \$64         | 7 seasons, 3 with large credits       | Finds a wrong price rule; misses faults shared by both |
| 3   | Rack slope on HO                                                            | 1.00 ± 0.02; R-squared ≥ 0.90                        | 1.003; 0.96        | 2,700 days                            | Finds a slope error of 0.01 or a one-day shift         |
| 4   | Gallons one season ahead, actual weather                                    | RMSE ≤ 6%; none over 10%                             | 4.3%; 8.2%         | 8 seasons                             | True error could be 3.1% to 7.4%                       |
| 5   | Final enrolment, season left out                                            | RMSE ≤ 12%; none over 20%                            | 9.1%; 18.0%        | 11 seasons                            | True error could be 6.8% to 14.2%                      |
| 6   | Credits, given actual prices and weather                                    | Within 15% where over \$50,000                       | Worst 8.8%         | 5 seasons                             | Finds bias of 15%; says nothing on rarity              |
| 7   | Simulation against closed-form call value, enrolment and weather held fixed | Within 0.5% or 2 standard errors                     | For builder        | Unlimited                             | Coding errors only                                     |
| 8   | Hedge rule replayed                                                         | Board measure ≤ \$1.5M every season                  | Worst \$0.61M      | 10 full seasons, 5 with large credits | Finds gross failure; v0.3 fails at \$2.5M              |
| 9   | Board figure                                                                | Known-answer totals met; upper bound ≤ \$1.5M        | \$1.10M            | None direct (Section 7)               | Cannot confirm 1 in 20                                 |

Seasons are always held out whole, as the model will meet them. Forecast tests 4 and 8 use only data available on 15 June for gallons; enrolment parameters in tests 5 and 8 come from the other seasons, since too few precede the early ones. The workbook’s Known_answer sheet holds a hand-checkable case and the totals for test 9.

#### 10. Known limitations and effects left out

**Table 6. Effects, direction and size**

| **Limitation or omission**                                                                                                                         | **Direction**         | **Likely size (test season)**                                                                    |
|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|--------------------------------------------------------------------------------------------------|
| Fee and premium effects on enrolment cannot be estimated. The premium was \$0.25 every year. Use the model within \$0.20–0.30 and fees of \$79–149 | Unknown               | ±10% on enrolment moves mean credits by \$0.18M                                                  |
| More homes add second heat before winter                                                                                                           | Gallons too high      | −\$0.06M mean credits per 5 points on h                                                          |
| Customers burn less when oil is dear (elasticity −0.127 on price paid; left out)                                                                   | Either way            | \$0.03M mean credits for a 15% price move; \$0.07M on the Board figure                           |
| No. 2 basis also rises in cold, 0.0098 per °F (left out)                                                                                           | Board figure too low  | \$0.07M                                                                                          |
| Month effects on gallons (left out)                                                                                                                | Either way            | Under 2% of any month’s gallons                                                                  |
| Closed accounts missing from tickets. The sample overstates ledger gallons by 13% in 2015-16, 0.6% in 2025-26                                      | r, φ₀ and h uncertain | Level corrected by k. One standard error on r: \$0.06M mean credits, \$0.14M on the Board figure |
| Customers may cancel or sell the house. k is per enrolled account, so it carries the average rate                                                  | Either way            | Inside the 4.3% error on gallons                                                                 |
| Volatility read at one strike                                                                                                                      | Tail too low          | At the +20% strike quote: +\$0.22M mean credits, +\$0.02M on the Board figure                    |
| Quotes are indications without bid and offer; premiums are not discounted                                                                          | All-in cost too low   | About \$0.1M for each \$0.01 per gallon; about 2% of premium for six months at 4%                |

#### 11. Data to be collected

Requests are ranked by two tests. Does the data feed an equation or test? Will it still exist if we wait? Archives can be bought later, so they wait.

**Table 7. Ranked decisions: \$53,000 and 33 days funded; \$62,000 and 12 days left**

|     | **Request**                         | **Decision** | **Cost** | **Days** | **Deadline**     | **Reason**                                                                                               |
|-----|-------------------------------------|--------------|----------|----------|------------------|----------------------------------------------------------------------------------------------------------|
| 1   | DR-10 Closed accounts from Cardinal | **Fund**     | \$8,500  | 8        | 30 Jun           | System off and backups destroyed. Eq. 4, tests 2 and 4                                                   |
| 2   | DR-02 Offer and response log        | **Fund**     | \$14,000 | 11       | 15 Jun           | Only acceptances are kept; mailing file is cleared each October. Eq. 2, test 5                           |
| 3   | DR-03 Four questions at enrolment   | **Fund**     | \$9,500  | 5        | 15 Jun           | Second heat and tank position by home. Eqs. 3 and 4                                                      |
| 4   | DR-04 Two rack date fields          | **Fund**     | \$3,000  | 3        | 1 May            | Prevents a repeat of the 0.755 error. Eq. 5, test 1                                                      |
| 5   | DR-06 Daily K-1 and No. 2 offers    | **Fund**     | \$18,000 | 6        | Screen by 15 Jun | Quotes vanish each day, and cold spells are few. Eq. 5, tests 3 and 6. Weakest of the five; first to cut |
| 6   | DR-11 All active tickets            | Defer        | \$6,000  | 9        | Any time         | DR-03 answers the same question for the enrolled book                                                    |
| 7   | DR-05 Option price history          | Defer        | \$22,000 | 4        | Any time         | Archive. Would improve past premiums in test 8 only                                                      |
| 8   | DR-07 Hourly weather                | Defer        | \$19,000 | 6        | Any time         | Archive. No equation is hourly                                                                           |
| 9   | DR-01 Tank monitors                 | Decline      | \$78,000 | 12       | —                | Credit is paid on gallons delivered                                                                      |
| 10  | DR-09 Thermostat panel              | Decline      | \$41,000 | 9        | —                | No equation uses it; volunteers                                                                          |
| 11  | DR-08 Competitor prices             | Decline      | \$26,000 | 3        | —                | No equation or test uses it                                                                              |

**Amanda’s request for tank monitors.** She is right that homes do not burn as the routes assume, and the tickets already show why. At 40 °F a second-heat home burns 38% of the oil of an oil-only home. At 0 °F it burns the same. So a degree-day route reaches it too early in October and April and too late in a cold snap. Dispatch can identify these homes now from fills, at no cost to this budget. Volume is not where cap estimates go most wrong: setting the season’s gallons error to zero moves the 1-in-20 Board figure by about \$1,000. Monitors would also start after the 15 June decision, and adding them to the five funded requests would cost \$131,000 against \$115,000. If monitors pay for themselves in fewer trips, that is a case for the Operations budget. The vendor’s 31 March deadline is no reason to decide it here.

**Table 8. Fields to collect**

| **Field**                                                                                                  | **How recorded**                                                                                         | **Owner**         | **From**                        | **Feeds**         |
|------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|-------------------|---------------------------------|-------------------|
| Account, zone, product, gallons, date, delivery type, program flag, open and close dates (closed accounts) | Contractor extract; accept if capped gallons match the ledger within 1% each season                      | Sergio Montgomery | Start 30 Mar, reconciled 29 May | Eq. 4             |
| Account, offer date, fee, channel, response, response date                                                 | Mailing file loaded in June and kept; branch and telephone declines logged; non-responders closed 30 Sep | Olivia Dunn       | 15 Jun                          | Eq. 2             |
| Tank indoors or out; other heating, its type and year                                                      | Two enrolment screen fields, form and call script                                                        | Olivia Dunn       | 15 Jun                          | Eqs. 3, 4         |
| Rack publication time; effective date                                                                      | Feed loader writes both                                                                                  | Sergio Montgomery | 1 May                           | Eq. 5             |
| Supplier, product, price, gallons available, allocation status, time                                       | Clerk enters each quote daily, Nov to Mar                                                                | Albert Brown      | Screen 12 Jun, data 1 Nov       | Eq. 5             |
| Strike, premium, date, lots and proceeds of each option trade; each Penhallow sheet                        | Trade log and saved files; no cost                                                                       | Albert Brown      | 15 Jun                          | Eqs. 9–11, test 8 |

We also ask that destruction of the Cardinal backups be held until the extract is reconciled. All screens and loaders must be finished by 12 June, because the developers move to propane billing after 15 June. The 12 spare days are cover for DR-10 and DR-02. Noah’s own build time is assumed to sit outside the 45 days.

## WinterCap\_Model\_Supporting\_Workbook.xlsx

[Open the file](output/WinterCap_Model_Supporting_Workbook.xlsx) · Excel workbook, 828 KB

**Sheet: Index**

| WinterCap Cap Cost and Hedge Model: supporting workbook |   |   |   |   |
|---|---|---|---|---|
| Supports the model specification for the Model Risk Committee, 26 March 2026. Data to 28 February 2026. |   |   |   |   |
| Blue = figure from a source file or from a calculation run outside the workbook; black = live formula. The test season is a test case for judging the design. It is not a fee, hedge or cost estimate for 2026-27. |   |   |   |   |
| figure in the specification | value | sheet and cell | source file | spec section |
| Parameters, eleven | see sheet | Parameters | as listed there | 4 |
| Hedge slope, v0.3 join | 0.7547 | Rack\_dates F4 | rack\_and\_posted\_prices, ho\_futures\_settlements | 8 |
| Hedge slope, corrected | 1.0026 | Rack\_dates F5 | same | 8 |
| No. 2 basis before / after July 2018 | -0.052 / 0.059 | Rack\_dates J6, F6 | same | 4, 8 |
| Enrolment response beta | 1.3108 | Enrolment O7 | wintercap\_program\_history, ho\_futures\_settlements | 4 |
| Enrolment error, season left out | 0.0913 | Enrolment Q24 | same | 9 |
| Gallons error one season ahead, specified | 0.0431 | Volume\_seasons D28 | history, tickets, weather | 8, 9 |
| Gallons error one season ahead, v0.3 | 0.0991 | Volume\_seasons E28 | same | 8 |
| Sample over ledger, 2015-16 | 0.1312 | Volume\_seasons F5 | tickets, history | 10 |
| Second-heat share h | 0.4955 | Heat\_pump\_accounts K9 | tickets, weather | 4 |
| Restated credits 2021-22 | 7,028,864.10 | Credits\_reconciliation I11 | tickets, posted prices, history | 9 |
| K-1 credit above par, 2017-18 | 372935 | Credits\_reconciliation F22 | same | 8 |
| Board figure, proposed rule at 1.00 | 531921 | Hedge\_policies D11 | simulation | 6 |
| Board figure, v0.3 rule | 2,865,522.73 | Hedge\_policies D5 | simulation | 6 |
| All-in 1-in-20: October 1.00 AT / proposed | 7,288,249 / 3,539,731 | Hedge\_policies G8, G11 | simulation | 6 |
| Upper bound of Board figure at 1.00 | 1,101,289.07 | Board\_figure C8 | simulation | 7 |
| Effect of a perfect gallons model | 1287.8 | Sizing | simulation | 11 |
| Data plan: cost and days | \$53,000, 33 days | Data\_requests E17, F17 | data\_requests\_project\_26-114 | 11 |
| sheet |   | contents |   |   |
| Parameters |   | Starting values, errors, windows |   |   |
| Rack\_dates, Futures\_roll, K1\_cold |   | Date and roll rules applied; basis and K-1 |   |   |
| Enrolment |   | Weekly data, regression, left-out seasons |   |   |
| Heat\_pump\_accounts, Volume\_months, Volume\_seasons |   | Gallons model and its tests |   |   |
| Credits\_reconciliation |   | Tickets to ledger; end-to-end credit check |   |   |
| Quotes\_vol |   | Broker quotes to simulation volatility |   |   |
| Draft\_v03\_check, Other\_checks |   | v0.3 figures reproduced; smaller statistics |   |   |
| Hedge\_policies, Sizing, Board\_figure |   | Simulation results |   |   |
| Tests, Data\_requests |   | Acceptance tests; ranked requests |   |   |
| Known\_answer, Resid\_seasons |   | For the builder |   |   |

**Sheet: Parameters**

| Starting values of the eleven parameters |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Values link to the calculation sheets; the rounded values in column D are those printed in the specification and used in the simulations. Standard errors for rows marked c are clustered by season and computed outside the workbook. |   |   |   |   |   |   |   |   |
| symbol | meaning and unit | value (live) | used | std error | window | observations | reason for window | sheet |
| g0 | Enrolment hazard level, ln per week | -4.4092 | -4.409 | 0.038 c | 2015-16 to 2025-26 | 173 weeks, 11 seasons | All seasons on the same offer terms | Enrolment |
| g1 | Mailing and deadline shape | 1.3656 | 1.366 | 0.042 c | same | same | same | Enrolment |
| beta | Response to the strip, per \$/gal | 1.3108 | 1.311 | 0.151 c | same | same | Needs rising and falling years; one or two seasons cannot show it | Enrolment |
| k | Gallons per equivalent degree day per enrolled account | 0.0803 | 0.0803 | 0.0035 | 2025-26 to 28 Feb | 1 season; error from 8 | Last season of the ledger. Free of the survivor gap and of older heating habits. Refresh when the season closes | Volume\_seasons |
| r | Base load, equivalent degree days per day | 7.2052 | 7.21 | 1.14 c | 2019-20 to Feb 2026 | 261 zone-months, 7 seasons | Second heat first appears in 2019 | Volume\_months |
| phi0 | Oil share of degree-day burn left above 25 F, second-heat homes | 0.1977 | 0.198 | 0.026 c | same | same | same | Volume\_months |
| h | Share of automatic accounts with second heat | 0.4955 | 0.496 | 0.0258 | Status at Feb 2026 | 430 accounts | Weighted to enrolled accounts by zone. Current status is what the next season needs | Heat\_pump\_accounts |
| b2 | No. 2 rack at Bangor less HO, \$/gal | 0.059 | 0.059 | 0.0026 c | Oct-Apr from 1 Jul 2018 | 1122 | Level moved by \$0.11 on 2 July 2018 | Rack\_dates |
| dS | Searsport less Bangor, \$/gal | -0.0179 | -0.018 | 0.0001 c | Jun 2015 to Feb 2026 | 2703 | No break in the series | Rack\_dates |
| b\_K | K-1 rack at Bangor less HO, \$/gal | 0.5413 | 0.541 | 0.0066 c | Oct-Apr from Oct 2015 | 1557 | K-1 level did not move in July 2018; early winters hold the largest spikes | K1\_cold |
| gamma\_K | K-1 response to the cold index, \$/gal per F | 0.0509 | 0.0509 | 0.0028 c | same | 1557 | same | K1\_cold |
| Count: 11 of 12 allowed under MS-07 4.1. |   |   |   |   |   |   |   |   |

**Sheet: Data\_requests**

| Data requests ranked, with decision and cost |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: data\_requests\_project\_26-114.xlsx. Change a decision in column D to Fund or Defer and the totals follow. |   |   |   |   |   |   |   |
| rank | ref | request | decision | cost, \$ | developer days | last date it can be captured | reason |
| 1 | DR-10 | Closed accounts from Cardinal | Fund | 8500 | 8 | 30 Jun 2026 | System off 30 June and backups destroyed that week. Removes the survivor gap in tickets. Equation 4, tests 2 and 4. |
| 2 | DR-02 | Offer and response log | Fund | 14000 | 11 | 15 Jun 2026 | Only acceptances are kept today; the mailing file is cleared in October. Equation 2, test 5. |
| 3 | DR-03 | Four questions at enrolment | Fund | 9500 | 5 | 15 Jun 2026 | Second heat and tank position for each enrolled home. Equations 3 and 4, test 4. |
| 4 | DR-04 | Rack feed dates as two fields | Fund | 3000 | 3 | 1 May 2026 | The one-column date caused the 0.755 hedge slope. Equation 5, test 1. |
| 5 | DR-06 | Daily K-1 and No. 2 winter offers | Fund | 18000 | 6 | 1 Nov 2026 | Quotes last a day and are not kept; screen must be built before 15 June. Equation 5, tests 3 and 6. |
| 6 | DR-11 | Full ticket extract, active accounts | Defer | 6000 | 9 | Any time | Would narrow h, but the sample serves and DR-03 asks the enrolled book. Revisit in November. |
| 7 | DR-05 | HO option settlement history | Defer | 22000 | 4 | Any time | Archive from 2006, price steady. Improves the premiums in test 8 only. Quotes at run date set the model. |
| 8 | DR-07 | Hourly gridded weather | Defer | 19000 | 6 | Any time | Archive from 1980. Branch stations give 20 complete winters with 7 days missing per zone. No equation is hourly. |
| 9 | DR-01 | Tank monitors, 500 accounts | Decline | 78000 | 12 | n/a | Credit is paid on gallons delivered, not burned. A perfect gallons model changes the Board figure by about \$1,000. |
| 10 | DR-09 | Smart thermostat panel | Decline | 41000 | 9 | n/a | Volunteers, and no equation uses indoor temperature. |
| 11 | DR-08 | Competitor price survey | Decline | 26000 | 3 | n/a | No equation or test uses competitor prices. |
|   |   | Funded |   | 53000 | 33 |   |   |
|   |   | Approved |   | 115000 | 45 |   |   |
|   |   | Left unspent |   | 62000 | 12 |   |   |
|   |   | All requests |   | 245000 | 76 |   |   |
|   |   | If DR-01 were added |   | 131000 | 45 |   |   |

**Sheet: Hedge\_policies**

| Hedge rules compared |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Simulation of the test season (40,000 paths; see Known\_answer) and replay of past seasons. Board measure = cap credits less hedge proceeds. All-in cost = Board measure plus option premium, before enrolment fees. Option values use the model variance (second form of V under Equation 11), without … |   |   |   |   |   |   |   |
| rule | premium, mean | Board measure, mean | Board measure, 1-in-20 | chance above \$1.5M | all-in cost, mean | all-in cost, 1-in-20 | all-in cost, 1-in-100 |
| Draft v0.3: first week of October, 0.755, same-name contract, OH | 1,245,122.48 | 554904 | 2,865,522.73 | 0.1134 | 1,800,026.52 | 7,496,306.78 | 15,333,499.10 |
| October, 0.755, correct contract, OH | 1,379,999.54 | 418934 | 2,209,306.32 | 0.0851 | 1,798,933.99 | 7,341,305.08 | 15,049,783.68 |
| October, 1.00, OH | 1,827,890.69 | -29080.5 | 673442 | 0.0143 | 1,798,810.17 | 7,312,346.43 | 14,662,154.52 |
| October, 1.00, AT | 1,712,285.57 | 87537.1 | 743674 | 0.0162 | 1,799,822.64 | 7,288,248.85 | 14,696,090.18 |
| Weekly on accounts enrolled to date, 1.00, AT | 1,709,237.53 | 87537.1 | 743674 | 0.0162 | 1,796,774.60 | 5,246,746.48 | 10,070,814.57 |
| Weekly on expected final book, 0.90, AT | 1,626,336.64 | 168068 | 1,010,846.82 | 0.0299 | 1,794,404.32 | 3,836,940.20 | 7,072,242.55 |
| Weekly on expected final book, 1.00, AT | 1,807,454.53 | -13550.2 | 531921 | 0.0113 | 1,793,904.28 | 3,539,730.84 | 6,295,620.26 |
| Weekly on expected final book, 1.10, AT | 1,987,907.34 | -194662 | 277564 | 0.0016 | 1,793,244.89 | 3,389,920.77 | 5,691,056.28 |
| Weekly on expected final book, 1.20, AT | 2,168,927.88 | -376081 | 164553 | 0 | 1,792,846.67 | 3,369,443.81 | 5,317,359.18 |
| Weekly on expected final book, 1.00, OH | 1,936,322.58 | -142672 | 527156 | 0.0109 | 1,793,650.51 | 3,661,079.55 | 6,467,559.49 |
| Weekly on expected final book, 1.10, OH | 2,129,614.36 | -336658 | 291661 | 0.0033 | 1,792,956.58 | 3,583,077.31 | 6,096,689.34 |
| Replay of past seasons, \$ (restated credits; enrolment parameters from the other seasons, k from the season before) |   |   |   |   |   |   |   |
| Strikes and premiums paid are not in the history workbook. The replay assumes strikes at the No. 2 cap and premiums at current volatility, so premiums are indicative. |   |   |   |   |   |   |   |
| season | restated credits | Board: lots actually bought, October | Board: v0.3 rule | Board: proposed rule 1.00 | All-in: October, lots actually bought | All-in: October, 1.00 x book | All-in: proposed rule 1.00 |
| 2015-16 | 0 | 0 | 0 | 0 | 64266.1 | 74040.9 | 1,138,215.36 |
| 2016-17 | 10774.3 | 10774.3 | 10774.3 | 10774.3 | 233800 | 312955 | 813358 |
| 2017-18 | 1,839,440.61 | 725067 | 1,065,901.41 | 614308 | 1,585,993.28 | 1,507,534.45 | 1,497,798.58 |
| 2018-19 | 114012 | 99429.7 | 89013.7 | 31019.8 | 1,047,513.48 | 1,265,876.90 | 1,194,524.37 |
| 2019-20 | 7740.41 | 7740.41 | 7740.41 | 7740.41 | 1,162,462.89 | 1,289,081.86 | 1,180,898.52 |
| 2020-21 | 2,069,972.18 | 398775 | 827196 | -524870 | 579145 | -172983 | 356397 |
| 2021-22 | 7,028,864.10 | 1,771,606.50 | 2,469,663.30 | -996113 | 2,633,967.24 | 366299 | 368105 |
| 2022-23 | 0 | 0 | 0 | 0 | 798277 | 1,053,126.83 | 2,915,603.35 |
| 2023-24 | 841550 | 630509 | 460774 | -155862 | 4,898,927.41 | 7,236,628.04 | 3,940,208.20 |
| 2024-25 | 0 | 0 | 0 | 0 | 110942 | 111337 | 1,323,217.59 |
| 2025-26 | 9207.02 | 9207.02 | 9207.02 | 9207.02 | 145809 | 128304 | 969616 |
| Highest | 7,028,864.10 | 1,771,606.50 | 2,469,663.30 | 614308 | 4,898,927.41 | 7,236,628.04 | 3,940,208.20 |
| Total | 11,921,561.00 | 3,653,109.20 | 4,940,270.60 | -1,003,794.73 | 13,261,103.41 | 13,172,200.37 | 15,697,940.79 |

**Sheet: Board\_figure**

| How far the 1-in-20 figure can be relied on |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Left: 200 draws of all eleven parameters from their standard errors, hedge bought with the starting values, 4,000 paths each. Right: chance that the v0.3 test (none or one exceedance in 11 seasons) passes a model whose true exceedance rate is wrong. |   |   |   |   |   |   |   |
| Board figure, \$ | coverage 0.90 | coverage 1.00 | coverage 1.10 | coverage 1.20 | true exceedance rate | passes, 11 seasons | passes, 10 seasons |
| Mean | 1,083,884.26 | 586720 | 312321 | 184034 | 0.05 | 0.8981 | 0.9139 |
| 5th percentile | 562322 | 280359 | 160817 | 109844 | 0.1 | 0.6974 | 0.7361 |
| Median | 1,009,763.58 | 532556 | 270276 | 163764 | 0.15 | 0.4922 | 0.5443 |
| 95th percentile (upper bound) | 1,819,812.48 | 1,101,289.07 | 603365 | 329183 | 0.2 | 0.3221 | 0.3758 |
| Share of draws above \$1.5M | 0.155 | 0.01 | 0 | 0 | 0.3 | 0.113 | 0.1493 |
|   |   |   |   |   | 0.4 | 0.0302 | 0.0464 |
| draw | coverage 0.90 | coverage 1.00 | coverage 1.10 | coverage 1.20 |   |   |   |
| 1 | 876394 | 451861 | 224484 | 148495 |   |   |   |
| 2 | 1,177,621.03 | 636542 | 328616 | 183454 |   |   |   |
| 3 | 594252 | 291349 | 178030 | 125195 |   |   |   |
| 4 | 1,533,657.18 | 934762 | 514084 | 305046 |   |   |   |
| 5 | 698529 | 375853 | 203274 | 129746 |   |   |   |
| 6 | 624537 | 306055 | 162281 | 116800 |   |   |   |
| 7 | 1,264,903.86 | 710631 | 364820 | 202206 |   |   |   |
| 8 | 863799 | 392424 | 207015 | 147275 |   |   |   |
| 9 | 548016 | 262221 | 141427 | 108942 |   |   |   |
| 10 | 1,237,706.38 | 675949 | 343784 | 200114 |   |   |   |
| 11 | 934809 | 461720 | 214064 | 141343 |   |   |   |
| 12 | 1,024,859.29 | 546998 | 281766 | 158059 |   |   |   |
| 13 | 1,680,496.69 | 921165 | 451581 | 251319 |   |   |   |
| 14 | 873775 | 438940 | 245948 | 139741 |   |   |   |
| 15 | 2,449,805.98 | 1,646,382.32 | 1,024,964.16 | 529419 |   |   |   |
| 16 | 713050 | 333690 | 170335 | 115018 |   |   |   |
| 17 | 1,208,436.03 | 611050 | 310933 | 173422 |   |   |   |
| 18 | 567042 | 276246 | 146698 | 97527.4 |   |   |   |
| 19 | 687604 | 338881 | 184957 | 123905 |   |   |   |
| 20 | 976694 | 508035 | 271098 | 173172 |   |   |   |
| 21 | 627052 | 313024 | 169878 | 109892 |   |   |   |
| 22 | 1,261,407.30 | 732985 | 372238 | 205359 |   |   |   |
| 23 | 665303 | 332484 | 175212 | 115475 |   |   |   |
| 24 | 2,108,247.80 | 1,301,463.38 | 654478 | 368819 |   |   |   |
| 25 | 962711 | 484078 | 247218 | 150900 |   |   |   |
| 26 | 1,053,048.44 | 568148 | 296825 | 180943 |   |   |   |
| 27 | 965209 | 530001 | 260510 | 156880 |   |   |   |
| 28 | 629307 | 301779 | 168566 | 112006 |   |   |   |
| 29 | 1,095,382.47 | 555902 | 298964 | 195620 |   |   |   |
| 30 | 727838 | 335490 | 167670 | 111745 |   |   |   |
| 31 | 1,854,038.61 | 1,101,155.03 | 611539 | 323297 |   |   |   |
| 32 | 1,099,714.99 | 549555 | 272585 | 166991 |   |   |   |
| 33 | 745026 | 371149 | 199860 | 127587 |   |   |   |
| 34 | 970635 | 461250 | 238809 | 143588 |   |   |   |
| 35 | 942888 | 467828 | 239816 | 141208 |   |   |   |
| 36 | 583894 | 270848 | 152599 | 111279 |   |   |   |
| 37 | 1,541,063.04 | 907842 | 448552 | 221489 |   |   |   |
| 38 | 1,228,433.28 | 654265 | 335811 | 174790 |   |   |   |
| 39 | 803456 | 383741 | 207196 | 140496 |   |   |   |
| 40 | 1,559,458.17 | 935150 | 507716 | 289574 |   |   |   |
| 41 | 780032 | 399683 | 212662 | 134244 |   |   |   |
| 42 | 1,918,644.41 | 1,103,835.66 | 602935 | 329127 |   |   |   |
| 43 | 612319 | 288762 | 165832 | 122818 |   |   |   |
| 44 | 1,296,065.79 | 702425 | 370524 | 197282 |   |   |   |
| 45 | 674329 | 335813 | 196958 | 131477 |   |   |   |
| 46 | 1,386,389.07 | 753301 | 398185 | 222395 |   |   |   |
| 47 | 1,550,312.03 | 859685 | 452226 | 249852 |   |   |   |
| 48 | 519627 | 270655 | 165386 | 119819 |   |   |   |
| 49 | 1,262,485.49 | 678057 | 338593 | 191181 |   |   |   |
| 50 | 848098 | 420903 | 233896 | 153380 |   |   |   |

… (150 more rows in the original file)

**Sheet: Sizing**

| Dollar size of each choice, omission and one-standard-error move |   |   |   |
|---|---|---|---|
| Test season, hedge at 1.00 set with the starting parameters. Change from base. Monte Carlo standard error: about \$20,000 on mean credits, \$10,000 on the Board figure; common random numbers are used, so differences are tighter. |   |   |   |
| case | mean credits | credits, 1-in-20 | Board figure, 1-in-20 |
| Base | 1,799,433.30 | 9,174,613.07 | 531921 |
| K-1 and blend gallons valued at No. 2 par (v0.3) | -49736.3 | -160283 | -194825 |
| Enrolment fixed, not linked to price (v0.3) | -459165 | -2,422,329.57 | -272746 |
| No heat-pump term | 609091 | 3,049,007.36 | 2,404,742.64 |
| K-1 cold response set to zero | -36521.4 | -117459 | -161334 |
| Basis 0.024 instead of 0.059 in the strike (v0.3) | -110317 | -402621 | -16937.8 |
| Paid-price elasticity -0.127 omitted: 15% price move | -34279.2 | -174776 | -69659.1 |
| Further heat-pump conversions by winter: h +0.05 | -61400.3 | -315978 | -103870 |
| k +1 se | 78431.1 | 399890 | 194889 |
| r +1 se | 62929.9 | 325553 | 137345 |
| phi0 +1 se | 19746.1 | 108975 | 38305.2 |
| h +1 se | -31928.2 | -171879 | -56300.6 |
| beta +1 se | 69188.5 | 370692 | 59846.7 |
| g0 +1 se | 49849.8 | 250455 | 52294.3 |
| g1 +1 se | 32860.6 | 179188 | 41507.1 |
| b\_K +1 se | 4047.53 | 11604 | 10846.5 |
| gamma\_K +1 se | 2285.34 | 5651.36 | 10924.8 |
| Volatility from ATM quotes | -162513 | -804189 | -16716.6 |
| Volatility from +20% strike quotes | 222972 | 1,105,379.16 | 22302.7 |
| No. 2 basis cold response 0.0098 \$/gal per F omitted (level held) | 7005 | 21247 | 74405 |
| Gallons model made perfect (season error set to zero) | 0 | -29963.7 | 1287.8 |
| Std deviation of season credits, base / perfect gallons model | 4,033,839.92 | 4,032,096.82 |   |
| Cost per account relative to program average: Valley / Houlton / Penobscot | 1.1437 | 1.0658 | 0.9147 |

**Sheet: Tests**

| Acceptance tests: pass marks and what the prototype scored |   |   |   |   |   |
|---|---|---|---|---|---|
| Numbers match Section 9 of the specification. |   |   |   |   |   |
| test | what is tested | pass mark | prototype | independent observations | what it can and cannot detect |
| 1 | Posted price rebuilt from rack, margins and date rules | 99.5% of zone-product-days within \$0.0015 | 99.9% No. 2; 99.4% Searsport K-1 and blend before filling 14 missing days, 99.9% after | About 2,700 publications | Finds any run of 14 or more wrong days; misses a single bad day |
| 2 | Credits recomputed from tickets against ledger, 2019-20 on | Within 0.5% of ledger or \$1,000 | Worst \$64 (seven seasons) | 7 seasons, 3 with material credits | Finds a wrong price rule; cannot see errors common to tickets and ledger |
| 3 | Rack slope on HO | 1.00 +/- 0.02 and R-squared at least 0.90 | 1.003, 0.96 | 2,700 days | Finds a slope error of 0.01 or more, or any one-day shift |
| 4 | Gallons one season ahead, actual weather | Root mean square error at most 6%; no season over 10% | 4.3%; worst 8.2% | 8 seasons | True error could be 3.1% to 7.4% |
| 5 | Final enrolment, season left out | Root mean square at most 12%; none over 20% | 9.1%; worst 18.0% | 11 seasons | True error could be 6.8% to 14.2% |
| 6 | Credits given actual prices and weather | Within 15% where credits exceed \$50,000 | Worst 8.8% (five seasons) | 5 seasons | Finds errors of 15% or more; not the rarity of a season |
| 7 | Simulation against closed form | Within 0.5% or 2 standard errors | Builder to run | Simulation, no limit | Coding errors only |
| 8 | Hedge rule replayed, parameters from other seasons | Credits less proceeds at most \$1.5M in each season | Worst \$0.61M (2017-18) | 10 full seasons, 5 with material credits | Finds gross failure; v0.3 rule fails at \$2.47M |
| 9 | Board figure | 95% upper bound at most \$1.5M; known-answer totals met | \$1.10M at coverage 1.00 | Not testable on 11 seasons | See Board\_figure |

**Sheet: Draft\_v03\_check**

| What v0.3 reported, reproduced, and what changes |   |   |   |
|---|---|---|---|
| Each v0.3 figure was rebuilt from the source files before it was set aside. |   |   |   |
| v0.3 item | v0.3 figure | reproduced | finding |
| Degree-day coefficient | 0.0688 | 0.0688 | Reproduced with all sample accounts (automatic and will-call) and accounts counted from first ticket. |
| Degree days squared, per 10,000 | 0.0771 | 0.0771 | Picks up second-heat homes, which burn oil mainly in cold weather. |
| Trend per month | -0.2047 | -0.2047 | Combines heat-pump conversion, price response and a sample that leaves out closed accounts. |
| Log price | -7.71 | -7.71 | Response is to the price paid (elasticity -0.127, se 0.004), not the posted price. A capped customer pays no more than the cap. |
| R-squared | 0.96 | 0.959 | 18 coefficients. Degree days alone reach 0.904 in the same sample: season drives the fit. |
| R-squared, random 20% held out | 0.95 | 0.952 | Random months share a season with the fitting data. One season ahead the same regression misses by 9.9% (Volume\_seasons). |
| Hedge slope | 0.755 | 0.7547 | With publication dates and the roll rule the slope is 1.003, R-squared 0.96. |
| Average basis (figure not stated in v0.3) |   | 0.0241 | Mixes two levels: -0.052 before July 2018 and 0.059 since. |
| Volatility, front month, ten years | 0.333 | 0.3335 | One figure for every month. Quotes run from 33.8% (Nov contract) to 30.2% (May contract) at the +10% strike. |
| Parameters estimated from Company data in v0.3: 18 regression coefficients (constant included), basis, hedge slope = 20, against a limit of 12. |   |   |   |
| Slope of daily rack change on front HO change | same stamped day | HO one day earlier | days |
| OilDesk period, to 31 Aug 2020 | -0.009 | 0.982 | 1,324 |
| Terminal Price Service, from 1 Sep 2020 | 0.989 | -0.065 | 1,378 |

**Sheet: Other\_checks**

| Smaller statistics quoted in the specification |   |   |   |
|---|---|---|---|
| Run outside the workbook from the source files named. Cap check at the foot is live. |   |   |   |
| statistic | value | std error | method and source |
| Elasticity of gallons to the price paid | -0.127 | 0.004 | Log of gallons per fill over expected burn, on log of price paid (lower of cap and posted) and trend, within account; oil-only automatic accounts; tickets, posted prices, weather |
| Trend in gallons once price paid is included, per year | -0.0012 | 0.0002 | Same regression |
| Weekly deliveries on burn index, same week | 122.4 | 7.5 | Automatic accounts, Oct 2015 to Apr 2019, weekly totals on current and five earlier weeks of 0.5 + 0.0885 x degree days, summed over zones |
| one week earlier | 5.8 | 10.1 | Same regression |
| two weeks earlier | -18.8 | 9.9 | Same |
| three weeks earlier | 4.4 | 9.9 | Same |
| four weeks earlier | -2.5 | 9.9 | Same |
| five weeks earlier | 0.5 | 7.4 | Same |
| Correlation of monthly HO change with cold at Houlton, Nov-Mar | -0.15 |   | 54 winter months; same-contract log changes against temperature departure from normal |
| Share of variance in first factor, seven winter contracts | 0.995 |   | Mean over eleven summers (15 Jun to 25 Oct) of the first eigenvalue of the correlation matrix of daily changes; lowest year 0.992 |
| Volatility decay lambda, from settlements by contract rank | 0.645 |   | Log of realized volatility on time to delivery, ranks 1 to 12 |
| No. 2 basis response to cold index, since July 2018 | 0.0098 | 0.0012 | Oct-Apr days, clustered by season |
| Slope of Bangor K-1 rack on HO, dates aligned | 0.982 | 0.013 | Daily changes; R-squared 0.75 |
| Posted No. 2 days matched to \$0.0015 by rebuilt rack | 0.9997 |   | 3,924 calendar days a zone; the one miss is the price published 31 Aug 2020 |
| Posted No. 2 days matched after Sep 2020 if the date is read as effective | 0.027 |   | Valley; mean gap \$0.041 |
| Month effect left out: Oct / Nov / Dec | 0.015 |   | Nov -0.019, Dec 0.003. Actual over fitted gallons, Volume\_months data |
| Month effect left out: Jan / Feb / Mar / Apr | -0.012 |   | Feb 0.012, Mar 0.000, Apr 0.017 |
| Cap formula against announced caps, Houlton: S0 + basis + margin + \$0.25 |   |   |   |
| season | S0 | margin | announced cap less formula (basis -0.052 to 2017-18, 0.059 after) |
| 2015-16 | 1.9522 | 0.65 | 0.0038 |
| 2016-17 | 1.6121 | 0.682 | -0.0031 |
| 2017-18 | 1.5773 | 0.714 | -0.0003 |
| 2018-19 | 2.0141 | 0.746 | -0.0051 |
| 2019-20 | 1.8386 | 0.778 | -0.0066 |
| 2020-21 | 1.2424 | 0.81 | -0.0074 |
| 2021-22 | 2.0073 | 0.842 | -0.0093 |
| 2022-23 | 3.5937 | 0.92 | -0.0137 |
| 2023-24 | 2.4163 | 0.94 | -0.0013 |
| 2024-25 | 2.7061 | 0.96 | -0.0061 |
| 2025-26 | 2.4771 | 0.98 | -0.0071 |

**Sheet: Enrolment**

| Weekly enrolment and the winter strip |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sources: wintercap\_program\_history.xlsx (Weekly\_enrolment, Season\_history) and ho\_futures\_settlements.csv. S = simple mean of the November to May contracts at the week-ending settlement; S0 = same on the announcement date. ln hazard = g0 + g1 x + beta (S - S0), x = exp(-i/3) + exp(-days to 30 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| season | week ending | week i | new enrolments | eligible | enrolled before | S0 | S | days to 30 Sep | x | S - S0 | ln hazard | estimate | value | OLS std error |   |
| 2015-16 | 2015-06-19 | 0 | 1425 | 41800 | 0 | 1.9522 | 1.9512 | 103 | 1.0074 | -0.0009 | -3.3787 | g0 level | -4.4092 | 0.0279 |   |
| 2015-16 | 2015-06-26 | 1 | 1365 | 41800 | 1425 | 1.9522 | 1.9447 | 96 | 0.7269 | -0.0074 | -3.3871 | g1 mailing and deadline shape | 1.3656 | 0.0542 |   |
| 2015-16 | 2015-07-03 | 2 | 1174 | 41800 | 2790 | 1.9522 | 1.878 | 89 | 0.5279 | -0.0741 | -3.5034 | beta response per \$/gal | 1.3108 | 0.0629 |   |
| 2015-16 | 2015-07-10 | 3 | 622 | 41800 | 3964 | 1.9522 | 1.8313 | 82 | 0.388 | -0.1209 | -4.1081 | R-squared | 0.8668 |   |   |
| 2015-16 | 2015-07-17 | 4 | 543 | 41800 | 4586 | 1.9522 | 1.8665 | 75 | 0.2917 | -0.0857 | -4.2273 | Residual std dev | 0.1935 |   |   |
| 2015-16 | 2015-07-24 | 5 | 361 | 41800 | 5129 | 1.9522 | 1.8519 | 68 | 0.2281 | -0.1003 | -4.6209 | Weeks | 173 |   |   |
| 2015-16 | 2015-07-31 | 6 | 390 | 41800 | 5490 | 1.9522 | 1.8026 | 61 | 0.1901 | -0.1495 | -4.5337 |   |   |   |   |
| 2015-16 | 2015-08-07 | 7 | 428 | 41800 | 5880 | 1.9522 | 1.8337 | 54 | 0.1734 | -0.1184 | -4.4299 | season left out | actual | model, others only | error |
| 2015-16 | 2015-08-14 | 8 | 320 | 41800 | 6308 | 1.9522 | 1.7777 | 47 | 0.1761 | -0.1744 | -4.7087 | 2015 | 10033 | 11502 | 0.1464 |
| 2015-16 | 2015-08-21 | 9 | 328 | 41800 | 6628 | 1.9522 | 1.6436 | 40 | 0.1986 | -0.3086 | -4.675 | 2016 | 12823 | 11893 | -0.0725 |
| 2015-16 | 2015-08-28 | 10 | 316 | 41800 | 6956 | 1.9522 | 1.7301 | 33 | 0.2434 | -0.2221 | -4.7029 | 2017 | 16073 | 14452 | -0.1009 |
| 2015-16 | 2015-09-04 | 11 | 417 | 41800 | 7272 | 1.9522 | 1.6415 | 26 | 0.3155 | -0.3107 | -4.4164 | 2018 | 13998 | 14326 | 0.0234 |
| 2015-16 | 2015-09-11 | 12 | 345 | 41800 | 7689 | 1.9522 | 1.6092 | 19 | 0.423 | -0.3429 | -4.5938 | 2019 | 14734 | 15294 | 0.038 |
| 2015-16 | 2015-09-18 | 13 | 411 | 41800 | 8034 | 1.9522 | 1.5508 | 12 | 0.5778 | -0.4014 | -4.4086 | 2020 | 18107 | 16058 | -0.1132 |
| 2015-16 | 2015-09-25 | 14 | 802 | 41800 | 8445 | 1.9522 | 1.63 | 5 | 0.7975 | -0.3222 | -3.7279 | 2021 | 16533 | 16316 | -0.0131 |
| 2015-16 | 2015-09-30 | 15 | 786 | 41800 | 9247 | 1.9522 | 1.5838 | 0 | 1.0067 | -0.3683 | -3.7237 | 2022 | 14191 | 13255 | -0.066 |
| 2016-17 | 2016-06-17 | 0 | 1686 | 42300 | 0 | 1.6121 | 1.5845 | 105 | 1.0067 | -0.0276 | -3.2224 | 2023 | 23406 | 27630 | 0.1805 |
| 2016-17 | 2016-06-24 | 1 | 1516 | 42300 | 1686 | 1.6121 | 1.5555 | 98 | 0.7259 | -0.0566 | -3.288 | 2024 | 10670 | 11242 | 0.0536 |
| 2016-17 | 2016-07-01 | 2 | 1322 | 42300 | 3202 | 1.6121 | 1.5897 | 91 | 0.5265 | -0.0224 | -3.3869 | 2025 | 12987 | 12882 | -0.0081 |
| 2016-17 | 2016-07-08 | 3 | 970 | 42300 | 4524 | 1.6121 | 1.5542 | 84 | 0.3862 | -0.0579 | -3.6621 | Root mean square |   |   | 0.0913 |
| 2016-17 | 2016-07-15 | 4 | 594 | 42300 | 5494 | 1.6121 | 1.4584 | 77 | 0.2892 | -0.1538 | -4.1265 | Leave-one-season-out refits are run outside the workbook. |   |   |   |
| 2016-17 | 2016-07-22 | 5 | 423 | 42300 | 6088 | 1.6121 | 1.4313 | 70 | 0.2245 | -0.1808 | -4.4498 |   |   |   |   |
| 2016-17 | 2016-07-29 | 6 | 434 | 42300 | 6511 | 1.6121 | 1.431 | 63 | 0.1851 | -0.1812 | -4.4124 | Enrolment fee added to the regression: coefficient 0.000 per \$ (se 0.001). The premium was \$0.25 in every season, so its effect cannot be estimated. |   |   |   |
| 2016-17 | 2016-08-05 | 7 | 335 | 42300 | 6945 | 1.6121 | 1.382 | 56 | 0.1665 | -0.2301 | -4.6591 |   |   |   |   |
| 2016-17 | 2016-08-12 | 8 | 362 | 42300 | 7280 | 1.6121 | 1.4037 | 49 | 0.1665 | -0.2085 | -4.572 |   |   |   |   |
| 2016-17 | 2016-08-19 | 9 | 354 | 42300 | 7642 | 1.6121 | 1.4141 | 42 | 0.1851 | -0.198 | -4.584 |   |   |   |   |
| 2016-17 | 2016-08-26 | 10 | 529 | 42300 | 7996 | 1.6121 | 1.4751 | 35 | 0.2245 | -0.1371 | -4.172 |   |   |   |   |
| 2016-17 | 2016-09-02 | 11 | 522 | 42300 | 8525 | 1.6121 | 1.4539 | 28 | 0.2892 | -0.1583 | -4.1698 |   |   |   |   |
| 2016-17 | 2016-09-09 | 12 | 586 | 42300 | 9047 | 1.6121 | 1.4116 | 21 | 0.3862 | -0.2005 | -4.0386 |   |   |   |   |
| 2016-17 | 2016-09-16 | 13 | 599 | 42300 | 9633 | 1.6121 | 1.3929 | 14 | 0.5265 | -0.2192 | -3.9989 |   |   |   |   |
| 2016-17 | 2016-09-23 | 14 | 1156 | 42300 | 10232 | 1.6121 | 1.4649 | 7 | 0.7259 | -0.1472 | -3.3229 |   |   |   |   |
| 2016-17 | 2016-09-30 | 15 | 1435 | 42300 | 11388 | 1.6121 | 1.5268 | 0 | 1.0067 | -0.0853 | -3.07 |   |   |   |   |
| 2017-18 | 2017-06-16 | 0 | 1576 | 43100 | 0 | 1.5773 | 1.5426 | 106 | 1.0064 | -0.0347 | -3.3086 |   |   |   |   |
| 2017-18 | 2017-06-23 | 1 | 1685 | 43100 | 1576 | 1.5773 | 1.5903 | 99 | 0.7255 | 0.013 | -3.2045 |   |   |   |   |
| 2017-18 | 2017-06-30 | 2 | 1375 | 43100 | 3261 | 1.5773 | 1.5998 | 92 | 0.5259 | 0.0225 | -3.3664 |   |   |   |   |
| 2017-18 | 2017-07-07 | 3 | 878 | 43100 | 4636 | 1.5773 | 1.6213 | 85 | 0.3853 | 0.044 | -3.7798 |   |   |   |   |
| 2017-18 | 2017-07-14 | 4 | 715 | 43100 | 5514 | 1.5773 | 1.5319 | 78 | 0.288 | -0.0454 | -3.9621 |   |   |   |   |
| 2017-18 | 2017-07-21 | 5 | 551 | 43100 | 6229 | 1.5773 | 1.5203 | 71 | 0.2229 | -0.057 | -4.2034 |   |   |   |   |
| 2017-18 | 2017-07-28 | 6 | 453 | 43100 | 6780 | 1.5773 | 1.4762 | 64 | 0.1828 | -0.1011 | -4.3842 |   |   |   |   |
| 2017-18 | 2017-08-04 | 7 | 412 | 43100 | 7233 | 1.5773 | 1.5318 | 57 | 0.1632 | -0.0455 | -4.4665 |   |   |   |   |
| 2017-18 | 2017-08-11 | 8 | 470 | 43100 | 7645 | 1.5773 | 1.5933 | 50 | 0.1619 | 0.016 | -4.3233 |   |   |   |   |
| 2017-18 | 2017-08-18 | 9 | 623 | 43100 | 8115 | 1.5773 | 1.635 | 43 | 0.1788 | 0.0577 | -4.0281 |   |   |   |   |
| 2017-18 | 2017-08-25 | 10 | 756 | 43100 | 8738 | 1.5773 | 1.6738 | 36 | 0.2158 | 0.0965 | -3.8167 |   |   |   |   |
| 2017-18 | 2017-09-01 | 11 | 731 | 43100 | 9494 | 1.5773 | 1.6275 | 29 | 0.2769 | 0.0502 | -3.828 |   |   |   |   |
| 2017-18 | 2017-09-08 | 12 | 778 | 43100 | 10225 | 1.5773 | 1.6641 | 22 | 0.3691 | 0.0868 | -3.7437 |   |   |   |   |
| 2017-18 | 2017-09-15 | 13 | 1303 | 43100 | 11003 | 1.5773 | 1.7414 | 15 | 0.5027 | 0.1641 | -3.2041 |   |   |   |   |
| 2017-18 | 2017-09-22 | 14 | 1847 | 43100 | 12306 | 1.5773 | 1.7629 | 8 | 0.6926 | 0.1856 | -2.8138 |   |   |   |   |
| 2017-18 | 2017-09-29 | 15 | 1920 | 43100 | 14153 | 1.5773 | 1.7585 | 1 | 0.9602 | 0.1812 | -2.7131 |   |   |   |   |
| 2018-19 | 2018-06-15 | 0 | 1432 | 43900 | 0 | 2.0141 | 2.0141 | 107 | 1.0061 | 0 | -3.4228 |   |   |   |   |
| 2018-19 | 2018-06-22 | 1 | 1401 | 43900 | 1432 | 2.0141 | 2.0426 | 100 | 0.7251 | 0.0285 | -3.4116 |   |   |   |   |
| 2018-19 | 2018-06-29 | 2 | 1283 | 43900 | 2833 | 2.0141 | 2.0511 | 93 | 0.5253 | 0.037 | -3.466 |   |   |   |   |
| 2018-19 | 2018-07-06 | 3 | 899 | 43900 | 4116 | 2.0141 | 2.0562 | 86 | 0.3845 | 0.0421 | -3.7899 |   |   |   |   |
| 2018-19 | 2018-07-13 | 4 | 664 | 43900 | 5015 | 2.0141 | 2.0405 | 79 | 0.2868 | 0.0264 | -4.0701 |   |   |   |   |
| 2018-19 | 2018-07-20 | 5 | 667 | 43900 | 5679 | 2.0141 | 2.0524 | 72 | 0.2213 | 0.0383 | -4.0484 |   |   |   |   |
| 2018-19 | 2018-07-27 | 6 | 444 | 43900 | 6346 | 2.0141 | 2.0076 | 65 | 0.1806 | -0.0065 | -4.4377 |   |   |   |   |
| 2018-19 | 2018-08-03 | 7 | 476 | 43900 | 6790 | 2.0141 | 1.955 | 58 | 0.1601 | -0.0591 | -4.3562 |   |   |   |   |
| 2018-19 | 2018-08-10 | 8 | 472 | 43900 | 7266 | 2.0141 | 2.0586 | 51 | 0.1576 | 0.0445 | -4.3518 |   |   |   |   |

… (116 more rows and more columns in the original file)

**Sheet: Volume\_seasons**

| Gallons by season: sample against ledger, level k, and one-season-ahead tests |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sources: wintercap\_program\_history.xlsx (ledger gallons and enrolment), delivery\_tickets\_sample.csv, branch\_weather\_daily.csv. The ticket sample was drawn from accounts active in March 2026, so it leaves out everyone who has left. |   |   |   |   |   |   |   |
| season | enrolled | ledger gallons | ledger gal per account | sample gal per account, zone weighted | sample over ledger | equivalent degree days x accounts | k = ledger / equivalent degree days |
| 2015-16 | 10033 | 6882100 | 685.946 | 775.952 | 0.1312 | 85,549,096.34 | 0.0804 |
| 2016-17 | 12823 | 8491400 | 662.201 | 739.893 | 0.1173 | 112,448,277.58 | 0.0755 |
| 2017-18 | 16073 | 11954500 | 743.763 | 820.927 | 0.1037 | 155,016,871.81 | 0.0771 |
| 2018-19 | 13998 | 9406200 | 671.967 | 732.786 | 0.0905 | 122,533,944.45 | 0.0768 |
| 2019-20 | 14734 | 11239700 | 762.841 | 822.029 | 0.0776 | 143,315,793.94 | 0.0784 |
| 2020-21 | 18107 | 11582000 | 639.642 | 681.193 | 0.065 | 146,717,535.81 | 0.0789 |
| 2021-22 | 16533 | 9689500 | 586.07 | 616.915 | 0.0526 | 129,289,769.67 | 0.0749 |
| 2022-23 | 14191 | 7403300 | 521.69 | 542.862 | 0.0406 | 100,541,403.77 | 0.0736 |
| 2023-24 | 23406 | 11280200 | 481.936 | 495.821 | 0.0288 | 155,367,190.71 | 0.0726 |
| 2024-25 | 10670 | 5591900 | 524.077 | 533.143 | 0.0173 | 71,629,688.39 | 0.0781 |
| 2025-26 | 12987 | 5462100 | 420.582 | 423.12 | 0.006 | 68,015,841.60 | 0.0803 |
| 2025-26 is to 28 February 2026. Equivalent degree days = r x days + degree days adjusted for the share of second-heat homes, summed over enrolled accounts. |   |   |   |   |   |   |   |
| One-season-ahead test: forecast gallons with parameters known on 15 June, actual enrolment and actual weather |   |   |   |   |   |   |   |
| season | ledger gallons | specified model | error | v0.3 regression, error | degree days only, error | last season per degree day, error |   |
| 2018-19 | 9406200 | 9,449,500.70 | 0.0046 | 0.0329 | 0.0746 | -0.0146 |   |
| 2019-20 | 11239700 | 11,094,489.09 | -0.0129 | 0.0576 | 0.052 | 0.0098 |   |
| 2020-21 | 11582000 | 11,728,974.55 | 0.0127 | 0.0651 | 0.0759 | -0.0019 |   |
| 2021-22 | 9689500 | 10,481,530.36 | 0.0817 | 0.0963 | 0.1826 | 0.1123 |   |
| 2022-23 | 7403300 | 7,877,617.64 | 0.0641 | 0.1364 | 0.2897 | 0.1129 |   |
| 2023-24 | 11280200 | 11,732,807.30 | 0.0401 | 0.1657 | 0.3417 | 0.0647 |   |
| 2024-25 | 5591900 | 5,357,628.72 | -0.0419 | 0.119 | 0.2813 | -0.0092 |   |
| 2025-26 | 5462100 | 5,360,578.60 | -0.0186 | 0.0203 | 0.186 | -0.0408 |   |
| Root mean sq. |   |   | 0.0431 | 0.0991 | 0.2127 | 0.0629 |   |
| Mean error |   |   | 0.0162 | 0.0867 | 0.1855 | 0.0291 |   |
| k std error |   |   | 0.0035 | one-season-ahead error x k |   |   |   |

**Sheet: Volume\_months**

| Monthly gallons per capped account |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: delivery\_tickets\_sample.csv, accounts on WinterCap, by zone, month and heat class, 2019-20 to February 2026 (accounts converting mid-season left out). gallons = alpha x days + k1 x A + k2 x B, weighted by accounts. A = degree days for oil-only homes, or their cold part for second-heat … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| zone | season | heat class | month | accounts | gallons per account | days | degree days (65 F) | cold part H x a(T) | A | B | wtd gallons | wtd days | wtd A | wtd B | estimate |
| HOULTON | 2019 | OIL | 2019-10-01 | 57 | 72.993 | 31 | 752 | 2.49 | 752 | 0 | 551.085 | 234.045 | 5677.48 | 0 | alpha, gal/day |
| HOULTON | 2019 | OIL | 2019-11-01 | 57 | 110.026 | 30 | 1112.5 | 93.82 | 1112.5 | 0 | 830.678 | 226.495 | 8399.19 | 0 | k1, gal/degree day |
| HOULTON | 2019 | OIL | 2019-12-01 | 57 | 114.172 | 31 | 1340.5 | 322.13 | 1340.5 | 0 | 861.98 | 234.045 | 10120.6 | 0 | k2 |
| HOULTON | 2019 | OIL | 2020-01-01 | 57 | 160.211 | 31 | 1792 | 1354.84 | 1792 | 0 | 1209.57 | 234.045 | 13529.3 | 0 | r = alpha/k1 |
| HOULTON | 2019 | OIL | 2020-02-01 | 57 | 152.388 | 29 | 1559.5 | 928.95 | 1559.5 | 0 | 1150.5 | 218.945 | 11774 | 0 | phi0 = k2/k1 |
| HOULTON | 2019 | OIL | 2020-03-01 | 57 | 135.082 | 31 | 1296.5 | 334.96 | 1296.5 | 0 | 1019.85 | 234.045 | 9788.36 | 0 | Zone-months |
| HOULTON | 2019 | OIL | 2020-04-01 | 57 | 70.354 | 30 | 801.5 | 3.3 | 801.5 | 0 | 531.161 | 226.495 | 6051.19 | 0 |   |
| HOULTON | 2020 | HP | 2020-10-01 | 8 | 70.025 | 31 | 758 | 0 | 0 | 758 | 198.061 | 87.6812 | 0 | 2143.95 |   |
| HOULTON | 2020 | HP | 2020-11-01 | 8 | 16.387 | 30 | 1093 | 80.44 | 80.44 | 1012.56 | 46.3494 | 84.8528 | 227.519 | 2863.95 |   |
| HOULTON | 2020 | HP | 2020-12-01 | 8 | 81.1 | 31 | 1144 | 72.5 | 72.5 | 1071.5 | 229.385 | 87.6812 | 205.061 | 3030.66 |   |
| HOULTON | 2020 | HP | 2021-01-01 | 8 | 38.85 | 31 | 1260.5 | 250.27 | 250.27 | 1010.23 | 109.884 | 87.6812 | 707.87 | 2857.36 |   |
| HOULTON | 2020 | HP | 2021-02-01 | 8 | 68.562 | 28 | 1317.5 | 506.11 | 506.11 | 811.39 | 193.923 | 79.196 | 1431.5 | 2294.96 |   |
| HOULTON | 2020 | HP | 2021-03-01 | 8 | 81.6 | 31 | 1003.5 | 111.59 | 111.59 | 891.91 | 230.8 | 87.6812 | 315.624 | 2522.7 |   |
| HOULTON | 2020 | HP | 2021-04-01 | 8 | 0 | 30 | 735.5 | 0 | 0 | 735.5 | 0 | 84.8528 | 0 | 2080.31 |   |
| HOULTON | 2020 | OIL | 2020-10-01 | 63 | 91.225 | 31 | 758 | 0 | 758 | 0 | 724.076 | 246.055 | 6016.44 | 0 |   |
| HOULTON | 2020 | OIL | 2020-11-01 | 63 | 114.267 | 30 | 1093 | 80.44 | 1093 | 0 | 906.966 | 238.118 | 8675.42 | 0 |   |
| HOULTON | 2020 | OIL | 2020-12-01 | 63 | 118.289 | 31 | 1144 | 72.5 | 1144 | 0 | 938.89 | 246.055 | 9080.22 | 0 |   |
| HOULTON | 2020 | OIL | 2021-01-01 | 63 | 118.006 | 31 | 1260.5 | 250.27 | 1260.5 | 0 | 936.644 | 246.055 | 10004.9 | 0 |   |
| HOULTON | 2020 | OIL | 2021-02-01 | 63 | 147.732 | 28 | 1317.5 | 506.11 | 1317.5 | 0 | 1172.59 | 222.243 | 10457.3 | 0 |   |
| HOULTON | 2020 | OIL | 2021-03-01 | 63 | 88.608 | 31 | 1003.5 | 111.59 | 1003.5 | 0 | 703.304 | 246.055 | 7965.03 | 0 |   |
| HOULTON | 2020 | OIL | 2021-04-01 | 63 | 101.849 | 30 | 735.5 | 0 | 735.5 | 0 | 808.401 | 238.118 | 5837.85 | 0 |   |
| HOULTON | 2021 | HP | 2021-10-01 | 8 | 18.55 | 31 | 701 | 0 | 0 | 701 | 52.4673 | 87.6812 | 0 | 1982.73 |   |
| HOULTON | 2021 | HP | 2021-11-01 | 8 | 39.438 | 30 | 884 | 0 | 0 | 884 | 111.547 | 84.8528 | 0 | 2500.33 |   |
| HOULTON | 2021 | HP | 2021-12-01 | 8 | 63.575 | 31 | 1292 | 229.75 | 229.75 | 1062.25 | 179.817 | 87.6812 | 649.831 | 3004.5 |   |
| HOULTON | 2021 | HP | 2022-01-01 | 8 | 21.113 | 31 | 1184.25 | 127.45 | 127.45 | 1056.8 | 59.7166 | 87.6812 | 360.483 | 2989.08 |   |
| HOULTON | 2021 | HP | 2022-02-01 | 8 | 86.45 | 28 | 1452 | 819.41 | 819.41 | 632.59 | 244.518 | 79.196 | 2317.64 | 1789.23 |   |
| HOULTON | 2021 | HP | 2022-03-01 | 8 | 83.7 | 31 | 1264.5 | 308.05 | 308.05 | 956.45 | 236.739 | 87.6812 | 871.297 | 2705.25 |   |
| HOULTON | 2021 | HP | 2022-04-01 | 8 | 0 | 30 | 711 | 0 | 0 | 711 | 0 | 84.8528 | 0 | 2011.01 |   |
| HOULTON | 2021 | OIL | 2021-10-01 | 49 | 66.186 | 31 | 701 | 0 | 701 | 0 | 463.302 | 217 | 4907 | 0 |   |
| HOULTON | 2021 | OIL | 2021-11-01 | 49 | 95.443 | 30 | 884 | 0 | 884 | 0 | 668.101 | 210 | 6188 | 0 |   |
| HOULTON | 2021 | OIL | 2021-12-01 | 49 | 115.422 | 31 | 1292 | 229.75 | 1292 | 0 | 807.954 | 217 | 9044 | 0 |   |
| HOULTON | 2021 | OIL | 2022-01-01 | 49 | 118.712 | 31 | 1184.25 | 127.45 | 1184.25 | 0 | 830.984 | 217 | 8289.75 | 0 |   |
| HOULTON | 2021 | OIL | 2022-02-01 | 49 | 134.996 | 28 | 1452 | 819.41 | 1452 | 0 | 944.972 | 196 | 10164 | 0 |   |
| HOULTON | 2021 | OIL | 2022-03-01 | 49 | 129.418 | 31 | 1264.5 | 308.05 | 1264.5 | 0 | 905.926 | 217 | 8851.5 | 0 |   |
| HOULTON | 2021 | OIL | 2022-04-01 | 49 | 60.106 | 30 | 711 | 0 | 711 | 0 | 420.742 | 210 | 4977 | 0 |   |
| HOULTON | 2022 | HP | 2022-10-01 | 19 | 26.637 | 31 | 602.5 | 0 | 0 | 602.5 | 116.108 | 135.126 | 0 | 2626.24 |   |
| HOULTON | 2022 | HP | 2022-11-01 | 19 | 16.453 | 30 | 904.5 | 32.54 | 32.54 | 871.96 | 71.717 | 130.767 | 141.839 | 3800.79 |   |
| HOULTON | 2022 | HP | 2022-12-01 | 19 | 84.363 | 31 | 1348.5 | 342.5 | 342.5 | 1006 | 367.73 | 135.126 | 1492.92 | 4385.05 |   |
| HOULTON | 2022 | HP | 2023-01-01 | 19 | 52.068 | 31 | 1466 | 502.06 | 502.06 | 963.94 | 226.959 | 135.126 | 2188.43 | 4201.72 |   |
| HOULTON | 2022 | HP | 2023-02-01 | 19 | 46.663 | 28 | 1239 | 278.89 | 278.89 | 960.11 | 203.399 | 122.049 | 1215.65 | 4185.02 |   |
| HOULTON | 2022 | HP | 2023-03-01 | 19 | 68.847 | 31 | 1059.5 | 33.97 | 33.97 | 1025.53 | 300.097 | 135.126 | 148.072 | 4470.18 |   |
| HOULTON | 2022 | HP | 2023-04-01 | 19 | 18.558 | 30 | 774 | 0 | 0 | 774 | 80.8924 | 130.767 | 0 | 3373.79 |   |
| HOULTON | 2022 | OIL | 2022-10-01 | 38 | 73.663 | 31 | 602.5 | 0 | 602.5 | 0 | 454.089 | 191.097 | 3714.06 | 0 |   |
| HOULTON | 2022 | OIL | 2022-11-01 | 38 | 77.261 | 30 | 904.5 | 32.54 | 904.5 | 0 | 476.269 | 184.932 | 5575.71 | 0 |   |
| HOULTON | 2022 | OIL | 2022-12-01 | 38 | 115.653 | 31 | 1348.5 | 342.5 | 1348.5 | 0 | 712.933 | 191.097 | 8312.71 | 0 |   |
| HOULTON | 2022 | OIL | 2023-01-01 | 38 | 142.237 | 31 | 1466 | 502.06 | 1466 | 0 | 876.808 | 191.097 | 9037.03 | 0 |   |
| HOULTON | 2022 | OIL | 2023-02-01 | 38 | 105.563 | 28 | 1239 | 278.89 | 1239 | 0 | 650.734 | 172.604 | 7637.71 | 0 |   |
| HOULTON | 2022 | OIL | 2023-03-01 | 38 | 101.626 | 31 | 1059.5 | 33.97 | 1059.5 | 0 | 626.465 | 191.097 | 6531.2 | 0 |   |
| HOULTON | 2022 | OIL | 2023-04-01 | 38 | 74.305 | 30 | 774 | 0 | 774 | 0 | 458.047 | 184.932 | 4771.26 | 0 |   |
| HOULTON | 2023 | HP | 2023-10-01 | 39 | 21.536 | 31 | 397 | 0 | 0 | 397 | 134.492 | 193.595 | 0 | 2479.26 |   |
| HOULTON | 2023 | HP | 2023-11-01 | 39 | 85.574 | 30 | 1075.5 | 289 | 289 | 786.5 | 534.409 | 187.35 | 1804.8 | 4911.69 |   |
| HOULTON | 2023 | HP | 2023-12-01 | 39 | 18.036 | 31 | 1160.5 | 126.4 | 126.4 | 1034.1 | 112.635 | 193.595 | 789.368 | 6457.95 |   |
| HOULTON | 2023 | HP | 2024-01-01 | 39 | 97.359 | 31 | 1512.5 | 668.42 | 668.42 | 844.08 | 608.007 | 193.595 | 4174.28 | 5271.28 |   |
| HOULTON | 2023 | HP | 2024-02-01 | 39 | 36.015 | 29 | 1253 | 323.1 | 323.1 | 929.9 | 224.914 | 181.105 | 2017.76 | 5807.22 |   |
| HOULTON | 2023 | HP | 2024-03-01 | 39 | 38.095 | 31 | 1101 | 39.31 | 39.31 | 1061.69 | 237.903 | 193.595 | 245.491 | 6630.25 |   |
| HOULTON | 2023 | HP | 2024-04-01 | 39 | 37.821 | 30 | 788.25 | 0 | 0 | 788.25 | 236.192 | 187.35 | 0 | 4922.62 |   |
| HOULTON | 2023 | OIL | 2023-10-01 | 55 | 50.078 | 31 | 397 | 0 | 397 | 0 | 371.388 | 229.902 | 2944.23 | 0 |   |

… (204 more rows and more columns in the original file)

… (8 more sheets in the original file: Heat\_pump\_accounts, Credits\_reconciliation, Quotes\_vol, K1\_cold, Rack\_dates, Futures\_roll, Known\_answer, Resid\_seasons)
