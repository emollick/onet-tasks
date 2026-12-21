# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Line4\_yield\_memo.docx

[Open the file](output/Line4_yield_memo.docx) · Word document, 151 KB

**MEMO**

**To:** Matthew Mills

**From:** Thuy Rose

**Cc:** Frances Rivera

**Date:** November 20, 2026

**Subject:** Line 4, 6 mm balloon: where we lose product and what to start in January

**Start the three changes below in January. Together they are worth about \$150,000 a year and should take the yield board from 90.8% to about 95.7%, against the 94% goal.** They are changes to settings and work instructions, not equipment. The records do not support rebuilding BF-3, retraining nights or raising the laser energy.

|     | **Change**                                                             | **Setting or limit**                                                                 | **Fewer scrapped a year** | **Worth a year** |
|-----|------------------------------------------------------------------------|--------------------------------------------------------------------------------------|---------------------------|------------------|
| 1   | Set the stretch to suit each tubing lot, instead of 3.00 for every lot | Calculated from the receiving measurements, kept between 2.85 and 3.15               | 1,990                     | \$72,000         |
| 2   | Let parts cool before the leak test                                    | No test until 30 minutes after the oven-out scan                                     | 750                       | \$66,000         |
| 3   | Stop changing the blow pressure after every check piece                | Hold 31.0 bar; move it only if a five-piece average is more than 0.04 mm off 6.00 mm | 750                       | \$10,000         |
|     | **All three together**                                                 |                                                                                      | **3,580**                 | **\$150,000**    |

The total is slightly more than the sum because parts saved at the leak test then go on to folding, where change 1 stops some of them being lost. Change 1 is a calculated saving, since the line never ran at another stretch in this period; a reasonable range is \$55,000 to \$82,000. For change 2 it is \$58,000 to \$72,000. The order is by value. If approval of the stretch settings runs late, start change 2 first, since it only needs a time added to the work instruction. About \$114,000 a year of scrap would remain, with real leaks the largest single piece.

##### Where the losses are

| **Where it is scrapped** | **Pieces, May to Oct** | **Cost each** | **Six months** | **A year**    | **Main cause**                            |
|--------------------------|------------------------|---------------|----------------|---------------|-------------------------------------------|
| Press: diameter off      | 529                    | \$14.20       | \$7,512        | \$15,024      | Pressure changed too often                |
| Press: wall too thin     | 523                    | \$14.20       | \$7,427        | \$14,853      | Light tubing, fixed stretch               |
| Press: wall too heavy    | 263                    | \$14.20       | \$3,735        | \$7,469       | Heavy tubing, fixed stretch               |
| Press: visual defects    | 401                    | \$14.20       | \$5,694        | \$11,388      | Not found; no pattern                     |
| Bond: visual             | 130                    | \$79.30       | \$10,309       | \$20,618      | Not found                                 |
| Leak test                | 606                    | \$88.50       | \$53,631       | \$107,262     | About two thirds tested warm, not leaking |
| Fold: profile too big    | 327                    | \$112.00      | \$36,624       | \$73,248      | Heavy tubing, fixed stretch               |
| Fold: wrap defects       | 64                     | \$112.00      | \$7,168        | \$14,336      | Not found                                 |
| **Total**                | **2,843**              |               | **\$132,099**  | **\$264,198** |                                           |

The press makes 60% of the scrapped pieces but only 18% of the dollars, because a part costs far more by the time it is bonded, tested and folded. Leak test and profile are the money: two thirds of the total. The yield board starts counting at bonding, so it does not show press scrap. Of every 100 balloons formed after setup, 77 ship; five per lot of the rest are used for burst testing.

(picture)

##### The three changes

**1. Set the stretch by tubing lot.** Stretch is how far the tube is pulled lengthwise as it is blown. We use 3.00 for every tube, but lots arrive with different amounts of plastic in them, all inside the drawing. A light tube makes a thin wall and a heavy tube makes a thick one. All 523 thin-wall rejects came from the four light lots; 260 of 263 heavy-wall and 259 of 327 profile rejects came from the three heavy lots. Stretching light tubes less and heavy tubes more puts the wall back near 0.056 mm. Process Engineering would set it once per lot: **stretch = (OD² − ID²) ÷ 0.672**, using the average receiving measurements in mm, rounded to 0.01 and held within the qualified 2.85 to 3.15. For this year's lots that is 2.85 for the light ones, 3.01 to 3.04 for nominal and 3.13 to 3.15 for heavy. The 2024 qualification, which I wrote, used only one tubing lot, so it did not show the problem. Run the first light, nominal and heavy lots as confirmation lots, with burst tests, and continue if the average wall is between 0.0545 and 0.0575 mm.

**2. Let parts cool before the leak test.** The work instruction says to let the tray cool but gives no time, and half the trays start testing within 10 minutes of leaving the oven. A warm part loses pressure as it cools, which the tester reads as a leak. Parts tested in the first 10 minutes fail 68% of the time; after 15 minutes it is about 2% and stays there. Quality's teardown agrees: 43 of 60 scrapped parts had no leak, and all 43 had been tested within 12 minutes. That is about 390 good parts scrapped in six months. Thirty minutes leaves margin. Keep the limit of one retest.

**3. Leave the pressure alone unless the average moves.** Each balloon varies by a few hundredths of a millimeter at random. Step 3.4 has the operator correct for one balloon, so the next ones are pushed off by that amount. Days do this and lose 5.3% on diameter. Nights normally do not and lose 0.7%. When nights followed the step, from August 17 to September 2, they went to 5.1%. New rule: keep measuring every tenth piece. If it reads between 5.94 and 6.06 mm, do nothing. If not, measure the next five, and only if their average is more than 0.04 mm from 6.00 move the pressure once, 0.1 bar per 0.01 mm. In six months this rule would not have moved it at all.

##### Answers on each idea in the thread

| **Idea**                           | **Answer**                            | **Why**                                                                                                                                                                                                                                                                                                 |
|------------------------------------|---------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Adam: rebuild BF-3, \$86,400       | **No**                                | BF-3 ran 3,600 of the 4,800 light-tubing balloons. On that tubing its thin-wall scrap is 10.3%, against 10.5% on BF-1 and 14.8% on BF-2. On all other tubing no press made any. Everything BF-3 scraps costs \$20,700 a year, so even a perfect rebuild takes over four years to pay back.              |
| Adam: retrain nights               | **No**                                | Nights also ran 3,600 of those 4,800. On light tubing nights scrap 11.2% for thin wall and days 10.0%. Training nights to the present step would add about \$6,000 a year of diameter scrap.                                                                                                            |
| Margaret: audit finding IA-26-31   | **Finding is right; change the step** | Nights are not following step 3.4, but the step causes the scrap. I suggest the December 4 response says we will replace the step with the rule in change 3 for both shifts, not retrain again. Until it is reissued, nights are still out of procedure, so we need a temporary deviation from Quality. |
| Ravi: leave the pressure alone     | **Yes**                               | The August trial proves his point. The new rule puts a written limit on "really moving".                                                                                                                                                                                                                |
| Kathryn: laser energy up 8%        | **No**                                | Most leak scrap does not leak. On cooled parts, leaks do not go up or down with laser energy, and 8% more is above anything in the records. About 220 real leaks remain in six months, mostly at the bonds. That is the next thing to study.                                                            |
| Kathryn: replace LB-1              | **No**                                | On cooled parts LB-1 leaks 2.1% and LB-2 1.6%, a gap small enough to be chance.                                                                                                                                                                                                                         |
| Vikram: wall limit to 0.048        | **No**                                | All 12 balloons he burst were 0.050 to 0.051 mm; none was near 0.048. From 492 burst results, about 1 in 8 at 0.048 would burst below the 18 atm on our label. The limit is also on Corvanta's drawing. After change 1 it would save under \$1,000 a year.                                              |
| Vikram: 3.10 stretch on everything | **No, but right about the cause**     | Heavy wall does drive profile rejects and stretch does fix it. At 3.10 for all, though, the light lots go too thin: thin-wall scrap rises from 523 to about 2,330 in six months and the saving is roughly nil. Change 1 gets the benefit without that.                                                  |
| Arthur: tubing is fine             | **Yes**                               | All 12 lots meet the drawing and there is no case against the supplier. But the drawing allows enough variation to use up the whole balloon wall tolerance at a fixed stretch. His measurements are what we will set the stretch from.                                                                  |

##### One item for Quality now

The work instruction allows one leak retest. The tester export shows 76 parts tested three to five times; 37 of them passed on the third try or later and **36 shipped**. All but one were first tested within 12 minutes of the oven and their readings fell as they cooled, so they are probably good. The exception, S414191, was first tested after 28 minutes, so warmth does not explain it. Margaret needs to decide what is done about them; the list is in the workbook.

##### Assumptions

Standard costs from the yield board, six months doubled, same number of parts bonded. Savings are scrap avoided and do not include the cost of making the changes. I assumed the new stretch settings can go through our normal change control because they stay inside the qualified range; Margaret should confirm that, and whether Corvanta has to be told, before January.

## Line4\_yield\_workbook.xlsx

[Open the file](output/Line4_yield_workbook.xlsx) · Excel workbook, 4.3 MB

**Sheet: Read\_me**

