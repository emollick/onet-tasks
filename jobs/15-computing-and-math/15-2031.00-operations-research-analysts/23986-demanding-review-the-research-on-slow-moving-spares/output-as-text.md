# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Slow\_mover\_evidence\_and\_working.xlsx

[Open the file](output/Slow_mover_evidence_and_working.xlsx) · Excel workbook, 828 KB

**Sheet: Start here**

| Slow movers: evidence table and working (REQ-0048812) |   |   |   |   |
|---|---|---|---|---|
| Companion to the Word write-up. Figures below are live links. |   |   |   |   |
| Answer | Low | Planning number | High | Note |
| Inventory out by December 31, 2027, \$ million | 0.3 | 0.8 | 1.3 | Against the June 30, 2026 balance of \$80.1 million |
| Percent of total slow-mover balance | 0.0037 | 0.01 | 0.0165 |   |
| Cumulative by December 31, 2028, \$ million | 0.8711 | 1.3351 | 2.3196 | Includes the 2027 amount |
| Forecast method |   | TSB |   | Teunter-Syntetos-Babai |
| Demand distribution |   | Negative binomial |   |   |
| Service target |   | About 96% |   | Raised from 95% so that line fill stays at 95.0% |
| Sheet | What is in it |   |   |   |
| Sources | One row per source: what they studied, compared and found, and what I make of it |   |   |   |
| Number | The calculation, low to high, with sensitivity |   |   |   |
| Base | The \$80.1 million split, counted from the extract |   |   |   |
| Restated findings | The arithmetic that puts each paper on the same footing |   |   |   |
| Review unpicked | The review's eleven studies, sorted |   |   |   |
| Cordant claims | Each claim against the record |   |   |   |
| Assumptions | What I assumed and what would change it |   |   |   |
| Parts | The June extract, unchanged |   |   |   |
| Blue figures are typed from a source. Black figures are calculated. Yellow marks the results that feed the write-up. |   |   |   |   |

**Sheet: Sources**

| Source by source |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Order is by how much weight each one carries, not by file number. SES = exponential smoothing (our method today). SBA and TSB = methods built for slow movers. NB = negative binomial distribution. |   |   |   |   |   |   |   |   |
| File | Source | What they studied | What they compared | What they found (as published) | What it says on our terms | What I make of it | Weight | Pages used |
| 06 | Pruett, Nakagawa and Bell (2020). Forecast method, demand distribution and stock performance for power-utility spares. J. Applied Inventory Studies 16(4). | Electric utility, 11 stations. 2,964 slow movers, monthly data over 108 months, insurance items set aside. Parts needed 5+ demand months in 60. Average gap between demands 6.8 months. | All 12 pairings of SES, Croston, SBA, TSB with Normal, Poisson, NB. Stock compared at 95.0% achieved line fill. | SBA with NB 9.6% below SES with Normal (95% interval 8.1% to 11.0%). TSB with NB 9.3% below. The authors recommend SBA. | 9.3% for TSB with NB, against exactly what we run, at exactly our line fill. The gap between SBA and TSB is within the noise (interval -0.9 to +0.4). | Best match we have: same baseline, same service, monthly, long-lived plant. It tests each half of the choice separately, and NB wins in every row. Limits: one utility, and it left out 4,766 low-usage codes holding 54% of the value. No station opened or closed, so it is silent on EDC. | Leaned on | 388-389 |
| 07 | Rasmussen and Idowu (2022). From simulation to storeroom. Practice of Operations 13(1). | Chemicals producer. 6,120 codes at three plants that changed; 3,480 at two that did not. Followed for 24 months from January 1, 2018. Insurance spares excluded. | Real storerooms before and after a move from SES with Normal to SBA with NB. | Stock down 9.2% in 12 months and 16.9% in 24, line fill steady at about 95%. Simulation had promised 11.8%. "Exceeded in practice." | Plants that did not change also fell 4.7% and 9.4%. The gap is 4.5 points at 12 months and 7.5 at 24: 38% and 64% of the promise. | The only field evidence, and from our industry. It sets the timing. The abstract skips its own comparison plants; a company-wide cash programme explains much of the fall. One author ran materials there. Not a randomized trial; plants differed in size. | Leaned on | 19-20 |
| 08 | Morrow and Achterberg (2017). Forecasting spares demand when the fleet is going away. Maintenance Logistics Review 23(2). | Passenger rail operator that withdrew one of five fleets. 3,310 parts (626 only for that fleet), monthly, 2006 to 2014. | TSB against SBA, both with NB, at 95.0% achieved line fill. | TSB needs 21% less stock for the withdrawn fleet, 0.5% more elsewhere, 3.6% less overall. SBA kept ordering 88 parts after the fleet had gone; TSB 19. | EDC is about 8% of our base by value. On that mix TSB comes out about 1% ahead; the two tie at about 2%. | Decides TSB over SBA for us, because we get one setting and one unit is closing. Trains are not chemical plants, but the mechanics of a planned retirement are the same. It says nothing about savings against SES. The authors add that a planner who knows the date beats either method. | Leaned on | 117-118 |
| 01 | Harlow and Venkataraman (2015). Forecasting and stock control for slow-moving refinery spares. J. Applied Inventory Studies 11(2). | Three US Gulf Coast refineries. 4,871 codes, monthly, 84 months. Insurance items excluded. | SES with Normal against Croston, SBA and TSB, each with NB, at the same 95% TARGET. | SBA with NB holds 17.4% less stock, TSB with NB 15.0% less, "with comparable line fill". | Line fill slipped from 95.2% to 94.1% (SBA) and 94.4% (TSB). Holding 95.0%: 9.8% and 9.2% less. | Good data, closest industry, and its full tables let us correct it. Supports Pruett and shows the target must rise to about 96%. Also shows the saving shrinks on the slowest parts: 7.2% where demand comes less than yearly, with 83% of those levels unchanged. Do not quote the 17.4%. | Leaned on, after correction | 141-143 |
| 03 | Lindqvist and Aboagye (2019). Stock control for extremely intermittent demand. Nordic J. Supply Chain Analytics 7(3). | Truck and bus parts distributor, 7 warehouses. 18,240 parts, WEEKLY data over 3 years. | Planner-typed min-max limits against SES/Normal, Croston, SBA and TSB, at 95.0% achieved line fill. | SBA with NB needs 24.0% less than planner limits. Says savings should grow as parts get slower. | Against SES with Normal: 11.7% (SBA), 11.0% (TSB). The "8.2 periods" between demands is weeks, so under 2 months. | Careful method, wrong comparison for us. Most of the 24% is the gain from no longer using stale typed-in limits, which we do not use. Not "extremely slow" by our standard. Useful for one thing: TSB needed a 95.8% target to deliver 95.0% line fill. | Minor: target setting only | 201-202 |
| 02 | Oyelaran, Stroud and Harlow (2018). Bootstrapping or parametric methods for spare parts? Maintenance Logistics Review 24(1). | "Energy-sector operator". 5,214 codes, monthly, 84 months from January 2006. | SES with Normal, SBA with NB, and bootstrapping, at the same 95% target. | 16.1% less (SBA with NB) and 16.8% less (bootstrapping). Says this "confirms" Harlow. | About 9.0% at equal line fill. | Almost certainly the same refiner and records as Harlow, so it confirms nothing new. Still useful: the resampling method (bootstrapping) is not worth chasing, and adding back the 343 least-used parts did not add savings. | Not counted separately | 33-34 |
| 05 | Whitcombe and Durand (2022). How much stock do better spare parts forecasts save? Int. Review of Operations Practice 18(4). | Review of 11 comparisons, 70,058 codes, ten sectors. | Pools every study that tried a slow-mover method against anything. | Weighted average saving 19.9%. Suggests "one fifth" for planning, more for slower parts. | Like-for-like studies only (three companies): 8.1%, 9.6% and 11.3%. | Do not use the average. One refiner is in it three times (22% of all codes), one entry is Cordant's own report, and baselines and service rules are mixed. "Slower parts save more" comes from comparing weeks with months. The table of studies is useful as a map. | Average set aside; table used | 377-379 |
| 04 | Castellanos, Nwosu and Brandt (2024). Gradient boosting for maintenance spares. Computational Operations Letters 9. | Two mining and processing companies, nine sites. 22,615 codes, monthly, 72 months. | Machine learning (LightGBM) against SES, Croston, SBA, TSB. Same safety factor for all. | Forecast error 33% lower, stock 31% lower. | Line fill fell from 94.7% to 85.2%. No result at equal line fill is given. | The model is rewarded for guessing low. It forecasts about a third of real demand, so it buys less and runs out more. Not on our menu, and it fails Omar's test. The idea may be worth another look one day, measured on stock at equal service. | Set aside | 58-59 |
| 09 | Cordant Parts Analytics (May 2026). "28% less slow-moving inventory. The research is in." White paper CPA-WP-26-017. | Sales paper for Tunica Bend. Own 2019 benchmark: three-site Gulf Coast refiner, 5,214 codes, 84 months. | Stock on the shelf on one day against the level its software calculated at a "95% service setting". | 28% lower. Applied to \$80 million: \$22 million in year one. | No method was replaced, achieved line fill is not reported, and it reports no stock actually removed. The figure is a gap on paper. | Not evidence for a saving at our plants. See the Cordant claims sheet. | Set aside | 1-2 |

