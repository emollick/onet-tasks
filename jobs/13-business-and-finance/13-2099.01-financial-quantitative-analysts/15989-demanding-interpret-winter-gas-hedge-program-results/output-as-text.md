# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Winter\_2026-27\_Gas\_Hedge\_Memo.docx

[Open the file](output/Winter_2026-27_Gas_Hedge_Memo.docx) · Word document, 119 KB

**To:** Gregory Kelly, Chair, and members of the Risk Oversight Committee

**From:** Market Risk Analytics

**Date:** March 18, 2026, for decision at the meeting of Thursday, March 19

#### What we ask the Committee to approve

1.  **Program.** Swaps on 45% of the normal winter requirement (13.5 million MMBtu), plus daily calls for 200,000 MMBtu a day from December 1 to February 28. Both are on the Bridger Divide term sheet. The premium is \$5.76 million.

2.  **Exception.** One exception to the \$60.0 million risk tolerance (policy 5.1), ending March 31, 2027. We estimate this program at \$82.7 million, which is \$22.7 million over.

3.  **Fallback.** Authority to cut the swaps to 40% if the cash check on trade day comes out above Treasury's \$25.0 million. The excess would then be \$24.1 million.

Bridger Divide is holding its prices until 2:00 pm Mountain Time on Friday, March 27.

We advise against Program C, 60% swaps, which Gas Supply's draft recommends. It passes the tolerance only because the model assumes a severe cold-snap winter about once in 80 years. We have had three in the last 16. At that rate C comes out at \$147.8 million, and nothing on the term sheet meets \$60.0 million.

Those dollar figures are what we call **bad-winter cost** in this memo: the average cost over plan in the worst 5% of winters. The policy calls it CVaR95. Plan is \$119.6 million, the cost of a normal winter at March 13 forward prices. A **cold-snap winter** is one with three or more days of daily gas above \$20 per MMBtu.

#### What the results say about next winter

We face two price risks next winter. Swaps deal with only one of them.

**The monthly price.** We buy about 60% of normal volume at an index set just before each month starts. Swaps settle on the same index, so they offset it well. On this risk the results are sound.

**The cold-snap price.** We buy everything else at the daily price. On the days above \$20 in our three cold-snap winters, demand ran 80% to 114% above normal and the price peaked between \$33 and \$129. The monthly index was already set, so swaps paid nothing extra for those days. Daily calls do: they pay us the amount by which the daily price exceeds \$10.

February 2021 shows the difference. The monthly index was \$2.87 and the daily price reached \$128.50. Replayed at next winter's volumes, that winter costs about \$220 million over plan with no swaps and slightly more with them.

Table 1. Our three cold-snap winters replayed at next winter's volumes, \$ million over plan

| **Winter** | **Days above \$20** | **Peak daily price** | **No hedges** | **Today's 40% swaps (B)** | **Program C** | **Recommended** |
|------------|---------------------|----------------------|---------------|---------------------------|---------------|-----------------|
| 2013-14    | 3                   | \$33.10              | 65.7          | 58.4                      | 54.8          | 51.0            |
| 2020-21    | 7                   | \$128.50             | 219.8         | 221.6                     | 222.5         | 110.4           |
| 2022-23    | 5                   | \$51.25              | 147.3         | 132.8                     | 125.6         | 87.8            |

We added the daily calls, charged at today's premium. Dealer swap spread is left out here, as in the pack.

#### How far the Committee can lean on the results

They are reliable for ordinary winters. For the worst winters they needed a correction, and the worst winters are what the tolerance tests.

The model sets the chance of a cold-snap winter from the last 500 trading days. None fell in that window, so it used a built-in minimum of 1.25%. If that were the true rate, the chance of seeing three or more in 16 winters would be about 1 in 1,000. The simulated cold snaps themselves look broadly like ours in price, length and demand. The fault is in how often they occur.

We did not rerun the model. We took its 10,000 simulated winters and gave the cold-snap ones the share they have on our own record, 3 in 16. Policy 5.1 asks us to test on the winters we consider representative of our system, and that is our judgment of what is representative.

Figure 1. Bad-winter cost at the model's cold-snap rate and at our own

(picture: Bar chart of bad-winter cost in \$ million over plan. At the model rate: no hedges 85.9, B 65.5, C 57.2, recommended 59.3. At our own record: 156.2, 149.9, 147.8 and 82.7. Tolerance is 60.0.)

Figures in this memo include the dealer's 3-cent swap spread, which the pack leaves out. C therefore reads 57.2 here and 56.7 in the pack.

Table 2. What each result can be used for

| **Result in the pack**                           | **Can we lean on it?**  | **Why**                                                                                                                                               |
|--------------------------------------------------|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Effect of swaps and collars on the monthly price | Yes                     | We rebuilt all seven programs from the individual winters and matched the pack.                                                                       |
| Cash margin                                      | Yes, with premium added | Margin follows monthly prices, so cold snaps do not change it. The pack scores premium separately, but Treasury counts it in the same \$25.0 million. |
| Bad-winter cost, and who passes the tolerance    | No                      | It rests on the 1.25% rate. Every program is over once cold snaps are counted at our own rate.                                                        |
| Daily calls paying back \$3.28 on \$28.80        | No                      | Same cause. At our own rate the average payback is about \$43. They break even at one cold-snap winter in eight.                                      |
| The daily risk measure (VaR) passing its test    | Not in winter           | All eight breaches fell in December and January. The largest loss, \$9.7 million, was over seven times the estimate.                                  |

**How sure are we of \$82.7 million?** Not very. Sixteen winters is a short record, and the true rate could plausibly be anywhere from 1 in 25 to nearly 1 in 2. Across that range C runs from \$84 million to \$177 million and the recommended program from \$65 million to \$94 million. The recommended program is well ahead throughout. The simulation adds a margin of error of about \$7 million either way. Either one meets \$60.0 million only if cold-snap winters come less often than about 1 in 65.

A full rerun could also give lower figures, because the model trims ordinary daily prices when it adds cold snaps. We estimate about \$67 million for the recommended program and \$128 million for C on that basis. Our price history does not show that offset, so we have used the higher figures. The choice is the same.

#### What the recommended program does against policy

Table 3. Programs against policy limits, at dealer prices, \$ million

|                                                            | **Limit**  | **Today's 40% swaps (B)** | **Program C, 60% swaps** | **G: 40% swaps, 250,000 of calls** | **Recommended**        |
|------------------------------------------------------------|------------|---------------------------|--------------------------|------------------------------------|------------------------|
| Bad-winter cost, our own cold-snap rate                    | 60.0       | 149.9                     | 147.8                    | 74.5                               | **82.7**               |
| Bad-winter cost, the model's rate                          | 60.0       | 65.5                      | 57.2                     | 61.9                               | 59.3                   |
| Chance of more than \$60.0 million over plan, our own rate | none set   | 14%                       | 14%                      | 5%                                 | 7%                     |
| Option premium                                             | 6.0        | 0.0                       | 0.0                      | **7.2, over**                      | 5.76                   |
| Cash: peak margin plus premium (95th percentile)           | 25.0       | 16.9                      | **25.3, over**           | 24.1                               | 24.8                   |
| Swap volume, share of normal                               | 30% to 80% | 40%                       | 60%                      | 40%                                | 45%                    |
| Can the Committee approve it?                              |            | Yes, with an exception    | No                       | No                                 | Yes, with an exception |

The Committee may approve one exception a winter, to the tolerance or to the premium limit. It may not approve one for cash or volume. G would need two.

Even at the model's own rate the recommended program is inside every limit, though narrowly. A member who doubts our correction can still support it. Program C cannot be approved either way, because the dealer's spread takes its cash to \$25.3 million.

**Why 200,000 MMBtu a day.** It is the largest call size inside the \$6.0 million premium limit; the next step costs \$6.05 million. On past days above \$20, next winter's customer base would have needed about 300,000 MMBtu a day at the daily price. The calls cover about two-thirds of that.

**Why 45% swaps.** It is the most that fits under Treasury's \$25.0 million once the premium is counted. At 50%, cash would be \$26.9 million. The room left at 45% is only \$0.2 million, which is why we ask for the 40% fallback. Falling back adds \$1.5 million to bad-winter cost.

