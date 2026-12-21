# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SY2027\_Winter\_Acres\_Report.docx

[Open the file](output/SY2027_Winter_Acres_Report.docx) · Word document, 301 KB

**SY2027 winter acres: validation of WPM v2.3 and the recommended release**

To: Leticia Marquez \| From: Sean Wong \| Cc: Martha Friedman, Tyrone Martin \| 13 November 2026

**No. WPM v2.3 is not adequate to set the SY2027 acres.** Release **6,000 acres (75 pivots)** from the reformulated model, v3.0, in place of v2.3's 4,560. **Decline the 24 extra pivots.**

v2.3 treats what we shipped as what dealers wanted. In the last four sales years 62 of 122 hybrid-years sold out, so shipments show our supply and not the demand. v2.3 reads the shortfall as an optimistic forecast, cuts every forecast by 11%, and leaves 1,440 acres unplanted that are worth planting.

|                                    | **v2.3 plan** | **v3.0 plan** | **Difference** |
|------------------------------------|---------------|---------------|----------------|
| Acres                              | 4,560         | **6,000**     | +1,440         |
| Expected season contribution       | \$515.6M      | **\$517.3M**  | +\$1.7M        |
| One-in-ten bad season              | \$493.4M      | **\$492.4M**  | −\$1.1M        |
| Due to growers, good season or bad | \$21.4M       | **\$28.2M**   | +\$6.8M        |

The trade in signing: \$1.7M more on average, against \$1.1M less in a one-in-ten bad season. v3.0 comes out ahead in 70% of simulated seasons.

**Acres to release, in blocks of 80**

| **Hybrid** | **v2.3 acres** | **Pivots** | **Release acres** |     | **Hybrid**  | **v2.3 acres** | **Pivots** | **Release acres** |
|------------|----------------|------------|-------------------|-----|-------------|----------------|------------|-------------------|
| FC92-22    | 80             | 1          | **80**            |     | FC100-48    | 0              | 1          | **80**            |
| FC92-82    | 160            | 3          | **240**           |     | FC100-53 \* | 320            | 5          | **400**           |
| FC92-87 \* | 0              | 1          | **80**            |     | FC101-78    | 480            | 8          | **640**           |
| FC92-91    | 160            | 1          | **80**            |     | FC103-37    | 80             | 1          | **80**            |
| FC93-82 \* | 240            | 3          | **240**           |     | FC104-50    | 80             | 1          | **80**            |
| FC94-60    | 0              | 1          | **80**            |     | FC111-11    | 0              | 1          | **80**            |
| FC94-70 \* | 640            | 9          | **720**           |     | FC112-13    | 0              | 1          | **80**            |
| FC96-52    | 160            | 2          | **160**           |     | FC113-21    | 160            | 3          | **240**           |
| FC96-78    | 0              | 1          | **80**            |     | FC115-25    | 160            | 2          | **160**           |
| FC97-41    | 400            | 7          | **560**           |     | FC116-30 \* | 320            | 6          | **480**           |
| FC98-76 \* | 1,040          | 16         | **1,280**         |     | FC116-65    | 80             | 1          | **80**            |
|            |                |            |                   |     | **Total**   | **4,560**      | **75**     | **6,000**         |

\* Launch, first or second season: 3,200 acres in total (2,560 in v2.3). No winter acres in either plan: FC92-20, FC93-14, FC94-78, FC96-66, FC96-80, FC98-30, FC102-94, FC106-94, FC112-84, FC114-87.

The largest single bet is FC98-76: 1,280 acres. We have never contracted more than 800 acres of one hybrid. Sergio needs the assignments by Friday 20 November, when unassigned pivots go back to the growers.

**The 24 pivots.** They cost \$10.2M whether or not we plant them. Taking them lowers the expected season by \$0.3M and the one-in-ten bad season by \$3.5M. Sergio needs to tell Los Ceibos no by noon on Wednesday 18 November.

**What could overturn this.** We have no record of what dealers do when a hybrid runs out. If about 30% of unmet demand moves to another of our hybrids, v3.0's advantage is gone (section 6).

#### 1. Why v2.3 fails, and why the back-test did not show it

I reproduced the November 5 run exactly. The code does what the specification says; the fault is in the specification (A2, "net shipped units represent demand"). The data dictionary says closing stock under 1% is normal residue, so I count those hybrid-years as sold out: 112 of 318, and 44 of 59 in the last two seasons.

**Exhibit 1. As supply fell below forecast, shipments fell with it**

(picture)

Adam's test passes because it predicts shipments from the supply we really had. Supply sets much of the answer: "we ship everything we have" scores 0.947 on his R² measure, against 0.955 for v2.3. v3.0 passes all three tests as well, while asking for 1,440 more acres. A test that passes both plans cannot choose between them.

This one can: how many hybrid-years should have sold out, given the supply in each? v2.3 expects 51, v3.0 expects 105, and 112 did. v2.3's 80% interval also hides a split. It holds 89% of established hybrids and 56% of launches.

**Exhibit 2. What is wrong, and what each fault is worth in this decision**

| **Fault in v2.3**                          | **What our data show**                                                                                  | **Pivots moved** | **Cost if left in v3.0**                                     |
|--------------------------------------------|---------------------------------------------------------------------------------------------------------|------------------|--------------------------------------------------------------|
| Sold-out seasons read as demand            | Demand averages 1.01 of forecast for established hybrids and 0.99 for launches, not 0.89                | 15               | \$1.22M                                                      |
| One spread for every hybrid                | Launch spread is 0.42, the rest 0.14; v2.3 uses 0.16                                                    | 6                | \$0.30M                                                      |
| Same percentage cut when ground runs short | Blocks are worth very different amounts. No effect on the November 5 run, which did not reach the limit | 5                | \$0.18M                                                      |
| Final-season seed carried over at 88%      | Five hybrids leave the catalogue. Their leftovers cost \$9 a unit to destroy                            | 2                | \$0.11M                                                      |
| Yield per harvested acre                   | We pay for contracted acres. 35 of 561 blocks were lost. Yield is 41.8 units, not 45.9                  | 1                | \$2k, but it would turn the 24-pivot answer to yes (+\$0.3M) |
| Hybrids and fields treated as independent  | Good and bad years hit all hybrids together, and good and bad winters all fields                        | none to 1        | \$2k, but it overstates Martha's bad season by \$7.3M        |

The faults partly cancel. The first makes v2.3 plant too little; the spread, yield and final-season faults make it plant too much. Repairing any one of those three alone makes v2.3's plan worse, by \$0.5M to \$1.0M. They have to be repaired together.

**Imperfect, no difference to the acres, left alone.** The Normal curve: the lognormal fits better and v3.0 uses it, but the change moves 1 pivot and \$2k. One yield for all hybrids: I find no effect of hybrid, trait, grower, town or planting date. Winter seed in time for the season: in 89 sold-out hybrid-years with winter seed, over 99% of supply shipped.

#### 2. v3.0, and the evidence that it is better

v3.0 reads a sold-out year as "demand was at least this". It gives launches their own spread, uses yield per contracted acre from whole past winters, and charges disposal on final-season seed. It then places blocks one at a time where each earns most, up to the limit. Forecast, North American count and rate card are unchanged.

**Prediction.** I refitted both models before each of the last six seasons, on earlier seasons only, then compared them with what happened.

**Exhibit 3. Rolling test: each season predicted from the seasons before it**

| **Season** | **Hybrids** | **Sold out, actual** | **Expected, v2.3** | **Expected, v3.0** | **v3.0 fit better by \*** |
|------------|-------------|----------------------|--------------------|--------------------|---------------------------|
| SY2021     | 35          | 13                   | 6.2                | 8.3                | 9.0                       |
| SY2022     | 35          | 13                   | 4.3                | 7.0                | 10.0                      |
| SY2023     | 36          | 7                    | 8.8                | 11.1               | 2.7                       |
| SY2024     | 27          | 11                   | 7.4                | 8.5                | 5.7                       |
| SY2025     | 28          | 23                   | 17.0               | 17.4               | 4.2                       |
| SY2026     | 31          | 21                   | 17.5               | 20.4               | 8.2                       |
| **Total**  | **192**     | **88**               | **61.2**           | **72.8**           | **39.8**                  |

\* Log-likelihood of the outcome; above zero favours v3.0. It wins in 6 seasons of 6. On sell-outs v3.0 is closer in 5 of 6; both models expected too few in total.

**Dollars in past seasons.** The two plans differ in 35 hybrid-years where the result is known without any assumption about unfilled orders. There v3.0 earns \$1.6M more, ahead in 5 seasons of 6. In 20 more the hybrid sold out, so the result depends on demand nobody recorded. With those included, the total runs from −\$3.2M, if each unrecorded demand was the one least kind to v3.0, to +\$5.9M with demand as fitted. Past dollars alone do not prove the case; the prediction test does most of that work.

**Dollars in this decision.** v3.0 is worth \$1.67M more than v2.3 for SY2027. Across 500 refits that allow for estimation error the gain runs from \$0.7M to \$2.6M and is positive in 99%. If v2.3 were right after all, planting v3.0 would cost \$0.8M.

#### 3. For Martha: the season on one basis

**Exhibit 4. Season contribution, all plans under v3.0 demand, yield and leftover values**

|                                | **No winter acres** | **v2.3 plan** | **v3.0 plan** | **v3.0 plus 24 pivots** |
|--------------------------------|---------------------|---------------|---------------|-------------------------|
| Expected season                | \$503.2M            | \$515.6M      | **\$517.3M**  | \$517.0M                |
| One-in-ten bad season          | \$489.1M            | \$493.4M      | **\$492.4M**  | \$488.8M                |
| Due to growers                 | \$0.0M              | \$21.4M       | **\$28.2M**   | \$38.4M                 |
| Variable winter cost, expected | \$0.0M              | \$7.9M        | **\$10.3M**   | \$13.6M                 |

The November 5 run gave you \$499.2M and \$483.5M for the v2.3 plan. Please replace both. The average rises because the 11% forecast cut is gone. The gap between average and bad season widens from \$15.7M to \$22.2M, because good and bad years move the whole line-up together. Against v2.3, the v3.0 plan commits \$6.8M more to growers, and falls at least \$1.8M behind in one season in ten.

#### 4. The 24 extra pivots: no

The farm costs \$10.2M whether or not we plant it. Its best use earns \$0.89M over the standard grower rate, against a standby fee of \$1.15M. Taking it changes the expected season by **−\$0.26M** and the one-in-ten bad season by **−\$3.5M**. Only the first few pivots beyond 75 cover their fee.

**Exhibit 5. What each further pivot earns, before the standby fee**

(picture)

On average this is close to break-even, and the sign is not certain: the offer loses money in 61% of the refits, and demand 5% above our fit would make it worth +\$1.1M. With nothing gained on average, the worse bad season settles it. The offer breaks even at a standby fee near \$463 an acre. If Los Ceibos come back well under that, ask again; the workbook lists the 24 pivots by hybrid. I found no sign that Sergio's comparison fields yield differently from the rest.

#### 5. Joan's two points

**Point 1, keep the haircut at 0.89 and use 0.77 for launches: no.** Both averages are right as arithmetic; I get 0.89 and 0.77. But they average shipments, and 62 of those 122 hybrid-years sold out, with 11 of the 18 launches among them. Read sold-out years as "at least", and demand in the same four seasons averages 1.00 of forecast: 1.01 for established hybrids and 0.98 for launches. The forecast needs no haircut. Applying 0.77 and 0.89 in v3.0 would cut the release to 2,800 acres and cost \$4.9M.

**Point 2, base launch risk on the panel seasons: no, not yet.** The 0.26 and 0.16 are also right. What changed is supply. Launches had 119% of forecast to sell before the panel and 87% in the panel seasons, and a launch cannot ship more than it has. The good half of the outcomes was cut off, which narrows the spread however good the forecast is.

**Exhibit 6. Launches: what we shipped against what we had**

(picture)

To test it, I sold the old-process demand (SY2017-24) through the 18 supplies of the panel seasons. With no improvement in forecasting at all, that gives an average of 0.76 and a spread of 0.15 (90% range 0.10 to 0.19). Joan's 0.77 and 0.16 are what a short supply produces. With sell-outs read correctly, the panel-season spread is 1.08 times the old one, 95% range 0.63 to 1.86. An improvement of a third would fit the data, and so would none; two short seasons cannot tell us.

It does not hold up this release. The panel spread on its own moves 2 pivots and \$3k. Both of Joan's settings together would cut the release to 2,240 acres and cost \$6.2M. If we record unfilled order lines from now on, the panel can be judged fairly next year.

#### 6. What v3.0 cannot be trusted to do