**Sheet: Number**

| The planning number |   |   |   |   |
|---|---|---|---|---|
| Base x saving at equal line fill x share that shows up in time. All three columns are live. Low and high are "what if several things go wrong / right together" cases, not statistical limits. |   |   |   |   |
| By December 31, 2027 | Low | PLANNING NUMBER | High | Where it comes from |
| 1. Parts the evidence covers, \$ | 20,803,022.84 | 22,586,300.28 | 28,021,334.59 | Low: 5+ issue months, without EDC. Central: 5+ issue months. High: 3+ issue months. |
| 2. Less stock needed at the same line fill | 0.081 | 0.093 | 0.118 | Low: bottom of Pruett's 95% interval for SBA (p. 388), also the Bergqvist result quoted in the review. Central: Pruett, TSB with negative binomial. High: what Rasmussen's own simulation promised at a chemicals producer. |
| 3. Full saving once everything has worked through, \$ | 1,685,044.85 | 2,100,525.93 | 3,306,517.48 | No study followed this past two years, so there is no date on it. |
| 4. Share that has shown up after 12 months | 0.178 | 0.3814 | 0.4002 | Rasmussen, net of the plants that did not change. Low: their 6-month result, as if we lose half a year. High: the same 12-month result worked as a ratio. |
| 5. Off the balance sheet by December 31, 2027, \$ | 299881 | 801048 | 1,323,148.01 | Compare with the June 30, 2026 balance |
| Rounded, \$ million | 0.3 | 0.8 | 1.3 | Use these |
| Percent of the total slow-mover balance | 0.0037 | 0.01 | 0.0165 | All of SM01, classes I and D |
| What comes later | Low | Central | High | Where it comes from |
| Share that has shown up after 24 months | 0.5169 | 0.6356 | 0.7015 | Low uses the 18-month result (still half a year behind) |
| Cumulative by December 31, 2028, \$ | 871083 | 1,335,080.04 | 2,319,646.90 | Includes the 2027 amount |
| of which after December 31, 2027, \$ | 571202 | 534032 | 996499 | Real, but Randy cannot count it for 2027 |
| Cumulative percent of the total balance | 0.0109 | 0.0167 | 0.029 |   |
| Full saving, percent of the total balance | 0.021 | 0.0262 | 0.0413 | From row 3 of the calculation. Not dated. |
| Cross-checks and sensitivity (central case unless stated) |   |   |   |   |
| Change one thing | Result, \$ | Difference, \$ | Percent of total | Comment |
| Apply Rasmussen's 12-month gap straight to our base (4.5%) | 1,016,383.51 | 215335 | 0.0127 | Skips the simulation step. Lands inside the range. |
| Leave EDC out of the base | 737802 | -63245.9 | 0.0092 | EDC alone barely moves the number. |
| Use SBA instead of TSB | 826888 | 25840.3 | 0.0103 | No practical difference on steady parts. |
| Use Harlow restated for TSB | 794595 | -6453.26 | 0.0099 | An independent refinery gives almost the same answer. |
| Extend to parts with 3 or 4 issue months | 993808 | 192759 | 0.0124 |   |
| Count every class D part (not supported) | 1,613,965.82 | 812918 | 0.0201 | Even the whole of class D stays far below \$22 million. |
| Do not net off the other plants (not supported) | 1,637,698.18 | 836650 | 0.0204 | Credits the method with a working-capital programme we are not running. |
| Each 1 point of saving in the replay is worth, \$ | 86134.2 |   |   | Use this to rescale the number when Kai's replay is in |
| Outside the number, on purpose | Value, \$ |   |   | Why |
| EDC stock, classes I and D | 7,122,640.62 |   |   | Disposal after the June 2027 shutdown goes through MM-PR-214 section 6. Scrapping it is a write-off charged to the unit, not a saving from new settings. Some could leave the balance before year-end 2027. |
| Class D with no issue in 60 months | 7,754,067.27 |   |   | New settings cannot use up a part nobody draws. Needs a disposal review. Overlaps the EDC line by about \$0.7 million. |

**Sheet: Base**