**What it costs.** The \$5.76 million premium is spent whatever happens, and the swap spread adds \$0.4 million. Both pass through to customers in the gas cost adjustment. In about four winters out of five the calls will pay back less than they cost. If prices fall, the swaps will also lose money. That is the price of protection, and neither outcome would mean the program had failed.

**What it leaves.** About one-third of cold-snap buying stays at the daily price, and the calls do not run in November or March. A repeat of February 2021 would still cost about \$110 million over plan.

#### The exception we are requesting

| **Policy 6.2 asks for** | **Our answer**                                                                                                                                                                                                                |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Size of the excess      | \$22.7 million over the \$60.0 million tolerance, or \$24.1 million at the 40% fallback.                                                                                                                                      |
| Reason                  | At our own cold-snap rate no permitted size on the term sheet meets the tolerance. We tested all 3,172. The lowest, 80% swaps with 250,000 of calls, is still \$62.6 million and breaks both the premium and the cash limits. |
| Considered instead      | Today's program (excess \$89.9 million). C and D, 60% and 80% swaps: over the cash limit. G: needs a second exception. F, 40% swaps with 150,000 of calls: excess \$38.1 million. Swaps mixed with collars: no real gain.     |
| End date                | March 31, 2027. It is the one exception the policy allows for this winter.                                                                                                                                                    |

#### Conditions and follow-up

| **What**                                                                                                                                                                                                                                           | **Who**                           | **When**                       |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|--------------------------------|
| Confirm prices by phone, recalculate cash with Treasury, and use 40% swaps if it is above \$25.0 million.                                                                                                                                          | Gas Supply, Market Risk Analytics | Trade day, by 2:00 pm March 27 |
| Confirm we can carry the credit exposure to Bridger Divide. As we read the terms, it posts no margin on the calls. In a repeat of February 2021 it would owe us about \$117 million. If credit is not satisfied, bring the size back to the Chair. | Enterprise Risk                   | Before the trade               |
| Set the cold-snap rate from the full price record, rerun the model and report any change in these figures.                                                                                                                                         | Market Risk Analytics             | Before November 1              |
| Bring options for the cold-snap exposure that is left, such as storage and firm transportation. These sit outside the hedging policy.                                                                                                              | Gas Supply                        | Before November 1              |
| Report the VaR test for winter and for daily purchases separately.                                                                                                                                                                                 | Market Risk Analytics             | Next quarterly report          |

**Calls we made.** We counted 2025-26 as a full winter without a cold snap, though the data stop on March 12. We assumed no hedges for 2026-27 are in place yet. Owners and dates above are our proposals. The workings are in the accompanying workbook.

#### Annex. Review of Gas Supply's eleven draft takeaways

Two can stay as drafted, seven need rewording and two should be cut. The arithmetic in the draft is right in nearly every case. Most of the problems are in what the figures are taken to mean, and several rest on the model's cold-snap rate. "Our own rate" below means three cold-snap winters in 16.

| **\#** | **Draft takeaway**                                                                                                                                                         | **Verdict** | **Why**                                                                                                                                                                                                                                                              | **Wording for Thursday**                                                                                                                                                                                                                                                                                           |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1      | Our swaps are 98% effective (R-squared 0.984). Going from 40% to 60% cover therefore takes out about 60% of our winter cost risk.                                          | **Reword**  | The 0.984 says swaps track the monthly price of baseload gas. It does not measure a share of winter cost. Going from 40% to 60% lowers bad-winter cost by 13% in the pack (\$65.2 million to \$56.7 million) and by about 1% at our own rate.                        | "Our swaps track the monthly price we pay for baseload gas very closely. They do not protect us from daily prices in a cold snap. Going from 40% to 60% cover cuts the average cost of the worst 5% of winters by 13% in the model run, and by about 1% when cold snaps are counted as often as we have had them." |
| 2      | The VaR model passed its backtest: 8 exceptions against 5 expected, p = 0.21. We can rely on it for daily price risk through the winter.                                   | **Reword**  | All eight exceptions fell in December and January. From November to March that is 8 in 201 days, when we would expect 2. Over 90% of the loss on those days came from daily purchases. No day in the test reached \$20, so it says nothing about a severe cold snap. | "The daily risk measure passed its test over two full years, but all eight breaches came in December and January. The largest loss was over seven times the estimate. We should not rely on it for cold-weather prices."                                                                                           |
| 3      | Program C is the only one that meets every limit. Its CVaR95 is \$56.7 million over plan against a tolerance of \$60.0 million.                                            | **Reword**  | True of the seven programs in the pack as run. It depends on one cold-snap winter in about 80. At our own rate C is at \$147.8 million. C's cash is also \$25.3 million at dealer prices, over Treasury's limit.                                                     | "In the model run, C is the only one of the seven programs inside every limit. That assumes a cold-snap winter about once in 80 years, and we have had three in 16. At that rate C averages about \$148 million over plan in the worst 5% of winters, and nothing on the term sheet meets the tolerance."          |
| 4      | Moving from B to C is free. Average cost over plan is \$3.22 million under both.                                                                                           | **Reword**  | The averages match because the model assumes forward prices are right on average and leaves out the dealer's charge. It is an assumption, so it cannot show that C is free. C costs \$0.2 million more in spread and adds \$8.3 million of peak margin.              | "The model shows the same average cost for B and C because it assumes fair prices and no dealer charge. In practice C would cost about \$0.2 million more and could tie up about \$8 million more cash."                                                                                                           |
| 5      | Daily calls are poor value. The dealer wants \$28.80 for something the model says pays back \$3.28, nearly nine times over.                                                | **Reword**  | Both numbers are right, but the \$3.28 depends on the model's cold-snap rate. At our own rate the average payback is about \$43. On our 16 recorded winters it is \$60, or \$25 without 2020-21. That makes the calls fairly priced insurance.                       | "Daily calls are insurance against a cold snap. They cost \$28.80 for each MMBtu a day of cover. The model puts the average payback at \$3.28, but at the rate we have had cold snaps it is about \$43. In about four winters out of five they will pay back less than they cost."                                 |
| 6      | F is no better than B. The error bars on their CVaR95 overlap, so the calls make no measurable difference to the tail.                                                     | **Cut**     | Overlapping bars are the wrong test. Every program was costed on the same 10,000 winters, so the programs can be compared winter by winter. F is lower by \$3.2 million (95% range 1.7 to 4.8) in the run and by about \$52 million at our own rate.                 | Leave out. If asked: "The calls do make a difference. Adding 150,000 MMBtu a day to B lowers the average cost of the worst 5% of winters by about \$3 million in the model run and about \$52 million at our own cold-snap rate."                                                                                  |
| 7      | The model runs a little high. It uses today's forward curve, yet with no hedges it averages \$3.22 million above plan. We should knock that off every program.             | **Cut**     | It is a real cost, and the model is not biased here: its prices and volumes average to the curve and to normal. We buy more on cold days, when gas is dearer, and plan leaves that out. At our own rate it is about \$18 million.                                    | Leave out. If asked: "We expect to spend more than plan on average, because we buy most when gas is dearest. The model puts that at about \$3 million, and at our own cold-snap rate it is nearer \$18 million. It should not be deducted."                                                                        |
| 8      | Hedging has cost us \$17.9 million over 15 winters, about \$1.2 million a winter. The Committee should expect to pay about that each year, and half as much again under C. | **Reword**  | The total is right. It is not a forecast. Results ran from an \$8.0 million loss to a \$12.7 million gain, and the average cannot be told apart from zero. The cost we can expect is the dealer's spread: \$0.4 million at 45% swaps and \$0.5 million under C.      | "Our swaps have lost \$17.9 million in total over 15 winters, with nine losing and six gaining. That is history, and we do not expect it to repeat each year. Swaps pay us when prices rise and cost us when prices fall. The cost we can count on is the dealer's charge, about \$0.4 million."                   |
| 9      | Under C there is a 1-in-20 chance that winter cost comes in more than \$56.7 million over plan.                                                                            | **Reword**  | This mixes up two measures. The 1-in-20 level for C is \$35.7 million. The \$56.7 million is the average of the winters beyond it. In the run the chance of passing \$56.7 million is about 1 in 70.                                                                 | "In the model run there is a 1-in-20 chance that C costs more than \$35.7 million over plan, and the average of those winters is \$56.7 million. At our own cold-snap rate the two figures are about \$107 million and \$148 million."                                                                             |
| 10     | D should stay off the list. It has the lowest CVaR95 in the pack, but at \$33.1 million its peak margin does not fit inside Treasury's \$25.0 million.                     | **Keep**    | Correct. The policy does not allow an exception to the cash limit, so D cannot be approved at any cold-snap rate.                                                                                                                                                    | As drafted.                                                                                                                                                                                                                                                                                                        |
| 11     | The costless collar (E) needs about \$6 million less margin than C, but gives up about \$6.5 million of CVaR95 protection in this run.                                     | **Keep**    | Correct. Margin is \$18.4 million against \$24.8 million, and CVaR95 is \$63.2 million against \$56.7 million. "In this run" is the right qualifier, because neither protects against a cold snap.                                                                   | As drafted.                                                                                                                                                                                                                                                                                                        |
| –      | Recommendation: approve Program C for winter 2026-27.                                                                                                                      | **Replace** | C passes the tolerance only at the model's cold-snap rate, and goes over the cash limit at dealer prices.                                                                                                                                                            | "We recommend swaps on 45% of normal volume plus 200,000 MMBtu a day of daily calls, with one exception to the risk tolerance until March 31, 2027."                                                                                                                                                               |