- **Know where a dealer goes when a hybrid is short.** We have no data, and this is the assumption that could undo the answer. If 20% of unmet demand moves to another of our hybrids, 6,000 acres is still right. At 30% the right release is 4,880 and the gain over v2.3 is gone; at 50% v2.3's plan is better by \$1.0M. My test for switching found no sign of it, but it is a weak test.

- **Say how far a launch can run above forecast.** The best launch on record shipped 1.29 times forecast and sold out there. FC98-76 and FC94-70 are new to most dealers, and together they take 33% of the plan.

- **Price a winter outside the ten we have seen.** Two of the ten, SY2021 and SY2025, were poor. The bad-season figures rest on ten years of data.

- **Rank the last blocks.** The last block in, FC92-82, is worth \$64.0k and the first one out, FC97-41, \$63.2k. If isolation needs it, Sergio can swap them.

- **Value seed beyond one year.** It takes Finance's 88% as given. At 60% the release is still 6,000 acres, but the gain over v2.3 falls to \$0.7M.

- **Vouch for itself.** I ran v2.3 this year and I built v3.0. You asked for validation by someone who did not build the model, and v3.0 deserves the same. I suggest Adam reruns the script before Wednesday.

**Before next November:** record order lines we cannot fill, and which hybrid the dealer took instead. Replace the acceptance tests with the sell-out count and the rolling test.

## SY2027\_Winter\_Acres\_Workbook.xlsx

[Open the file](output/SY2027_Winter_Acres_Workbook.xlsx) · Excel workbook, 80 KB

**Sheet: Summary**

| SY2027 winter acres: summary |   |   |   |   |
|---|---|---|---|---|
| All figures link to the sheets behind them. USD unless stated. Built from wpm\_v3\_0.py --tests. |   |   |   |   |
| Is v2.3 adequate to set the SY2027 acres? | NO |   |   |   |
| Take the 24 extra pivots? | NO |   |   |   |
|   | v2.3 plan | v3.0 plan | Difference | Where |
| Acres | 4560 | 6000 | 1440 | Plan by hybrid |
| Pivots | 57 | 75 | 18 | Plan by hybrid |
| Launch acres | 2560 | 3200 | 640 | Plan by hybrid |
| Expected season contribution | 515,609,222.12 | 517,281,144.03 | 1,671,921.91 | Finance |
| One-in-ten bad season | 493,431,066.08 | 492,374,146.63 | -1,056,919.45 | Finance |
| Due to growers | 21432000 | 28200000 | 6768000 | Finance |
| v3.0 plan less v2.3 plan: range over 500 refits, low |   | 704762 |   | Robustness |
| v3.0 plan less v2.3 plan: range over 500 refits, high |   | 2,613,919.12 |   | Robustness |
| Offer: change in expected contribution |   | -263352 |   | Offer |
| Offer: change in one-in-ten bad season |   | -3,544,733.28 |   | Offer |
| Sell-outs in 318 hybrid-years: actual |   | 112 |   | Back-test repeated |
| expected by v2.3 |   | 50.8301 |   | Back-test repeated |
| expected by v3.0 |   | 105.388 |   | Back-test repeated |
| Sheets |   |   |   |   |
| Plan by hybrid |   |   |   | v2.3 next to v3.0, with checks |
| Release for Sergio |   |   |   | Blocks to assign |
| Finance |   |   |   | Mean, one-in-ten season, commitments |
| Offer |   |   |   | 24 pivots: arithmetic and which hybrids |
| Faults sized |   |   |   | Each fault on its own, dollars and acres |
| Demand model; Sell-outs by season; Winter yield |   |   |   | Fits and tests on our data |
| Rolling test; Rolling detail; Back-test repeated |   |   |   | Evidence that v3.0 is better |
| Joan's two points |   |   |   | Both claims reproduced and tested |
| Robustness; Left alone; Inputs |   |   |   | What could change the answer, what does not, sources |
| Report tie-out |   |   |   | Every figure in the report against its cell |

**Sheet: Plan by hybrid**

| Plan by hybrid: v2.3 (run of 5 Nov 2026) next to v3.0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One block = one pivot = 80 acres. Acres and totals are formulas; model outputs are values. Winter value = expected contribution added by the winter blocks, after the grower rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hybrid | Season of life | Trait | Final season | Nov forecast, units | NA supply, units | Expected demand, units | Demand, low (1 in 10) | Demand, high (1 in 10) | v2.3 blocks | v3.0 blocks | v2.3 acres | v3.0 acres | Change, acres | v3.0 winter units, expected | Chance of selling out, no winter |
| FC92-20 | 1 | TX5 |   | 17800 | 18960 | 17670.3 | 9478.51 | 27663.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0.3529 |
| FC92-22 | 5 | DG2 | Y | 13550 | 10660 | 13663.1 | 11254.2 | 16250.3 | 1 | 1 | 80 | 80 | 0 | 3358.47 | 0.9515 |
| FC92-82 | 7 | DG2 |   | 45400 | 37730 | 45778.8 | 37707.7 | 54447.4 | 2 | 3 | 160 | 240 | 80 | 10080.2 | 0.8993 |
| FC92-87 | 1 | TX5 |   | 73750 | 74120 | 73212.8 | 39271.9 | 114618 | 0 | 1 | 0 | 80 | 80 | 3358.47 | 0.4058 |
| FC92-91 | 6 | DG2 | Y | 44950 | 37560 | 45325.1 | 37333.9 | 53907.8 | 2 | 1 | 160 | 80 | -80 | 3358.47 | 0.8924 |
| FC93-14 | 6 | CNV |   | 26550 | 26170 | 26771.5 | 22051.5 | 31841 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5346 |
| FC93-82 | 1 | TX5 |   | 32400 | 22950 | 32164 | 17253 | 50354 | 3 | 3 | 240 | 240 | 0 | 10080.2 | 0.7253 |
| FC94-60 | 3 | DG2 |   | 207750 | 206480 | 209483 | 172550 | 249151 | 0 | 1 | 0 | 80 | 80 | 3358.47 | 0.5116 |
| FC94-70 | 1 | TX5 |   | 80450 | 52130 | 79864 | 42839.7 | 125030 | 8 | 9 | 640 | 720 | 80 | 30250.2 | 0.7916 |
| FC94-78 | 4 | DG2 |   | 30300 | 31140 | 30552.8 | 25166.1 | 36338.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0.419 |
| FC96-52 | 5 | DG2 |   | 71650 | 64260 | 72247.8 | 59510 | 85928.6 | 2 | 2 | 160 | 160 | 0 | 6721.58 | 0.7721 |
| FC96-66 | 2 | TX5 |   | 35950 | 43210 | 35688.1 | 19143.4 | 55871.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2525 |
| FC96-78 | 3 | DG2 |   | 93850 | 91930 | 94633.1 | 77948.5 | 112553 | 0 | 1 | 0 | 80 | 80 | 3358.47 | 0.5519 |
| FC96-80 | 2 | TX5 |   | 12050 | 11420 | 11962.2 | 6416.63 | 18727.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0.461 |
| FC97-41 | 4 | TX5 |   | 212450 | 196210 | 214223 | 176454 | 254788 | 5 | 7 | 400 | 560 | 160 | 23517.6 | 0.7058 |
| FC98-30 | 6 | CNV |   | 71150 | 70880 | 71743.7 | 59094.7 | 85329 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5051 |
| FC98-76 | 2 | TX5 |   | 138600 | 92480 | 137590 | 73804.6 | 215403 | 13 | 16 | 1040 | 1280 | 240 | 53755.6 | 0.7709 |
| FC100-48 | 4 | DG2 |   | 58900 | 57350 | 59391.5 | 48920.3 | 70637.8 | 0 | 1 | 0 | 80 | 80 | 3358.47 | 0.5684 |
| FC100-53 | 2 | TX5 |   | 41200 | 27840 | 40899.9 | 21939 | 64030.4 | 4 | 5 | 320 | 400 | 80 | 16802.6 | 0.7616 |
| FC101-78 | 7 | DG2 |   | 123650 | 97310 | 124682 | 102699 | 148291 | 6 | 8 | 480 | 640 | 160 | 26887.8 | 0.9513 |
| FC102-94 | 3 | DG2 |   | 24800 | 24410 | 25006.9 | 20598 | 29742.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5386 |
| FC103-37 | 5 | DG2 | Y | 26400 | 21980 | 26620.3 | 21926.9 | 31661.1 | 1 | 1 | 80 | 80 | 0 | 3358.47 | 0.897 |
| FC104-50 | 8 | CNV | Y | 38800 | 30870 | 39123.7 | 32225.9 | 46532.2 | 1 | 1 | 80 | 80 | 0 | 3358.47 | 0.9431 |
| FC106-94 | 8 | DG2 |   | 39150 | 39020 | 39476.7 | 32516.6 | 46951.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5038 |
| FC111-11 | 3 | TX5 |   | 66400 | 65280 | 66954 | 55149.5 | 79632.4 | 0 | 1 | 0 | 80 | 80 | 3358.47 | 0.5418 |
| FC112-13 | 6 | CNV |   | 83800 | 76450 | 84499.2 | 69601.3 | 100500 | 0 | 1 | 0 | 80 | 80 | 3358.47 | 0.7346 |
| FC112-84 | 4 | CNV |   | 88500 | 87930 | 89238.4 | 73505 | 106137 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5125 |
| FC113-21 | 5 | DG2 |   | 122350 | 113740 | 123371 | 101620 | 146732 | 2 | 3 | 160 | 240 | 80 | 10080.2 | 0.6898 |
| FC114-87 | 5 | CNV |   | 46850 | 46210 | 47240.9 | 38912 | 56186.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5328 |
| FC115-25 | 8 | CNV | Y | 30100 | 20900 | 30351.2 | 25000 | 36098.4 | 2 | 2 | 160 | 160 | 0 | 6721.58 | 0.9943 |
| FC116-30 | 1 | TX5 |   | 70350 | 55180 | 69837.6 | 37461.4 | 109333 | 4 | 6 | 320 | 480 | 160 | 20155.1 | 0.6386 |
| FC116-65 | 3 | DG2 |   | 21900 | 18480 | 22082.7 | 18189.4 | 26264.3 | 1 | 1 | 80 | 80 | 0 | 3358.47 | 0.8792 |
| Total |   |   |   | 2091750 | 1871240 | 2,101,349.73 |   |   | 57 | 75 | 4560 | 6000 | 1440 | 251996 |   |
| Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Within the 6,000-acre limit |   |   |   |   |   |   |   |   | OK |   |   |   |   |   |   |
| No hybrid above 25 blocks (parent seed) |   |   |   |   |   |   |   |   | OK |   |   |   |   |   |   |
| v2.3 blocks reproduced by our code equal the run of 5 November, all 32 hybrids |   |   |   |   |   |   |   |   | OK |   |   |   |   |   |   |
| Launch acres (season 1 or 2), v3.0 |   |   |   |   |   |   |   |   | 3200 |   |   |   |   |   |   |
| Launch acres (season 1 or 2), v2.3 |   |   |   |   |   |   |   |   | 2560 |   |   |   |   |   |   |
| Hybrids with winter acres, v3.0 |   |   |   |   |   |   |   |   | 22 |   |   |   |   |   |   |
| Most acres ever contracted for one hybrid in one season, SY2017-26 |   |   |   |   |   |   |   |   | 800 |   |   |   |   |   |   |
| Share of v3.0 acres in FC98-76 and FC94-70 |   |   |   |   |   |   |   |   | 0.3333 |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Release for Sergio**

| Release: blocks to assign by Friday 20 November 2026 |   |   |   |   |
|---|---|---|---|---|
| One hybrid per block. Planting complete by 5 December. Linked to the plan sheet. |   |   |   |   |
| Hybrid | Blocks of 80 acres | Acres | Parent seed limit, blocks | Grower cost at USD 4,700 per acre |
| FC92-22 | 1 | 80 | 25 | 376000 |
| FC92-82 | 3 | 240 | 25 | 1128000 |
| FC92-87 | 1 | 80 | 25 | 376000 |
| FC92-91 | 1 | 80 | 25 | 376000 |
| FC93-82 | 3 | 240 | 25 | 1128000 |
| FC94-60 | 1 | 80 | 25 | 376000 |
| FC94-70 | 9 | 720 | 25 | 3384000 |
| FC96-52 | 2 | 160 | 25 | 752000 |
| FC96-78 | 1 | 80 | 25 | 376000 |
| FC97-41 | 7 | 560 | 25 | 2632000 |
| FC98-76 | 16 | 1280 | 25 | 6016000 |
| FC100-48 | 1 | 80 | 25 | 376000 |
| FC100-53 | 5 | 400 | 25 | 1880000 |
| FC101-78 | 8 | 640 | 25 | 3008000 |
| FC103-37 | 1 | 80 | 25 | 376000 |
| FC104-50 | 1 | 80 | 25 | 376000 |
| FC111-11 | 1 | 80 | 25 | 376000 |
| FC112-13 | 1 | 80 | 25 | 376000 |
| FC113-21 | 3 | 240 | 25 | 1128000 |
| FC115-25 | 2 | 160 | 25 | 752000 |
| FC116-30 | 6 | 480 | 25 | 2256000 |
| FC116-65 | 1 | 80 | 25 | 376000 |
| Total | 75 | 6000 |   | 28200000 |
| No winter acres: FC92-20, FC93-14, FC94-78, FC96-66, FC96-80, FC98-30, FC102-94, FC106-94, FC112-84, FC114-87 |   |   |   |   |
| If isolation forces a change: the last block in (FC92-82) and the first left out (FC97-41) differ in value by under USD 1,000. One block can move between them. |   |   |   |   |