| What the \$80.1 million is made of |   |   |   |   |
|---|---|---|---|---|
| Every figure is counted live from the Parts sheet (the June 30, 2026 extract, unchanged). "Issue months" means the number of calendar months in the last 60 with at least one issue. |   |   |   |   |
| Slice | Parts | Value | Share of total | Why it matters |
| Total SM01 balance | 9486 | 80,100,645.36 | 1 | Randy's line. Ties to the extract cover sheet (\$80,100,645.36; 9,486 lines). |
| Class I, insurance | 1068 | 34,593,365.49 | 0.4319 | Set by Reliability, not by the planning run. No forecast setting touches it. |
| Class D, demand planned | 8418 | 45,507,279.87 | 0.5681 | The only stock the settings reach. |
| Class D, 0 issue months | 1972 | 7,754,067.27 | 0.0968 | Nothing has been used in five years. No forecast can use it up. |
| Class D, 1 to 4 issue months | 3400 | 15,166,912.32 | 0.1893 | Too little usage for the best study (Pruett) to include. |
| Class D, 5 or more issue months  = THE BASE | 3046 | 22,586,300.28 | 0.282 | Pruett's entry rule: at least 5 demand months in 60. Our extract covers exactly 60 months, so the rule carries over directly. |
| of which EDC unit (PLQ-EDC) | 236 | 1,783,277.44 | 0.0223 | Usage is fading ahead of the June 2027 shutdown. Dropped in the low case. |
| of which everything else | 2810 | 20,803,022.84 | 0.2597 | Base for the low case. |
| Class D, 3 or more issue months | 4147 | 28,021,334.59 | 0.3498 | Wider base used only in the high case. |
| Checks |   |   |   |   |
| Check | Parts | Value | Result | Note |
| Class I + class D = total | 9486 | 80,100,645.36 | OK |   |
| 0 + (1 to 4) + (5 or more) = class D | 8418 | 45,507,279.87 | OK |   |
| Extract cover sheet | 9486 | 80,100,645.36 | OK | Typed from the About sheet of the extract |
| Does the choice of entry rule move the base? |   |   |   |   |
| Entry rule | Parts | Value | Share of total | Note |
| Pruett: 5 or more in 60 months (used) | 3046 | 22,586,300.28 | 0.282 |   |
| Harlow: 3 or more in 36 months | 3152 | 22,668,907.29 | 0.283 | Within 1% of the base. The rule is not driving the answer. |
| Looser: 4 or more in 60 months | 3529 | 25,365,463.44 | 0.3167 |   |
| The EDC unit (PLQ-EDC), all classes |   |   |   |   |
| Slice | Parts | Value | Share | Note |
| EDC class D | 715 | 3,741,976.75 | 0.0822 | Share of all class D value |
| EDC class I | 114 | 3,380,663.87 | 0.0977 | Share of all class I value |
| EDC total | 829 | 7,122,640.62 | 0.0889 | Share of total balance. Parts coded SHARED may also serve EDC; the extract does not say which. |
| EDC share of the base | 236 | 1,783,277.44 | 0.079 | Used in the TSB or SBA test (Restated findings, section D) |
| How our class D compares with Pruett's utility |   |   |   |   |
| Measure | Tunica Bend | Pruett |   |   |
| Share of demand-planned parts with too little usage to test | 0.6382 | 0.6166 |   | Pruett p. 388: 4,766 of 7,730 codes left out, holding 54% of value |
| Share of demand-planned value in those parts | 0.5037 | 0.54 |   | The two storerooms are very alike on this point |

**Sheet: Restated findings**

| Putting the papers on one footing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = typed from the paper. Black = calculated here. The fair question is: how much less stock at the SAME achieved line fill, against smoothing with a Normal distribution (what we run today)? |   |   |   |   |   |   |
| A. Harlow and Venkataraman 2015 (Table 3, p. 142): same target was not same service |   |   |   |   |   |   |
| Target | SES/Normal stock \$M | SES line fill % | SBA/NB stock \$M | SBA line fill % | TSB/NB stock \$M | TSB/NB line fill % |
| 0.925 | 10.98 | 93.5 | 8.77 | 91.6 | 9.04 | 92 |
| 0.95 | 12.46 | 95.2 | 10.29 | 94.1 | 10.59 | 94.4 |
| 0.97 | 14.03 | 96.5 | 11.79 | 95.8 | 12.09 | 96 |
| Straight-line reading between the rows above | SES/Normal | SBA/NB | TSB/NB |   |   |   |
| Line fill to hold, % | 95 | 95 | 95 |   |   | Our goal and current result (Omar) |
| Stock needed, \$M | 12.2859 | 11.0841 | 11.1525 |   |   |   |
| Saving at equal line fill |   | 0.0978 | 0.0923 |   |   | The published 17.4% (SBA) and 15.0% (TSB) shrink to this once service is held level. |
| Saving as published (equal target) |   | 0.1742 | 0.1501 |   |   | 17.4% and 15.0% in the paper |
| Target needed to reach that line fill | 0.9471 | 0.9606 | 0.9575 |   |   | Lindqvist reports 96.1% (SBA) and 95.8% (TSB) in Table 2. Two separate studies agree: set about 96%. |
| Same test at 95.2% line fill |   | 0.0963 | 0.0899 |   |   | No interpolation needed on the SES side. Same story. |
| B. Oyelaran, Stroud and Harlow 2018 (Table 3, p. 34): same correction |   |   |   |   |   |   |
| Target | SES/Normal stock \$M | SES line fill % | SBA/NB stock \$M | SBA line fill % |   |   |
| 0.95 | 12.71 | 95 | 10.66 | 94 |   |   |
| 0.98 | 15.46 | 97.1 | 13.3 | 96.9 |   |   |
| SBA/NB stock at 95.0% line fill, \$M |   |   | 11.5703 |   |   | Wide gap between the two targets, so this slightly overstates the stock needed. |
| Saving at equal line fill |   |   | 0.0897 |   |   | Published as 16.1% |
| What the 343 least-used parts add: stock, \$M | 0.25 |   | 0.37 |   |   | All 5,214 codes less the 4,871 in Harlow. Holds only if the two papers used the same simulation, as they appear to. On the least-used parts the new method held MORE stock, not less. |
| C. Other studies rebased to smoothing with Normal |   |   |   |   |   |   |
| Study | Baseline index | SBA/NB index | TSB/NB index | SBA saving | TSB saving | Note |
| Pruett 2020 (Table 2, p. 389) | 100 | 90.4 | 90.7 | 0.096 | 0.093 | Equal achieved line fill, monthly data, same baseline as ours. The central saving uses the TSB figure. |
| Lindqvist 2019 (Table 2, p. 202) | 86.1 | 76 | 76.6 | 0.1173 | 0.1103 | Paper headline is 24.0% against limits typed in by planners (index 100). Against smoothing with Normal it is this. |
| Lindqvist: mean gap between demands, weeks to months | 8.2 | 1.8882 |   |   |   | 8.2 is in WEEKS. In months it is under 2, so these parts are far busier than ours. |
| D. TSB or SBA for one profile that includes a unit being shut down |   |   |   |   |   |   |
| Item | Closing unit | Everything else | Net |   |   | Note |
| TSB stock against SBA, equal line fill | -0.21 | 0.005 |   |   |   | Morrow and Achterberg 2017, Table 2, p. 118 |
| Our mix, by value of the base | 0.079 | 0.921 | -0.012 |   |   | Negative means TSB holds less overall |
| Share in a closing unit at which the two tie | 0.0233 |   |   |   |   | We are at more than three times this share. Morrow is a six-year average, so read this as direction, not a dollar saving. None of it is in the number. |
| E. Rasmussen and Idowu 2022 (Table 1, p. 20): what arrived, and when |   |   |   |   |   |   |
| Months after go-live | Plants that changed (index) | Plants that did not (index) | Gap, points | Share of simulated 11.8% | Same, as a ratio | Note |
| 6 | 95.9 | 98 | 2.1 | 0.178 | 0.1816 | Used in the low case |
| 12 | 90.8 | 95.3 | 4.5 | 0.3814 | 0.4002 | Central case. Go-live January 1, 2018; our window is January 4 to December 31, 2027 |
| 18 | 86.6 | 92.7 | 6.1 | 0.5169 | 0.5577 | Used for the low case at December 2028 |
| 24 | 83.1 | 90.6 | 7.5 | 0.6356 | 0.7015 | Used for December 2028 |
| Saving the simulation promised | 0.118 |   |   |   |   | p. 19 |
| Why net off the other plants? |   |   |   |   |   | A group-wide working-capital programme ran at all five plants. Plants that kept the old method still fell 4.7% in year one and 9.4% in two. Only the gap can be credited to the method. |
| F. Castellanos 2024 (Table 4, p. 59): how much of the 31% is just lower service? |   |   |   |   |   |   |
| Item | Stock | Line fill % | Change in stock |   |   | Note |
| SBA | 100 | 94.7 |   |   |   |   |
| Machine learning | 69 | 85.2 | -0.31 |   |   | Line fill falls 9.5 points |
| SBA let slide by the same amount, using Harlow's curve: at 94.7% | 10.8194 | 94.7 |   |   |   | \$M, Harlow Table 3 |
| and at 85.2% | 6.4361 | 85.2 | -0.4051 |   |   | A simple method held to the same poor service would cut stock by even more. Different companies, so illustrative only. |
| Forecast bias as a share of average demand | -0.6537 |   |   |   |   | Table 2 and Table 1. The model forecasts about a third of actual demand. It wins on average error because the usual answer in any month is zero. |