## Winter\_2026-27\_Gas\_Hedge\_Workbook.xlsx

[Open the file](output/Winter_2026-27_Gas_Hedge_Workbook.xlsx) · Excel workbook, 2.6 MB

**Sheet: Read me**

| Winter 2026-27 gas hedge program: numbers behind the Committee memo |   |
|---|---|
| Run GH-2026-03b, curve date March 13, 2026. Supports the memo of March 18, 2026. \$ million unless stated. |   |
| Purpose | Every figure in the memo that is not printed in the results pack, with its working. Start at Memo numbers. |
| Basis | Two choices separate these figures from the pack. First, spike winters are counted at the rate on our own record (3 of 16), not the model's floor (1.25%). Second, swaps are costed at the dealer's price, 3 cents over mid. |
| How it works | The scenario file holds the cost of all 10,000 winters. Every program on the term sheet is a sum of four columns in it: unhedged cost, swap gain, collar gain and call payoff. Rebuilding A to G this way matches the file to within \$500 a winter and pack Table 5 at one decimal. |
| Spike frequency | 123 of the 10,000 winters are spike winters. We give them a combined weight of 18.75% and the other 9,877 a combined 81.25%. No path is changed and the engine was not rerun. |
| CVaR95 | Average cost over plan in the worst 5% of winters by weight. Found on sheet CVaR steps. |
| Live and fixed | Live formulas: Inputs, Programs, Try a program, CVaR steps, Paths, Spike record, Replay, VaR check, Swap history, Takeaway checks, Memo numbers. Fixed values, calculated outside the workbook: the CVaR95 and margin columns on Size search, and most of Sensitivity. If you change a yellow input, the … |
| Limits of this work | The worst winters rest on 123 simulated spikes and three real ones. Spike size and length come from the 2023 regional study. The model has no link between spikes and monthly prices; after our December 2022 spike the January monthly index settled at \$9.90 against a strip of \$6.11, so swaps may help … |
| Assumptions | 2025-26 counts as a full winter though data stop on March 12, 2026. No hedges for 2026-27 are in place yet. Treasury counts premium in full on top of peak margin. Collar quotes carry no spread because they sit at the pack's strikes. |
| Sheets |   |
| Memo numbers | Each memo figure and its source sheet |
| Inputs | Curve, volumes, limits, dealer terms, spike frequency |
| Programs | A to G, the recommendation and the fallback, against policy |
| Try a program | Any size on the term sheet |
| Size search | All 3,172 permitted sizes, ranked |
| Spike record | 16 winters of cold snaps |
| Sensitivity | Other spike rates, margin of error, rerun effect, sizing steps |
| Replay | 15 past winters at next winter's volumes |
| VaR check | Backtest by season and book |
| Swap history | 15 winters of settlements |
| Takeaway checks | Figures behind the annex |
| CVaR steps | Working |
| Paths | Data and program costs, 10,000 winters |
| Cold days | Data |
| VaR days | Data |

**Sheet: Memo numbers**

| Where each number in the memo comes from |   |   |   |
|---|---|---|---|
| Figures not printed in the results pack. Values are linked to the sheet named. |   |   |   |
| Number in the memo | Value | Sheet | Note |
| Bad-winter cost, recommended, our record, \$M | 82.6572 | Programs |   |
| Excess over the tolerance, \$M | 22.6572 | Programs | Policy 6.2 size of the excess |
| Bad-winter cost, recommended, pack frequency, \$M | 59.3434 | Programs | Dealer prices |
| Bad-winter cost, C, our record, \$M | 147.835 | Programs |   |
| Bad-winter cost, C, pack frequency, dealer prices, \$M | 57.2329 | Programs | Pack prints 56.7 at mid |
| Bad-winter cost, B, our record, \$M | 149.941 | Programs |   |
| Bad-winter cost, B, pack frequency, dealer prices, \$M | 65.5347 | Programs | Pack prints 65.2 at mid |
| Bad-winter cost, G, our record, \$M | 74.5041 | Programs |   |
| Bad-winter cost, G, pack frequency, dealer prices, \$M | 61.9001 | Programs | Pack prints 61.5 at mid |
| Bad-winter cost, no hedges, our record, \$M | 156.242 | Programs |   |
| Premium, recommended, \$M | 5.76 | Programs |   |
| Cash, recommended, dealer prices, \$M | 24.7698 | Programs | Margin 18.6, spread 0.4, premium 5.8 |
| Cash, B, dealer prices, \$M | 16.8976 | Programs |   |
| Cash, C, dealer prices, \$M | 25.3463 | Programs |   |
| Cash, G, dealer prices, \$M | 24.0976 | Programs |   |
| Cash, recommended at the 40% fallback, \$M | 22.6576 | Programs |   |
| Bad-winter cost, 40% fallback, \$M | 84.138 | Programs |   |
| Cash at 50% swaps and 200,000 of calls, \$M | 26.8819 | Sensitivity |   |
| Premium at 210,000 of calls, \$M | 6.048 | Sensitivity |   |
| Chance of more than \$60.0M over plan, B | 0.1439 | Programs | Our record |
| Chance of more than \$60.0M over plan, C | 0.1388 | Programs | About 1 in 7 |
| Chance of more than \$60.0M over plan, G | 0.0518 | Programs |   |
| Chance of more than \$60.0M over plan, recommended | 0.0671 | Programs | About 1 in 15 |
| Sizes tested | 3172 | Size search |   |
| Lowest bad-winter cost at any size, \$M | 62.643 | Size search | 80% swaps and 250,000 of calls; cash 41.0, premium 7.2 |
| Our spike record | 0.1875 | Spike record | 3 of 16 |
| Range for the true rate, low | 0.0405 | Spike record | About 1 in 25 |
| Range for the true rate, high | 0.4565 | Spike record | Nearly 1 in 2 |
| Chance of our record if the true rate were 1.25% | 0.001 | Spike record | About 1 in 1,000 |
| C reaches \$60.0M at one spike winter in | 66.6223 | Sensitivity |   |
| Recommended reaches \$60.0M at one spike winter in | 64.433 | Sensitivity |   |
| Bad-winter cost at 1 in 25, C, \$M | 83.9 | Sensitivity |   |
| Bad-winter cost at 1 in 25, recommended, \$M | 64.7 | Sensitivity |   |
| Bad-winter cost at 46%, C, \$M | 176.8 | Sensitivity |   |
| Bad-winter cost at 46%, recommended, \$M | 93.8 | Sensitivity |   |
| Rerun approximation, C, \$M | 128 | Sensitivity |   |
| Rerun approximation, recommended, \$M | 66.6 | Sensitivity |   |
| Daily index over monthly index, 16-winter average, \$ | 0.5034 | Spike record |   |
| Replay 2013-14, recommended, \$M | 50.9579 | Replay |   |
| Replay 2020-21, recommended, \$M | 110.383 | Replay |   |
| Replay 2022-23, recommended, \$M | 87.8332 | Replay |   |
| Call payoff owed by the dealer in a repeat of 2020-21, \$M | 117.18 | Replay | 200,000 MMBtu/d |
| Bought at the daily price on days above \$20, MMBtu/d | 303079 | Spike record | Three spike winters |
| Share covered by the calls | 0.6599 | Spike record |   |
| Average call payoff at our record, \$ per MMBtu/d | 42.8401 | Takeaway checks |   |
| Spike rate at which the calls break even | 0.1253 | Takeaway checks | One in eight |
| Chance the calls pay more than they cost | 0.1821 | Takeaway checks |   |
| Dealer spread, recommended, \$M | 0.405 | Programs |   |
| Margin of error, recommended, low, \$M | 75.8 | Sensitivity | 95% range from 123 simulated spikes |
| Margin of error, recommended, high, \$M | 89 | Sensitivity |   |
| Bad-winter cost, F, our record, \$M | 98.0914 | Programs | Considered instead |
| VaR exceptions, November to March | 8 | VaR check | Of 201 days |
| Largest loss as a multiple of VaR | 7.6336 | VaR check | January 17, 2025 |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yellow cells drive the live sheets. Change them and the workbook recalculates. |   |   |   |   |   |   |   |   |
| Month | Forward (mid) \$/MMBtu | Normal requirement MMBtu | Dealer swap \$/MMBtu | Collar call \$/MMBtu | Collar put \$/MMBtu | Baseload MMBtu | Days |   |
| Nov | 3.42 | 4800000 | 3.45 | 3.83 | 3.1 | 2880000 | 30 |   |
| Dec | 4.05 | 6900000 | 4.08 | 4.54 | 3.67 | 4140000 | 31 |   |
| Jan | 4.38 | 7400000 | 4.41 | 4.91 | 3.98 | 4440000 | 31 |   |
| Feb | 4.21 | 6200000 | 4.24 | 4.72 | 3.83 | 3720000 | 28 |   |
| Mar | 3.55 | 4700000 | 3.58 | 3.98 | 3.23 | 2820000 | 31 |   |
| Winter | 3.9853 | 30000000 | 4.0153 |   |   | 18000000 | 151 |   |
| Plan cost, \$ million | 119.56 |   |   |   |   |   |   |   |
| Limits and dealer terms |   |   |   |   |   |   |   |   |
| Item | Value |   |   |   |   |   |   | Source |
| Risk tolerance, CVaR95 over plan, \$M | 60 |   |   |   |   |   |   | Policy 5.1 |
| Option premium limit, \$M | 6 |   |   |   |   |   |   | Policy 5.2 |
| Treasury sub-limit, \$M: margin plus premium | 25 |   |   |   |   |   |   | Policy 5.3 and Treasury email of March 10, 2026 |
| Minimum swaps plus collars, share of normal | 0.3 |   |   |   |   |   |   | Policy 5.4 |
| Maximum swaps plus collars, share of normal | 0.8 |   |   |   |   |   |   | Policy 5.4 |
| Daily call premium, \$/MMBtu per day | 0.32 |   |   |   |   |   |   | Term sheet |
| Daily call strike, \$/MMBtu | 10 |   |   |   |   |   |   | Term sheet |
| Daily call days, Dec 1 to Feb 28 | 90 |   |   |   |   |   |   | Term sheet |
| Dealer swap spread over mid, \$/MMBtu | 0.03 |   |   |   |   |   |   | Term sheet swap price less FOM mid |
| Spike frequency used in the pack | 0.0123 |   |   |   |   |   |   | Pack appendix: 123 of 10,000 (parameter 0.0125, the floor) |
| Spike frequency used in the memo | 0.1875 |   |   |   |   |   |   | Our own record: 3 of 16 winters. Overtype to test another rate |