| Line 4 yield review, NVC-6040 6 mm balloon: workbook behind the memo |   |
|---|---|
| Records May to October 2026. Prepared for V. Ramirez and M. Brown to follow the memo numbers back to the records. |   |
| Sheets |   |
| Losses | Scrap by cause in pieces and dollars. Rebuilds the yield board and checks it. |
| Savings | The three changes, alone and together, and two of the thread ideas. Inputs in yellow. |
| 1\_Stretch | Tubing size, wall and scrap for each lot; stretch to set; check against OQ-2291. |
| 2\_Leak\_cooling | Leak fails against minutes out of the oven; teardown log; laser energy; bonders; testers. |
| 3\_Check\_piece | Diameter scrap with and without the step 3.4 adjustment; proposed rule. |
| BF3\_and\_nights | Presses and shifts compared on the same tubing. |
| Wall\_limit | Burst pressure against wall; what the 12-balloon look does and does not show. |
| Thread\_answers | One line for each idea. |
| Retest\_list | The 76 assemblies tested more than twice, including those that shipped. |
| Lots | All 96 forming lots. |
| Unit\_data | One row for each of the 14,880 balloons. Dark blue columns are records joined by serial and tray; light blue columns are calculated. |
| Burst\_data, Tubing\_readings, Teardown\_data | Source records, unchanged, with the minutes and decay added to the teardown log. |
| Assumptions |   |
| • | Standard costs are the FY26 figures on the yield board. No salvage value. A year is six months doubled, as asked. |
| • | Savings are scrap avoided at standard cost with the number of assemblies bonded held at the actual 12,204. A second basis, holding shipments instead, is shown as a cross-check on Savings. |
| • | Costs to make the changes (rack space, confirmation runs, engineering time) are not included. |
| • | Change 1 is calculated: each measured wall is multiplied by 3.00 ÷ new stretch. Production never ran at any other stretch in this period. OQ-2291 supports the formula within about 1%. |
| • | Profile after change 1 uses the measured relation between wall and folded profile on 11,468 folded parts. |
| • | Change 2 assumes parts that have cooled 30 minutes or more show the true leak rate. The teardown log, which is separate evidence, gives a similar answer. |
| • | Change 3 restates each diameter at 31.0 bar using 0.01 mm per 0.1 bar. |
| • | Press inspection records only the first fault found (visual, then diameter, then wall). The reruns apply the same order, so a balloon saved on diameter can still be lost on wall. |
| • | A "lot where pressure moved" is any lot whose logged blow pressure was not constant. Months follow the day the lot started, which matches the board. |
| • | Setup pieces and burst samples are planned use and are left out of the losses; they are shown separately. |
| Source files |   |
| Unit\_data | forming\_unit\_log\_NVC6040\_May-Oct2026.csv; bond\_anneal\_fold\_records.xlsx; leak\_tester\_export\_LT1\_LT2.csv |
| Burst\_data | burst\_results\_NVC6040.xlsx |
| Tubing\_readings | tubing\_receiving\_inspection\_2026.xlsx |
| Teardown\_data | leak\_scrap\_teardown\_log.xlsx |
| Costs and board | line4\_yield\_board\_and\_costs.xlsx |
| Limits and rules | WI-4030 rev F; OQ-2291 summary; email thread of 3 to 6 November |

**Sheet: Losses**

| Where the product goes, May to October 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every formed balloon (setup pieces excluded) traced by serial number to where it ended up. |   |   |   |   |   |   |   |   |   |   |   |   |
| Where it was lost | Step | Pieces | Cost each | Six months | A year (x2) | Share of dollars | Cause found |   |   |   |   |   |
| Visual: gel, scratch, wrinkle | Press, Op 40 | 401 | 14.2 | 5694.2 | 11388.4 | 0.0431 | No pattern by press, shift or tubing lot |   |   |   |   |   |
| Diameter, low and high | Press, Op 40 | 529 | 14.2 | 7511.8 | 15023.6 | 0.0569 | Pressure changed after every check piece (3\_Check\_piece) |   |   |   |   |   |
| Thin wall | Press, Op 40 | 523 | 14.2 | 7426.6 | 14853.2 | 0.0562 | Light tubing at fixed stretch (1\_Stretch) |   |   |   |   |   |
| Heavy wall | Press, Op 40 | 263 | 14.2 | 3734.6 | 7469.2 | 0.0283 | Heavy tubing at fixed stretch (1\_Stretch) |   |   |   |   |   |
| Bond visual | Bond, Op 70 | 130 | 79.3 | 10309 | 20618 | 0.078 | Not found in these records |   |   |   |   |   |
| Leak test | Leak, Op 80 | 606 | 88.5 | 53631 | 107262 | 0.406 | About two thirds were tested warm and do not leak (2\_Leak\_cooling) |   |   |   |   |   |
| Profile over 1.75 mm | Fold, Op 90 | 327 | 112 | 36624 | 73248 | 0.2772 | Heavy wall from heavy tubing (1\_Stretch) |   |   |   |   |   |
| Wrap defects | Fold, Op 90 | 64 | 112 | 7168 | 14336 | 0.0543 | Not found in these records |   |   |   |   |   |
| Total scrap |   | 2843 |   | 132099 | 264198 | 1 |   |   |   |   |   |   |
| of which at the press |   | 1716 |   | 24367.2 | 48734.4 | 0.1845 |   |   |   |   |   |   |
| Planned use, not counted as a loss: setup pieces | Op 30 | 480 | 14.2 | 6816 | 13632 |   | 5 per lot, WI-4030 step 3.3 |   |   |   |   |   |
| Planned use, not counted as a loss: burst samples | Op 50 | 480 | 14.2 | 6816 | 13632 |   | 5 per lot, WI-4030 step 4.3 |   |   |   |   |   |
| The yield board rebuilt from the unit records, and checked against the board |   |   |   |   |   |   |   |   |   |   |   |   |
| Month lot was formed | Formed, ex setup | Accepted at press | Bonded | Bond visual fail | Leak scrap | Fold and profile scrap | Shipped | Line yield | Board: shipped | Board: line yield | Shipped matches? | Shipped ÷ formed |
| 2026-05 | 2250 | 2010 | 1935 | 20 | 98 | 27 | 1790 | 0.9251 | 1790 | 0.9251 | Yes | 0.7956 |
| 2026-06 | 2550 | 2244 | 2159 | 23 | 117 | 78 | 1941 | 0.899 | 1941 | 0.899 | Yes | 0.7612 |
| 2026-07 | 2550 | 2224 | 2139 | 24 | 117 | 68 | 1930 | 0.9023 | 1930 | 0.9023 | Yes | 0.7569 |
| 2026-08 | 2550 | 2211 | 2126 | 23 | 105 | 86 | 1912 | 0.8993 | 1912 | 0.8993 | Yes | 0.7498 |
| 2026-09 | 2400 | 2089 | 2009 | 18 | 90 | 108 | 1793 | 0.8925 | 1793 | 0.8925 | Yes | 0.7471 |
| 2026-10 | 2100 | 1906 | 1836 | 22 | 79 | 24 | 1711 | 0.9319 | 1711 | 0.9319 | Yes | 0.8148 |
| Total | 14400 | 12684 | 12204 | 130 | 606 | 391 | 11077 | 0.9077 | 11077 | 0.9077 | Yes | 0.7692 |
| The board yield (90.8%) starts counting at bonding. It leaves out press scrap, and it counts a part that fails its first leak test and passes a retest as a plain pass. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Savings**