**Sheet: Review unpicked**

| The review's 19.9%, taken apart (Whitcombe and Durand 2022, Table 1, p. 378) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Columns A to G are from the review. Column H and I are my reading. A study counts as like-for-like if it tests against smoothing with Normal, holds achieved line fill level, uses monthly data and is a separate company. |   |   |   |   |   |   |   |   |   |
| Study | Sector | Codes | Time bucket | Compared with | Service held equal | Stock reduction | Same refiner? | Like for like? | Comment |
| Bergqvist 2013 | Pulp and paper mill | 1870 | Month | SES / Normal | Achieved | 0.081 |   | Yes | Master's thesis. Seen only through the review. |
| Achterberg 2014 | Airline maintenance | 9650 | Week | As-found stock | Target | 0.265 |   | No | Compares with whatever was on the shelf. |
| Harlow and Venkataraman 2015 | Oil refining | 4871 | Month | SES / Normal | Target | 0.174 | Yes | No | About 9% to 10% once service is held level. |
| Ito and Salcedo 2016 | Municipal water | 2205 | Month | SES / Normal | Achieved | 0.113 |   | Yes | Seen only through the review. Uses a compound Poisson distribution, not on our menu. |
| Ferreira and Kwan 2017 | Open-pit mining | 4120 | Month | SES / Normal | Target | 0.139 |   | No | Same-target comparison. We lack the detail to correct it. |
| Morrow and Achterberg 2017 | Passenger rail | 3310 | Month | SBA / NB | Achieved | 0.036 |   | No | Compares two new methods, so it says nothing about leaving the old one. |
| Oyelaran et al. 2018 | Energy operator | 5214 | Month | SES / Normal | Target | 0.161 | Yes | No | Same 84 months and parts as Harlow. About 9% once service is held level. |
| Cordant 2019 | Oil refining | 5214 | Month | As-found stock | Not stated | 0.28 | Yes | No | Vendor report. Same 5,214 codes and 84 months again. |
| Lindqvist and Aboagye 2019 | Vehicle aftermarket | 18240 | Week | Planner min-max | Achieved | 0.24 |   | No | Weekly data and limits typed in by hand. About 11% to 12% against smoothing with Normal. |
| Dunmore 2020 | Retail service parts | 12400 | Week | Planner judgement | Target | 0.198 |   | No | Retail, weekly, against judgement. |
| Pruett et al. 2020 | Power utility | 2964 | Month | SES / Normal | Achieved | 0.096 |   | Yes | The closest match to us. Read in full. |
| All eleven, weighted by codes |   | 70058 |   |   |   | 0.1986 |   |   | Reproduces the published 19.9% |
| Like for like only, weighted |   | 7039 |   |   |   | 0.0973 |   |   | Three separate companies: 8.1%, 9.6%, 11.3%. Our central 9.3% sits inside. |
| Codes from one refiner, counted three times |   | 15299 |   |   |   | 0.2184 |   |   | Share of all the codes in the review |
| "Oil, energy and power": four studies |   | 18263 |   |   |   | 0.1879 |   |   | The review reads this as strong support for heavy industry. It is two companies: one refiner three times, plus Pruett's utility. |
| Why I read the three as one refiner |   |   |   |   |   |   |   |   |   |
| • Harlow: three US Gulf Coast refineries, 5,214 codes issued at least once, January 2006 to December 2012 (84 months). 4,871 kept after removing 343. |   |   |   |   |   |   |   |   |   |
| • Oyelaran: "energy-sector operator with several large sites", 5,214 codes, 84 months from January 2006. Its Table 1 gives the same 4,871 subset with the same averages. Harlow is an author on both. |   |   |   |   |   |   |   |   |   |
| • Cordant: "three-site Gulf Coast refiner", 5,214 codes, 84 months. |   |   |   |   |   |   |   |   |   |
| • None of the three says so outright. The match is an inference, but a very strong one. |   |   |   |   |   |   |   |   |   |

**Sheet: Cordant claims**