**Sheet: Programs**

| Programs compared, at the pack's spike frequency and at our own record |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Live. Rebuilt from the 10,000 winters in the scenario file (sheet Paths). |   |   |   |   |   |   |   |   |   |   |
|   | A | B | C | D | E | F | G | Recommended | Fallback 40% | Note |
| Swaps, share of normal requirement | 0 | 0.4 | 0.6 | 0.8 | 0 | 0.4 | 0.4 | 0.45 | 0.4 |   |
| Collars, share of normal requirement | 0 | 0 | 0 | 0 | 0.6 | 0 | 0 | 0 | 0 |   |
| Daily calls, MMBtu a day | 0 | 0 | 0 | 0 | 0 | 150000 | 250000 | 200000 | 200000 |   |
| Dealer swap spread, \$M | 0 | 0.36 | 0.54 | 0.72 | 0 | 0.36 | 0.36 | 0.405 | 0.36 | Not in the pack. Collars are quoted at the pack strikes, so no extra |
| At mid, as in the pack (spike winters 1.23% of winters) |   |   |   |   |   |   |   |   |   |   |
| CVaR95, rebuilt | 85.8682 | 65.1747 | 56.6929 | 50.2273 | 63.1602 | 61.9588 | 61.5401 | 58.9384 | 61.4394 |   |
| CVaR95, printed in the pack | 85.9 | 65.2 | 56.7 | 50.2 | 63.2 | 62 | 61.5 |   |   | Table 5. Ties to the rebuilt row at one decimal |
| Cost exceeded 1 winter in 20 (P95) | 60.68 | 42.7837 | 35.7369 | 29.0801 | 42.6523 | 46.3366 | 47.9814 | 45.2462 | 47.179 |   |
| Average cost over plan | 3.2153 | 3.2152 | 3.2152 | 3.2152 | 3.229 | 7.0427 | 9.5944 | 8.3185 | 8.3185 |   |
| At dealer prices, pack spike frequency |   |   |   |   |   |   |   |   |   |   |
| CVaR95 | 85.8682 | 65.5347 | 57.2329 | 50.9473 | 63.1602 | 62.3188 | 61.9001 | 59.3434 | 61.7994 |   |
| Chance of more than \$60.0M over plan | 0.0516 | 0.0206 | 0.0127 | 0.0105 | 0.017 | 0.0212 | 0.0227 | 0.0184 | 0.0225 |   |
| At dealer prices, our own spike record |   |   |   |   |   |   |   |   |   |   |
| CVaR95 (bad-winter cost in the memo) | 156.242 | 149.941 | 147.835 | 146.519 | 149.78 | 98.0914 | 74.5041 | 82.6572 | 84.138 | Figures used in the memo |
| Cost exceeded 1 winter in 20 (P95) | 107.937 | 109.222 | 107.309 | 107.25 | 108.62 | 75.9598 | 60.4899 | 65.1783 | 66.189 |   |
| Average cost over plan | 17.8962 | 18.316 | 18.526 | 18.7359 | 18.0292 | 16.21 | 14.806 | 15.5605 | 15.508 |   |
| Chance of more than \$60.0M over plan | 0.1621 | 0.1439 | 0.1388 | 0.1413 | 0.1409 | 0.0895 | 0.0518 | 0.0671 | 0.0733 |   |
| Cash and premium |   |   |   |   |   |   |   |   |   |   |
| Peak margin, 95th percentile, pack basis, \$M | 0 | 16.5376 | 24.8063 | 33.0751 | 18.3906 | 16.5376 | 16.5376 | 18.6048 | 16.5376 | Margin follows monthly prices, not spikes, so the pack figure stands |
| Extra margin from the dealer spread, \$M | 0 | 0.36 | 0.54 | 0.72 | 0 | 0.36 | 0.36 | 0.405 | 0.36 | Swaps start 3 cents out of the money. Upper bound: full volume unsettled at the peak |
| Option premium, \$M | 0 | 0 | 0 | 0 | 0 | 4.32 | 7.2 | 5.76 | 5.76 |   |
| Cash counted by Treasury, pack basis, \$M | 0 | 16.5376 | 24.8063 | 33.0751 | 18.3906 | 20.8576 | 23.7376 | 24.3648 | 22.2976 | Margin plus premium, per Treasury email |
| Cash counted by Treasury, dealer prices, \$M | 0 | 16.8976 | 25.3463 | 33.7951 | 18.3906 | 21.2176 | 24.0976 | 24.7698 | 22.6576 | Used in the memo |
| Against policy, at our own spike record and dealer prices |   |   |   |   |   |   |   |   |   |   |
| 5.1 Tolerance \$60.0M | Over | Over | Over | Over | Over | Over | Over | Over | Over |   |
| 5.2 Premium \$6.0M | Meets | Meets | Meets | Meets | Meets | Meets | Over | Meets | Meets |   |
| 5.3 Cash \$25.0M (no exception possible) | Meets | Meets | Over | Over | Meets | Meets | Meets | Meets | Meets |   |
| 5.4 Volume 30% to 80% (no exception possible) | Outside | Meets | Meets | Meets | Meets | Meets | Meets | Meets | Meets |   |
| Can the Committee approve it with one exception? | No | Yes | No | No | Yes | Yes | No | Yes | Yes | Policy 6.1: one exception, to 5.1 or to 5.2 |
| Excess over the \$60.0M tolerance, \$M | 96.2417 | 89.9409 | 87.8351 | 86.5187 | 89.7804 | 38.0914 | 14.5041 | 22.6572 | 24.138 |   |