| What each change is worth |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. Everything else is a formula back to Unit\_data. Six months, May to October 2026, doubled for a year. |   |   |   |   |   |   |   |   |   |
| Input | Where it comes from | Value |   | Standard cost at scrap (FY26) | USD |   |   |   |   |
| Double wall, lower limit, mm | CP-6040 rev D | 0.051 |   | Formed balloon, through Op 40 | 14.2 |   |   |   |   |
| Double wall, upper limit, mm | CP-6040 rev D | 0.061 |   | Bonded assembly, through Op 70 | 79.3 |   |   |   |   |
| Diameter, lower limit, mm | CP-6040 rev D | 5.92 |   | Leak tested, through Op 80 | 88.5 |   |   |   |   |
| Diameter, upper limit, mm | CP-6040 rev D | 6.08 |   | Folded, through Op 90 | 112 |   |   |   |   |
| Folded profile limit, mm | CP-6040 rev D | 1.75 |   |   |   |   |   |   |   |
| Blow pressure set point, bar | WI-4030 section 2 | 31 |   |   |   |   |   |   |   |
| Diameter change per bar, mm | WI-4030 step 3.4; log slope agrees | 0.1 |   |   |   |   |   |   |   |
| Cooling time before first leak test, min | Proposed, see 2\_Leak\_cooling | 30 |   |   |   |   |   |   |   |
| Six months to a year | F. Rivera, 9 Nov | 2 |   |   |   |   |   |   |   |
| Profile vs wall: slope, mm per mm | Fitted, Unit\_data | 13.2765 |   |   |   |   |   |   |   |
| Profile vs wall: intercept, mm | Fitted, Unit\_data | 0.9234 |   |   |   |   |   |   |   |
| Profile vs wall: scatter, mm | Fitted, Unit\_data | 0.0313 |   |   |   |   |   |   |   |
| Pieces, six months | How | Today | Change 1 only: stretch by tubing lot | Change 2 only: cool before leak test | Change 3 only: leave pressure alone | All three | Idea: 3.10 stretch on everything | Idea: wall limit 0.048 | Wall limit 0.048 on top of change 1 |
| Visual (V1, V2, V3) | Not affected by any change | 401 | 401 | 401 | 401 | 401 | 401 | 401 | 401 |
| Diameter (OD-L, OD-H) | Count of codes in Unit\_data | 529 | 529 | 529 | 112 | 112 | 529 | 529 | 529 |
| Thin wall (DW-L) | Count of codes in Unit\_data | 523 | 11 | 523 | 537 | 12 | 2332 | 3 | 0 |
| Heavy wall (DW-H) | Count of codes in Unit\_data | 263 | 2 | 263 | 289 | 2 | 8 | 263 | 2 |
| Press scrap, total | Sum of the four rows above | 1716 | 943 | 1716 | 1339 | 527 | 3270 | 1196 | 932 |
| Assemblies bonded | Held at the actual number | 12204 | 12204 | 12204 | 12204 | 12204 | 12204 | 12204 | 12204 |
| Bond visual fail | Actual | 130 | 130 | 130 | 130 | 130 | 130 | 130 | 130 |
| Leak scrap | Actual, or true leak rate on cooled parts x parts tested | 606 | 606 | 218.336 | 606 | 218.336 | 606 | 606 | 606 |
| Parts reaching fold | Bonded less bond and leak scrap | 11468 | 11468 | 11855.7 | 11468 | 11855.7 | 11468 | 11468 | 11468 |
| Profile rejects | Profile chance for the walls that reach fold, scaled to match the actual 327 today | 327 | 105.808 | 338.054 | 330.012 | 111.592 | 107.706 | 314.122 | 105.808 |
| Wrap (cosmetic) rejects | Actual rate x parts reaching fold | 64 | 64 | 66.1635 | 64 | 66.1635 | 64 | 64 | 64 |
| Shipped | From the same number bonded | 11077 | 11298.2 | 11451.4 | 11074 | 11677.9 | 11296.3 | 11089.9 | 11298.2 |
| Line yield (shipped ÷ bonded) | Yield board definition | 0.9077 | 0.9258 | 0.9383 | 0.9074 | 0.9569 | 0.9256 | 0.9087 | 0.9258 |
| Dollars at standard cost | How | Today | Change 1 only: stretch by tubing lot | Change 2 only: cool before leak test | Change 3 only: leave pressure alone | All three | Idea: 3.10 stretch on everything | Idea: wall limit 0.048 | Wall limit 0.048 on top of change 1 |
| Press scrap | Pieces x \$14.20 | 24367.2 | 13390.6 | 24367.2 | 19013.8 | 7483.4 | 46434 | 16983.2 | 13234.4 |
| Bond visual | Pieces x \$79.30 | 10309 | 10309 | 10309 | 10309 | 10309 | 10309 | 10309 | 10309 |
| Leak scrap | Pieces x \$88.50 | 53631 | 53631 | 19322.8 | 53631 | 19322.8 | 53631 | 53631 | 53631 |
| Profile and wrap rejects | Pieces x \$112.00 | 43792 | 19018.5 | 45272.3 | 44129.3 | 19908.6 | 19231 | 42349.7 | 19018.5 |
| Scrap cost, six months |   | 132099 | 96349.1 | 99271.3 | 127083 | 57023.8 | 129605 | 123273 | 96192.9 |
| Saved against today, six months |   | 0 | 35750.1 | 32827.9 | 5016.06 | 75075.4 | 2494.17 | 8826.31 | 35906.3 |
| Saved a year | Six months doubled | 0 | 71500.1 | 65655.8 | 10032.1 | 150151 | 4988.33 | 17652.6 | 71812.5 |
| Rounded, as quoted in the memo | Nearest \$1,000 | 0 | 72000 | 66000 | 10000 | 150000 | 5000 | 18000 | 72000 |
| Cross-check: saved a year if shipments, not bonded quantity, are held at today's number | Also credits forming and building fewer parts to ship the same 11,077 | 0 | 76836.7 | 72147.8 | 11102.8 | 157280 | -3267.45 | 19325.4 | 77145.4 |
| Scrap pieces avoided a year | Press, leak and fold, six months doubled | 0 | 1988.38 | 748.893 | 747.976 | 3579.82 | -2669.41 | 1065.76 | 2010.38 |
| Scaling used above |   |   |   |   |   |   |   |   |   |
| Profile: actual ÷ fitted | Makes the fitted curve reproduce today's 327 | 0.9689 |   |   |   |   |   |   |   |
| Wrap reject rate | Actual, today | 0.0056 |   |   |   |   |   |   |   |
| Three changes added up, a year | Compare with all three run together | 147188 |   |   |   |   |   |   |   |
| Difference from overlap, a year | Together less added up | 2962.75 |   |   |   |   |   |   |   |
| Why the total is not the plain sum: parts rescued at leak test go on to fold, where some are lost again unless change 1 has fixed the profile, and balloons rescued on diameter can still be thrown out for wall. "All three" reruns every balloon with all the changes on. |   |   |   |   |   |   |   |   |   |
| How far could these numbers be out? |   |   |   |   |   |   |   |   |   |
| Change | What is varied | Low, \$ a year | High, \$ a year |   |   |   |   |   |   |
| Change 2: cooling | True leak rate at either end of its 95% range | 57759.8 | 72183.6 |   |   |   |   |   |   |
| Change 1: stretch | Every wall lands 1% heavier or 1% lighter than calculated (largest miss in the nine OQ runs was 1%). Run separately on Unit\_data; fixed values. | 55000 | 82000 |   |   |   |   |   |   |

**Sheet: 1\_Stretch**