| Cordant's claims, checked |   |   |   |
|---|---|---|---|
| Claims are from the May 2026 white paper. |   |   |   |
| Claim | What the record shows | Figure | Working or source |
| 28% is the research result | It is Cordant's own 2019 benchmark. It compares stock on the shelf on one day with a calculated level. It is not the gain from a better method, and achieved line fill is not stated. | n/a | White paper p. 1; review Table 1 |
| Applies to our whole \$80 million | The refiner's planning group held no insurance spares (Harlow p. 141, if this is the same refiner). \$34.6 million of our balance is insurance stock that Reliability has closed to changes. | 0.4319 | Insurance share of our balance |
| \$22 million | As a share of class D, the only stock the settings can reach | 0.4922 | 28% x \$80 million / class D |
| \$22 million | As a share of the parts the evidence covers (5+ issue months) | 0.9918 | 28% x \$80 million / base |
| Released in the first year | In the one field study, 38% of the simulated saving had arrived after 12 months. Parts above the new level leave only when someone uses them. | 0.3814 | Rasmussen, net of comparison plants |
| More than 120,000 parts in total | The review's 70,058 already contains the Cordant, Lindqvist and Harlow parts listed beside it. | 28325 | Parts counted twice in Cordant's table |
| Independent teams | The 28% is Cordant's own and sits inside the review. The Cordant, Harlow and Oyelaran figures almost certainly come from one refiner. | 0.2184 | Share of the review's codes from that refiner |
| Machine learning cuts stock 31% | Line fill fell 9.5 points, to 85.2%. | 85.2% | Castellanos Table 4 |
| Tuned to the lowest mean absolute error | That is the measure that rewards forecasting too low in Castellanos. Cordant also starts from Croston, which trailed SBA and TSB in both studies here that compared all three at equal line fill. | n/a | Pruett Table 2; Lindqvist Table 2 |
| \$640,000 a year | The upgrade already includes SBA, TSB and the negative binomial (Kai, July 13). At Cordant's own 20% carrying rate, the fee pays only if its software removes this much MORE than the built-in methods: | 3200000 | \$640,000 / 20% |
| For comparison | Our full saving once everything has worked through | 2,100,525.93 | Number sheet, row 7 |
| A customer took 19% out in year one | One unnamed customer, no comparison group. Plants in Rasmussen that changed nothing fell 4.7% in a year. | 4.7% | Rasmussen Table 1 |

**Sheet: Assumptions**

| Assumptions and limits |   |   |
|---|---|---|
| # | Assumption | Why, and what would change it |
| 1 | The base is the June 30, 2026 balance. | It will move before go-live. Re-run Base on the January 2027 balance and freeze that list of parts. |
| 2 | No saving is counted on class D parts with fewer than 5 issue months. | No study shows one. In the refinery data the least-used parts mostly kept a level of one unit. |
| 3 | The 9.3% carries over from a utility to us. | Same baseline, service and time bucket, and the restated refinery gives 9.2%. Only a replay on our own monthly history can confirm it. The extract has counts, not monthly quantities, so I could not run one. |
| 4 | The target is raised from 95% to about 96%. | Without this, the refinery and distributor studies both say line fill will end below 95.0%. |
| 5 | TSB starts with both smoothing constants at 0.10. | All four studies that tested TSB on stock at a fixed constant used 0.10 for the demand probability; three of the four (Pruett, Lindqvist, Morrow) used 0.10 for size too, and Harlow used 0.15. The replay should try both. |
| 6 | Our drawdown follows the pace in Rasmussen. | One company. There, 58% of in-scope parts began above their new level. If fewer of ours do, the saving is slower. |
| 7 | Rasmussen's timing (measured with SBA) holds for TSB. | Drawdown depends on usage, not on which of the two is chosen. They hold nearly the same stock. |
| 8 | Planners keep overrides modest. | Rasmussen's planners overrode 22% of reductions at first, 9% by the end. That drag is already in the timing. Existing overrides at our sites are not in the extract. |
| 9 | Nothing is scrapped or returned to reach the number. | MM-PR-214 section 6. EDC and dead stock are listed separately. |
| 10 | The low and high stack several changes together. | They are judgment cases, not a confidence interval. |
| 11 | Five studies in the review were not in the pack (Bergqvist, Achterberg, Ito, Ferreira, Dunmore). | I know them only through the review's table. None feeds the central number. |

**Sheet: Parts**