**Sheet: Try a program**

| Try any size on the term sheet |   |   |   |
|---|---|---|---|
| Change the yellow cells. Everything below recalculates. |   |   |   |
| Choose | Value | Allowed | Note |
| Swaps, share of normal requirement | 0.45 | 0% to 80% | Steps of 5 points |
| Collars, share of normal requirement | 0 | 0% to 60% | Swaps plus collars not above 80% |
| Daily calls, MMBtu a day | 200000 | 0 to 250,000 | Steps of 10,000 |
| Spike frequency | 0.1875 |   | Change it on sheet Inputs, cell B25 |
| Result, \$ million | Pack frequency | Your frequency | Note |
| Dealer swap spread | 0.405 | 0.405 | Added to every cost below |
| CVaR95 over plan | 59.3434 | 82.6572 | Policy limit 60.0 |
| Cost exceeded 1 winter in 20 | 45.6512 | 65.1783 |   |
| Option premium | 5.76 | 5.76 | Policy limit 6.0 |
| Cash: peak margin plus premium | 24.7698 | 24.7698 | Treasury sub-limit 25.0. With swaps and collars together the two peaks are added, which slightly overstates cash |
| Swaps plus collars, share of normal | 0.45 | 0.45 | Policy 30% to 80% |
| Exceptions needed (5.1 or 5.2) | 0 | 1 | One at most may be approved |
| Inside the limits that allow no exception (5.3, 5.4) | Yes | Yes |   |

**Sheet: Size search**

| Every size the term sheet and the 30% to 80% volume rule allow |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3,172 combinations at our own spike record (3 in 16), with the dealer's swap spread. CVaR95 and cash are calculated values; the pass columns are live. |   |   |   |   |   |   |   |   |   |   |   |
| What the search shows |   |   |   |   |   |   |   |   |   |   |   |
| Sizes tested |   |   |   |   |   | 3172 |   |   |   |   |   |
| Lowest CVaR95 at any size, \$M |   |   |   |   |   | 62.643 |   |   |   |   |   |
| Sizes at or under \$60.0M |   |   |   |   |   | 0 |   |   |   |   |   |
| Sizes inside premium, cash and volume limits |   |   |   |   |   | 1365 |   |   |   |   |   |
| Lowest CVaR95 among those, swaps only or mixed, \$M |   |   |   |   |   | 82.652 |   |   |   |   |   |
| Lowest among those with no collars, \$M |   |   |   |   |   | 82.657 |   |   |   |   |   |
| Mixing collars with swaps gains less than \$0.1M against the recommended 45% swaps, for a second instrument and no more room on cash. We kept swaps only. |   |   |   |   |   |   |   |   |   |   |   |
| Swaps | Collars | Calls MMBtu/d | CVaR95 \$M | Premium \$M | Peak margin P95 \$M | Cash: margin plus premium \$M | Inside tolerance | Inside premium | Inside cash | Inside premium and cash | Recommended |
| 0.8 | 0 | 250000 | 62.643 | 7.2 | 33.795 | 40.995 | 0 | 0 | 0 | 0 |   |
| 0.75 | 0.05 | 250000 | 62.915 | 7.2 | 33.215 | 40.415 | 0 | 0 | 0 | 0 |   |
| 0.7 | 0.1 | 250000 | 63.189 | 7.2 | 32.629 | 39.829 | 0 | 0 | 0 | 0 |   |
| 0.65 | 0.15 | 250000 | 63.489 | 7.2 | 32.044 | 39.244 | 0 | 0 | 0 | 0 |   |
| 0.75 | 0 | 250000 | 63.614 | 7.2 | 31.683 | 38.883 | 0 | 0 | 0 | 0 |   |
| 0.6 | 0.2 | 250000 | 63.819 | 7.2 | 31.461 | 38.661 | 0 | 0 | 0 | 0 |   |
| 0.7 | 0.05 | 250000 | 63.918 | 7.2 | 31.102 | 38.302 | 0 | 0 | 0 | 0 |   |
| 0.55 | 0.25 | 250000 | 64.154 | 7.2 | 30.901 | 38.101 | 0 | 0 | 0 | 0 |   |
| 0.65 | 0.1 | 250000 | 64.26 | 7.2 | 30.516 | 37.716 | 0 | 0 | 0 | 0 |   |
| 0.5 | 0.3 | 250000 | 64.497 | 7.2 | 30.344 | 37.544 | 0 | 0 | 0 | 0 |   |
| 0.6 | 0.15 | 250000 | 64.609 | 7.2 | 29.932 | 37.132 | 0 | 0 | 0 | 0 |   |
| 0.8 | 0 | 240000 | 64.742 | 6.912 | 33.795 | 40.707 | 0 | 0 | 0 | 0 |   |
| 0.7 | 0 | 250000 | 64.76 | 7.2 | 29.571 | 36.771 | 0 | 0 | 0 | 0 |   |
| 0.45 | 0.35 | 250000 | 64.882 | 7.2 | 29.765 | 36.965 | 0 | 0 | 0 | 0 |   |
| 0.75 | 0.05 | 240000 | 64.986 | 6.912 | 33.215 | 40.127 | 0 | 0 | 0 | 0 |   |
| 0.55 | 0.2 | 250000 | 64.988 | 7.2 | 29.349 | 36.549 | 0 | 0 | 0 | 0 |   |
| 0.65 | 0.05 | 250000 | 65.132 | 7.2 | 28.989 | 36.189 | 0 | 0 | 0 | 0 |   |
| 0.7 | 0.1 | 240000 | 65.262 | 6.912 | 32.629 | 39.541 | 0 | 0 | 0 | 0 |   |
| 0.4 | 0.4 | 250000 | 65.3 | 7.2 | 29.195 | 36.395 | 0 | 0 | 0 | 0 |   |
| 0.5 | 0.25 | 250000 | 65.409 | 7.2 | 28.803 | 36.003 | 0 | 0 | 0 | 0 |   |
| 0.6 | 0.1 | 250000 | 65.544 | 7.2 | 28.403 | 35.603 | 0 | 0 | 0 | 0 |   |
| 0.65 | 0.15 | 240000 | 65.564 | 6.912 | 32.044 | 38.956 | 0 | 0 | 0 | 0 |   |
| 0.75 | 0 | 240000 | 65.702 | 6.912 | 31.683 | 38.595 | 0 | 0 | 0 | 0 |   |
| 0.35 | 0.45 | 250000 | 65.727 | 7.2 | 28.601 | 35.801 | 0 | 0 | 0 | 0 |   |
| 0.45 | 0.3 | 250000 | 65.835 | 7.2 | 28.231 | 35.431 | 0 | 0 | 0 | 0 |   |
| 0.6 | 0.2 | 240000 | 65.878 | 6.912 | 31.461 | 38.373 | 0 | 0 | 0 | 0 |   |
| 0.55 | 0.15 | 250000 | 65.97 | 7.2 | 27.821 | 35.021 | 0 | 0 | 0 | 0 |   |
| 0.7 | 0.05 | 240000 | 66.001 | 6.912 | 31.102 | 38.014 | 0 | 0 | 0 | 0 |   |
| 0.65 | 0 | 250000 | 66.125 | 7.2 | 27.459 | 34.659 | 0 | 0 | 0 | 0 |   |
| 0.3 | 0.5 | 250000 | 66.154 | 7.2 | 28.007 | 35.207 | 0 | 0 | 0 | 0 |   |
| 0.55 | 0.25 | 240000 | 66.215 | 6.912 | 30.901 | 37.813 | 0 | 0 | 0 | 0 |   |
| 0.4 | 0.35 | 250000 | 66.262 | 7.2 | 27.667 | 34.867 | 0 | 0 | 0 | 0 |   |
| 0.65 | 0.1 | 240000 | 66.332 | 6.912 | 30.516 | 37.428 | 0 | 0 | 0 | 0 |   |
| 0.5 | 0.2 | 250000 | 66.397 | 7.2 | 27.238 | 34.438 | 0 | 0 | 0 | 0 |   |
| 0.6 | 0.05 | 250000 | 66.552 | 7.2 | 26.876 | 34.076 | 0 | 0 | 0 | 0 |   |
| 0.5 | 0.3 | 240000 | 66.553 | 6.912 | 30.344 | 37.256 | 0 | 0 | 0 | 0 |   |
| 0.25 | 0.55 | 250000 | 66.582 | 7.2 | 27.419 | 34.619 | 0 | 0 | 0 | 0 |   |
| 0.6 | 0.15 | 240000 | 66.671 | 6.912 | 29.932 | 36.844 | 0 | 0 | 0 | 0 |   |
| 0.35 | 0.4 | 250000 | 66.689 | 7.2 | 27.073 | 34.273 | 0 | 0 | 0 | 0 |   |
| 0.7 | 0 | 240000 | 66.808 | 6.912 | 29.571 | 36.483 | 0 | 0 | 0 | 0 |   |
| 0.45 | 0.25 | 250000 | 66.825 | 7.2 | 26.686 | 33.886 | 0 | 0 | 0 | 0 |   |
| 0.45 | 0.35 | 240000 | 66.893 | 6.912 | 29.765 | 36.677 | 0 | 0 | 0 | 0 |   |
| 0.55 | 0.1 | 250000 | 66.985 | 7.2 | 26.291 | 33.491 | 0 | 0 | 0 | 0 |   |
| 0.2 | 0.6 | 250000 | 67.01 | 7.2 | 26.825 | 34.025 | 0 | 0 | 0 | 0 |   |
| 0.55 | 0.2 | 240000 | 67.012 | 6.912 | 29.349 | 36.261 | 0 | 0 | 0 | 0 |   |
| 0.8 | 0 | 230000 | 67.05 | 6.624 | 33.795 | 40.419 | 0 | 0 | 0 | 0 |   |
| 0.3 | 0.45 | 250000 | 67.117 | 7.2 | 26.48 | 33.68 | 0 | 0 | 0 | 0 |   |
| 0.65 | 0.05 | 240000 | 67.154 | 6.912 | 28.989 | 35.901 | 0 | 0 | 0 | 0 |   |
| 0.4 | 0.4 | 240000 | 67.235 | 6.912 | 29.195 | 36.107 | 0 | 0 | 0 | 0 |   |