**Sheet: Finance**

| Season contribution for Finance, all plans on the same basis |   |   |   |   |   |
|---|---|---|---|---|---|
| v3.0 demand and yield. Contribution before sunk North American cost, as in spec eq. (6), with final-season leftovers destroyed at USD 9. Means are exact expectations; the one-in-ten figures come from 200,000 simulated seasons (sampling error about USD 0.1 million). |   |   |   |   |   |
|   | No winter acres | v2.3 plan | v3.0 plan | v3.0 plus 24 pivots | v3.0 less v2.3 |
| Expected season contribution | 503,247,881.25 | 515,609,222.12 | 517,281,144.03 | 517,017,792.04 | 1,671,921.91 |
| One-in-ten bad season (P10) | 489,078,451.19 | 493,431,066.08 | 492,374,146.63 | 488,829,413.34 | -1,056,919.45 |
| Gap between the two | 14,169,430.06 | 22,178,156.05 | 24,906,997.40 | 28,188,378.70 | 2,728,841.36 |
| Due to growers, USD | 0 | 21432000 | 28200000 | 38376000 | 6768000 |
| Winter units received, expected | 0 | 191529 | 251996 | 332677 | 60467 |
| Variable winter cost at USD 41 per unit, expected | 0 | 7,852,684.67 | 10,331,831.14 | 13,639,770.42 | 2,479,146.47 |
| v3.0 against v2.3, season by season |   |   |   |   |   |
| Share of seasons in which v3.0 does better | 0.7049 |   |   |   |   |
| v3.0 less v2.3, one season in ten it is this or worse | -1,780,743.82 |   |   |   |   |
| v3.0 less v2.3, middle season | 1,455,422.66 |   |   |   |   |
| v3.0 less v2.3, one season in ten it is this or better | 5,405,535.65 |   |   |   |   |
| What v2.3 reported, and the same plans on v2.3's own assumptions |   |   |   |   |   |
| v2.3 run of 5 Nov: mean | 499182566 |   |   |   |   |
| v2.3 run of 5 Nov: P10 | 483451528 |   |   |   |   |
| v2.3 run of 5 Nov: gap | 15731038 |   |   |   |   |
| v2.3 plan on v2.3's assumptions, exact mean | 499,155,745.69 |   |   |   |   |
| v3.0 plan on v2.3's assumptions, exact mean | 498,324,212.12 |   |   |   |   |
| Cost of the v3.0 plan if v2.3 were right after all | 831534 |   |   |   |   |
| Where the bad season comes from (simulated) |   |   |   |   |   |
| Assumption | v2.3 plan, P10 | v3.0 plan, P10 |   |   |   |
| As in v3.0: hybrids share good and bad years, fields share good and bad winters | 493,431,066.08 | 492,374,146.63 |   |   |   |
| Hybrids independent (spec assumption A6) | 500,762,648.59 | 500,550,291.15 |   |   |   |
| Hybrids and fields independent (A4 and A6) | 502,002,061.72 | 502,217,884.83 |   |   |   |
| Overstated by treating hybrids as independent | 7,331,582.51 |   |   |   |   |

**Sheet: Offer**

| Los Ceibos: 24 more pivots, all or nothing |   |   |
|---|---|---|
| Grower rate and standby fee are due on all 1,920 acres whether or not they are planted. |   |   |
| Pivots |   | 24 |
| Acres |   | 1920 |
| Cost per acre: grower rate plus standby fee |   | 5300 |
| Fixed cost of the offer |   | 10176000 |
| Best 24 further pivots: gain after the grower rate (sum of pivots 76 to 99 below) |   | 888648 |
| Standby fee on 1,920 acres |   | 1152000 |
| Change in expected contribution |   | -263352 |
| Change in the one-in-ten bad season |   | -3,544,733.28 |
| Standby fee per acre at which the offer breaks even |   | 462.837 |
| Share of simulated seasons in which taking the offer does better |   | 0.4352 |
| Share of 500 refits in which the offer loses money |   | 0.614 |
| Refits: low end (5%) |   | -1,134,441.87 |
| Refits: high end (95%) |   | 994820 |
| Answer |   | NO |
| If the answer were yes, the 24 further pivots by hybrid |   |   |
| FC92-87 2, FC92-91 1, FC93-82 1, FC94-60 2, FC94-70 3, FC96-52 1, FC96-78 1, FC96-80 1, FC97-41 2, FC98-76 3, FC100-53 1, FC101-78 1, FC111-11 1, FC112-13 1, FC113-21 1, FC116-30 2 |   |   |
| Every pivot worth planting, in order of value (gain after USD 4,700 per contracted acre) |   |   |
| Pivots 75 to 101. Pivot 75 is the last inside the limit. |   |   |
| Hybrid | Pivot no. | Gain, USD |
| FC92-82 | 75 | 63967.2 |
| FC97-41 | 76 | 63200.6 |
| FC96-52 | 77 | 62261 |
| FC94-70 | 78 | 62006.4 |
| FC98-76 | 79 | 51599.3 |
| FC116-30 | 80 | 49932.7 |
| FC94-60 | 81 | 47641.9 |
| FC93-82 | 82 | 44524.7 |
| FC92-87 | 83 | 42496.8 |
| FC113-21 | 84 | 41674.8 |
| FC101-78 | 85 | 40570.1 |
| FC96-80 | 86 | 38559.2 |
| FC98-76 | 87 | 37180 |
| FC111-11 | 88 | 37038.9 |
| FC94-70 | 89 | 36496.8 |
| FC92-91 | 90 | 35524.8 |
| FC112-13 | 91 | 33329.3 |
| FC97-41 | 92 | 32775.6 |
| FC116-30 | 93 | 23822.8 |
| FC98-76 | 94 | 23067.5 |
| FC96-78 | 95 | 20534.6 |
| FC94-60 | 96 | 19335.3 |
| FC92-87 | 97 | 15788.8 |
| FC100-53 | 98 | 14793.8 |
| FC94-70 | 99 | 14492.3 |
| FC98-76 | 100 | 10563.6 |
| FC97-41 | 101 | 4893.14 |

**Sheet: Faults sized**

| Faults in v2.3, each tested on the SY2027 decision |   |   |   |   |   |
|---|---|---|---|---|---|
| Value is judged with the v3.0 demand and yield. Pivots moved = pivots that leave a hybrid or the plan. |   |   |   |   |   |
| A. Each repair made to v2.3 on its own |   |   |   |   |   |
| Repair | Acres required before rounding | Pivots | Acres planned | Change in acres | Change in expected contribution, USD |
| 1 Sold-out seasons treated as censored | 9591.18 | 75 | 6000 | 1440 | 840146 |
| 2 Launches given their own spread | 4418.81 | 54 | 4320 | -240 | -954364 |
| 3 Yield per contracted acre, lost fields in | 4133.84 | 53 | 4240 | -320 | -486144 |
| 4 Final-season leftovers destroyed at USD 9 | 4084.77 | 51 | 4080 | -480 | -699935 |
| 5 Limit shared by value, not by equal cut | 4380.3 | 57 | 4560 | 0 | 0 |
| 6 Common good and bad winters in the yield |   | 55 | 4400 | -240 | -414830 |
| Faults 2 to 4 and 6 make v2.3 plant too much; fault 1 makes it plant too little. Repairing 2, 3, 4 or 6 alone makes the v2.3 plan worse. They have to be repaired together. Row 6 is measured against v2.3 planned one block at a time. |   |   |   |   |   |
| B. Each repair taken out of v3.0 on its own |   |   |   |   |   |
| Repair removed | Pivots worth planting without a limit | Pivots planned | Pivots moved | Loss in expected contribution, USD | Value the 24-pivot offer would seem to have |
| 1 Sold-out seasons treated as censored | 60 | 60 | 15 | 1,219,788.72 | -1152000 |
| 2 Launches given their own spread | 118 | 75 | 6 | 304258 | -44413.6 |
| 3 Yield per contracted acre, lost fields in | 114 | 75 | 1 | 1706.21 | 299283 |
| 4 Final-season leftovers destroyed at USD 9 | 104 | 75 | 2 | 106929 | -160396 |
| 5 Limit shared by value, not by equal cut | 101 | 75 | 5 | 178526 |   |
| 6 Common good and bad winters in the yield | 109 | 75 | 1 | 2432.94 | -155313 |
| 7 Lognormal in place of Normal demand | 97 | 75 | 1 | 1749.3 | -377782 |
| Equal cut as coded in v2.3 rounds to 73 pivots; it was topped up to 75 here so that only the sharing rule differs. |   |   |   |   |   |

**Sheet: Demand model**

| Demand model: fitted values and tests of what belongs in it |   |   |   |   |   |
|---|---|---|---|---|---|
| ln(demand / forecast) = mean of group + year effect + hybrid effect. Maximum likelihood on 318 hybrid-years; a sold-out year counts as "demand at least this". |   |   |   |   |   |
|   | Established | Launch (season 1 or 2) | v2.3, all hybrids | Note |   |
| Demand / forecast, mean | 1.0083 | 0.9927 | 0.8901 |   |   |
| Demand / forecast, median | 0.998 | 0.9097 |   |   |   |
| Spread, total (sd of ln; v2.3: sd of the ratio) | 0.1433 | 0.4179 | 0.1635 | About the same meaning for small spreads |   |
| Spread between hybrids within a year | 0.1241 | 0.4117 |   |   |   |
| Spread between years, shared | 0.0717 | 0.0717 |   | Ten years only |   |
| Cut v2.3 applies to every forecast |   |   | 0.1099 |   |   |
| Fitted parameters (mean est., mean launch, ln sd est., ln sd ratio, ln year sd) and standard errors |   |   |   |   |   |
| Estimate | -0.002 | -0.0946 | -2.0868 | 1.1993 | -2.6346 |
| Standard error | 0.0248 | 0.0529 | 0.0619 | 0.117 | 0.2633 |
| Question | Gain in log-likelihood | Extra parameters | p-value | What was done |   |
| Launches have a different spread from the rest | 61.0267 | 1 | 0 | IN v3.0 |   |
| Launches have a different mean from the rest | 1.6008 | 1 | 0.0736 | Not proven; kept, moves the mean by under 2% |   |
| Good and bad years move all hybrids together | 21.1295 | 1 | 0 | IN v3.0 |   |
| Dealer panel changed launch mean or spread (SY2025-26) | 0.056 | 2 | 0.9455 | No evidence; left out |   |
| Dealer panel changed launch spread only | 0.0405 | 1 | 0.7759 | No evidence; left out |   |
| Forecast bias differs in the last four seasons | 0 | 1 | 0.9931 | No evidence; left out |   |
| Forecast bias drifts year by year | 0.0589 | 1 | 0.7314 | No evidence; left out |   |
| Final-season hybrids sell differently from forecast | 0.0772 | 1 | 0.6944 | No evidence; left out |   |
| Trait platform matters | 1.6123 | 2 | 0.1994 | No evidence; left out |   |
| Size of forecast matters (mean and spread) | 0.4214 | 2 | 0.6561 | No evidence; left out |   |
| A separate mean and spread for each season of life | 4.3099 | 10 | 0.5685 | No evidence beyond launch/rest; left out |   |
| Last year's shipped/forecast of the same hybrid matters | 0.719 | 2 | 0.4873 | No evidence; left out |   |
| Sell-outs of neighbours (within 2 days maturity) lift demand | 0.2212 | 1 | 0.5059 | No sign of it, but a weak test |   |
| Log-likelihood: lognormal (used) | 11.0116 |   |   |   |   |
| Log-likelihood: Normal | 3.7918 |   |   |   |   |
| Launch spread, panel seasons over earlier seasons: best estimate and 95% range | 1.0805 | 0.6281 | 1.8589 |   |   |

**Sheet: Sell-outs by season**