| Material | Description | Plant | Storeroom | Unit | Plan class | Crit | UoM | MAP USD | On hand | Value USD | Repl LT days | Issue months L12 | Issue months L36 | Issue months L60 | Avg qty per issue month L60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4100206 | GEARBOX,COOLING TWR,8.6:1 | 1100 | BR02 | BTR-PE1 | I | A | EA | 24178.6 | 1 | 24178.6 | 158 | 0 | 0 | 0 |   |
| 4100305 | POSITIONER,VALVE,DIGITAL,HART,DELTEC | 1400 | LC01 | LKC-CHL | D | B | EA | 2985.56 | 2 | 5971.12 | 86 | 0 | 0 | 0 |   |
| 4100388 | ELEMENT,FILTER,5MIC,SS | 1300 | GE01 | GEI-GLY | D | A | EA | 146.63 | 1 | 146.63 | 66 | 1 | 4 | 5 | 1.8 |
| 4100421 | VALVE,GATE,1-1/2IN,600#,CS,RF | 1300 | GE01 | GEI-GLY | D | B | EA | 1218.82 | 4 | 4875.28 | 119 | 1 | 3 | 3 | 2.33 |
| 4100617 | POSITIONER,VALVE,DIGITAL,HART,ORION | 1300 | GE01 | GEI-UTL | D | B | EA | 1634.74 | 2 | 3269.48 | 52 | 1 | 7 | 12 | 1.5 |
| 4100638 | GASKET,SPIRAL WND,3IN,600#,316SS/FG | 1400 | LC01 | LKC-UTL | D | C | EA | 44.87 | 6 | 269.22 | 96 | 2 | 4 | 14 | 1.93 |
| 4100694 | POSITIONER,VALVE,DIGITAL,HART,FLOWMARK | 1400 | LC01 | LKC-UTL | D | C | EA | 2751.62 | 3 | 8254.86 | 80 | 0 | 2 | 4 | 1.5 |
| 4100763 | ROTOR ASSY,COMPRESSOR,STG 3 | 1200 | PQ01 | PLQ-EDC | I | A | EA | 127721 | 1 | 127721 | 321 | 0 | 0 | 0 |   |
| 4100979 | RUPTURE DISC,12IN,400PSIG,316SS | 1400 | LC01 | LKC-UTL | D | A | EA | 1787.36 | 10 | 17873.6 | 89 | 6 | 15 | 23 | 1.83 |
| 4101008 | SLEEVE,SHAFT,PUMP,HAST C,FLOWMARK | 1300 | GE01 | GEI-AMN | D | C | EA | 2186.53 | 3 | 6559.59 | 85 | 3 | 6 | 11 | 1.82 |
| 4101020 | TRANSMITTER,PRESS,0-100PSI,HART | 1300 | GE01 | GEI-GLY | D | B | EA | 1256.34 | 3 | 3769.02 | 32 | 0 | 0 | 0 |   |
| 4101105 | SLEEVE,SHAFT,PUMP,316SS,ORION | 1200 | PQ01 | PLQ-EDC | D | A | EA | 1409.54 | 3 | 4228.62 | 50 | 0 | 3 | 5 | 1.8 |
| 4101111 | TRANSMITTER,PRESS,0-100PSI,HART | 1200 | PQ01 | PLQ-UTL | D | C | EA | 3051.01 | 2 | 6102.02 | 55 | 1 | 1 | 1 | 1 |
| 4101167 | POSITIONER,VALVE,DIGITAL,HART,DELTEC | 1100 | BR01 | BTR-PE1 | D | C | EA | 2337.12 | 2 | 4674.24 | 45 | 1 | 1 | 1 | 2 |
| 4102074 | VALVE,CONTROL,1-1/2IN,150#,W/ACTR | 1100 | BR02 | SHARED | I | A | EA | 7893.96 | 1 | 7893.96 | 116 | 0 | 0 | 0 |   |
| 4102309 | COUPLING,DISC PACK,SIZE 225 | 1200 | PQ01 | SHARED | D | C | EA | 853.29 | 3 | 2559.87 | 90 | 0 | 0 | 2 | 1 |
| 4102318 | ROTOR ASSY,COMPRESSOR,STG 1 | 1200 | PQ01 | PLQ-EDC | I | A | EA | 68222.7 | 1 | 68222.7 | 315 | 0 | 0 | 0 |   |
| 4102319 | CONTACTOR,SIZE 5,120V | 1300 | GE01 | GEI-UTL | D | C | EA | 417.23 | 10 | 4172.3 | 30 | 1 | 5 | 7 | 7.14 |
| 4102406 | CARD,DCS,CONTROLLER,RED,DELTEC | 1100 | BR01 | BTR-UTL | I | A | EA | 7315.21 | 1 | 7315.21 | 282 | 0 | 0 | 1 | 1 |
| 4102565 | VALVE,GATE,12IN,150#,CS,RF | 1400 | LC01 | LKC-CHL | D | C | EA | 1931.27 | 2 | 3862.54 | 138 | 1 | 3 | 3 | 1.67 |
| 4102752 | SLEEVE,SHAFT,PUMP,HAST C,ORION | 1300 | GE01 | GEI-GLY | D | C | EA | 1103.7 | 5 | 5518.5 | 49 | 0 | 1 | 2 | 1.5 |
| 4103024 | SLEEVE,SHAFT,PUMP,316SS,ORION | 1200 | PQ01 | SHARED | D | C | EA | 1053.45 | 2 | 2106.9 | 120 | 0 | 0 | 2 | 1 |
| 4103059 | O-RING KIT,EPDM,PUMP,PRECISE | 1400 | LC01 | SHARED | D | C | KT | 302.46 | 3 | 907.38 | 82 | 0 | 2 | 6 | 1.33 |
| 4103227 | TRANSMITTER,PRESS,0-3000PSI,HART | 1100 | BR01 | BTR-PE1 | D | B | EA | 1195.55 | 8 | 9564.4 | 95 | 1 | 2 | 7 | 1.71 |
| 4103262 | VALVE,BALL,4IN,600#,316SS,FP | 1300 | GE01 | GEI-GLY | D | C | EA | 410.34 | 2 | 820.68 | 53 | 0 | 0 | 0 |   |
| 4103276 | RUPTURE DISC,4IN,250PSIG,TANTALUM | 1300 | GE01 | GEI-AMN | D | C | EA | 1813.04 | 4 | 7252.16 | 42 | 1 | 2 | 4 | 2.75 |
| 4103442 | GASKET,SPIRAL WND,8IN,600#,316SS/FG | 1100 | BR02 | BTR-UTL | D | C | EA | 20.87 | 2 | 41.74 | 79 | 0 | 0 | 0 |   |
| 4103448 | O-RING KIT,EPDM,PUMP,DELTEC | 1100 | BR02 | SHARED | D | C | KT | 282.83 | 5 | 1414.15 | 102 | 0 | 2 | 2 | 3 |
| 4103556 | O-RING KIT,KALREZ,PUMP,HYDRAMAX | 1100 | BR02 | BTR-PE1 | D | B | KT | 148.9 | 3 | 446.7 | 130 | 0 | 0 | 0 |   |
| 4103581 | O-RING KIT,KALREZ,PUMP,VERSA | 1100 | BR01 | BTR-CRK | D | C | KT | 492.22 | 4 | 1968.88 | 124 | 1 | 1 | 1 | 1 |
| 4103648 | BEARING,ROLLER,NU320 | 1300 | GE01 | GEI-AMN | D | C | EA | 2321.61 | 3 | 6964.83 | 86 | 3 | 10 | 14 | 1.5 |
| 4103684 | VALVE,BALL,1IN,300#,316SS,FP | 1100 | BR02 | BTR-CRK | D | B | EA | 1780.45 | 2 | 3560.9 | 83 | 3 | 7 | 8 | 1.38 |
| 4103798 | CONTACTOR,SIZE 2,120V | 1100 | BR01 | BTR-PE1 | D | B | EA | 1807 | 3 | 5421 | 107 | 0 | 0 | 0 |   |
| 4103819 | ELEMENT,FILTER,25MIC,GF | 1100 | BR01 | BTR-CRK | D | C | EA | 34.36 | 2 | 68.72 | 95 | 0 | 0 | 0 |   |
| 4103861 | SHAFT,PUMP,17-4PH,ORION | 1100 | BR01 | BTR-UTL | I | A | EA | 3037.86 | 2 | 6075.72 | 45 | 0 | 0 | 1 | 1 |
| 4103884 | IMPELLER,PUMP,15.5IN,CD4MCU | 1100 | BR01 | BTR-CRK | I | A | EA | 7130.09 | 3 | 21390.3 | 155 | 0 | 0 | 1 | 1 |
| 4104066 | VALVE,GATE,1IN,600#,CS,RF | 1400 | LC01 | LKC-CHL | D | B | EA | 737.15 | 3 | 2211.45 | 106 | 1 | 4 | 4 | 1.5 |
| 4104306 | RUPTURE DISC,2IN,150PSIG,TANTALUM | 1400 | LC01 | LKC-SOL | D | C | EA | 1625.09 | 3 | 4875.27 | 82 | 7 | 18 | 26 | 2.12 |
| 4104340 | GASKET,SPIRAL WND,3IN,150#,316SS/FG | 1100 | BR01 | BTR-CRK | D | C | EA | 45.12 | 4 | 180.48 | 122 | 0 | 0 | 0 |   |
| 4104523 | O-RING KIT,VITON,PUMP,FLOWMARK | 1100 | BR01 | BTR-UTL | D | C | KT | 68.31 | 3 | 204.93 | 244 | 0 | 3 | 7 | 1.29 |
| 4104561 | CONTACTOR,SIZE 4,480V | 1100 | BR02 | BTR-PE1 | D | B | EA | 3751.02 | 5 | 18755.1 | 44 | 0 | 0 | 0 |   |
| 4104586 | GASKET,SPIRAL WND,1-1/2IN,300#,316SS/FG | 1200 | PQ01 | PLQ-EDC | D | C | EA | 32.7 | 3 | 98.1 | 77 | 1 | 7 | 9 | 1.33 |
| 4104678 | RUPTURE DISC,12IN,150PSIG,INCONEL | 1300 | GE01 | GEI-AMN | D | C | EA | 609.76 | 2 | 1219.52 | 83 | 2 | 2 | 5 | 2.4 |
| 4104790 | CARD,DCS,CONTROLLER,RED,FLOWMARK | 1400 | LC01 | LKC-UTL | I | A | EA | 2881.26 | 2 | 5762.52 | 251 | 0 | 0 | 1 | 1 |
| 4104801 | VALVE,BALL,12IN,300#,316SS,FP | 1100 | BR02 | BTR-CRK | D | B | EA | 1833.16 | 9 | 16498.4 | 79 | 1 | 2 | 4 | 2.75 |
| 4104847 | BEARING,BALL,7311-2RS | 1100 | BR02 | BTR-PE1 | D | B | EA | 194.35 | 5 | 971.75 | 41 | 0 | 0 | 1 | 2 |
| 4104899 | SLEEVE,SHAFT,PUMP,CD4MCU,HYDRAMAX | 1100 | BR01 | BTR-UTL | D | A | EA | 1320.91 | 5 | 6604.55 | 88 | 2 | 4 | 6 | 3.67 |
| 4105028 | RUPTURE DISC,1IN,75PSIG,316SS | 1100 | BR01 | BTR-UTL | D | C | EA | 631.65 | 1 | 631.65 | 140 | 0 | 0 | 0 |   |
| 4105152 | CONTACTOR,SIZE 2,120V | 1200 | PQ01 | PLQ-EDC | D | C | EA | 1025.31 | 3 | 3075.93 | 294 | 1 | 3 | 4 | 1.5 |
| 4105203 | BEARING,BALL,7311-BECBM | 1100 | BR01 | BTR-PE1 | D | B | EA | 134.48 | 4 | 537.92 | 133 | 0 | 1 | 1 | 1 |
| 4105266 | O-RING KIT,EPDM,PUMP,PRECISE | 1100 | BR01 | BTR-PE1 | D | C | KT | 477.04 | 3 | 1431.12 | 130 | 2 | 5 | 8 | 1.5 |
| 4105286 | COUPLING,DISC PACK,SIZE 225 | 1300 | GE01 | GEI-AMN | D | B | EA | 1114.45 | 5 | 5572.25 | 106 | 0 | 0 | 0 |   |
| 4105294 | ELEMENT,FILTER,10MIC,SS | 1400 | LC01 | LKC-CHL | D | B | EA | 319.27 | 2 | 638.54 | 88 | 2 | 8 | 12 | 1.83 |
| 4105352 | BEARING,BALL,6205-C3 | 1100 | BR01 | BTR-CRK | D | C | EA | 118.23 | 2 | 236.46 | 95 | 0 | 0 | 2 | 3 |
| 4105680 | COUPLING,DISC PACK,SIZE 225 | 1300 | GE01 | GEI-GLY | D | B | EA | 2132.17 | 1 | 2132.17 | 94 | 1 | 4 | 7 | 1.14 |
| 4105893 | COUPLING,DISC PACK,SIZE 225 | 1200 | PQ01 | PLQ-VCM | D | B | EA | 2157.95 | 3 | 6473.85 | 129 | 0 | 1 | 1 | 1 |
| 4105940 | SEAL,MECH,CARTRIDGE,2.125IN,HYDRAMAX | 1300 | GE01 | GEI-UTL | D | C | EA | 5974.46 | 2 | 11948.9 | 183 | 0 | 1 | 1 | 2 |
| 4106133 | TRANSMITTER,PRESS,0-3000PSI,HART | 1100 | BR01 | SHARED | D | B | EA | 1888.39 | 4 | 7553.56 | 127 | 0 | 0 | 1 | 2 |
| 4106134 | POSITIONER,VALVE,DIGITAL,HART,DELTEC | 1200 | PQ01 | PLQ-EDC | D | C | EA | 2619.29 | 3 | 7857.87 | 42 | 0 | 0 | 0 |   |