… (3,123 more rows in the original file)

**Sheet: Spike record**

| How often spike winters happen at Cheyenne Hub |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Method note definition: three or more gas days with the daily index above \$20.00. Source: cheyenne\_hub\_history.xlsx, sheet Daily. |   |   |   |   |   |   |   |   |   |
| Winter | Gas days in file | Peak daily index | Days above \$20 | Spike winter (3 or more) | Degree days | Avg daily index | Avg monthly index | Daily over monthly | Call payoff, \$ per MMBtu/d |
| 2010-11 | 151 | 5.2 | 0 | 0 | 4784 | 3.565 | 3.692 | -0.127 | 0 |
| 2011-12 | 152 | 4.36 | 0 | 0 | 4404 | 2.891 | 2.981 | -0.09 | 0 |
| 2012-13 | 151 | 4.96 | 0 | 0 | 4788 | 3.37 | 3.426 | -0.056 | 0 |
| 2013-14 | 151 | 33.1 | 3 | 1 | 5274 | 5.012 | 4.189 | 0.823 | 61.65 |
| 2014-15 | 151 | 5.96 | 0 | 0 | 4759 | 3.13 | 3.111 | 0.019 | 0 |
| 2015-16 | 152 | 2.94 | 0 | 0 | 4411 | 2.092 | 2.174 | -0.082 | 0 |
| 2016-17 | 151 | 8.1 | 0 | 0 | 5162 | 3.178 | 3.055 | 0.123 | 0 |
| 2017-18 | 151 | 4.42 | 0 | 0 | 4540 | 2.689 | 2.693 | -0.004 | 0 |
| 2018-19 | 151 | 9.85 | 0 | 0 | 4846 | 3.437 | 3.31 | 0.127 | 0 |
| 2019-20 | 152 | 3.31 | 0 | 0 | 4970 | 2.015 | 2.015 | 0 | 0 |
| 2020-21 | 151 | 128.5 | 7 | 1 | 5622 | 7.108 | 2.723 | 4.385 | 585.9 |
| 2021-22 | 151 | 6.49 | 0 | 0 | 4653 | 4.495 | 4.549 | -0.054 | 0 |
| 2022-23 | 151 | 51.25 | 5 | 1 | 5529 | 8.381 | 6.586 | 1.795 | 244.62 |
| 2023-24 | 152 | 22.3 | 2 | 0 | 4717 | 3.118 | 2.643 | 0.475 | 50.15 |
| 2024-25 | 151 | 13.85 | 0 | 0 | 4906 | 3.518 | 2.985 | 0.533 | 13.3 |
| 2025-26 | 132 | 9.6 | 0 | 0 | 4267 | 3.405 | 3.218 | 0.187 | 0 |
| All 16 winters | 2401 | 128.5 | 17 | 3 |   | 3.8378 | 3.3344 | 0.5034 | 59.7263 |
| Spike winters / winters on record |   |   |   |   | 0.1875 |   |   |   |   |
| Leaving out 2025-26 (data end March 12, 2026) |   |   |   |   | 0.2 |   |   |   |   |
| Low end of 95% range for the true rate |   |   |   |   | 0.0405 |   |   |   |   |
| High end of 95% range for the true rate |   |   |   |   | 0.4565 |   |   |   |   |
| Chance of 3 or more in 16 if the true rate were 1.25% |   |   |   |   | 0.001 |   |   |   |   |
| Last five winters (the 1,250-day window used before v3.1), spike winters |   |   |   |   | 0.2 | About five years of trading days. The version note ties the change to the daily-price residual window; we use it here only for context. |   |   |   |
| Average call payoff leaving out 2020-21, \$ |   |   |   |   | 24.648 |   |   |   |   |
| Do the simulated spike winters look like ours? |   |   |   |   |   |   |   |   |   |
| Measure | Our three |   |   | Model low (5%) | Model median | Model high (95%) |   |   |   |
| Peak daily index, \$/MMBtu | 33.10, 51.25 and 128.50 |   |   | 32.1 | 62.8 | 111.6 |   |   |   |
| Gas days above \$20 | 3, 5 and 7 |   |   | 4 | 6 | 8 |   |   |   |
| Requirement over normal, days above \$20 | 80% to 114% |   |   | 0.65 |   | 1.05 |   |   |   |
| Bought at the daily price on those days, MMBtu/d (average) | 303079 |   |   |   |   |   |   |   |   |
| Share of that covered by 200,000 MMBtu/d of calls | 0.6599 |   |   |   |   |   |   |   |   |
| The model draws the timing of spikes independently of monthly prices, so giving spike winters their recorded share of the total is the same as raising the spike frequency, with one difference described on sheet Sensitivity (row "If the engine were rerun"). |   |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| How much the answer moves |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Calculated values (weighted CVaR95 on the same 10,000 winters, dealer swap spread included). Any cell in the first table can be re-performed on sheet Try a program. |   |   |   |   |   |   |   |   |
| CVaR95 over plan by spike frequency, \$M |   |   |   |   |   |   |   |   |
| Program | 1 in 81 | 1 in 25 | 1 in 15 | 1 in 10 | 1 in 8 | 3 in 16 (memo) | 1 in 5 | 46% (high end) |
| Frequency | 0.0123 | 0.04 | 0.0667 | 0.1 | 0.125 | 0.1875 | 0.2 | 0.456 |
| No hedges (A) | 85.9 | 102.9 | 116.6 | 130.3 | 138.7 | 156.2 | 159.2 | 187.6 |
| Current program, 40% swaps (B) | 65.5 | 88.7 | 106.4 | 122.8 | 132.4 | 149.9 | 152.6 | 180.2 |
| Program C, 60% swaps | 57.2 | 83.9 | 104.1 | 121 | 131 | 147.8 | 150.5 | 176.8 |
| F, 40% swaps and 150,000 of calls | 62.3 | 70.9 | 77.8 | 84.8 | 89.2 | 98.1 | 99.5 | 113.9 |
| G, 40% swaps and 250,000 of calls | 61.9 | 64.5 | 66.8 | 69.3 | 71 | 74.5 | 75.1 | 82.2 |
| Recommended, 45% swaps and 200,000 of calls | 59.3 | 64.7 | 69.1 | 73.9 | 76.9 | 82.7 | 83.6 | 93.8 |
| Fallback, 40% swaps and 200,000 of calls | 61.8 | 66.8 | 71.1 | 75.7 | 78.4 | 84.1 | 85.1 | 95.5 |
| 1 in 81 is the rate in the run. 4% is the low end and 46% the high end of the 95% range for the true rate (sheet Spike record). |   |   |   |   |   |   |   |   |
| Spike frequency at which each program reaches \$60.0M |   |   |   |   |   |   |   |   |
| Program | Frequency | One winter in |   |   |   |   |   |   |
| Program C, 60% swaps | 0.015 | 66.6223 |   |   |   |   |   |   |
| Recommended, 45% swaps and 200,000 of calls | 0.0155 | 64.433 |   |   |   |   |   |   |
| Margin of error from having 123 simulated spike winters, at 3 in 16 |   |   |   |   |   |   |   |   |
| Quantity | Estimate \$M | Standard error | 95% low | 95% high |   |   |   |   |
| CVaR95, Program C | 147.8 | 8.05 | 131.7 | 163.2 |   |   |   |   |
| CVaR95, recommended | 82.7 | 3.33 | 75.8 | 89 |   |   |   |   |
| Recommended less C, same winters | -65.2 | 6.2 | -77 | -52.9 |   |   |   |   |
| F less B, same winters | -51.8 | 4.6 | -60.6 | -42.8 |   |   |   |   |
| F less B, same winters, pack frequency | -3.2 | 0.84 | -4.8 | -1.7 |   |   |   |   |
| C less B, same winters | -2.1 | 0.91 | -3.8 | -0.3 |   |   |   |   |
| Bootstrap, 1,000 draws. Spike and other winters are drawn separately. Differences are taken draw by draw on the same winters, which is the right comparison because every program is costed on the same 10,000. |   |   |   |   |   |   |   |   |
| If the engine were rerun at 3 in 16 |   |   |   |   |   |   |   |   |
| Program | As in the memo \$M | Daily price scaled back \$M |   |   |   |   |   |   |
| Current program, 40% swaps (B) | 149.9 | 130.2 |   |   |   |   |   |   |
| Program C, 60% swaps | 147.8 | 128 |   |   |   |   |   |   |
| Recommended, 45% swaps and 200,000 of calls | 82.7 | 66.6 |   |   |   |   |   |   |
| The engine sets ordinary daily prices so that the daily index averages the monthly forward, spikes included. A rerun with more spikes would lower ordinary days to compensate. The last column approximates this by scaling all daily purchases down by the same percentage in each month. We do not use … |   |   |   |   |   |   |   |   |
| What limits the size of the recommended program |   |   |   |   |   |   |   |   |
| Step | Swaps | Calls MMBtu/d | Premium \$M | Cash, dealer prices \$M | CVaR95 \$M | Verdict |   |   |
| Recommended | 0.45 | 200000 | 5.76 | 24.7698 | 82.7 | Premium fits; cash fits |   |   |
| Next step up in calls | 0.45 | 210000 | 6.048 | 25.0578 | 80.2 | Premium over; cash over |   |   |
| Next step up in swaps | 0.5 | 200000 | 5.76 | 26.8819 | 81.3 | Premium fits; cash over |   |   |
| Swaps at the 40% fallback | 0.4 | 200000 | 5.76 | 22.6576 | 84.1 | Premium fits; cash fits |   |   |
| No swaps above the 30% minimum | 0.3 | 200000 | 5.76 | 18.4332 | 87.5 | Premium fits; cash fits |   |   |
| Maximum swaps and maximum calls | 0.8 | 250000 | 7.2 | 40.9951 | 62.6 | Premium over; cash over |   |   |