| Change 1: set axial stretch by tubing lot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Why walls go thin or thick, and the setting for each lot. Tubing sizes are the averages of the 10 receiving readings (Tubing\_readings). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same plastic, different shape: wall = (OD² − ID²) ÷ (2 × balloon diameter × stretch). Turn it round and the stretch that gives a 0.056 mm wall on a 6.00 mm balloon is (OD² − ID²) ÷ 0.672. Round to 0.01 and stay inside the qualified 2.85 to 3.15. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tubing lot | OD mean, mm | ID mean, mm | OD² − ID² | Wall predicted at 3.00, mm | Wall measured at 3.00, mm | Stretch calculated | Stretch to set (2.85 to 3.15) | Wall expected at that setting, mm | Balloons formed | Thin scrap today | Heavy scrap today | Profile scrap today | Thin scrap, change 1 | Heavy scrap, change 1 | Wall at 3.10, mm |
| T26-0311 | 1.8044 | 1.1005 | 2.0448 | 0.0568 | 0.0566 | 3.0428 | 3.04 | 0.0561 | 1200 | 0 | 0 | 17 | 0 | 0 | 0.0547 |
| T26-0318 | 1.7756 | 1.1221 | 1.8936 | 0.0526 | 0.0526 | 2.8179 | 2.85 | 0.0554 | 1200 | 132 | 0 | 0 | 2 | 0 | 0.0509 |
| T26-0402 | 1.815 | 1.0904 | 2.1053 | 0.0585 | 0.0584 | 3.1328 | 3.13 | 0.0561 | 1200 | 0 | 42 | 62 | 1 | 0 | 0.0565 |
| T26-0427 | 1.7989 | 1.1023 | 2.021 | 0.0561 | 0.0559 | 3.0074 | 3.01 | 0.056 | 1200 | 0 | 1 | 9 | 0 | 0 | 0.0541 |
| T26-0511 | 1.774 | 1.1237 | 1.8844 | 0.0523 | 0.0524 | 2.8041 | 2.85 | 0.0551 | 1200 | 174 | 0 | 0 | 5 | 0 | 0.0507 |
| T26-0519 | 1.8021 | 1.0989 | 2.04 | 0.0567 | 0.0566 | 3.0357 | 3.04 | 0.0559 | 1200 | 0 | 1 | 19 | 1 | 0 | 0.0548 |
| T26-0608 | 1.8199 | 1.0834 | 2.1383 | 0.0594 | 0.0594 | 3.182 | 3.15 | 0.0566 | 1200 | 0 | 129 | 112 | 0 | 1 | 0.0575 |
| T26-0622 | 1.7767 | 1.1215 | 1.8989 | 0.0527 | 0.0529 | 2.8257 | 2.85 | 0.0555 | 1200 | 75 | 0 | 0 | 0 | 0 | 0.0512 |
| T26-0714 | 1.7968 | 1.0972 | 2.0246 | 0.0562 | 0.0559 | 3.0129 | 3.01 | 0.0561 | 1200 | 0 | 0 | 8 | 0 | 0 | 0.0541 |
| T26-0729 | 1.8221 | 1.092 | 2.1276 | 0.0591 | 0.0591 | 3.166 | 3.15 | 0.0563 | 1200 | 0 | 89 | 85 | 0 | 0 | 0.0572 |
| T26-0811 | 1.7749 | 1.1216 | 1.8923 | 0.0526 | 0.0526 | 2.8159 | 2.85 | 0.0553 | 1200 | 142 | 0 | 1 | 2 | 0 | 0.0509 |
| T26-0826 | 1.8012 | 1.1037 | 2.0262 | 0.0563 | 0.0564 | 3.0151 | 3.02 | 0.0559 | 1200 | 0 | 1 | 14 | 0 | 1 | 0.0545 |
| Total |   |   |   |   |   |   |   |   | 14400 | 523 | 263 | 327 | 11 | 2 |   |
| Does stretch really move the wall this way? Check against the 2024 qualification runs (OQ-2291, tubing 1.800 / 1.101 mm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Blow, bar | Stretch | OD mean, mm | Wall measured, mm | Wall predicted, mm | Measured ÷ predicted − 1 | Burst measured, atm | Burst predicted from wall (2026 line), atm |   |   |   |   |   |   |   |
| 1 | 31 | 3 | 5.996 | 0.056 | 0.0564 | -0.0065 | 21.5 | 21.9397 |   |   |   |   |   |   |   |
| 2 | 29 | 2.85 | 5.811 | 0.0607 | 0.0612 | -0.0085 | 24.6 | 23.6762 |   |   |   |   |   |   |   |
| 3 | 33 | 2.85 | 6.194 | 0.0575 | 0.0574 | 0.0011 | 21.7 | 22.4939 |   |   |   |   |   |   |   |
| 4 | 29 | 3.15 | 5.8 | 0.0555 | 0.0555 | 0.0001 | 22.4 | 21.755 |   |   |   |   |   |   |   |
| 5 | 33 | 3.15 | 6.197 | 0.0517 | 0.0519 | -0.0046 | 19.7 | 20.351 |   |   |   |   |   |   |   |
| 6 | 31 | 2.85 | 5.99 | 0.0588 | 0.0594 | -0.01 | 22.8 | 22.9742 |   |   |   |   |   |   |   |
| 7 | 31 | 3.15 | 5.987 | 0.0536 | 0.0538 | -0.003 | 21.3 | 21.053 |   |   |   |   |   |   |   |
| 8 | 29 | 3 | 5.796 | 0.0584 | 0.0583 | 0.0015 | 24.2 | 22.8264 |   |   |   |   |   |   |   |
| 9 | 33 | 3 | 6.196 | 0.0548 | 0.0545 | 0.0047 | 20.5 | 21.4963 |   |   |   |   |   |   |   |
| Read-across: the wall formula holds within about 1% on all nine runs. At the production pressure of 31 bar (runs 1, 6, 7) diameter did not move with stretch, so change 1 and change 3 do not fight each other. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit of the evidence: production ran at 3.00 all six months, so the benefit is calculated, not yet seen on the line. The qualification used one tubing lot near the middle of the drawing. That is why the first light, nominal and heavy lots should be run as confirmation lots. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Balloons from tubing at the very edges of the drawing would come out between 0.0516 and 0.0612 mm at a fixed 3.00 stretch: the tubing tolerance alone uses up the whole balloon tolerance (0.051 to 0.061). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Possible later step: aiming at 0.055 mm instead of the drawing center of 0.056 would remove more profile rejects, worth roughly another \$8,000 a year by the same method. Not recommended until the confirmation lots have shown the wall lands where calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 2\_Leak\_cooling**

| Change 2: let trays cool before the leak test |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Minutes are from the tray's oven-out scan to the first test of each assembly. Nothing in WI-4030 step 6.1 says how long "allow to cool" is. |   |   |   |   |   |   |   |   |
| From, min | To, min | Assemblies | Failed first test | First-test fail rate | Scrapped in the end | Scrap rate | Average decay of parts that passed, psi | Mid-point, min |
| 0 | 5 | 80 | 77 | 0.9625 | 73 | 0.9125 | 0.2207 | 2.5 |
| 5 | 10 | 628 | 404 | 0.6433 | 290 | 0.4618 | 0.217 | 7.5 |
| 10 | 15 | 1427 | 179 | 0.1254 | 68 | 0.0477 | 0.1963 | 12.5 |
| 15 | 20 | 1644 | 33 | 0.0201 | 29 | 0.0176 | 0.1603 | 17.5 |
| 20 | 25 | 1626 | 34 | 0.0209 | 34 | 0.0209 | 0.1293 | 22.5 |
| 25 | 30 | 1139 | 13 | 0.0114 | 12 | 0.0105 | 0.1138 | 27.5 |
| 30 | 40 | 972 | 20 | 0.0206 | 20 | 0.0206 | 0.0991 | 35 |
| 40 | 50 | 1233 | 21 | 0.017 | 20 | 0.0162 | 0.0904 | 45 |
| 50 | 60 | 1029 | 14 | 0.0136 | 13 | 0.0126 | 0.087 | 55 |
| 60 | 70 | 1083 | 19 | 0.0175 | 19 | 0.0175 | 0.0848 | 65 |
| 70 | 95 | 1213 | 28 | 0.0231 | 28 | 0.0231 | 0.0856 | 82.5 |
| Total |   | 12074 | 842 | 0.0697 | 606 | 0.0502 |   |   |
| Is it the tester, or the cooling? |   |   |   |   |   |   |   |   |
| Tester | All parts: tested | All parts: first-test fail rate | Cooled 30 min or more: tested | Cooled 30 min or more: first-test fail rate | Under 10 min: first-test fail rate | Average wait, min |   |   |
| LT-1 | 6459 | 0.0957 | 1380 | 0.0123 | 0.6758 | 26.5013 |   |   |
| LT-2 | 5615 | 0.0399 | 4150 | 0.0205 | 0.6967 | 45.9732 |   |   |
| LT-1 looks worse only because it is fed trays straight from the oven. |   |   |   |   |   |   |   |   |
| How many of the 606 scrapped parts did not leak? Three looks at it |   |   |   |   |   |   |   |   |
| Step | How | Value |   |   |   |   |   |   |
| Parts first tested at or after the cooling time | Unit\_data, cooling time from Savings | 5530 |   |   |   |   |   |   |
| of which scrapped for leak | Unit\_data | 100 |   |   |   |   |   |   |
| True leak rate | Scrapped ÷ tested, cooled parts only | 0.0181 |   |   |   |   |   |   |
| 95% range, low | Wilson interval | 0.0149 |   |   |   |   |   |   |
| 95% range, high | Wilson interval | 0.0219 |   |   |   |   |   |   |
| Leak scrap today | Unit\_data | 606 |   |   |   |   |   |   |
| Look 1: good parts scrapped, from cooled trays | Today less true rate x all parts tested. Used in Savings. | 387.664 |   |   |   |   |   |   |
| Look 2: good parts scrapped, from the teardown log | Share with no leak found x 606 | 434.3 |   |   |   |   |   |   |
| Look 3: scrap above the true rate, parts first tested under 15 min | Scrapped under 15 min less true rate x parts tested under 15 min | 392.392 |   |   |   |   |   |   |
| Teardown log: bubble test on 60 scrapped parts against how warm they were |   |   |   |   |   |   |   |   |
| Finding | Share of 60 | Parts | First tested under 12 min | 12 min or later |   |   |   |   |
| No leak found | 0.7167 | 43 | 43 | 0 |   |   |   |   |
| Bubbles, bond (either end) | 0.2333 | 14 | 2 | 12 |   |   |   |   |
| Bubbles, balloon body | 0.05 | 3 | 0 | 3 |   |   |   |   |
| Total | 1 | 60 | 45 | 15 |   |   |   |   |
| Would more laser energy help? True leaks on cooled parts, by energy |   |   |   |   |   |   |   |   |
| Energy band | Proximal: tested | Proximal: leak rate | Distal: tested | Distal: leak rate |   |   |   |   |
| Lowest fifth | 1143 | 0.0131 | 1110 | 0.0225 |   |   |   |   |
| 2 | 1159 | 0.0216 | 1242 | 0.0201 |   |   |   |   |
| 3 | 1155 | 0.0182 | 1000 | 0.012 |   |   |   |   |
| 4 | 1042 | 0.0144 | 1084 | 0.0175 |   |   |   |   |
| Highest fifth | 1031 | 0.0233 | 1094 | 0.0174 |   |   |   |   |
| Highest energy used, J |   | 12.41 |   | 9.89 |   |   |   |   |
| Average plus 8%, J (above anything run) |   | 12.7402 |   | 10.1521 |   |   |   |   |
| Bonder | Cooled parts tested | True leaks | Leak rate |   |   |   |   |   |
| LB-1 | 2124 | 45 | 0.0212 |   |   |   |   |   |
| LB-2 | 3406 | 55 | 0.0161 |   |   |   |   |   |
| The LB-1 / LB-2 gap is within chance (Fisher exact test, p = 0.18). |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: 3\_Check\_piece**

| Change 3: stop changing the pressure after every check piece |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| WI-4030 step 3.4 as written against leaving the pressure at 31.0 bar. |   |   |   |   |   |   |   |
| Group | Shift | Pressure moved? | Lots | Balloons | Diameter scrap | Diameter scrap rate | Diameter spread (SD), mm |
| Days, by the book | D | Y | 54 | 8100 | 432 | 0.0533 | 0.0421 |
| Nights, pressure left alone | N | N | 34 | 5100 | 36 | 0.0071 | 0.0306 |
| Nights by the book, 17 Aug to 2 Sep | N | Y | 8 | 1200 | 61 | 0.0508 | 0.0402 |
| Same crews: when nights followed the step, their diameter scrap went from 0.7% to 5.1%, the same as days. The spread grew by about 1.4 times, which is what you get when each random wobble is "corrected" by an equal amount the other way. |   |   |   |   |   |   |   |
| If the pressure had stayed at 31.0 bar all along | Actual diameter scrap | Scrap at 31.0 bar | Fewer pieces |   |   |   |   |
| Days | 432 | 64 | 368 |   |   |   |   |
| Nights | 97 | 48 | 49 |   |   |   |   |
| Total | 529 | 112 | 417 |   |   |   |   |
| Each diameter is restated at 31.0 bar using 0.01 mm per 0.1 bar (the WI figure; the log gives the same slope). Method checked: it predicts 0.7% for nights that really did leave it alone, and they had 0.7%. |   |   |   |   |   |   |   |
| Proposed rule |   |   |   |   |   |   |   |
| 1. Start every lot at 31.0 bar and leave it there. Keep measuring every tenth piece and record it. |   |   |   |   |   |   |   |
| 2. If a check piece is between 5.94 and 6.06 mm, do nothing. |   |   |   |   |   |   |   |
| 3. If it is outside, measure the next five pieces and average them. |   |   |   |   |   |   |   |
| 4. Only if that average is more than 0.04 mm from 6.00, move the pressure once by 0.1 bar for each 0.01 mm the average is off, and log it. Stay inside 29.0 to 33.0 bar. |   |   |   |   |   |   |   |
| Testing the rule | Result | How |   |   |   |   |   |
| Check pieces May to October | 1440 | Unit\_data |   |   |   |   |   |
| Would have fallen outside 5.94 to 6.06 at 31.0 bar | 54 | Unit\_data, about one lot in two gets one extra look |   |   |   |   |   |
| Pressure moves the rule would have made | 0 | Replayed on all 96 lots at 31.0 bar; fixed value |   |   |   |   |   |
| If the press really shifts 0.06 mm: chance each check piece trips the rule | 0.5 | Normal curve, spread 0.030 mm |   |   |   |   |   |
| and that the five-piece average then confirms it | 0.932 | so a real shift is caught in about 20 pieces on average |   |   |   |   |   |
| No drift was found inside lots or between molds in six months, so the pressure rarely needs moving. |   |   |   |   |   |   |   |

**Sheet: BF3\_and\_nights**

| Is it BF-3? Is it nights? Comparing like with like |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The four light tubing lots went mostly to BF-3 on nights. Compared on the same tubing, the difference goes away. |   |   |   |   |   |   |   |   |   |   |   |
| Press or shift | Balloons formed | Scrap rate, as the board shows it | Thin wall rate, as quoted | Balloons from light tubing | Share from light tubing | Thin wall rate on light tubing | Thin wall on all other tubing | Scrap: light tubing | Scrap: nominal tubing | Scrap: heavy tubing | Scrap rate at the same tubing mix |
| BF-1 | 4950 | 0.1044 | 0.0127 | 600 | 0.1212 | 0.105 | 0 | 0.18 | 0.0703 | 0.1467 | 0.126 |
| BF-2 | 4200 | 0.1121 | 0.0212 | 600 | 0.1429 | 0.1483 | 0 | 0.2117 | 0.0676 | 0.1422 | 0.1343 |
| BF-3 | 5250 | 0.1387 | 0.0707 | 3600 | 0.6857 | 0.1031 | 0 | 0.1544 | 0.0547 | 0.1456 | 0.1106 |
| D | 8100 | 0.1212 | 0.0148 | 1200 | 0.1481 | 0.1 | 0 | 0.1792 | 0.0808 | 0.1473 | 0.1302 |
| N | 6300 | 0.1165 | 0.064 | 3600 | 0.5714 | 0.1119 | 0 | 0.16 | 0.0449 | 0.1267 | 0.1037 |
| Light lots: T26-0318, T26-0511, T26-0622, T26-0811. Heavy lots: T26-0402, T26-0608, T26-0729. Five nominal lots make up the rest. Same tubing mix = 4,800 light, 6,000 nominal, 3,600 heavy, the actual line total. |   |   |   |   |   |   |   |   |   |   |   |
| OQ-2291 agrees: on one tubing lot the three presses made walls of 0.0564, 0.0563 and 0.0564 mm. |   |   |   |   |   |   |   |   |   |   |   |
| The BF-3 rebuild in dollars |   |   |   |   |   |   |   |   |   |   |   |
| Quote (A. Henry, 3 Nov) | 86400 |   |   |   |   |   |   |   |   |   |   |
| All BF-3 press scrap, a year | 20675.2 |   |   |   |   |   |   |   |   |   |   |
| Payback if the rebuild removed every reject, years | 4.1789 |   |   |   |   |   |   |   |   |   |   |
| Retraining nights in dollars |   |   |   |   |   |   |   |   |   |   |   |
| Extra diameter scrap, six months, if the unadjusted night lots ran by the book | 223 |   |   |   |   |   |   |   |   |   |   |
| Extra cost, a year | 6333.2 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wall\_limit**

| Should the thin limit move from 0.051 to 0.048 mm? |   |   |   |
|---|---|---|---|
| Straight-line fit of burst pressure on wall, 480 lot release balloons plus the 12 in V. Ramirez's look. |   |   |   |
| Fit | Value |   |   |
| Intercept, atm | 1.2493 |   |   |
| Slope, atm per mm | 369.471 |   |   |
| Scatter around the line, atm | 0.8739 |   |   |
| Label rated burst, atm | 18 |   |   |
| Wall, mm | Expected burst, atm | Chance one balloon bursts below 18 atm | Chance a 5-piece lot sample has a failure |
| 0.048 | 18.9839 | 0.1301 | 0.5019 |
| 0.049 | 19.3534 | 0.0607 | 0.269 |
| 0.05 | 19.7229 | 0.0243 | 0.1159 |
| 0.051 | 20.0923 | 0.0083 | 0.041 |
| 0.053 | 20.8313 | 0.0006 | 0.003 |
| 0.056 | 21.9397 | 0 | 0 |
| What the September look covered |   |   |   |
| Balloons tested | 12 |   |   |
| Thinnest tested, mm | 0.0501 |   |   |
| Thickest tested, mm | 0.0509 |   |   |
| Lowest burst, atm | 18.7 |   |   |
| Thin scrap, six months | 523 |   |   |
| of which 0.0480 to 0.0499 mm: none burst tested | 128 |   |   |
| What 12 passes out of 12 proves, at 95% confidence: at least this share would pass | 0.7791 |   |   |
| The 0.051 mm limit is on the customer drawing (CP-6040 rev D). It is Corvanta's to change, not ours. After change 1 almost no balloon is in this range, so the question goes away (see Savings, last column). |   |   |   |

**Sheet: Thread\_answers**

| Each idea in the thread, and the number behind the answer |   |   |   |   |   |
|---|---|---|---|---|---|
| Who | Idea | Answer | Key number | What it is | Sheet |
| A. Henry | Rebuild BF-3, \$86,400 | No | 0.1106 | BF-3 press scrap at the same tubing mix (BF-1 12.6%, BF-2 13.4%) | BF3\_and\_nights |
| A. Henry | Retrain nights | No | 6333.2 | Added cost a year if nights go by the book | BF3\_and\_nights |
| M. Brown | Close IA-26-31 | Yes, by changing step 3.4 | 0.0508 | Night diameter scrap when they followed the step, against 0.7% when they did not | 3\_Check\_piece |
| R. Ellis | Leave the pressure alone | Yes, with a written limit | 10000 | Saved a year | 3\_Check\_piece |
| K. Young | Laser energy up 8% | No | 0.7167 | Share of torn-down leak scrap with no leak | 2\_Leak\_cooling |
| K. Young | Replace LB-1 | No | 0.0212 | LB-1 true leak rate on cooled parts (LB-2 1.6%, gap within chance) | 2\_Leak\_cooling |
| V. Ramirez | Wall limit down to 0.048 | No | 0.1301 | Chance a 0.048 mm balloon bursts below 18 atm | Wall\_limit |
| V. Ramirez | Run everything at 3.10 | No, set it by tubing lot | 2332 | Thin wall scrap in six months at 3.10 (523 today) | Savings |
| A. Burns | Tubing is fine | Yes, and it is still the cause | 7 | Lots off-center enough to cause wall scrap, all inside the drawing | 1\_Stretch |

**Sheet: Retest\_list**

| Assemblies leak tested more than twice |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| WI-4030 step 6.2 allows one retest. Quality needs to decide what to do about the ones that shipped. |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Forming lot | Tray | Tester | Min. oven-out to 1st test | Tests run | 1st decay, psi | Last decay, psi | Last result | Where it ended | Summary | Count |
| S410364 | BL260119 | TR2207 | LT-1 | 11.7 | 3 | 0.263 | 0.208 | PASS | SHIP | Tested more than twice | 76 |
| S410963 | BL260122 | TR2230 | LT-1 | 9.2 | 4 | 0.302 | 0.242 | PASS | SHIP | Passed on the 3rd, 4th or 5th try | 37 |
| S411447 | BL260126 | TR2248 | LT-1 | 3.9 | 5 | 0.34 | 0.21 | PASS | SHIP | of which shipped | 36 |
| S412376 | BL260132 | TR2278 | LT-1 | 7.7 | 4 | 0.27 | 0.245 | PASS | SHIP |   |   |
| S412641 | BL260133 | TR2288 | LT-1 | 5.3 | 5 | 0.274 | 0.233 | PASS | SHIP | Yellow: first tested 28 min out of the oven, so warmth does not explain the early fails. Look at this one first. |   |
| S412870 | BL260135 | TR2296 | LT-1 | 7.6 | 3 | 0.293 | 0.224 | PASS | SHIP |   |   |
| S412982 | BL260135 | TR2300 | LT-1 | 7.9 | 4 | 0.293 | 0.242 | PASS | SHIP |   |   |
| S413144 | BL260136 | TR2306 | LT-1 | 8.6 | 3 | 0.311 | 0.246 | PASS | SHIP |   |   |
| S413985 | BL260142 | TR2338 | LT-1 | 9.8 | 3 | 0.255 | 0.228 | PASS | SHIP |   |   |
| S414191 | BL260143 | TR2345 | LT-1 | 28.4 | 3 | 0.289 | 0.238 | PASS | SHIP |   |   |
| S414845 | BL260147 | TR2370 | LT-1 | 9.2 | 4 | 0.257 | 0.246 | PASS | SHIP |   |   |
| S415147 | BL260149 | TR2380 | LT-1 | 6 | 3 | 0.267 | 0.229 | PASS | SHIP |   |   |
| S415194 | BL260150 | TR2382 | LT-1 | 9.5 | 3 | 0.269 | 0.244 | PASS | SHIP |   |   |
| S415994 | BL260155 | TR2411 | LT-1 | 8.2 | 3 | 0.273 | 0.249 | PASS | SHIP |   |   |
| S416134 | BL260156 | TR2416 | LT-2 | 9.2 | 5 | 0.297 | 0.219 | PASS | SHIP |   |   |
| S416165 | BL260156 | TR2417 | LT-2 | 7.8 | 4 | 0.294 | 0.239 | PASS | SHIP |   |   |
| S416409 | BL260158 | TR2426 | LT-1 | 11.3 | 4 | 0.281 | 0.213 | PASS | SHIP |   |   |
| S417464 | BL260164 | TR2463 | LT-1 | 7.2 | 4 | 0.299 | 0.235 | PASS | SHIP |   |   |
| S418104 | BL260168 | TR2485 | LT-1 | 4.6 | 3 | 0.274 | 0.237 | PASS | SHIP |   |   |
| S418215 | BL260169 | TR2490 | LT-1 | 7.3 | 3 | 0.289 | 0.243 | PASS | SHIP |   |   |
| S418885 | BL260174 | TR2513 | LT-1 | 6.3 | 5 | 0.32 | 0.246 | PASS | SHIP |   |   |
| S419332 | BL260176 | TR2527 | LT-1 | 8.8 | 4 | 0.269 | 0.228 | PASS | SHIP |   |   |
| S419476 | BL260177 | TR2532 | LT-1 | 6.6 | 5 | 0.289 | 0.236 | PASS | SHIP |   |   |
| S419846 | BL260180 | TR2544 | LT-1 | 8.1 | 4 | 0.306 | 0.215 | PASS | SHIP |   |   |
| S419870 | BL260180 | TR2545 | LT-1 | 9.3 | 3 | 0.306 | 0.225 | PASS | SHIP |   |   |
| S420337 | BL260183 | TR2563 | LT-1 | 6.6 | 3 | 0.267 | 0.204 | PASS | SHIP |   |   |
| S420338 | BL260183 | TR2563 | LT-1 | 9 | 4 | 0.307 | 0.25 | PASS | SHIP |   |   |
| S421613 | BL260191 | TR2609 | LT-1 | 8.9 | 4 | 0.271 | 0.187 | PASS | SHIP |   |   |
| S422435 | BL260196 | TR2637 | LT-1 | 11.2 | 4 | 0.261 | 0.174 | PASS | SHIP |   |   |
| S422479 | BL260197 | TR2639 | LT-1 | 7.5 | 3 | 0.252 | 0.232 | PASS | SHIP |   |   |
| S422664 | BL260198 | TR2646 | LT-2 | 9.2 | 3 | 0.283 | 0.226 | PASS | SHIP |   |   |
| S422762 | BL260199 | TR2650 | LT-1 | 10.4 | 3 | 0.331 | 0.237 | PASS | SHIP |   |   |
| S424027 | BL260207 | TR2696 | LT-1 | 8.2 | 4 | 0.282 | 0.248 | PASS | SHIP |   |   |
| S424110 | BL260207 | TR2699 | LT-1 | 10.3 | 3 | 0.255 | 0.215 | PASS | SHIP |   |   |
| S424419 | BL260209 | TR2711 | LT-2 | 10 | 3 | 0.282 | 0.238 | PASS | SHIP |   |   |
| S424747 | BL260211 | TR2723 | LT-1 | 5.3 | 5 | 0.381 | 0.229 | PASS | SHIP |   |   |
| S410543 | BL260120 | TR2214 | LT-1 | 6 | 5 | 0.317 | 0.257 | FAIL | LEAK |   |   |
| S410562 | BL260120 | TR2214 | LT-1 | 23.1 | 5 | 0.947 | 0.938 | FAIL | LEAK |   |   |
| S410701 | BL260121 | TR2220 | LT-1 | 3.2 | 5 | 0.411 | 0.336 | FAIL | LEAK |   |   |
| S410785 | BL260121 | TR2223 | LT-1 | 7.6 | 5 | 0.346 | 0.297 | FAIL | LEAK |   |   |
| S410962 | BL260122 | TR2230 | LT-1 | 4.8 | 5 | 0.701 | 0.557 | FAIL | LEAK |   |   |
| S411383 | BL260125 | TR2245 | LT-2 | 52.8 | 5 | 1.159 | 1.125 | FAIL | LEAK |   |   |
| S411757 | BL260128 | TR2258 | LT-1 | 5.4 | 5 | 0.956 | 0.882 | FAIL | LEAK |   |   |
| S411971 | BL260129 | TR2265 | LT-2 | 8.8 | 5 | 0.308 | 0.271 | FAIL | LEAK |   |   |
| S412677 | BL260133 | TR2289 | LT-1 | 17 | 5 | 0.324 | 0.293 | FAIL | LEAK |   |   |
| S413150 | BL260137 | TR2307 | LT-1 | 3.9 | 5 | 0.405 | 0.298 | FAIL | LEAK |   |   |
| S413305 | BL260138 | TR2313 | LT-1 | 7.5 | 5 | 0.309 | 0.255 | FAIL | LEAK |   |   |
| S414101 | BL260143 | TR2342 | LT-1 | 24.4 | 5 | 0.626 | 0.608 | FAIL | LEAK |   |   |
| S414443 | BL260145 | TR2356 | LT-1 | 4 | 5 | 0.35 | 0.266 | FAIL | LEAK |   |   |
| S414782 | BL260147 | TR2367 | LT-1 | 23.2 | 5 | 0.985 | 0.93 | FAIL | LEAK |   |   |
| S415589 | BL260152 | TR2396 | LT-1 | 6.1 | 5 | 1.57 | 1.545 | FAIL | LEAK |   |   |
| S415683 | BL260153 | TR2399 | LT-2 | 79.1 | 5 | 1.04 | 1.069 | FAIL | LEAK |   |   |
| S415778 | BL260153 | TR2403 | LT-1 | 7.2 | 5 | 0.314 | 0.262 | FAIL | LEAK |   |   |
| S415787 | BL260154 | TR2404 | LT-2 | 6.4 | 5 | 0.37 | 0.261 | FAIL | LEAK |   |   |
| S415814 | BL260154 | TR2405 | LT-2 | 4.3 | 5 | 0.435 | 0.299 | FAIL | LEAK |   |   |
| S415876 | BL260154 | TR2407 | LT-2 | 4 | 5 | 0.445 | 0.278 | FAIL | LEAK |   |   |
| S416329 | BL260157 | TR2422 | LT-2 | 61.6 | 5 | 0.528 | 0.532 | FAIL | LEAK |   |   |

… (19 more rows in the original file)

**Sheet: Lots**

| Forming lot | Month | Tubing lot | Press | Shift | Lot start | Pressure moved? | Formed ex setup | Press scrap | Diameter scrap | Thin wall | Heavy wall | Bonded | Leak scrap | Profile scrap | Shipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BL260118 | 2026-05 | T26-0311 | BF-1 | D | 2026-05-04 07:14 | Y | 150 | 12 | 9 | 0 | 0 | 133 | 5 | 3 | 123 |
| BL260119 | 2026-05 | T26-0311 | BF-1 | N | 2026-05-05 19:22 | N | 150 | 3 | 0 | 0 | 0 | 142 | 4 | 3 | 133 |
| BL260120 | 2026-05 | T26-0311 | BF-2 | D | 2026-05-06 07:29 | Y | 150 | 13 | 8 | 0 | 0 | 132 | 8 | 1 | 121 |
| BL260121 | 2026-05 | T26-0311 | BF-2 | D | 2026-05-07 07:07 | Y | 150 | 9 | 5 | 0 | 0 | 136 | 11 | 1 | 123 |
| BL260122 | 2026-05 | T26-0311 | BF-3 | N | 2026-05-11 18:40 | N | 150 | 8 | 2 | 0 | 0 | 137 | 11 | 3 | 121 |
| BL260123 | 2026-05 | T26-0311 | BF-2 | N | 2026-05-12 18:41 | N | 150 | 9 | 1 | 0 | 0 | 136 | 4 | 0 | 130 |
| BL260124 | 2026-05 | T26-0311 | BF-1 | D | 2026-05-13 07:05 | Y | 150 | 11 | 6 | 0 | 0 | 134 | 8 | 3 | 123 |
| BL260125 | 2026-05 | T26-0318 | BF-3 | N | 2026-05-15 18:59 | N | 150 | 28 | 1 | 22 | 0 | 117 | 7 | 0 | 110 |
| BL260126 | 2026-05 | T26-0318 | BF-3 | N | 2026-05-18 19:10 | N | 150 | 24 | 0 | 19 | 0 | 121 | 6 | 0 | 111 |
| BL260127 | 2026-05 | T26-0318 | BF-3 | N | 2026-05-19 19:18 | N | 150 | 24 | 1 | 20 | 0 | 121 | 4 | 0 | 116 |
| BL260128 | 2026-05 | T26-0311 | BF-1 | D | 2026-05-20 07:01 | Y | 150 | 20 | 15 | 0 | 0 | 125 | 7 | 3 | 114 |
| BL260129 | 2026-05 | T26-0318 | BF-3 | N | 2026-05-22 19:04 | N | 150 | 20 | 0 | 14 | 0 | 125 | 3 | 0 | 121 |
| BL260130 | 2026-05 | T26-0318 | BF-3 | D | 2026-05-26 07:23 | Y | 150 | 22 | 6 | 13 | 0 | 123 | 9 | 0 | 114 |
| BL260131 | 2026-05 | T26-0318 | BF-1 | N | 2026-05-27 18:51 | N | 150 | 23 | 3 | 17 | 0 | 122 | 4 | 0 | 113 |
| BL260132 | 2026-05 | T26-0318 | BF-3 | N | 2026-05-29 19:02 | N | 150 | 14 | 0 | 10 | 0 | 131 | 7 | 0 | 117 |
| BL260133 | 2026-06 | T26-0402 | BF-2 | D | 2026-06-01 07:02 | Y | 150 | 7 | 5 | 0 | 1 | 138 | 12 | 6 | 118 |
| BL260134 | 2026-06 | T26-0402 | BF-1 | D | 2026-06-02 07:10 | Y | 150 | 24 | 13 | 0 | 7 | 121 | 13 | 12 | 95 |
| BL260135 | 2026-06 | T26-0402 | BF-1 | D | 2026-06-03 07:02 | Y | 150 | 12 | 4 | 0 | 0 | 133 | 8 | 7 | 117 |
| BL260136 | 2026-06 | T26-0402 | BF-2 | D | 2026-06-05 06:49 | Y | 150 | 18 | 12 | 0 | 3 | 127 | 4 | 8 | 115 |
| BL260137 | 2026-06 | T26-0402 | BF-1 | D | 2026-06-08 07:04 | Y | 150 | 15 | 9 | 0 | 3 | 130 | 5 | 9 | 114 |
| BL260138 | 2026-06 | T26-0318 | BF-2 | D | 2026-06-09 07:06 | Y | 150 | 29 | 8 | 17 | 0 | 116 | 10 | 0 | 103 |
| BL260139 | 2026-06 | T26-0402 | BF-2 | D | 2026-06-11 07:23 | Y | 150 | 18 | 7 | 0 | 8 | 127 | 7 | 10 | 108 |
| BL260140 | 2026-06 | T26-0427 | BF-2 | N | 2026-06-12 19:21 | N | 150 | 8 | 1 | 0 | 0 | 137 | 7 | 0 | 126 |
| BL260141 | 2026-06 | T26-0402 | BF-3 | N | 2026-06-15 19:13 | N | 150 | 15 | 0 | 0 | 13 | 130 | 4 | 6 | 118 |
| BL260142 | 2026-06 | T26-0427 | BF-1 | D | 2026-06-17 07:01 | Y | 150 | 14 | 11 | 0 | 1 | 131 | 6 | 2 | 118 |
| BL260143 | 2026-06 | T26-0427 | BF-2 | D | 2026-06-18 06:46 | Y | 150 | 14 | 8 | 0 | 0 | 131 | 11 | 1 | 117 |
| BL260144 | 2026-06 | T26-0427 | BF-1 | N | 2026-06-19 19:12 | N | 150 | 5 | 0 | 0 | 0 | 140 | 9 | 1 | 126 |
| BL260145 | 2026-06 | T26-0427 | BF-1 | D | 2026-06-22 07:13 | Y | 150 | 13 | 8 | 0 | 0 | 132 | 5 | 0 | 125 |
| BL260146 | 2026-06 | T26-0402 | BF-3 | D | 2026-06-24 06:59 | Y | 150 | 22 | 10 | 0 | 7 | 123 | 2 | 4 | 117 |
| BL260147 | 2026-06 | T26-0427 | BF-1 | D | 2026-06-25 07:22 | Y | 150 | 16 | 10 | 0 | 0 | 129 | 8 | 1 | 119 |
| BL260148 | 2026-06 | T26-0511 | BF-3 | N | 2026-06-26 18:56 | N | 150 | 40 | 3 | 34 | 0 | 105 | 2 | 0 | 102 |
| BL260149 | 2026-06 | T26-0511 | BF-2 | D | 2026-06-30 06:44 | Y | 150 | 36 | 9 | 21 | 0 | 109 | 4 | 0 | 103 |
| BL260150 | 2026-07 | T26-0427 | BF-3 | N | 2026-07-01 18:42 | N | 150 | 8 | 1 | 0 | 0 | 137 | 8 | 4 | 123 |
| BL260151 | 2026-07 | T26-0511 | BF-3 | N | 2026-07-02 18:49 | N | 150 | 22 | 1 | 18 | 0 | 123 | 5 | 0 | 117 |
| BL260152 | 2026-07 | T26-0427 | BF-2 | D | 2026-07-06 07:21 | Y | 150 | 13 | 10 | 0 | 0 | 132 | 10 | 0 | 120 |
| BL260153 | 2026-07 | T26-0511 | BF-3 | N | 2026-07-08 18:45 | N | 150 | 16 | 2 | 12 | 0 | 129 | 8 | 0 | 120 |
| BL260154 | 2026-07 | T26-0511 | BF-2 | N | 2026-07-09 19:12 | N | 150 | 24 | 1 | 19 | 0 | 121 | 11 | 0 | 108 |
| BL260155 | 2026-07 | T26-0519 | BF-2 | D | 2026-07-10 06:53 | Y | 150 | 5 | 3 | 0 | 0 | 140 | 7 | 3 | 129 |
| BL260156 | 2026-07 | T26-0511 | BF-3 | N | 2026-07-14 18:37 | N | 150 | 30 | 2 | 23 | 0 | 115 | 5 | 0 | 109 |
| BL260157 | 2026-07 | T26-0519 | BF-2 | D | 2026-07-15 07:22 | Y | 150 | 19 | 15 | 0 | 0 | 126 | 8 | 3 | 113 |
| BL260158 | 2026-07 | T26-0511 | BF-3 | D | 2026-07-16 07:04 | Y | 150 | 38 | 16 | 18 | 0 | 107 | 9 | 0 | 95 |
| BL260159 | 2026-07 | T26-0519 | BF-1 | D | 2026-07-17 06:47 | Y | 150 | 16 | 9 | 0 | 1 | 129 | 8 | 1 | 120 |
| BL260160 | 2026-07 | T26-0511 | BF-3 | N | 2026-07-21 19:09 | N | 150 | 36 | 1 | 29 | 0 | 109 | 1 | 0 | 106 |
| BL260161 | 2026-07 | T26-0519 | BF-1 | D | 2026-07-22 06:47 | Y | 150 | 9 | 9 | 0 | 0 | 136 | 10 | 0 | 122 |
| BL260162 | 2026-07 | T26-0519 | BF-2 | N | 2026-07-23 19:12 | N | 150 | 2 | 0 | 0 | 0 | 143 | 5 | 5 | 132 |
| BL260163 | 2026-07 | T26-0608 | BF-3 | D | 2026-07-27 07:29 | Y | 150 | 23 | 7 | 0 | 12 | 122 | 3 | 15 | 101 |
| BL260164 | 2026-07 | T26-0608 | BF-2 | D | 2026-07-28 07:22 | Y | 150 | 29 | 5 | 0 | 21 | 116 | 10 | 11 | 92 |
| BL260165 | 2026-07 | T26-0608 | BF-2 | D | 2026-07-29 06:52 | Y | 150 | 30 | 4 | 0 | 21 | 115 | 3 | 16 | 95 |
| BL260166 | 2026-07 | T26-0519 | BF-3 | N | 2026-07-31 19:21 | N | 150 | 6 | 0 | 0 | 0 | 139 | 6 | 2 | 128 |
| BL260167 | 2026-08 | T26-0608 | BF-1 | D | 2026-08-03 06:53 | Y | 150 | 25 | 10 | 0 | 9 | 120 | 8 | 16 | 96 |
| BL260168 | 2026-08 | T26-0608 | BF-2 | D | 2026-08-04 07:26 | Y | 150 | 19 | 6 | 0 | 11 | 126 | 5 | 13 | 107 |
| BL260169 | 2026-08 | T26-0519 | BF-1 | N | 2026-08-05 19:19 | N | 150 | 3 | 0 | 0 | 0 | 142 | 4 | 4 | 133 |
| BL260170 | 2026-08 | T26-0519 | BF-1 | D | 2026-08-07 07:24 | Y | 150 | 7 | 5 | 0 | 0 | 138 | 7 | 1 | 128 |
| BL260171 | 2026-08 | T26-0608 | BF-3 | N | 2026-08-10 18:56 | N | 150 | 29 | 2 | 0 | 23 | 116 | 6 | 11 | 96 |
| BL260172 | 2026-08 | T26-0608 | BF-1 | D | 2026-08-11 07:20 | Y | 150 | 28 | 5 | 0 | 20 | 117 | 4 | 17 | 94 |
| BL260173 | 2026-08 | T26-0608 | BF-1 | D | 2026-08-13 07:11 | Y | 150 | 30 | 16 | 0 | 12 | 115 | 8 | 13 | 93 |
| BL260174 | 2026-08 | T26-0622 | BF-1 | D | 2026-08-14 07:17 | Y | 150 | 21 | 7 | 9 | 0 | 124 | 10 | 0 | 111 |
| BL260175 | 2026-08 | T26-0622 | BF-3 | N | 2026-08-17 19:03 | Y | 150 | 22 | 11 | 6 | 0 | 123 | 4 | 0 | 117 |
| BL260176 | 2026-08 | T26-0622 | BF-1 | N | 2026-08-18 19:14 | Y | 150 | 34 | 17 | 14 | 0 | 111 | 3 | 0 | 104 |

… (38 more rows in the original file)

**Sheet: Unit\_data**

| Serial | Forming lot | Month lot was formed | Press | Shift | Tubing lot | Cycle | Check piece | Blow pressure, bar | Pressure moved in this lot? | OD, mm | Double wall, mm | Press code | Tray | Bonder | Prox energy, J |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S410200 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 1 |   | 31 | Y | 6.078 | 0.0562 | SU |   |   |   |
| S410201 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 2 |   | 31 | Y | 5.887 | 0.057 | SU |   |   |   |
| S410202 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 3 |   | 31 | Y | 5.978 | 0.0656 | SU |   |   |   |
| S410203 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 4 |   | 31 | Y | 5.952 | 0.0553 | SU |   |   |   |
| S410204 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 5 |   | 31 | Y | 5.899 | 0.0576 | SU |   |   |   |
| S410205 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 6 |   | 31 | Y | 5.976 | 0.0562 | OK | TR2201 | LB-2 | 11.81 |
| S410206 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 7 |   | 31 | Y | 5.994 | 0.0562 | OK | TR2201 | LB-2 | 11.76 |
| S410207 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 8 |   | 31 | Y | 6.02 | 0.0574 | OK | TR2201 | LB-2 | 11.8 |
| S410208 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 9 |   | 31 | Y | 5.991 | 0.0598 | OK | TR2201 | LB-2 | 11.92 |
| S410209 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 10 |   | 31 | Y | 5.992 | 0.0577 | OK | TR2201 | LB-2 | 11.99 |
| S410210 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 11 |   | 31 | Y | 6.012 | 0.0566 | OK | TR2201 | LB-2 | 11.68 |
| S410211 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 12 |   | 31 | Y | 5.997 | 0.0552 | OK | TR2201 | LB-2 | 11.96 |
| S410212 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 13 |   | 31 | Y | 6.029 | 0.0565 | OK | TR2201 | LB-2 | 11.68 |
| S410213 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 14 |   | 31 | Y | 5.993 | 0.0559 | OK | TR2201 | LB-2 | 11.73 |
| S410214 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 15 | Y | 31 | Y | 5.974 | 0.0595 | OK | TR2201 | LB-2 | 11.57 |
| S410215 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 16 |   | 31.3 | Y | 6.022 | 0.0568 | OK | TR2201 | LB-2 | 11.71 |
| S410216 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 17 |   | 31.3 | Y | 6.037 | 0.0561 | OK | TR2201 | LB-2 | 11.85 |
| S410217 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 18 |   | 31.3 | Y | 6.057 | 0.0572 | OK | TR2201 | LB-2 | 11.66 |
| S410218 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 19 |   | 31.3 | Y | 6.037 | 0.0561 | OK | TR2201 | LB-2 | 11.96 |
| S410219 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 20 |   | 31.3 | Y | 5.958 | 0.0579 | OK | TR2201 | LB-2 | 11.74 |
| S410220 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 21 |   | 31.3 | Y | 6.024 | 0.0583 | OK | TR2201 | LB-2 | 11.72 |
| S410221 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 22 |   | 31.3 | Y | 6.096 | 0.0578 | OD-H |   |   |   |
| S410222 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 23 |   | 31.3 | Y | 6.067 | 0.053 | OK | TR2201 | LB-2 | 12.1 |
| S410223 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 24 |   | 31.3 | Y | 6.007 | 0.0569 | OK | TR2201 | LB-2 | 11.83 |
| S410224 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 25 | Y | 31.3 | Y | 6.028 | 0.058 | OK | TR2201 | LB-2 | 11.86 |
| S410225 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 26 |   | 31 | Y | 6.034 | 0.0579 | OK | TR2201 | LB-2 | 11.82 |
| S410226 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 27 |   | 31 | Y | 5.96 | 0.0555 | OK | TR2201 | LB-2 | 11.46 |
| S410227 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 28 |   | 31 | Y | 5.987 | 0.0573 | V1 |   |   |   |
| S410228 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 29 |   | 31 | Y | 5.973 | 0.057 | OK | TR2201 | LB-2 | 11.93 |
| S410229 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 30 |   | 31 | Y | 6.056 | 0.0568 | OK | TR2201 | LB-2 | 11.85 |
| S410230 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 31 |   | 31 | Y | 5.991 | 0.0565 | OK | TR2201 | LB-2 | 11.84 |
| S410231 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 32 |   | 31 | Y | 6.024 | 0.0548 | OK | TR2201 | LB-2 | 11.91 |
| S410232 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 33 |   | 31 | Y | 6.024 | 0.0563 | OK | TR2202 | LB-2 | 11.9 |
| S410233 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 34 |   | 31 | Y | 5.927 | 0.056 | OK | TR2202 | LB-2 | 11.79 |
| S410234 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 35 | Y | 31 | Y | 6.015 | 0.0541 | OK |   |   |   |
| S410235 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 36 |   | 30.9 | Y | 5.974 | 0.0551 | V3 |   |   |   |
| S410236 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 37 |   | 30.9 | Y | 6.005 | 0.0573 | OK | TR2202 | LB-2 | 11.88 |
| S410237 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 38 |   | 30.9 | Y | 6.039 | 0.057 | OK | TR2202 | LB-2 | 11.81 |
| S410238 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 39 |   | 30.9 | Y | 6.007 | 0.056 | OK | TR2202 | LB-2 | 11.78 |
| S410239 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 40 |   | 30.9 | Y | 5.983 | 0.0578 | OK | TR2202 | LB-2 | 11.95 |
| S410240 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 41 |   | 30.9 | Y | 6.027 | 0.0568 | OK | TR2202 | LB-2 | 11.99 |
| S410241 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 42 |   | 30.9 | Y | 6.009 | 0.0554 | OK | TR2202 | LB-2 | 11.72 |
| S410242 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 43 |   | 30.9 | Y | 5.976 | 0.059 | OK | TR2202 | LB-2 | 11.9 |
| S410243 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 44 |   | 30.9 | Y | 6.001 | 0.0553 | OK | TR2202 | LB-2 | 11.78 |
| S410244 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 45 | Y | 30.9 | Y | 5.958 | 0.0558 | OK | TR2202 | LB-2 | 11.89 |
| S410245 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 46 |   | 31.3 | Y | 6.001 | 0.0572 | OK | TR2202 | LB-2 | 11.55 |
| S410246 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 47 |   | 31.3 | Y | 6.049 | 0.0593 | OK | TR2202 | LB-2 | 11.96 |
| S410247 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 48 |   | 31.3 | Y | 6.03 | 0.0548 | OK | TR2202 | LB-2 | 11.71 |
| S410248 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 49 |   | 31.3 | Y | 6.046 | 0.0546 | OK | TR2202 | LB-2 | 12 |
| S410249 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 50 |   | 31.3 | Y | 6.064 | 0.0599 | OK | TR2202 | LB-2 | 11.69 |
| S410250 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 51 |   | 31.3 | Y | 6.012 | 0.0607 | OK | TR2202 | LB-2 | 11.77 |
| S410251 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 52 |   | 31.3 | Y | 6.027 | 0.0542 | OK | TR2202 | LB-2 | 12.01 |
| S410252 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 53 |   | 31.3 | Y | 6.027 | 0.0569 | OK | TR2202 | LB-2 | 11.77 |
| S410253 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 54 |   | 31.3 | Y | 6.031 | 0.0569 | OK | TR2202 | LB-2 | 12.14 |
| S410254 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 55 | Y | 31.3 | Y | 6.026 | 0.0575 | OK | TR2202 | LB-2 | 11.98 |
| S410255 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 56 |   | 31 | Y | 6.02 | 0.0574 | OK | TR2202 | LB-2 | 11.92 |
| S410256 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 57 |   | 31 | Y | 5.999 | 0.0539 | OK | TR2202 | LB-2 | 12.16 |
| S410257 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 58 |   | 31 | Y | 6.011 | 0.0567 | OK | TR2202 | LB-2 | 11.66 |
| S410258 | BL260118 | 2026-05 | BF-1 | D | T26-0311 | 59 |   | 31 | Y | 6.026 | 0.0564 | OK | TR2202 | LB-2 | 11.55 |

… (14,821 more rows and more columns in the original file)

… (3 more sheets in the original file: Burst\_data, Tubing\_readings, Teardown\_data)