… (9,427 more rows and more columns in the original file)

## Slow\_mover\_research\_writeup.docx

[Open the file](output/Slow_mover_research_writeup.docx) · Word document, 103 KB

To: Debra Nichols, Randy Medina Copy: Kai Rice From: Decision Sciences Request: REQ-0048812 July 2026

**Plan on \$0.8 million off the slow-mover balance by December 31, 2027. That is 1.0% of the \$80.1 million, with a low of \$0.3 million and a high of \$1.3 million.** The research does support changing our settings, and the new ones come with the system upgrade at no extra cost. It does not support 28%, or anything near \$22 million.

| **Forecast method**                 | **TSB** (Teunter-Syntetos-Babai)                                                                                                 |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **Demand distribution**             | **Negative binomial**                                                                                                            |
| **One setting to change with them** | Raise the service target from 95% to **about 96%**. Left at 95%, line fill would likely slip below the 95.0% Omar needs.         |
| **Out by December 31, 2027**        | **\$0.8 million, 1.0%** of the total balance (low \$0.3 million, 0.4%; high \$1.3 million, 1.7%)                                 |
| **Later**                           | About \$0.5 million more during 2028. The full effect is about \$2.1 million (2.6%), but no study shows how long the rest takes. |
| **Cordant**                         | Don’t plan on the 28%, and don’t sign on the strength of it.                                                                     |
| **Before the August 14 freeze**     | Replay the new settings on our own usage history. Until that is done, call the \$0.8 million provisional.                        |

#### Why these settings

**The negative binomial is the easy half.** Slow movers are used in lumps: nothing for months, then two or three at once. The Normal curve we use now assumes smooth demand. The best study in the stack, at a power utility (Pruett, 2020), tried every pairing on our menu. The negative binomial needed the least stock with all four forecast methods.

**TSB or SBA is a closer call, and the EDC unit settles it.** Most of these papers recommend SBA. On steady parts the two are a tie: in Pruett, SBA needed 9.6% less stock than our current method and TSB 9.3% less, a gap within the margin of error. They part ways when a unit is closing. SBA changes its forecast only when someone draws a part, so once usage stops, it keeps the old forecast. TSB marks the forecast down every month.

A railroad study of a retired train fleet (Morrow, 2017) put numbers on that: TSB held 21% less stock on the retired fleet’s parts and 0.5% more on everything else. EDC closes in June 2027 and is about 8% of the stock these settings can move. TSB comes out ahead once that share passes about 2%. Since every class D part gets the same setting, TSB is the safer pick.

**The target has to move too.** The refinery and distributor studies both found that the new methods, set at 95%, delivered a bit less than 95% line fill. Both needed about 95.8% with TSB to hold 95.0%. Our target is a profile setting like the others, so it goes in at the same freeze.

#### How we get to \$0.8 million

(picture)

- **Insurance spares come out: \$34.6 million.** Reliability sets those by hand, and the planning run doesn’t touch them.