**Sheet: Replay**

| Past winters replayed at next winter's volumes |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same method as pack section 8, extended to all complete winters and to daily calls. \$ million over that winter's own plan. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Winter | No hedges (A) | Swap gain at 100% | Call payoff, \$ per MMBtu/d | A | B | C | D | Recommended | F | Pack A | Pack B | Pack C | Pack D |
| 2010-11 | -4.451 | -5.044 | 0 | -4.451 | -2.4334 | -1.4246 | -0.4158 | 3.5788 | 1.8866 |   |   |   |   |
| 2011-12 | -28.867 | -22.288 | 0 | -28.867 | -19.9518 | -15.4942 | -11.0366 | -13.0774 | -15.6318 |   |   |   |   |
| 2012-13 | 3.246 | 1.549 | 0 | 3.246 | 2.6264 | 2.3166 | 2.0068 | 8.3089 | 6.9464 |   |   |   |   |
| 2013-14 | 65.654 | 18.058 | 61.65 | 65.654 | 58.4308 | 54.8192 | 51.2076 | 50.9579 | 53.5033 | 65.7 | 58.4 | 54.8 | 51.2 |
| 2014-15 | -21.363 | -24.398 | 0 | -21.363 | -11.6038 | -6.7242 | -1.8446 | -4.6239 | -7.2838 |   |   |   |   |
| 2015-16 | -19.675 | -14.738 | 0 | -19.675 | -13.7798 | -10.8322 | -7.8846 | -7.2829 | -9.4598 |   |   |   |   |
| 2016-17 | 15.347 | 1.718 | 0 | 15.347 | 14.6598 | 14.3162 | 13.9726 | 20.3339 | 18.9798 |   |   |   |   |
| 2017-18 | -7.258 | -5.43 | 0 | -7.258 | -5.086 | -4 | -2.914 | 0.9455 | -0.766 |   |   |   |   |
| 2018-19 | 16.971 | 9.441 | 0 | 16.971 | 13.1946 | 11.3064 | 9.4182 | 18.4825 | 17.5146 |   |   |   |   |
| 2019-20 | -14.476 | -17.01 | 0 | -14.476 | -7.672 | -4.27 | -0.868 | -1.0615 | -3.352 |   |   |   |   |
| 2020-21 | 219.796 | -4.461 | 585.9 | 219.796 | 221.58 | 222.473 | 223.365 | 110.383 | 138.015 | 219.8 | 221.6 | 222.5 | 223.4 |
| 2021-22 | -10.887 | -9.54 | 0 | -10.887 | -7.071 | -5.163 | -3.255 | -0.834 | -2.751 |   |   |   |   |
| 2022-23 | 147.329 | 36.293 | 244.62 | 147.329 | 132.812 | 125.553 | 118.295 | 87.8332 | 100.439 | 147.3 | 132.8 | 125.6 | 118.3 |
| 2023-24 | 8.824 | -20.272 | 50.15 | 8.824 | 16.9328 | 20.9872 | 25.0416 | 13.6764 | 13.7303 |   |   |   |   |
| 2024-25 | 31.741 | 5.919 | 13.3 | 31.741 | 29.3734 | 28.1896 | 27.0058 | 32.1775 | 31.6984 |   |   |   |   |
| Average, 15 winters | 26.7954 | -3.3469 | 63.708 | 26.7954 | 28.1341 | 28.8035 | 29.4729 | 21.3199 | 22.8979 |   |   |   |   |
| Average, 3 spike winters | 144.26 | 16.63 | 297.39 | 144.26 | 137.608 | 134.282 | 130.956 | 83.0582 | 97.3192 |   |   |   |   |
| Method. Cost is today's baseload (60% of normal, flat by day) at that winter's monthly index, plus the rest of the recorded requirement at the daily index, less that winter's plan (2026-27 normal volumes at its October 31 strip). February 29 is left out. Swaps are struck at the strip. The shaded … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calls are charged today's premium of \$28.80 per MMBtu/d in every winter and settle against \$10.00. What a dealer would have charged in those years is not known. Dealer swap spread is left out here, as in the pack; it would add \$0.36M to B, \$0.54M to C and \$0.41M to the recommended program. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What the recommended calls would have paid in 2020-21, gross, \$M |   |   | 117.18 |   |   |   |   |   |   |   |   |   |   |

**Sheet: VaR check**