| Supply, shipments and sell-outs by sales year |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sold out = closing stock under 1% of available, the normal residue in the data dictionary. Averages are simple averages over hybrids. |   |   |   |   |   |   |   |
| Sales year | Hybrids | Supply / forecast | Shipped / forecast | Sold out | of which launches | Share sold out | v2.3 adjustment used for this year |
| 2017 | 29 | 1.1679 | 1.047 | 13 | 4 | 0.4483 |   |
| 2018 | 32 | 1.1179 | 0.8839 | 3 | 1 | 0.0938 |   |
| 2019 | 32 | 1.1449 | 0.8329 | 1 | 1 | 0.0312 |   |
| 2020 | 33 | 1.159 | 0.9686 | 7 | 2 | 0.2121 |   |
| 2021 | 35 | 1.1071 | 1.0083 | 13 | 3 | 0.3714 |   |
| 2022 | 35 | 1.1407 | 1.0075 | 13 | 5 | 0.3714 |   |
| 2023 | 36 | 1.0831 | 0.9086 | 7 | 3 | 0.1944 | 0.9568 |
| 2024 | 27 | 1.0814 | 0.9161 | 11 | 2 | 0.4074 | 0.9729 |
| 2025 | 28 | 0.9149 | 0.8858 | 23 | 6 | 0.8214 | 0.9624 |
| 2026 | 31 | 0.9029 | 0.8499 | 21 | 5 | 0.6774 | 0.9326 |
| Total | 318 |   |   | 112 |   |   |   |
| SY2023-26 | 122 |   |   | 62 |   |   |   |
| SY2025-26 | 59 |   |   | 44 |   |   |   |
| v2.3's adjustment for SY2028 if its SY2027 plan is planted and demand is as fitted (average = the forecast) |   |   |   |   |   |   | 0.8886 |
| Highest shipped / forecast of any launch (it sold out) |   |   |   |   |   |   | 1.2932 |

**Sheet: Rolling test**

| Rolling test: each season predicted only from the seasons before it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v2.3 was refitted each year by its own rules. Score = log-likelihood of what happened; higher is better. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Season | Hybrids | Sold out, actual | Sold out, v2.3 expected | Sold out, v3.0 expected | Score v2.3 | Score v3.0 | v3.0 better by | v3.0 mean, established | v3.0 mean, launch | v3.0 spread, established | v3.0 spread, launch | v2.3 adjustment | Pivots v2.3 | Pivots v3.0 | Units per contracted acre, actual |
| 2021 | 35 | 13 | 6.2202 | 8.3265 | -13.7695 | -4.7918 | 8.9777 | 0.988 | 0.9202 | 0.1473 | 0.4097 | 0.9307 | 22 | 20 | 28.7779 |
| 2022 | 35 | 13 | 4.2912 | 7.0388 | -15.3656 | -5.3942 | 9.9714 | 0.9999 | 0.9498 | 0.1408 | 0.4099 | 0.9257 | 24 | 36 | 48.5665 |
| 2023 | 36 | 7 | 8.8123 | 11.1207 | 4.1016 | 6.8356 | 2.734 | 1.0073 | 1.0009 | 0.1434 | 0.4222 | 0.9568 | 37 | 38 | 47.1364 |
| 2024 | 27 | 11 | 7.4105 | 8.4869 | -12.7195 | -7.0404 | 5.6791 | 0.9973 | 0.9989 | 0.1428 | 0.4164 | 0.9729 | 38 | 39 | 40.1533 |
| 2025 | 28 | 23 | 16.9999 | 17.386 | -13.7704 | -9.5638 | 4.2066 | 0.9999 | 0.9822 | 0.1449 | 0.4135 | 0.9624 | 73 | 75 | 31.602 |
| 2026 | 31 | 21 | 17.4908 | 20.4025 | -14.2166 | -5.999 | 8.2176 | 1.009 | 0.997 | 0.1453 | 0.4149 | 0.9326 | 75 | 75 | 39.7525 |
| Total | 192 | 88 | 61.2247 | 72.7615 | -65.74 | -25.9537 | 39.7863 |   |   |   |   |   |   |   |   |
| Seasons in which v3.0 scored higher |   |   |   |   |   |   | 6 |   |   |   |   |   |   |   |   |
| Seasons with a v3.0 gain where the result is known |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seasons in which v3.0 was closer on the number sold out |   |   |   | 5 |   |   |   |   |   |   |   |   |   |   |   |
| How the dollars were measured. Both models plan every season with a 75-pivot limit, that season's prices and standard costs, SY2027 winter rates scaled by standard cost, and the yield that season really gave. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result is known when the hybrid did not sell out, or when both plans would have held no more than the supply we actually had: sales are then min(shipped, supply) with no assumption. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Elsewhere the hybrid sold out and extra demand was never recorded. Worst case: demand takes the value least kind to v3.0. Demand as fitted: uses the v3.0 demand curve, so it is not independent evidence. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hybrids that did not sell out are ones where demand was low, so the known part leans against whichever plan planted more. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Rolling detail**

| Rolling test, hybrid by hybrid |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Season | Hybrid | Launch = 1 | Sold out | Pivots v2.3 | Pivots v3.0 | Result known | Chance of selling out, v2.3 | Chance, v3.0 | v3.0 gain, worst case, USD | v3.0 gain, demand as fitted, USD |
| 2021 | FC100-42 | 0 | FALSE | 0 | 0 | TRUE | 0.1791 | 0.2157 | 0 | 0 |
| 2021 | FC101-15 | 0 | TRUE | 0 | 0 | TRUE | 0.1375 | 0.164 | 0 | 0 |
| 2021 | FC101-78 | 1 | FALSE | 3 | 3 | TRUE | 0.1532 | 0.2494 | 0 | 0 |
| 2021 | FC102-16 | 0 | FALSE | 1 | 1 | TRUE | 0.1328 | 0.1582 | 0 | 0 |
| 2021 | FC102-17 | 0 | TRUE | 0 | 0 | TRUE | 0.1618 | 0.1941 | 0 | 0 |
| 2021 | FC103-17 | 1 | FALSE | 0 | 1 | TRUE | 0.051 | 0.182 | -209419 | -209419 |
| 2021 | FC104-50 | 1 | TRUE | 0 | 0 | TRUE | 0.0702 | 0.1979 | 0 | 0 |
| 2021 | FC104-71 | 1 | TRUE | 0 | 0 | TRUE | 0.1353 | 0.2397 | 0 | 0 |
| 2021 | FC106-43 | 0 | FALSE | 0 | 0 | TRUE | 0.2013 | 0.2438 | 0 | 0 |
| 2021 | FC106-51 | 0 | FALSE | 0 | 0 | TRUE | 0.1994 | 0.2413 | 0 | 0 |
| 2021 | FC106-94 | 1 | FALSE | 0 | 0 | TRUE | 0.0645 | 0.1934 | 0 | 0 |
| 2021 | FC107-28 | 0 | FALSE | 0 | 0 | TRUE | 0.2118 | 0.2572 | 0 | 0 |
| 2021 | FC108-82 | 0 | FALSE | 3 | 1 | TRUE | 0.2213 | 0.2693 | -17691.6 | -17691.6 |
| 2021 | FC110-20 | 0 | FALSE | 3 | 2 | TRUE | 0.3577 | 0.4467 | -62222.1 | -62222.1 |
| 2021 | FC111-44 | 0 | FALSE | 1 | 1 | TRUE | 0.2244 | 0.2733 | 0 | 0 |
| 2021 | FC112-47 | 0 | FALSE | 0 | 0 | TRUE | 0.1925 | 0.2327 | 0 | 0 |
| 2021 | FC112-91 | 0 | TRUE | 1 | 1 | TRUE | 0.1685 | 0.2025 | 0 | 0 |
| 2021 | FC113-52 | 0 | TRUE | 3 | 3 | TRUE | 0.2645 | 0.3249 | 0 | 0 |
| 2021 | FC113-80 | 0 | FALSE | 0 | 0 | TRUE | 0.173 | 0.2081 | 0 | 0 |
| 2021 | FC115-25 | 1 | FALSE | 0 | 0 | TRUE | 0.0308 | 0.1609 | 0 | 0 |
| 2021 | FC92-82 | 1 | TRUE | 0 | 0 | TRUE | 0.1186 | 0.23 | 0 | 0 |
| 2021 | FC93-66 | 1 | FALSE | 1 | 1 | TRUE | 0.2391 | 0.2916 | 0 | 0 |
| 2021 | FC93-72 | 0 | FALSE | 0 | 0 | TRUE | 0.1298 | 0.1546 | 0 | 0 |
| 2021 | FC93-89 | 0 | TRUE | 1 | 1 | TRUE | 0.3085 | 0.3823 | 0 | 0 |
| 2021 | FC94-39 | 0 | FALSE | 0 | 0 | TRUE | 0.1367 | 0.163 | 0 | 0 |
| 2021 | FC94-98 | 1 | FALSE | 1 | 1 | TRUE | 0.15 | 0.2477 | 0 | 0 |
| 2021 | FC95-47 | 0 | TRUE | 0 | 0 | TRUE | 0.1611 | 0.1932 | 0 | 0 |
| 2021 | FC96-13 | 0 | FALSE | 0 | 0 | TRUE | 0.1094 | 0.1299 | 0 | 0 |
| 2021 | FC96-22 | 0 | TRUE | 0 | 0 | TRUE | 0.2052 | 0.2487 | 0 | 0 |
| 2021 | FC96-25 | 0 | FALSE | 0 | 0 | TRUE | 0.1179 | 0.1401 | 0 | 0 |
| 2021 | FC97-31 | 0 | TRUE | 0 | 0 | TRUE | 0.1329 | 0.1583 | 0 | 0 |
| 2021 | FC97-63 | 0 | FALSE | 2 | 2 | TRUE | 0.2087 | 0.2532 | 0 | 0 |
| 2021 | FC98-66 | 0 | TRUE | 1 | 1 | TRUE | 0.2621 | 0.3218 | 0 | 0 |
| 2021 | FC98-74 | 0 | TRUE | 0 | 1 | FALSE | 0.4222 | 0.5308 | -257698 | 38188.8 |
| 2021 | FC99-27 | 0 | FALSE | 1 | 0 | TRUE | 0.1872 | 0.226 | 328866 | 328866 |
| 2022 | FC100-42 | 0 | FALSE | 4 | 5 | TRUE | 0.0812 | 0.1134 | 503699 | 503699 |
| 2022 | FC101-15 | 0 | FALSE | 2 | 3 | TRUE | 0.1132 | 0.1576 | -171160 | -171160 |
| 2022 | FC101-78 | 1 | TRUE | 0 | 0 | TRUE | 0.0513 | 0.21 | 0 | 0 |
| 2022 | FC102-16 | 0 | TRUE | 2 | 2 | TRUE | 0.1863 | 0.26 | 0 | 0 |
| 2022 | FC102-17 | 0 | FALSE | 0 | 0 | TRUE | 0.0352 | 0.0507 | 0 | 0 |
| 2022 | FC103-17 | 1 | FALSE | 0 | 1 | TRUE | 0.0468 | 0.2055 | -134336 | -134336 |
| 2022 | FC104-50 | 0 | FALSE | 0 | 0 | TRUE | 0.136 | 0.1894 | 0 | 0 |
| 2022 | FC104-71 | 0 | TRUE | 3 | 4 | TRUE | 0.1132 | 0.1577 | 472267 | 472267 |
| 2022 | FC106-43 | 0 | FALSE | 0 | 0 | TRUE | 0.1766 | 0.2463 | 0 | 0 |
| 2022 | FC106-51 | 0 | FALSE | 0 | 0 | TRUE | 0.1606 | 0.2238 | 0 | 0 |
| 2022 | FC106-94 | 0 | TRUE | 0 | 0 | TRUE | 0.1111 | 0.1547 | 0 | 0 |
| 2022 | FC107-28 | 0 | FALSE | 1 | 0 | TRUE | 0.1164 | 0.1621 | 287282 | 287282 |
| 2022 | FC111-44 | 0 | FALSE | 0 | 0 | TRUE | 0.151 | 0.2104 | 0 | 0 |
| 2022 | FC112-13 | 1 | FALSE | 0 | 0 | TRUE | 0.0867 | 0.2395 | 0 | 0 |
| 2022 | FC112-47 | 0 | FALSE | 0 | 1 | TRUE | 0.1354 | 0.1886 | 214940 | 214940 |
| 2022 | FC112-91 | 0 | FALSE | 2 | 2 | TRUE | 0.1381 | 0.1924 | 0 | 0 |
| 2022 | FC113-52 | 0 | TRUE | 0 | 0 | TRUE | 0.0999 | 0.1392 | 0 | 0 |
| 2022 | FC113-80 | 0 | FALSE | 0 | 0 | TRUE | 0.161 | 0.2243 | 0 | 0 |
| 2022 | FC115-25 | 0 | FALSE | 1 | 2 | TRUE | 0.1859 | 0.2594 | -215676 | -215676 |
| 2022 | FC92-82 | 1 | TRUE | 3 | 3 | TRUE | 0.0591 | 0.2173 | 0 | 0 |
| 2022 | FC92-91 | 1 | TRUE | 0 | 0 | TRUE | 0.1024 | 0.2504 | 0 | 0 |
| 2022 | FC93-14 | 1 | TRUE | 0 | 0 | TRUE | 0.2255 | 0.3186 | 0 | 0 |
| 2022 | FC93-66 | 1 | FALSE | 0 | 0 | TRUE | 0.018 | 0.1669 | 0 | 0 |