- **Rarely used parts come out: \$22.9 million.** These are class D parts used in fewer than 5 of the last 60 months; 1,972 of them had no use at all. Pruett left such parts out, and the refinery data shows little or no saving on them. New settings can’t use up a part nobody draws.

- **That leaves \$22.6 million, in 3,046 parts.** Pruett’s 9.3% applies here, for a full effect of \$2.1 million. The refinery study gives 9.2% once its line fill is held level.

- **About 38% of that arrives in the first year: \$0.8 million.** Nothing is scrapped. The system stops reordering, and stock falls only as people draw parts.

The 38% comes from the one study that followed real storerooms, at a chemicals producer (Rasmussen, 2022). Its headline is a 9.2% drop in twelve months. But two sister plants that changed nothing also fell 4.7%, while a company-wide cash program was running at all of them. Only the 4.5-point gap can fairly be credited to the method, against 11.8% promised by their simulation. Go-live is January 4, 2027, so Randy’s year-end count falls almost exactly twelve months in.

|                                    | **Low**                                                                  | **Planning number**      | **High**                                                          |
|------------------------------------|--------------------------------------------------------------------------|--------------------------|-------------------------------------------------------------------|
| **By December 31, 2027**           | \$0.3 million (0.4%)                                                     | **\$0.8 million (1.0%)** | \$1.3 million (1.7%)                                              |
| **By December 31, 2028, in total** | \$0.9 million (1.1%)                                                     | \$1.3 million (1.7%)     | \$2.3 million (2.9%)                                              |
| **What it assumes**                | EDC parts give nothing, the saving is 8.1%, and we run six months behind | As above                 | Parts used in 3 or 4 months also respond, and the saving is 11.8% |

The low and high are judgment cases, not statistical limits.

**For Randy: three things that will move your line but aren’t in this number.**

- **EDC clean-out.** EDC holds \$7.1 million: \$3.7 million in class D and \$3.4 million in insurance spares. Our procedure calls for a transfer or disposal list within 90 days of final shutdown, so by late September 2027. Some could leave the books before year-end, but scrapping it is a write-off charged to the unit, not a saving from these settings.

- **Dead stock.** The 1,972 class D parts with no use in five years carry \$7.8 million. That is a bigger pool than the settings will ever reach, but it needs a disposal review. About \$0.7 million of it is also in the EDC figure.

- **Profile refresh.** Parts move in and out of SM01 every January and July. Freeze the parts list at go-live, or the line will shift for reasons unrelated to the settings.

#### What to make of Cordant’s 28%

The 28% is Cordant’s own 2019 benchmark. It compares what was on a refiner’s shelves one day with what Cordant’s software said should be there. It doesn’t report any stock actually removed, or what line fill would have been. Four more problems:

- **It is applied to the wrong balance.** \$22 million is 28% of everything, including insurance spares nobody may touch. It equals 49% of class D, and nearly all of the \$22.6 million the evidence covers.

- **“First year” has no support.** The only real-world study in the stack got 38% of its promised saving in twelve months. Cordant’s one customer quote (19%) has no comparison behind it.

- **The sources aren’t independent.** Cordant’s benchmark, the Harlow refinery paper and the Oyelaran paper all describe 5,214 parts over 84 months. They are almost certainly one refiner. The 20% “review of eleven studies” counts that refiner three times, Cordant’s own report included.

- **The machine learning result fails Omar’s test.** Its 31% stock cut came with line fill falling from 94.7% to 85.2%. Cordant tunes its engine to the same error measure, one that rewards forecasting too low.

The subscription is \$640,000 a year. At Cordant’s own 20% carrying rate, it pays only if it removes \$3.2 million more than the methods we already get with the upgrade. Our full effect from those is \$2.1 million. If they want to keep talking, ask for a test on our history, class D only, with line fill held at 95.0%, against TSB with the negative binomial. The August 31 price deadline isn’t a reason to skip that.

#### Which papers I leaned on

| **Paper**                              | **Use**              | **Why**                                                                                                                                |
|----------------------------------------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **Pruett 2020, power utility**         | Leaned on            | Same starting method as ours, same 95.0% line fill, monthly data. Source of the 9.3%.                                                  |
| **Rasmussen 2022, chemicals**          | Leaned on            | The only real storerooms, and our industry. Source of the timing, after netting off the sister plants.                                 |
| **Morrow 2017, railroad**              | Leaned on            | The only test of a planned retirement. Decides TSB over SBA.                                                                           |
| **Harlow 2015, refinery**              | Leaned on, corrected | Its 17.4% (SBA) let line fill slip from 95.2% to 94.1%. Held at 95.0%, the saving is about 9% to 10%.                                  |
| **Lindqvist 2019, truck parts**        | Target only          | Its 24% is against limits typed in by hand. Against our kind of method it is 11% to 12%. Its “slow” parts sell about every two months. |
| **Oyelaran 2018, energy**              | Not counted          | Same refiner data as Harlow, so it isn’t a second confirmation.                                                                        |
| **Whitcombe 2022, review**             | Average set aside    | Mixes unlike comparisons and repeats one refiner. Its three like-for-like studies run from 8.1% to 11.3%.                              |
| **Castellanos 2024, machine learning** | Set aside            | Its 31% came with a 9.5-point drop in line fill. Not on our menu.                                                                      |
| **Cordant 2026, white paper**          | Set aside            | A sales claim, not a test of a method.                                                                                                 |

#### What the papers can’t tell us, and what to do before August 14

No paper has tested our parts. The June extract has usage counts but not month-by-month quantities, so I couldn’t run that test. It is the most important step left.

| **What we don’t know**                                    | **What to do**                                                                                                                                                                                                                                                                                                                      | **Who, by when**                  |
|-----------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| **Does the saving hold on our parts at 95.0% line fill?** | Replay five years of monthly usage: today’s settings against TSB and SBA, each with the negative binomial. Set the target so line fill stays at 95.0%, then check it by site and criticality. Each point of saving above or below 9.3% moves the \$0.8 million by about \$86,000. If there is no saving, don’t change the settings. | Kai, August 7                     |
| **How much stock starts above its new level?**            | Count it in the same replay. At the chemicals producer it was 58% of parts. If ours is much lower, the first year will be slower.                                                                                                                                                                                                   | Kai, August 7                     |
| **Will rarely used parts go up or down?**                 | List every level that changes on the \$22.9 million. Planners review the increases, and any critical part falling to zero or one.                                                                                                                                                                                                   | Kai and MRO Planning, August 12   |
| **Which parts really belong to EDC?**                     | Get the last-need date for each, including parts marked SHARED. Set final orders by hand; a planner with a date beats any formula. Ask whether EDC’s insurance spares are still needed after June 2027.                                                                                                                             | Deepa and MRO Planning, August 12 |

**For the 30th,** I’d ask the committee to approve TSB, the negative binomial and a target of about 96%, subject to the replay, and to carry \$0.8 million as the provisional number. The owner of MM-PR-214 will also need to revise section 4 to match.

Source-by-source notes, page references and the full working are in the workbook.