| The VaR backtest split by season and by book |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: var\_backtest\_500d.csv (sheet VaR days). |   |   |   |   |   |   |
|   | All days | Nov to Mar | Apr to Oct |   |   |   |
| Trading days | 500 | 201 | 299 |   |   |   |
| Exceptions | 8 | 8 | 0 |   |   |   |
| Expected at 99% | 5 | 2.01 | 2.99 |   |   |   |
| Exception rate | 0.016 | 0.0398 | 0 |   |   |   |
| Kupiec likelihood ratio | 1.5383 | 10.3031 |   |   |   |   |
| p-value | 0.2149 | 0.0013 |   |   |   |   |
| Result at 5% | Passes | Fails |   |   |   |   |
| The split by season was made after seeing the data, so read the winter p-value as a warning, not as a formal test. The eight days also fall in three clusters. |   |   |   |   |   |   |
| The eight exceptions |   |   |   |   |   |   |
| Date | VaR \$M | P&amp;L \$M | Forward book \$M | Cash book \$M | Loss as a multiple of VaR | Cash book share of loss |
| 2025-01-08 | 0.6098 | -1.4637 | -0.1238 | -1.3399 | 2.4002 | 0.9154 |
| 2025-01-09 | 0.6865 | -1.7094 | -0.2754 | -1.434 | 2.4899 | 0.8389 |
| 2025-01-10 | 0.7785 | -4.5793 | -0.143 | -4.4363 | 5.8819 | 0.9688 |
| 2025-01-16 | 1.2398 | -1.395 | -0.0346 | -1.3604 | 1.1252 | 0.9752 |
| 2025-01-17 | 1.2726 | -9.7144 | -1.2522 | -8.4622 | 7.6336 | 0.8711 |
| 2025-12-04 | 0.6383 | -0.6713 | 0.131 | -0.8022 | 1.0516 | 1.1951 |
| 2026-01-22 | 0.6703 | -1.6094 | -0.197 | -1.4124 | 2.401 | 0.8776 |
| 2026-01-23 | 0.7515 | -3.551 | 0.1498 | -3.7007 | 4.7253 | 1.0422 |
| Total |   | -24.6934 | -1.7453 | -22.9481 |   | 0.9293 |
| Highest daily index inside the test window, \$/MMBtu | 13.85 |   |   |   |   |   |

**Sheet: Swap history**

| Swap settlements, 2010-11 to 2024-25 |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: cheyenne\_hub\_history.xlsx, sheet Swap\_Settlements. |   |   |   |   |   |
| Winter | Volume MMBtu | Fixed \$/MMBtu | FOM settle \$/MMBtu | Gain / (loss) \$, recalculated | Pack source \$ |
| 2010-11 | 7200000 | 3.94 | 3.742 | -1425600 | -1425600 |
| 2011-12 | 7200000 | 3.823 | 3.05 | -5565600 | -5565600 |
| 2012-13 | 8000000 | 3.448 | 3.47 | 176000 | 176000 |
| 2013-14 | 8000000 | 3.691 | 4.263 | 4576000 | 4576000 |
| 2014-15 | 8400000 | 4.038 | 3.195 | -7081200 | -7081200 |
| 2015-16 | 9000000 | 2.744 | 2.222 | -4698000 | -4698000 |
| 2016-17 | 9000000 | 3.057 | 3.085 | 252000 | 252000 |
| 2017-18 | 9000000 | 2.94 | 2.729 | -1899000 | -1899000 |
| 2018-19 | 9600000 | 3.058 | 3.342 | 2726400 | 2726400 |
| 2019-20 | 10200000 | 2.657 | 2.06 | -6089400 | -6089400 |
| 2020-21 | 10200000 | 2.942 | 2.763 | -1825800 | -1825800 |
| 2021-22 | 10800000 | 4.974 | 4.626 | -3758400 | -3758400 |
| 2022-23 | 10800000 | 5.679 | 6.858 | 12733200 | 12733200 |
| 2023-24 | 11400000 | 3.388 | 2.682 | -8048400 | -8048400 |
| 2024-25 | 12000000 | 2.875 | 3.042 | 2004000 | 2004000 |
| Total | 140800000 |   |   | -17923800 | -17923800 |
| Average a winter, \$M | -1.1949 |   |   |   |   |
| Standard error of that average, \$M | 1.3825 |   |   |   |   |
| 95% range, low, \$M | -4.16 |   |   |   |   |
| 95% range, high, \$M | 1.7701 |   |   |   |   |
| Losing winters | 9 |   |   |   |   |
| Gaining winters | 6 |   |   |   |   |
| Known cost next winter: dealer spread at 40% swaps, \$M | 0.36 |   |   |   |   |
| At 45%, \$M | 0.405 |   |   |   |   |
| At 60%, \$M | 0.54 |   |   |   |   |

**Sheet: Takeaway checks**

| Numbers behind the review of the eleven takeaways |   |   |   |   |   |
|---|---|---|---|---|---|
| In the order of the draft. |   |   |   |   |   |
| # | Check | Value | Compared with | Difference | What it shows |
| 1 | CVaR95, C against B, pack | 56.6929 | 65.1747 | -0.1301 | Moving from 40% to 60% swaps takes 13% off, not 60% |
| 1 | CVaR95, C against B, our spike record | 147.835 | 149.941 | -0.014 | About 1% once spikes are counted at the recorded rate |
| 1 | R-squared of monthly average daily price on the monthly index, 75 months | 0.197 | 0.984 |   | The index explains the baseload price, not the daily price |
| 2 | Exceptions in November to March against expected | 8 | 2.01 | 3.9801 | All eight exceptions are in winter |
| 2 | Largest loss against VaR that day, \$M | 9.7144 | 1.2726 | 7.6336 | January 17, 2025, mostly the cash book |
| 3 | C, CVaR95 at our spike record against tolerance | 147.835 | 60 | 87.8351 | C is far over once spikes are counted |
| 3 | C, cash at dealer prices against Treasury sub-limit | 25.3463 | 25 | 0.3463 | The pack shows 24.8 at mid. The dealer spread takes it over |
| 4 | Dealer spread, C against B, \$M | 0.54 | 0.36 | 0.18 | 3 cents on 6.0 million MMBtu |
| 4 | Peak margin, C against B, pack, \$M | 24.8063 | 16.5376 | 8.2688 | More cash at risk |
| 5 | Average call payoff at our spike record against premium, \$ | 42.8401 | 28.8 | 1.4875 | Payoff is above premium at the recorded rate |
| 5 | Spike frequency at which payoff equals premium | 0.1253 | 0.1875 | 7.9799 | Break-even is about one spike winter in eight |
| 5 | Average call payoff on 16 recorded winters against premium, \$ | 59.7263 | 28.8 | 2.0738 | Most of it comes from one winter |
| 5 | The same, leaving out 2020-21, \$ | 24.648 | 28.8 | 0.8558 | Fairly priced insurance, not a bargain |
| 5 | Chance the calls pay more than they cost, our spike record | 0.1821 |   |   | About four winters in five they return less than the premium |
| 6 | F less B, CVaR95, pack, at mid, \$M | 61.9588 | 65.1747 | -3.2159 | 95% range on the same winters: see Sensitivity row 29 |
| 6 | F less B, CVaR95, our spike record, \$M | 98.0914 | 149.941 | -51.8495 | Calls do most of the work in the worst winters |
| 7 | Average cost over plan with no hedges, our record against pack, \$M | 17.8962 | 3.2153 | 14.6809 | Buying more on cold, dear days is a real cost and it is larger at our spike rate |
| 8 | Average swap result a winter: low and high of 95% range, \$M | -4.16 | 1.7701 |   | The range includes zero |
| 9 | C, pack: cost exceeded 1 winter in 20 against average beyond it, \$M | 35.7369 | 56.6929 |   | \$35.7M is the 1-in-20 level; \$56.7M is the average beyond it |
| 9 | C, our spike record: the same two figures, \$M | 107.309 | 147.835 |   |   |
| 9 | C, pack: chance of more than \$56.7M over plan | 0.0141 |   |   | About 1 in 70, not 1 in 20 |
| 10 | D, peak margin against sub-limit, \$M | 33.0751 | 25 | 8.0751 | Correct as drafted |
| 11 | E against C, peak margin, pack, \$M | 18.3906 | 24.8063 | -6.4157 | Correct as drafted |
| 11 | E against C, CVaR95, pack, \$M | 63.1602 | 56.6929 | 6.4673 | Correct as drafted |

… (4 more sheets in the original file: CVaR steps, Paths, Cold days, VaR days)