… (134 more rows in the original file)

**Sheet: Back-test repeated**

| Adam's acceptance tests, repeated for other models |   |   |   |   |
|---|---|---|---|---|
| Parameters fitted on all seasons and scored on the same seasons, as in SA-BT-2026-02. |   |   |   |   |
| Model | R² as Adam computed it (squared correlation) | R² about the 1:1 line | Total shipments, SY2023-26 | Inside 80% interval |
| v2.3 (Adam's figures) | 0.9553 | 0.9301 | -0.0434 | 0.7956 |
| v3.0 | 0.9581 | 0.9574 | 0.015 | 0.7804 |
| Supply alone: ship everything we have | 0.9468 | 0.9026 | 0.1064 |   |
| Forecast cut to supply: smaller of forecast and supply | 0.9568 | 0.9539 | 0.0667 |   |
| Share inside the 80% interval by group |   |   |   |   |
| v2.3 as tested: established | 0.8904 |   |   |   |
| v2.3 as tested: launches | 0.5556 |   |   |   |
| v3.0, sold-out years counted by probability: established | 0.7888 |   |   |   |
| v3.0, same: launches | 0.7591 |   |   |   |
| v2.3, same method: established | 0.7695 |   |   |   |
| v2.3, same method: launches | 0.4937 |   |   |   |
| Sell-outs in 318 hybrid-years: actual | 112 |   |   |   |
| Sell-outs expected by v2.3 given actual supply | 50.8301 |   |   |   |
| Sell-outs expected by v3.0 given actual supply | 105.388 |   |   |   |

**Sheet: Joan's two points**

| Joan's two points, tested |   |   |   |   |
|---|---|---|---|---|
| Launch = first or second season. |   |   |   |   |
| Point 1: shipped / forecast, all hybrids, SY2023-26 | 0.8901 |   |   |   |
| of which sold out, hybrid-years | 62 |   |   |   |
| hybrid-years | 122 |   |   |   |
| Demand / forecast with sold-out years read as "at least", same four seasons, all | 1.0033 |   |   |   |
| established | 1.0148 |   |   |   |
| launches | 0.9759 |   |   |   |
| Launches SY2025-26: shipped / forecast, mean | 0.7696 |   |   |   |
| hybrid-years | 18 |   |   |   |
| sold out | 11 |   |   |   |
| supply / forecast, mean | 0.8674 |   |   |   |
| Point 2: sd of shipped / forecast, launches SY2017-24 | 0.2576 |   |   |   |
| hybrid-years | 72 |   |   |   |
| supply / forecast, mean | 1.1865 |   |   |   |
| sd of shipped / forecast, launches SY2025-26 | 0.1607 |   |   |   |
| Replay: SY2017-24 launch demand sold through the SY2025-26 supplies. Mean shipped / forecast | 0.7622 |   |   |   |
| 90% range, low | 0.6967 |   |   |   |
| 90% range, high | 0.8195 |   |   |   |
| Replay: sd of shipped / forecast | 0.1459 |   |   |   |
| 90% range, low | 0.0973 |   |   |   |
| 90% range, high | 0.192 |   |   |   |
| v3.0 run with Joan's settings | Pivots | Acres | Loss in expected contribution, USD | Pivots moved |
| Both of Joan's settings: 0.77 and 0.89, launch spread 0.16 | 28 | 2240 | 6,223,720.08 | 47 |
| Joan's haircut only: our spreads | 35 | 2800 | 4,862,692.89 | 40 |
| Joan's panel spread only: our means | 75 | 6000 | 3242.68 | 2 |

… (5 more sheets in the original file: Winter yield, Robustness, Left alone, Inputs, Report tie-out)

## wpm\_v3\_0.py

[Open the file](output/wpm_v3_0.py) · Python code, 46 KB

```
#!/usr/bin/env python3
"""
WPM - Winter Production Model, v3.0 (proposed replacement for v2.3)
Fall Creek AgriSciences, Supply Analytics

Sets contracted winter acres by hybrid, in whole 80-acre blocks, so that the expected
season contribution is as large as possible within the contracted limit.

USAGE (run it in the folder that holds the input files, or point to that folder)
    python wpm_v3_0.py                       plan, offer and Finance figures; under a minute
    python wpm_v3_0.py --tests               the same, plus every validation test; some minutes
    python wpm_v3_0.py --dir PATH --out DIR  other input and output folders
Writes wpm_v3_0_run.xlsx and wpm_v3_0_results.json. The seed is fixed: same files, same answer.

INPUTS (unchanged from v2.3)
    wpm_config_SY2027.json, sales_history_SY2017-SY2026.csv,
    winter_field_records_SY2017-SY2026.csv, SY2027_hybrid_inputs.xlsx

WHAT CHANGED FROM v2.3
    1 Demand     A hybrid-year that sold out (under 1% left) tells us demand was AT LEAST what
                 was shipped. It is fitted as a censored observation, not as demand.
    2 Launches   First- and second-season hybrids have their own mean and spread.
    3 Yield      Units per CONTRACTED acre, lost fields included, because growers are paid on
                 contracted acres. Good and bad winters hit all fields together.
    4 Last year  Unsold seed of a final-season hybrid is destroyed at a cost, not carried over.
    5 Limit      When the limit binds, each block goes to the hybrid where it earns most.
                 v2.3 cut every hybrid by the same percentage.

MODEL
    ln(D/F) = mu[g] + season + e,   season ~ N(0, tau^2) shared by all hybrids in a year,
    e ~ N(0, sd[g]^2),  g = established or launch.  Fitted by maximum likelihood.
    Yield: draw one of the ten past winters, then draw each block from that winter's fields.
    Value of b blocks of hybrid i:
      G_i(b) = E[ p min(D,S) + k max(0,S-D) - v Y ] - rate*80*b,   S = NA supply + Y(b)
    G_i is concave in b, so adding blocks one at a time, best first, gives the optimum.
"""
import argparse
import json
import os
import warnings

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import minimize
from scipy.stats import norm

warnings.filterwarnings("ignore", category=RuntimeWarning)

SOLD_OUT = 0.01             # closing stock below this share of available = sold out (data dictionary)
LAUNCH_MAX_SEASON = 2       # first and second commercial season
PARENT_SEED_BLOCKS = 25     # S. Payne, 6 Nov 2026: parent seed for up to 25 pivots per hybrid
OFFER_BLOCKS = 24           # S. Payne, 6 Nov 2026: all or nothing, due whether or not planted
OFFER_STANDBY = 600.0       # USD per contracted acre, on top of the grower rate
N_YIELD = 20000             # yield draws for expected values (equal number per past winter)
N_SEASONS = 200000          # simulated seasons for the one-in-ten figure
GH_X, GH_W = np.polynomial.hermite_e.hermegauss(40)
GH_W = GH_W / GH_W.sum()


# ------------------------------------------------------------------ data
def load(folder):
    path = lambda n: os.path.join(folder, n)
    with open(path("wpm_config_SY2027.json")) as fh:
        cfg = json.load(fh)
    sales = add_flags(pd.read_csv(path(cfg["files"]["sales_history"])))
    fields = pd.read_csv(path(cfg["files"]["field_records"]))
    fields["y_contracted"] = fields["units_received"] / fields["contracted_acres"]
    book = path(cfg["files"]["hybrid_inputs"])
    hyb = pd.read_excel(book, sheet_name="Hybrids", header=3)
    hyb = hyb.dropna(subset=["nov_forecast_units"]).reset_index(drop=True)
    hyb["launch"] = (hyb["sales_year_no"] <= LAUNCH_MAX_SEASON).astype(int)
    hyb["final"] = hyb["final_sales_year"] == "Y"
    card = pd.read_excel(book, sheet_name="Cost rates", header=2).set_index("Item")["Rate"]
    disposal = float(card["Disposal of treated seed"])
    e = cfg["economics"]
    econ = dict(rate=e["grower_rate_per_contracted_acre"], var=e["variable_cost_per_unit"],
                carry=e["carryover_fraction"], disposal=disposal)
    assert econ["var"] == float(card["Variable winter cost, total"]), "config and rate card differ"
    assert econ["rate"] == float(card["Grower rate, Argentina"]), "config and rate card differ"
    return cfg, sales, fields, hyb, econ


def add_flags(s, threshold=SOLD_OUT):
    s = s.copy()
    s["ratio"] = s["net_shipped_units"] / s["nov_forecast_units"]
    s["cover"] = s["available_units"] / s["nov_forecast_units"]
    s["sold_out"] = 1 - s["net_shipped_units"] / s["available_units"] < threshold
    s["launch"] = (s["sales_year_no"] <= LAUNCH_MAX_SEASON).astype(int)
    s["final"] = s["final_sales_year"] == "Y"
    return s


# ------------------------------------------------------------------ demand
class Demand:
    """Demand over forecast. mu, sd by group (0 established, 1 launch); tau = season effect."""

    def __init__(self, mu, sd, tau, dist="ln", ll=None, x=None, cov=None):
        self.mu, self.sd, self.tau = np.asarray(mu, float), np.asarray(sd, float), float(tau)
        self.dist, self.ll, self.x, self.cov = dist, ll, x, cov
        self.tot = np.sqrt(self.sd ** 2 + self.tau ** 2)

    def mean(self):
        return np.exp(self.mu + self.tot ** 2 / 2) if self.dist == "ln" else self.mu

    def quantile(self, q):
        v = self.mu + norm.ppf(q) * self.tot
        return np.exp(v) if self.dist == "ln" else v

    def exp_sold(self, q, g):
        """E[min(D/F, q)]"""
        m, v = self.mu[g], self.tot[g]
        if self.dist == "ln":
            z = (np.log(q) - m) / v
            return np.exp(m + v * v / 2) * norm.cdf(z - v) + q * norm.sf(z)
        z = (q - m) / v
        return m * norm.cdf(z) - v * norm.pdf(z) + q * norm.sf(z)

    def sf(self, q, g):
        y = np.log(q) if self.dist == "ln" else q
        return norm.sf((y - self.mu[g]) / self.tot[g])

    def draw(self, g, eta, eps):
        v = self.mu[g] + self.tau * eta + self.sd[g] * eps
        return np.exp(v) if self.dist == "ln" else np.maximum(0, v)


def fit_general(d, X, Z, dist="ln", season=True, censor=True):
    """Max likelihood; X = design of the mean, Z = design of ln(sd). Returns x, ll, cov."""
    r = d["ratio"].to_numpy()
    c = d["sold_out"].to_numpy() & censor
    yr = d["sales_year"].to_numpy()
    years = np.unique(yr)
    idx = np.searchsorted(years, yr)
    y = np.log(r) if dist == "ln" else r
    jac = -np.log(r)[~c].sum() if dist == "ln" else 0.0
    kx, kz = X.shape[1], Z.shape[1]

    def nll(p):
        m, ls = X @ p[:kx], Z @ p[kx:kx + kz]
        t = np.exp(p[-1]) if season else 0.0
        nodes, w = (GH_X, GH_W) if season else (np.zeros(1), np.ones(1))
        z = (y[:, None] - m[:, None] - t * nodes[None]) / np.exp(ls)[:, None]
        l = np.where(c[:, None], norm.logsf(z), norm.logpdf(z) - ls[:, None])
        S = np.zeros((len(years), len(nodes)))
        np.add.at(S, idx, l)
        top = S.max(1)
        return -(np.log(np.exp(S - top[:, None]) @ w) + top).sum() - jac

    p0 = np.r_[np.linalg.lstsq(X, y, rcond=None)[0], [-2.0], np.zeros(kz - 1),
               [-2.7] if season else []]
    best = minimize(nll, p0, method="BFGS")
    best = minimize(nll, best.x, method="Nelder-Mead",
                    options=dict(maxiter=4000, xatol=1e-6, fatol=1e-8))
    k = len(best.x)
    h = 1e-3
    H = np.zeros((k, k))
    I = np.eye(k) * h
    for i in range(k):
        for j in range(i, k):
            H[i, j] = H[j, i] = (nll(best.x + I[i] + I[j]) - nll(best.x + I[i] - I[j])
                                 - nll(best.x - I[i] + I[j]) + nll(best.x - I[i] - I[j])) / (4 * h * h)
    return best.x, -best.fun, np.linalg.pinv(H)


def fit_demand(d, dist="ln", censor=True, season=True, pooled=False):
    L = d["launch"].to_numpy(float)
    one = np.ones(len(d))
    if pooled:
        X, Z = one[:, None], one[:, None]
    else:
        X, Z = np.c_[1 - L, L], np.c_[one, L]
    x, ll, cov = fit_general(d, X, Z, dist, season, censor)
    dem = unpack(x, dist, season, pooled)
    dem.ll, dem.x, dem.cov = ll, x, cov
    return dem


def unpack(x, dist="ln", season=True, pooled=False):
    tau = np.exp(x[-1]) if season else 0.0
    if pooled:
        return Demand([x[0]] * 2, [np.exp(x[1])] * 2, tau, dist)
    return Demand(x[:2], [np.exp(x[2]), np.exp(x[2] + x[3])], tau, dist)


# ------------------------------------------------------------------ winter yield
def yield_pools(fields):
    """Units per contracted acre, field by field, one pool per winter. Lost fields are zeros."""
    return [g["y_contracted"].to_numpy() for _, g in fields.groupby("sales_year")]


def yield_table(pools, seed, blocks, n=N_YIELD, block_acres=80, fixed=None):
    """Units from 0..blocks blocks (columns) in n draws (rows)."""
    if fixed is not None:
        return np.arange(blocks + 1)[None] * block_acres * fixed
    rng = np.random.default_rng(seed)
    per = n // len(pools)
    y = np.vstack([rng.choice(p, size=(per, blocks)) for p in pools])
    return np.c_[np.zeros(len(y)), np.cumsum(y, 1)] * block_acres


# ------------------------------------------------------------------ value and plan
def leftover_value(hyb, econ, final_aware=True):
    k = econ["carry"] * hyb["std_cost_usd"].to_numpy(float)
    return np.where(hyb["final"], -econ["disposal"], k) if final_aware else k


def value_curves(hyb, dem, Y, econ, final_aware=True, switch=0.0):
    """G[i, b]: expected contribution of hybrid i with b blocks, before the grower rate.
    switch = share of unmet demand met from the leftover stock of another hybrid (tests only)."""
    k = leftover_value(hyb, econ, final_aware)
    G = np.zeros((len(hyb), Y.shape[1]))
    for i in range(len(hyb)):
        F, N = float(hyb["nov_forecast_units"][i]), float(hyb["na_units"][i])
        S = N + Y
        sold = F * dem.exp_sold(S / F, hyb["launch"][i])
        G[i] = (hyb["net_price_usd"][i] * sold + k[i] * (S - sold) - econ["var"] * Y).mean(0)
        if switch:
            margin = hyb["net_price_usd"][i] - econ["carry"] * hyb["std_cost_usd"][i]
            G[i] += switch * margin * (F * dem.mean()[hyb["launch"][i]] - sold).mean(0)
    return G


def allocate(G, limit, block_cost, free=0):
    """Add blocks best first. The first `free` blocks carry no further cost (fee already due)."""
    b = np.zeros(len(G), int)
    M = np.diff(G, axis=1)
    order = []
    for j in range(limit):
        g = np.array([M[i, b[i]] if b[i] < M.shape[1] else -np.inf for i in range(len(G))])
        i = int(g.argmax())
        cost = 0.0 if j < free else block_cost
        if g[i] <= cost:
            break
        b[i] += 1
        order.append((i, g[i] - cost))
    return b, order


def total(G, b, block_cost):
    return G[np.arange(len(b)), b].sum() - block_cost * b.sum()


def offer_value(G, limit, block_cost, offer_cost):
    """Best plan with the offer taken, and what it adds to the best plan without it."""
    base, _ = allocate(G, limit, block_cost)
    b, order = allocate(G, limit + OFFER_BLOCKS, block_cost, free=OFFER_BLOCKS)
    paid = max(0, b.sum() - OFFER_BLOCKS)
    v = G[np.arange(len(b)), b].sum() - block_cost * paid - offer_cost
    return b, v - total(G, base, block_cost)


def simulate(hyb, plans, dem, pools, econ, seed, n=N_SEASONS, block_acres=80, fees=None):
    """Season contribution for several plans on the same simulated seasons."""
    rng = np.random.default_rng(seed + 1)
    half = n // 2
    eta = rng.standard_normal(half)
    eta = np.r_[eta, -eta]
    winter = rng.permutation(np.arange(n) % len(pools))
    k = leftover_value(hyb, econ)
    out = {name: np.zeros(n) for name in plans}
    top = max(int(max(b)) for b in plans.values())
    sizes = np.array([len(p) for p in pools])
    grid = np.full((len(pools), sizes.max()), np.nan)
    for j, p in enumerate(pools):
        grid[j, :len(p)] = p
    for i in range(len(hyb)):
        eps = rng.standard_normal(half)
        eps = np.r_[eps, -eps]
        D = float(hyb["nov_forecast_units"][i]) * dem.draw(hyb["launch"][i], eta, eps)
        m = max(int(b[i]) for b in plans.values())
        Y = np.zeros((n, m + 1))
        if m:
            pick = (rng.random((n, m)) * sizes[winter][:, None]).astype(int)
            Y[:, 1:] = np.cumsum(grid[winter[:, None], pick], 1) * block_acres
        for name, b in plans.items():
            y = Y[:, int(b[i])]
            S = float(hyb["na_units"][i]) + y
            sold = np.minimum(D, S)
            out[name] += (hyb["net_price_usd"][i] * sold + k[i] * (S - sold) - econ["var"] * y
                          - econ["rate"] * block_acres * b[i])
    for name, f in (fees or {}).items():
        out[name] -= f
    return out


# ------------------------------------------------------------------ v2.3, kept for comparison
def v23_parameters(sales, fields, sales_year, window=4):
    r = sales["ratio"]
    adj = r[sales["sales_year"] > sales_year - 1 - window].mean()
    ok = fields[fields["harvested_acres"] > 0]
    y = (ok["units_received"] / ok["harvested_acres"]).mean()
    return adj, r.std(ddof=1), y


def v23_plan(hyb, m, c, y, econ, limit, block_acres=80, k=None, dist="n"):
    """v2.3 rule. m and c may be one number or one per hybrid; k is the leftover value."""
    cost = econ["rate"] / y + econ["var"]
    k = leftover_value(hyb, econ, False) if k is None else k
    p = hyb["net_price_usd"].to_numpy(float)
    F = hyb["nov_forecast_units"].to_numpy(float)
    z = norm.ppf((p - cost) / (p - k))
    S = F * np.exp(m + z * c) if dist == "ln" else F * (m + z * c)
    acres = np.maximum(0, S - hyb["na_units"].to_numpy(float)) / y
    factor = min(1.0, limit * block_acres / acres.sum())
    return np.round(acres * factor / block_acres).astype(int), acres


# ------------------------------------------------------------------ the SY2027 run
def run(folder):
    cfg, sales, fields, hyb, econ = load(folder)
    A = cfg["acreage"]["block_acres"]
    limit = cfg["acreage"]["contracted_limit_acres"] // A
    seed = cfg["simulation"]["seed"]
    cost = econ["rate"] * A
    offer_cost = OFFER_BLOCKS * A * (econ["rate"] + OFFER_STANDBY)
    dem = fit_demand(sales)
    pools = yield_pools(fields)
    Y = yield_table(pools, seed, PARENT_SEED_BLOCKS)
    G = value_curves(hyb, dem, Y, econ)
    b, order = allocate(G, limit, cost)
    free, free_order = allocate(G, 10 ** 6, cost)
    bo, dv = offer_value(G, limit, cost, offer_cost)
    adj, cv, y23 = v23_parameters(sales, fields, cfg["sales_year"], cfg["adj_window_years"])
    b23, req23 = v23_plan(hyb, adj, cv, y23, econ, limit)
    paid = max(0, bo.sum() - OFFER_BLOCKS)
    plans = {"none": 0 * b, "v2.3": b23, "v3.0": b, "offer": bo}
    fees = {"offer": offer_cost + cost * paid - cost * bo.sum()}
    sims = simulate(hyb, plans, dem, pools, econ, seed, fees=fees)
    ev = {n: total(G, x, cost) for n, x in plans.items()}
    ev["offer"] = ev["v3.0"] + dv
    return dict(cfg=cfg, sales=sales, fields=fields, hyb=hyb, econ=econ, A=A, limit=limit, seed=seed,
                cost=cost, offer_cost=offer_cost, dem=dem, pools=pools, Y=Y, G=G, b=b, order=order,
                free=free, free_order=free_order, bo=bo, dv=dv, adj=adj, cv=cv, y23=y23, b23=b23,
                req23=req23, plans=plans, sims=sims, ev=ev)


# ------------------------------------------------------------------ validation tests (--tests)
def lr_row(question, base_ll, ll, df, note=""):
    p = stats.chi2.sf(max(0, 2 * (ll - base_ll)), df)
    return dict(question=question, gain_in_loglik=ll - base_ll, extra_parameters=df, p_value=p, reading=note)


def test_demand(s):
    """Which features belong in the demand model? Likelihood-ratio tests on the base v3.0 form."""
    L = s["launch"].to_numpy(float)
    one = np.ones(len(s))
    X, Z = np.c_[1 - L, L], np.c_[one, L]
    f = lambda X, Z, **k: fit_general(s, X, Z, **k)[1]
    base = f(X, Z)
    panel = (s["sales_year"] >= 2025).to_numpy(float)
    recent = (s["sales_year"] >= 2023).to_numpy(float)
    n = s["sales_year_no"].to_numpy()
    ages = np.c_[[(n == a).astype(float) for a in (1, 2, 3, 4, 5, 6)] + [(n >= 7).astype(float)]].T
    lf = np.log(s["nov_forecast_units"]).to_numpy()
    lf = lf - lf.mean()
    share = np.zeros(len(s))
    for _, g in s.groupby("sales_year"):
        F, so, rm = (g[c].to_numpy(float) for c in ("nov_forecast_units", "sold_out", "rel_maturity"))
        for i, j in enumerate(g.index):
            near = (np.abs(rm - rm[i]) <= 2) & (np.arange(len(g)) != i)
            share[j] = (F * so)[near].sum() / F[near].sum() if near.any() else 0
    prev = s.assign(sales_year=s["sales_year"] + 1).set_index(["sales_year", "hybrid"])["ratio"]
    pr = prev.reindex(pd.MultiIndex.from_frame(s[["sales_year", "hybrid"]])).to_numpy()
    has = (~np.isnan(pr)).astype(float)
    pl = np.where(np.isnan(pr), 0, np.log(np.where(np.isnan(pr), 1, pr)))
    col = lambda *c: np.column_stack(c)
    rows = [
        lr_row("Launches have a different spread from the rest", f(X, one[:, None]), base, 1, "IN v3.0"),
        lr_row("Launches have a different mean from the rest", f(one[:, None], Z), base, 1,
               "Not proven; kept, moves the mean by under 2%"),
        lr_row("Good and bad years move all hybrids together", f(X, Z, season=False), base, 1, "IN v3.0"),
        lr_row("Dealer panel changed launch mean or spread (SY2025-26)", base,
               f(col(X, L * panel), col(Z, L * panel)), 2, "No evidence; left out"),
        lr_row("Dealer panel changed launch spread only", base, f(X, col(Z, L * panel)), 1, "No evidence; left out"),
        lr_row("Forecast bias differs in the last four seasons", base, f(col(X, recent), Z), 1, "No evidence; left out"),
        lr_row("Forecast bias drifts year by year", base, f(col(X, s["sales_year"].to_numpy(float) - 2021.5), Z), 1,
               "No evidence; left out"),
        lr_row("Final-season hybrids sell differently from forecast", base, f(col(X, s["final"].to_numpy(float)), Z), 1,
               "No evidence; left out"),
        lr_row("Trait platform matters", base, f(col(X, (s["trait_platform"] == "TX5").to_numpy(float),
               (s["trait_platform"] == "CNV").to_numpy(float)), Z), 2, "No evidence; left out"),
        lr_row("Size of forecast matters (mean and spread)", base, f(col(X, lf), col(Z, lf)), 2, "No evidence; left out"),
        lr_row("A separate mean and spread for each season of life", base, f(ages, ages), 10, "No evidence beyond launch/rest; left out"),
        lr_row("Last year's shipped/forecast of the same hybrid matters", base, f(col(X, has, pl), Z), 2, "No evidence; left out"),
        lr_row("Sell-outs of neighbours (within 2 days maturity) lift demand", base, f(col(X, share), Z), 1, "No sign of it, but a weak test"),
    ]
    extra = dict(sub=fit_general(s, col(X, share), Z)[0][2], prev=fit_general(s, col(X, has, pl), Z)[0][3])
    x, ll, cov = fit_general(s, X, col(Z, L * panel))
    extra["panel_sd_ratio"] = [np.exp(x[4] + q * np.sqrt(cov[4, 4])) for q in (-1.96, 0, 1.96)]
    nl = fit_demand(s, "n")
    extra["normal_ll"], extra["ln_ll"] = nl.ll, base
    extra["pooled_ll"] = fit_demand(s, pooled=True).ll
    return pd.DataFrame(rows), extra


def test_joan(s, n=20000, seed=11):
    """Joan's figures, and what the pre-panel launch demand would have shown through SY2025-26 supply."""
    L = s[s["launch"] == 1]
    pre, pan = L[L["sales_year"] < 2025], L[L["sales_year"] >= 2025]
    last4 = s[s["sales_year"] >= 2023]
    old = fit_demand(s[s["sales_year"] < 2025])
    rng = np.random.default_rng(seed)
    yrs = (pan["sales_year"] == 2026).to_numpy(int)
    eta = rng.standard_normal((n, 2))[:, yrs]
    D = old.draw(1, eta, rng.standard_normal((n, len(pan))))
    seen = np.minimum(D, pan["cover"].to_numpy() * 0.995)
    m, sdv = seen.mean(1), seen.std(1, ddof=1)
    four = fit_demand(last4)
    nl4 = (last4["launch"] == 1).mean()
    return dict(all4_mean=last4["ratio"].mean(), n_panel=len(pan), panel_mean=pan["ratio"].mean(),
                panel_sd=pan["ratio"].std(ddof=1), pre_sd=pre["ratio"].std(ddof=1), pre_n=len(pre),
                all4_sold_out=int(last4["sold_out"].sum()), all4_n=len(last4),
                panel_sold_out=int(pan["sold_out"].sum()), panel_cover=pan["cover"].mean(),
                pre_cover=pre["cover"].mean(), pre_sold_out=int(pre["sold_out"].sum()),
                panel_total_cover=pan["available_units"].sum() / pan["nov_forecast_units"].sum(),
                old_true_mean=old.mean()[1], old_true_sd=float(D.std()),
                sim_mean=m.mean(), sim_mean_lo=np.quantile(m, .05), sim_mean_hi=np.quantile(m, .95),
                sim_sd=sdv.mean(), sim_sd_lo=np.quantile(sdv, .05), sim_sd_hi=np.quantile(sdv, .95),
                share_sd_below=(sdv <= pan["ratio"].std(ddof=1)).mean(),
                four_est=four.mean()[0], four_launch=four.mean()[1], four_all=(1 - nl4) * four.mean()[0] + nl4 * four.mean()[1],
                share_mean_below=(m <= pan["ratio"].mean()).mean())


def test_yield(f, s):
    f = f.merge(s[["sales_year", "hybrid", "trait_platform", "launch"]], on=["sales_year", "hybrid"])
    f["lost"] = f["units_received"] == 0
    f["day"] = (pd.to_datetime(f["planted"]) - pd.to_datetime((f["sales_year"] - 1).astype(str) + "-11-01")).dt.days
    f["rel"] = f["y_contracted"] / f.groupby("sales_year")["y_contracted"].transform("mean")
    h = f[~f["lost"]].copy()
    h["y"] = h["units_received"] / h["harvested_acres"]
    h["rel"] = h["y"] / h.groupby("sales_year")["y"].transform("mean")
    an = lambda col, v: stats.f_oneway(*[g[v] for _, g in h.groupby(col) if len(g) > 1]).pvalue
    by = f.groupby("sales_year").agg(blocks=("lost", "size"), lost=("lost", "sum"), per_contracted=("y_contracted", "mean"))
    by["per_harvested"] = h.groupby("sales_year")["y"].mean()
    g = f[f["grower_id"].isin(["G-203", "G-208"])]
    rows = [("Season", an("sales_year", "y"), "IN v3.0: whole winters are good or bad"),
            ("Hybrid (female parent), season removed", an("hybrid", "rel"), "No effect; one yield is right"),
            ("Trait platform, season removed", an("trait_platform", "rel"), "No effect; left out"),
            ("Launch against the rest, season removed", an("launch", "rel"), "No effect; left out"),
            ("Grower, season removed", an("grower_id", "rel"), "No effect; left out"),
            ("Town, season removed", an("location", "rel"), "No effect; left out"),
            ("Planting date, season removed", stats.linregress(h["day"], h["rel"]).pvalue, "No effect; left out")]
    info = dict(harvested=h["y"].mean(), contracted=f["y_contracted"].mean(), lost=int(f["lost"].sum()), blocks=len(f),
                season_cv=by["per_contracted"].std() / by["per_contracted"].mean(), v23_cv=0.20 / np.sqrt(10),
                los_ceibos_rel=g["rel"].mean(), los_ceibos_n=len(g),
                los_ceibos_p=stats.ttest_ind(g["rel"], f.loc[~f["grower_id"].isin(["G-203", "G-208"]), "rel"]).pvalue)
    return by.reset_index(), pd.DataFrame(rows, columns=["factor", "p_value", "reading"]), info


def test_changes(R):
    """Each change put into v2.3 alone, and each change taken out of v3.0 alone."""
    s, f, hyb, econ, G, lim, cost = (R[k] for k in ("sales", "fields", "hyb", "econ", "G", "limit", "cost"))
    g = hyb["launch"].to_numpy()
    adj, cv, y23 = R["adj"], R["cv"], R["y23"]
    v = lambda b: total(G, b, cost)
    v0, v1 = v(R["b23"]), v(R["b"])
    pool_n = fit_demand(s, "n", pooled=True)
    sdg = s.groupby("launch")["ratio"].std().to_numpy()
    yc = f["y_contracted"].mean()
    harv = f[f["harvested_acres"] > 0]
    hp = [(x["units_received"] / x["harvested_acres"]).to_numpy() for _, x in harv.groupby("sales_year")]
    old = Demand([adj] * 2, [cv] * 2, 0, "n")
    c23 = lambda Y: allocate(value_curves(hyb, old, Y, econ, False), lim, cost)[0]
    Yrand, Yfix = yield_table(hp, R["seed"], 25), yield_table(hp, R["seed"], 25, fixed=y23)
    one = [("1 Sold-out seasons treated as censored", v23_plan(hyb, pool_n.mu[0], pool_n.tot[0], y23, econ, lim)),
           ("2 Launches given their own spread", v23_plan(hyb, adj, sdg[g], y23, econ, lim)),
           ("3 Yield per contracted acre, lost fields in", v23_plan(hyb, adj, cv, yc, econ, lim)),
           ("4 Final-season leftovers destroyed at USD 9", v23_plan(hyb, adj, cv, y23, econ, lim, k=leftover_value(hyb, econ))),
           ("5 Limit shared by value, not by equal cut", (R["b23"], R["req23"]))]
    rows = [dict(change=n, blocks=int(b.sum()), acres_required=q.sum(), acres=int(b.sum()) * R["A"], acres_change=int(b.sum() - R["b23"].sum()) * R["A"],
                 gain_usd=v(b) - v0) for n, (b, q) in one]
    br, bf = c23(Yrand), c23(Yfix)
    rows.append(dict(change="6 Common good and bad winters in the yield", blocks=int(br.sum()), acres_required=np.nan,
                     acres=int(br.sum()) * R["A"], acres_change=int(br.sum() - bf.sum()) * R["A"], gain_usd=v(br) - v(bf)))
    Y = R["Y"]
    cen, unc = R["dem"], fit_demand(s, censor=False)
    poolln = fit_demand(s, pooled=True)
    cur = lambda d, Y=Y, fa=True: value_curves(hyb, d, Y, econ, fa)
    drop = [("1 Sold-out seasons treated as censored", cur(unc)),
            ("2 Launches given their own spread", cur(poolln)),
            ("3 Yield per contracted acre, lost fields in", cur(cen, Yrand)),
            ("4 Final-season leftovers destroyed at USD 9", cur(cen, Y, False)),
            ("6 Common good and bad winters in the yield", cur(cen, yield_table(R["pools"], 0, 25, fixed=yc))),
            ("7 Lognormal in place of Normal demand", cur(fit_demand(s, "n")))]
    back = []
    for n, g2 in drop:
        b, want = allocate(g2, lim, cost)[0], allocate(g2, 10 ** 6, cost)[0]
        back.append(dict(change=n, blocks=int(b.sum()), want_blocks=int(want.sum()), blocks_moved=int(np.abs(b - R["b"]).sum()),
                         loss_usd=v1 - v(b), offer_without_it=offer_value(g2, lim, cost, R["offer_cost"])[1]))
    # change 5: v3.0 unconstrained plan cut by the same percentage, then rounded as in v2.3
    q = R["free"] * lim / R["free"].sum()
    b = np.round(q).astype(int)
    raw = int(b.sum())
    while b.sum() > lim:
        i = np.argmax(np.where(b > 0, b - q, -9))
        b[i] -= 1
    while b.sum() < lim:
        i = np.argmin(b - q)
        b[i] += 1
    back.insert(4, dict(change="5 Limit shared by value, not by equal cut", blocks=int(b.sum()), want_blocks=int(R["free"].sum()),
                        blocks_moved=int(np.abs(b - R["b"]).sum()), loss_usd=v1 - v(b), offer_without_it=np.nan))
    joan = {}
    for n, d in [("Both of Joan's settings: 0.77 and 0.89, launch spread 0.16", Demand([0.89, 0.77], [sdg[0], 0.16], 0, "n")),
                 ("Joan's haircut only: our spreads", Demand(np.log([0.89, 0.77]) - cen.tot ** 2 / 2, cen.sd, cen.tau)),
                 ("Joan's panel spread only: our means", Demand(np.log(cen.mean()) - np.array([cen.tot[0], 0.16 / cen.mean()[1]]) ** 2 / 2,
                                                          [cen.sd[0], np.sqrt((0.16 / cen.mean()[1]) ** 2 - cen.tau ** 2)], cen.tau))]:
        b = allocate(cur(d), lim, cost)[0]
        want = allocate(cur(d), 10 ** 6, cost)[0]
        joan[n] = dict(rest_spread=d.tot[0], launch_spread=d.tot[1], launch_mean=d.mean()[1], moved=int(np.abs(b - R["b"]).sum()), blocks=int(b.sum()), want=int(want.sum()), launch_blocks=int(b[g == 1].sum()), loss_usd=v1 - v(b))
    return pd.DataFrame(rows), pd.DataFrame(back), joan, raw


def v23_exp_sold(F, A, m, c):
    z = (A / F - m) / c
    return F * (m * norm.cdf(z) - c * norm.pdf(z) + A / F * norm.sf(z))


def test_adam(R):
    """Adam's three acceptance tests, repeated, for v2.3, v3.0 and two models that use no skill at all."""
    s = R["sales"]
    F, A, y = (s[c].to_numpy(float) for c in ("nov_forecast_units", "available_units", "net_shipped_units"))
    g, live = s["launch"].to_numpy(), (s["sales_year"] >= 2023).to_numpy()
    r2 = lambda p: 1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    tot = lambda p: p[live].sum() / y[live].sum() - 1
    d = R["dem"]
    p3 = np.array([F[i] * d.exp_sold(A[i] / F[i], g[i]) for i in range(len(s))])
    p23 = v23_exp_sold(F, A, R["adj"], R["cv"])
    r, so = s["ratio"].to_numpy(), s["sold_out"].to_numpy()
    inside23 = np.abs(r - R["adj"]) <= 1.2816 * R["cv"]
    cor = lambda p: np.corrcoef(y, p)[0, 1] ** 2

    def covered(low, high, sf):
        """Share inside the 80% interval; a sold-out year counts with the chance that demand was inside."""
        c = np.where(so, np.clip((sf(np.maximum(r, low)) - sf(high)) / sf(r), 0, 1), (r >= low) & (r <= high))
        return c.mean(), c[g == 0].mean(), c[g == 1].mean()
    c23 = covered(np.full(len(r), R["adj"] - 1.2816 * R["cv"]), np.full(len(r), R["adj"] + 1.2816 * R["cv"]),
                  lambda q: norm.sf((q - R["adj"]) / R["cv"]))
    c30 = covered(d.quantile(.1)[g], d.quantile(.9)[g], lambda q: norm.sf((np.log(q) - d.mu[g]) / d.tot[g]))
    sf30 = np.array([d.sf(A[i] / F[i], g[i]) for i in range(len(s))])
    sf23 = norm.sf((A / F - R["adj"]) / R["cv"])
    rows = [("v2.3 (Adam's figures)", r2(p23), tot(p23), inside23.mean()),
            ("v3.0", r2(p3), tot(p3), c30[0]),
            ("Supply alone: ship everything we have", r2(A), tot(A), np.nan),
            ("Forecast cut to supply: smaller of forecast and supply", r2(np.minimum(F, A)), tot(np.minimum(F, A)), np.nan)]
    adam = pd.DataFrame(rows, columns=["model", "r2", "total_live_error", "inside_80"])
    adam.insert(1, "r2_as_squared_correlation", [cor(p23), cor(p3), cor(A), cor(np.minimum(F, A))])
    info = dict(inside_est=inside23[g == 0].mean(), inside_launch=inside23[g == 1].mean(),
                v30_inside_est=c30[1], v30_inside_launch=c30[2], v23_fair_est=c23[1], v23_fair_launch=c23[2],
                sold_out_seen=int(so.sum()), sold_out_v23=sf23.sum(), sold_out_v30=sf30.sum())
    return adam, info


def backtest(R, first=2021, last=2026):
    """Rolling origin: for each season, both models are fitted only on the seasons before it."""
    s, f, hyb, econ, lim = R["sales"], R["fields"], R["hyb"], R["econ"], R["limit"]
    idx0 = hyb["std_cost_usd"].mean()
    rows, per, det = [], [], []
    for T in range(first, last + 1):
        tr, te = s[s["sales_year"] < T], s[s["sales_year"] == T].reset_index(drop=True)
        ft = f[f["sales_year"] < T]
        scale = te["std_cost_usd"].mean() / idx0
        ec = dict(rate=econ["rate"] * scale, var=econ["var"] * scale, carry=econ["carry"], disposal=econ["disposal"] * scale)
        cost = ec["rate"] * R["A"]
        d = fit_demand(tr)
        m, c, y = v23_parameters(tr, ft, T, R["cfg"]["adj_window_years"])
        q, g, so = te["cover"].to_numpy(), te["launch"].to_numpy(), te["sold_out"].to_numpy()
        r = te["ratio"].to_numpy()
        p23 = norm.sf((q - m) / c)
        p3 = np.array([d.sf(q[i], g[i]) for i in range(len(te))])
        ls23 = np.where(so, norm.logsf((r - m) / c), norm.logpdf((r - m) / c) - np.log(c))
        z = (np.log(r) - d.mu[g]) / d.tot[g]
        ls3 = np.where(so, norm.logsf(z), norm.logpdf(z) - np.log(d.tot[g]) - np.log(r))
        Y = yield_table(yield_pools(ft), R["seed"], PARENT_SEED_BLOCKS)
        b3 = allocate(value_curves(te, d, Y, ec), lim, cost)[0]
        b23, _ = v23_plan(te, m, c, y, ec, lim)
        ybar = f.loc[f["sales_year"] == T, "y_contracted"].mean()
        F, N, A = (te[x].to_numpy(float) for x in ("nov_forecast_units", "na_units", "available_units"))
        ship, price, k = te["net_shipped_units"].to_numpy(float), te["net_price_usd"].to_numpy(float), leftover_value(te, ec)

        def con(b, D):
            S = N + b * R["A"] * ybar
            sold = np.minimum(D, S)
            return price * sold + k * (S - sold) - ec["var"] * (S - N) - cost * b
        lo = con(b3, ship) - con(b23, ship)                       # demand no more than shipped
        hi = con(b3, np.full(len(te), 1e9)) - con(b23, np.full(len(te), 1e9))
        S3, S23 = N + b3 * R["A"] * ybar, N + b23 * R["A"] * ybar
        exact = ~so | ((S3 <= A) & (S23 <= A)) | (b3 == b23)
        worst = np.where(exact, lo, np.minimum(lo, hi))
        rng = np.random.default_rng(T)
        u = rng.random((4000, len(te)))
        full = R["dem"]
        ycut = (np.log(r) - full.mu[g]) / full.tot[g]
        Dc = F * np.exp(full.mu[g] + full.tot[g] * norm.isf(u * norm.sf(ycut)))
        Dm = np.where(so, Dc, ship)
        mid = np.mean([con(b3, x) - con(b23, x) for x in Dm], axis=0)
        mid = np.where(exact, lo, mid)
        per.append(dict(season=T, hybrids=len(te), sold_out=int(so.sum()), v23_expected=p23.sum(), v30_expected=p3.sum(),
                        sold_out_launch=int(so[g == 1].sum()), v23_launch=p23[g == 1].sum(), v30_launch=p3[g == 1].sum(),
                        score_v23=ls23.sum(), score_v30=ls3.sum(), adj_v23=m, mean_est_v30=d.mean()[0], mean_launch_v30=d.mean()[1],
                        sd_est=d.tot[0], sd_launch=d.tot[1], blocks_v23=int(b23.sum()), blocks_v30=int(b3.sum()), yield_actual=ybar,
                        n_exact=int((exact & (b3 != b23)).sum()), gain_exact=lo[exact].sum(),
                        n_exact_more=int((exact & (b3 > b23)).sum()), gain_exact_more=lo[exact & (b3 > b23)].sum(),
                        n_exact_less=int((exact & (b3 < b23)).sum()), gain_exact_less=lo[exact & (b3 < b23)].sum(),
                        n_bounded=int((~exact).sum()), gain_worst=worst.sum(), gain_central=mid.sum()))
        for i in range(len(te)):
            det.append(dict(season=T, hybrid=te["hybrid"][i], launch=int(g[i]), sold_out=bool(so[i]), blocks_v23=int(b23[i]),
                            blocks_v30=int(b3[i]), exact=bool(exact[i]), gain_if_demand_equals_shipped=lo[i],
                            gain_worst=worst[i], gain_central=mid[i], p_sold_out_v23=p23[i], p_sold_out_v30=p3[i]))
    return pd.DataFrame(per), pd.DataFrame(det)


def test_loop(R, n=4000):
    """What v2.3 would do to its own adjustment if its SY2027 plan went ahead."""
    hyb, d, g = R["hyb"], R["dem"], R["hyb"]["launch"].to_numpy()
    F, N = hyb["nov_forecast_units"].to_numpy(float), hyb["na_units"].to_numpy(float)
    out = {}
    for name, b in (("v2.3", R["b23"]), ("v3.0", R["b"])):
        S = N + np.stack([R["Y"][:, int(b[i])] for i in range(len(b))], 1)
        ratio = np.array([np.mean(d.exp_sold(S[:, i] / F[i], g[i])) for i in range(len(b))])
        so = np.array([np.mean(d.sf(S[:, i] / F[i], g[i])) for i in range(len(b))])
        l3 = R["sales"]
        l3 = l3[l3["sales_year"] >= 2024]["ratio"]
        out[name] = dict(ratio_2027=ratio.mean(), sold_out=so.sum(), adj_2028=(l3.sum() + ratio.sum()) / (len(l3) + len(ratio)))
    return out


def robustness(R):
    """Does the answer survive other reasonable readings of the data? Judge = the stated alternative."""
    s, f, hyb, econ, lim, cost = (R[k] for k in ("sales", "fields", "hyb", "econ", "limit", "cost"))
    raw = pd.read_csv(os.path.join(R["folder"], R["cfg"]["files"]["sales_history"]))
    P, Y, sd = R["pools"], R["Y"], R["seed"]
    d = R["dem"]
    launch = lambda mean, spread: Demand([d.mu[0], np.log(mean) - spread ** 2 / 2], [d.sd[0], np.sqrt(spread ** 2 - d.tau ** 2)], d.tau)
    harv = f[f["harvested_acres"] > 0]
    hp = [(x["units_received"] / x["harvested_acres"]).to_numpy() for _, x in harv.groupby("sales_year")]
    no2 = [p for (y, _), p in zip(f.groupby("sales_year"), P) if y not in (2021, 2025)]
    econ2 = lambda c: dict(econ, carry=c)
    cases = [("v3.0 as proposed", d, Y, econ, True),
             ("Normal demand in place of lognormal", fit_demand(s, "n"), Y, econ, True),
             ("Sold out = under 0.5% left", fit_demand(add_flags(raw, 0.005)), Y, econ, True),
             ("Sold out = under 2% left", fit_demand(add_flags(raw, 0.02)), Y, econ, True),
             ("Last four seasons only", fit_demand(s[s["sales_year"] >= 2023]), Y, econ, True),
             ("Launch spread half of ours (a much better panel)", launch(d.mean()[1], d.tot[1] / 2), Y, econ, True),
             ("Launch mean 10% lower", launch(d.mean()[1] * .9, d.tot[1]), Y, econ, True),
             ("Launch mean 10% higher", launch(d.mean()[1] * 1.1, d.tot[1]), Y, econ, True),
             ("All demand 5% lower", Demand(d.mu + np.log(.95), d.sd, d.tau), Y, econ, True),
             ("All demand 5% higher", Demand(d.mu + np.log(1.05), d.sd, d.tau), Y, econ, True),
             ("Carryover worth 75% of standard cost, not 88%", d, Y, econ2(.75), True),
             ("Carryover worth 60% of standard cost, not 88%", d, Y, econ2(.60), True),
             ("No winter like SY2021 or SY2025", d, yield_table(no2, sd, 25), econ, True),
             ("Yield per harvested acre, no lost fields (v2.3 basis)", d, yield_table(hp, sd, 25), econ, True),
             ("Harvested-acre yield and 88% carryover for final-season seed", d, yield_table(hp, sd, 25), econ, False)]
    rows = []
    cases = [c + (0.0,) for c in cases] + [
        (f"{int(100 * w)}% of unmet demand moves to another of our hybrids", d, Y, econ, True, w) for w in (.1, .2, .3, .4, .5)]
    for n, dm, y, e, fa, w in cases:
        G = value_curves(hyb, dm, y, e, fa, w)
        b = allocate(G, lim, cost)[0]
        want = allocate(G, 10 ** 6, cost)[0]
        _, dv = offer_value(G, lim, cost, R["offer_cost"])
        rows.append(dict(case=n, launch_mean=dm.mean()[1], launch_spread=dm.tot[1], acres_wanted=int(want.sum()) * R["A"], acres_planned=int(b.sum()) * R["A"],
                         blocks_moved=int(np.abs(b - R["b"]).sum()) , v30_over_v23=total(G, R["b"], cost) - total(G, R["b23"], cost),
                         cost_of_our_plan_against_best=total(G, b, cost) - total(G, R["b"], cost), offer=dv))
    # the fitted numbers are themselves uncertain
    rng = np.random.default_rng(5)
    y = yield_table(P, 3, 25, n=2000)
    gain, off = [], []
    Gm = 0
    for x in rng.multivariate_normal(d.x, d.cov, 500):
        G = value_curves(hyb, unpack(x), y, econ)
        gain.append(total(G, R["b"], cost) - total(G, R["b23"], cost))
        off.append(offer_value(G, lim, cost, R["offer_cost"])[1])
        Gm = Gm + G / 500
    gain, off = np.array(gain), np.array(off)
    unc = dict(gain_mean=gain.mean(), gain_p5=np.quantile(gain, .05), gain_p95=np.quantile(gain, .95), gain_pos=(gain > 0).mean(),
               offer_mean=offer_value(Gm, lim, cost, R["offer_cost"])[1], offer_p5=np.quantile(off, .05), offer_p95=np.quantile(off, .95), offer_neg=(off < 0).mean(),
               blocks_moved=int(np.abs(allocate(Gm, lim, cost)[0] - R["b"]).sum()))
    return pd.DataFrame(rows), unc


def p10_parts(R):
    """How much of the one-in-ten figure comes from hybrids and fields moving together."""
    d, plans = R["dem"], {k: R["plans"][k] for k in ("v2.3", "v3.0")}
    ind = Demand(d.mu, d.tot, 1e-9)
    flat = [np.concatenate(R["pools"])]
    q = lambda v: {k: dict(mean=x.mean(), p10=np.quantile(x, .1)) for k, x in v.items()}
    return dict(full=q({k: R["sims"][k] for k in plans}),
                hybrids_independent=q(simulate(R["hyb"], plans, ind, R["pools"], R["econ"], R["seed"])),
                hybrids_and_fields_independent=q(simulate(R["hyb"], plans, ind, flat, R["econ"], R["seed"])))


def test_timing(s):
    t = s[s["sold_out"] & (s["winter_units"] > 0)]
    return dict(winter_years=int((s["winter_units"] > 0).sum()), sold_out_with_winter=len(t), winter_units=int(t["winter_units"].sum()),
                share_shipped=t["net_shipped_units"].sum() / t["available_units"].sum())


def test_correlation(R):
    """Do good demand years and good winters go together? Season means, ten points."""
    s, f = R["sales"], R["fields"]
    e = s[(s["launch"] == 0)]
    r = [fit_one(g) for _, g in e.groupby("sales_year")]
    y = f.groupby("sales_year")["y_contracted"].mean()
    c = stats.pearsonr(r, y)
    return dict(r=c.statistic, p=c.pvalue, demand=dict(zip(y.index, r)))


def fit_one(g):

… (the rest is in the original file)
```
