# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Tarryall\_cooler\_estimate.xlsx

[Open the file](output/Tarryall_cooler_estimate.xlsx) · Excel workbook, 140 KB

**Sheet: Summary**

| Tarryall RFQ 2631: cooler family estimate |   |   |   |   |   |
|---|---|---|---|---|---|
| Sand Creek Rotational Molding. For J. Fuller, October 21, 2026. Every figure here is a link; change rates and choices on Inputs. |   |   |   |   |   |
| 1. Cost and price per unit |   |   |   |   |   |
|   | TO-35 | TO-55 | TO-75 | Mix average |   |
| Factory cost | 157.032 | 170.427 | 186.129 | 167.23 |   |
| Price to quote (target profit) | 199 | 215 | 235 | 211.375 |   |
| Tarryall target | 168 | 194 | 224 | 187.719 |   |
| Over target | 0.1845 | 0.1082 | 0.0491 | 0.126 |   |
| Lowest price Joe can sign | 188 | 204 | 223 | 200.219 |   |
| Profit if we took their target | -0.0375 | 0.0249 | 0.0777 | 0.0112 |   |
| Year-one profit after start-up, at quoted prices |   |   |   | 127602 | 9.4% of sales |
| Year-one profit after start-up, at their targets |   |   |   | -23797.6 | -2.0% of sales |
| 2. Molds and fixtures |   |   |   |   |   |
| Molds | 14 | Auglaize |   |   | 3 sets TO-35, 3 sets TO-55, 1 set TO-75 |
| Bill to Tarryall, molds, fixtures, spiders, first articles | 196718 |   |   |   |   |
| Over their \$160,000 | 36717.5 |   |   |   |   |
| 3. How we run it |   |   |   |   |   |
| Good units a week, second shift, Monday to Friday | 142.786 |   |   |   |   |
| Good units a week with a Saturday | 171.343 |   |   |   |   |
| Brian's plan: coolers a week | 61.3262 |   |   |   |   |
| Brian's plan: Plains Ag loads short a week | 8.4056 |   |   |   |   |
| 4. People |   |   |   |   |   |
| On second shift | 4 |   |   |   |   |
| New hires | 6 |   |   |   |   |
| New arm crew on the floor | 2027-03-01 |   |   |   |   |
| Second shift starts | 2027-03-29 |   |   |   |   |
| 5. April 30 and after |   |   |   |   |   |
|   | TO-35 | TO-55 | TO-75 | Total |   |
| Due April 30 | 350 | 400 | 150 | 900 |   |
| Ready April 30 (no April Saturdays in the plan) | 224.031 | 224.031 | 0 | 448.062 |   |
| On schedule from the release of | 2027-08-31 | 2027-08-31 | 2027-09-30 | 2027-08-31 |   |
| If tooling is ordered October 28: ready April 30 |   |   |   | 588.278 |   |
| With Ningbo molds: ready April 30 |   |   |   | 117.37 |   |
| Checks |   |   |   |   |   |
| April 30 total agrees, Calendar against Schedule | OK |   |   |   |   |
| What\_If base agrees with Cost\_Price | OK |   |   |   |   |
| Year-one quantity is 6,400 | OK |   |   |   |   |
| Wall keeps the low reading at .125 or better | OK |   |   |   |   |
| TO-35 + TO-75 arm is inside both limits | OK |   |   |   |   |
| Every release met from September 30 on | OK |   |   |   |   |

**Sheet: Inputs**

| Inputs: rates, times, prices, dates and choices |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue on yellow = typed value. Change it here and every other tab follows. The only other typed numbers are the comparison cases and job counts, in blue on their own tabs. |   |   |   |   |   |   |
| A. Plan choices (ours to change) |   |   |   |   |   |   |
| Item | Value / TO-35 | TO-55 | TO-75 | Unit | Source | Note |
| Nominal wall we set the shot for | 0.16 |   |   | in | Wall\_Weight tab | Lowest that keeps the thinnest reading at or above .125 |
| Mold sets to buy (1 set = 1 body + 1 lid) | 3 | 3 | 1 | sets | Tooling tab | 3/3/1 = 14 molds, the most Auglaize ships together |
| Mold supplier for the plan (1 = Auglaize, 2 = Ningbo Haoyi) | 1 |   |   |   | Tooling and Schedule tabs | Drives tooling cost and dates |
| Cooler arms on second shift | 3 |   |   | arms | Cycle tab | Two faces per arm. Change only between 2 and 3 |
| Tooling order, deposit and CAD released | 2026-11-09 |   |   |   | Tarryall RFQ 2631 sec. 6 | Their planned PO date |
| Early case: tooling-only order signed | 2026-10-28 |   |   |   | Tarryall RFQ 2631 sec. 6, last line | Assumed: the day after their October 27 board review |
| Post the second-shift jobs | 2026-10-26 |   |   |   | Recommendation |   |
| First Saturday counted in the plan | 2027-05-01 |   |   |   | Recommendation | April Saturdays are held back as our cushion |
| Last Saturday counted in the plan | 2027-09-25 |   |   |   | Recommendation | Skips long weekends. The September ones are for TO-75 |
| First day TO-75 goes on the arms | 2027-04-28 |   |   |   | Tarryall RFQ 2631 sec. 3 | Stores want TO-55, then TO-35. Set to the production start date to launch all three |
| Weeks TO-55 holds three faces after TO-75 starts | 2 |   |   | weeks | Judgment | After that TO-35 and TO-55 take turns with the third face |
| Signed-off people on second shift | 4 |   |   | people | People tab | PS-07 needs three in the building; the fourth covers absence |
| Round quoted price up to the nearest | 1 |   |   | \$ | Judgment |   |
| B. Customer: demand, targets, limits |   |   |   |   |   |   |
| Item | Value / TO-35 | TO-55 | TO-75 | Unit | Source | Note |
| Target price, each, FOB Denver | 168 | 194 | 224 | \$ | Tarryall RFQ 2631 sec. 4 |   |
| Their budget for molds, fixtures and first articles | 160000 |   |   | \$ | Tarryall RFQ 2631 sec. 4 |   |
| Thinnest reading accepted at any point | 0.125 |   |   | in | Tarryall RFQ 2631 sec. 5; drawing note 2 | A minimum, not a nominal. Going thinner means about ten weeks of retest |
| Wall the CAD weights were run at | 0.125 |   |   | in | TO-3500 mass properties |   |
| Color split (Slate, Sage, Sand) | 0.5 | 0.3 | 0.2 | share | Tarryall RFQ 2631 sec. 2 | Columns B, C, D are colors on this row |
| Quantity due, release 1 | 350 | 400 | 150 | 2027-04-30 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 2 | 235 | 240 | 85 | 2027-05-31 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 3 | 255 | 255 | 90 | 2027-06-30 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 4 | 255 | 255 | 90 | 2027-07-30 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 5 | 235 | 240 | 85 | 2027-08-31 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 6 | 200 | 205 | 75 | 2027-09-30 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 7 | 195 | 190 | 75 | 2027-10-29 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 8 | 210 | 215 | 75 | 2027-11-30 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 9 | 190 | 185 | 65 | 2027-12-30 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 10 | 160 | 160 | 60 | 2028-01-31 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 11 | 180 | 175 | 65 | 2028-02-29 | Tarryall RFQ 2631 sec. 2 |   |
| Quantity due, release 12 | 235 | 180 | 85 | 2028-03-31 | Tarryall RFQ 2631 sec. 2 |   |
| C. Part data at the CAD wall |   |   |   |   |   |   |
| Item | Value / TO-35 | TO-55 | TO-75 | Unit | Source | Note |
| Body plastic weight | 10.83 | 14 | 16.87 | lb | TO-3500 mass properties, 10/6/26 |   |
| Lid plastic weight | 4.31 | 5.45 | 6.55 | lb | TO-3500 mass properties, 10/6/26 |   |
| Body plastic volume | 320.4 | 414.3 | 499.1 | cu in | TO-3500 mass properties, 10/6/26 |   |
| Lid plastic volume | 127.7 | 161.3 | 193.7 | cu in | TO-3500 mass properties, 10/6/26 |   |
| Body foam cavity | 2496.3 | 3265.9 | 3959.5 | cu in | TO-3500 mass properties, 10/6/26 | Shrinks as the wall gets thicker |
| Lid foam cavity | 815.7 | 1059.5 | 1295.7 | cu in | TO-3500 mass properties, 10/6/26 |   |
| Foam density in place | 2.2 |   |   | lb/cu ft | Drawing note 3 |   |
| D. Wall survey, lowest single readings |   |   |   |   |   |   |
| Item | Value / TO-35 | TO-55 | TO-75 | Unit | Source | Note |
| HD-188 shot set for | 0.188 |   |   | in | UT wall survey, 7/22/26 |   |
| HD-188 lowest reading | 0.148 |   |   | in | UT wall survey, core bottom edge | Parts 2 and 6 |
| HD-188 lowest reading away from the two core edges | 0.171 |   |   | in | UT wall survey, core bottom center | Used only for the radius idea |
| HD-140 shot set for | 0.14 |   |   | in | UT wall survey, 8/12/26 |   |
| HD-140 lowest reading | 0.111 |   |   | in | UT wall survey, core bottom edge | Parts 4 and 6 |
| HD-140 lowest reading away from the two core edges | 0.128 |   |   | in | UT wall survey, core bottom center |   |
| E. C1 run log and machine |   |   |   |   |   |   |
| Item | Value / TO-35 | TO-55 | TO-75 | Unit | Source | Note |
| HD-140 nominal wall | 0.14 |   |   | in | C1 run log, averages Jul 6-Oct 9, 2026 | 95 loads, dual wall, cast aluminum |
| HD-140 cook | 19.627 |   |   | min | C1 run log, averages Jul 6-Oct 9, 2026 |   |
| HD-140 cool to demold | 22.048 |   |   | min | C1 run log, averages Jul 6-Oct 9, 2026 |   |
| HD-188 nominal wall | 0.1875 |   |   | in | C1 run log, averages Jul 6-Oct 9, 2026 | 86 loads, dual wall, cast aluminum |
| HD-188 cook | 23.276 |   |   | min | C1 run log, averages Jul 6-Oct 9, 2026 |   |

… (155 more rows in the original file)

**Sheet: Cost\_Price**

| Factory cost, quoted price and profit |   |   |   |   |   |
|---|---|---|---|---|---|
| Per good unit shipped, at full rate. Molding is the same for every size because each set uses one face for one turn. |   |   |   |   |   |
| 1. Cost of one second shift on C1 |   |   |   |   |   |
|   | \$/h loaded | People | \$/shift |   | How |
| Arm operators | 51.1 | 2 | 817.6 |   | (wage + shift premium) x 1.28 + overhead |
| Lead | 57.5 | 1 | 460 |   | Charged in full to the turret |
| C1 machine | 71 |   | 568 |   |   |
| One shift |   |   | 1845.6 |   |   |
| Good units per shift that runs |   |   | 29.3414 |   |   |
| Foam technician, \$/h loaded, nights | 52.7 |   |   |   |   |
| Finishing and assembly, \$/h loaded, days | 45.98 |   |   |   |   |
| 2. Factory cost per unit |   |   |   |   |   |
|   | TO-35 | TO-55 | TO-75 | Mix average | How |
| Resin | 30.0469 | 38.6005 | 46.4794 | 36.2231 | Charge weight, with molding and foam rejects. No regrind credit |
| Foam | 9.1653 | 11.9775 | 14.5575 | 11.1942 |   |
| Hardware, carton and pallet | 25.9633 | 27.5878 | 31.4041 | 27.4987 |   |
| Molding: turret, arm crew and lead | 62.9008 | 62.9008 | 62.9008 | 62.9008 | Includes flash trim |
| Foam labor | 9.1723 | 9.1723 | 9.1723 | 9.1723 | Standard time / 85% utilization |
| Assembly and pack labor | 19.7837 | 20.1885 | 21.6147 | 20.2405 | Standard time / 85% utilization |
| FACTORY COST | 157.032 | 170.427 | 186.129 | 167.23 |   |
| Selling and administration | 17.2735 | 18.747 | 20.4742 | 18.3953 |   |
| Full cost | 174.306 | 189.174 | 206.603 | 185.625 |   |
| 3. Price against target |   |   |   |   |   |
|   | TO-35 | TO-55 | TO-75 | Mix average | How |
| Price for target profit | 198.075 | 214.971 | 234.776 | 210.937 | 12% of price |
| PRICE TO QUOTE | 199 | 215 | 235 | 211.375 | Rounded up to the dollar |
| Tarryall target | 168 | 194 | 224 | 187.719 |   |
| Over target, \$ | 31 | 21 | 11 | 23.6562 |   |
| Over target, % | 0.1845 | 0.1082 | 0.0491 | 0.126 |   |
| Lowest price Joe can sign | 188 | 204 | 223 | 200.219 | 7% of price. Below this goes to the board |
| Lowest price against target | 0.119 | 0.0515 | -0.0045 | 0.0666 |   |
| Profit if we took their target | -0.0375 | 0.0249 | 0.0777 | 0.0112 |   |
| 4. Year one |   |   |   |   |   |
|   | TO-35 | TO-55 | TO-75 | Total | How |
| Units | 2700 | 2700 | 1000 | 6400 |   |
| Sales at quoted price | 537300 | 580500 | 235000 | 1352800 |   |
| Full cost | 470626 | 510771 | 206603 | 1,187,999.51 |   |
| Profit before start-up | 66674.3 | 69729.1 | 28397.1 | 164800 |   |
| Start-up cost (section 5) |   |   |   | 37198.1 |   |
| Profit after start-up, quoted prices |   |   |   | 127602 | 9.4% of sales |
| Same, at the lowest prices Joe can sign |   |   |   | 56202.4 | 4.4% of sales |
| Same, at their targets |   |   |   | -23797.6 | -2.0% of sales |
| 5. One-time start-up cost (not in the unit cost) |   |   |   |   |   |
|   | Quantity | \$ each |   | Cost | How |
| Training, three arm operators and one foam technician | 480 | 31.76 |   | 15244.8 | Hours x wage and fringe |
| Output lost in the first five weeks | 6.4 | 1845.6 |   | 11811.8 | Shift-equivalents x cost of a shift |
| Saturday overtime premium | 19 | 533.76 |   | 10141.4 | Saturdays in the plan x half-time on four people |
| Start-up cost |   |   |   | 37198.1 | \$5.81 a unit over year one |
| Second shifts needed for 6,400 units | 230.512 |   |   |   |   |
| Shifts in the plan through March 28, 2028 | 277 |   |   |   | The spare shifts mostly fall after October. Run four nights a week then, or sell the fifth. Paying an idle crew would cost about \$1,100 a night in wages and fringe. Profit above assumes we do not |

**Sheet: Tooling**

| Molds, fixtures and what we bill Tarryall |   |   |   |   |   |
|---|---|---|---|---|---|
| Tooling is invoiced separately at our cost plus 5 percent. Tarryall owns it and it stays here. |   |   |   |   |   |
| 1. The plan |   |   |   |   |   |
|   | TO-35 | TO-55 | TO-75 | Total | Note |
| Molds (bodies + lids) | 6 | 6 | 2 | 14 |   |
| Auglaize mold price | 56852 | 65148 | 31500 | 153500 |   |
| Ningbo mold price | 31050 | 35910 | 15500 | 82460 |   |
| What we bill | Auglaize | Ningbo | Plan |   | Note |
| Molds | 153500 | 82460 | 153500 |   |   |
| Freight | 2900 | 6200 | 2900 |   |   |
| Duty and tariff | 0 | 0 | 0 |   | Ningbo leaves this to the buyer. Shown at the Inputs rate; no rate in the folder |
| Foam fixtures, body and lid pair per model | 20100 | 20100 | 20100 |   |   |
| Quick-change spiders | 5300 | 5300 | 5300 |   | Billed to Tarryall, as Halvorsen's was theirs. If Joe keeps them ours, the bill drops by this plus 5% |
| Sampling and first articles | 5550 | 5550 | 5550 |   |   |
| Our cost | 187350 | 119610 | 187350 |   |   |
| Added 5 percent | 9367.5 | 5980.5 | 9367.5 |   |   |
| BILL TO TARRYALL | 196718 | 125590 | 196718 |   |   |
| Over (under) their \$160,000 | 36717.5 | -34409.5 | 36717.5 |   |   |
| Duty rate at which Ningbo stops being cheaper |   | 0.8215 |   |   |   |
| 2. How many sets? (Auglaize, production start per the Schedule tab) |   |   |   |   |   |
|   | 10 molds (2/2/1) | 12 molds (2/3/1) | 14 molds (3/3/1) |   | Note |
| TO-35 sets | 2 | 2 | 3 |   |   |
| TO-55 sets | 2 | 3 | 3 |   |   |
| TO-75 sets | 1 | 1 | 1 |   |   |
| Faces turning | 5 | 6 | 6 |   |   |
| Bill to Tarryall | 158918 | 179103 | 196718 |   |   |
| Over (under) budget | -1082.5 | 19102.7 | 36717.5 |   |   |
| Good units a week, Monday to Friday | 118.988 | 142.786 | 142.786 |   |   |
| Ready April 30, no Saturdays | 373.385 | 448.062 | 448.062 |   |   |
| Most units by March 31, 2028, no Saturdays | 5916.1 | 7099.32 | 7099.32 |   |   |
| Most TO-35 by March 31, 2028, no Saturdays | 2366.44 | 2366.44 | 3549.66 |   | Need 2,700. With 14 molds the third face can go to either size; shown with TO-55 at two faces |
| Enough for year one without Saturdays? | No | No | Yes |   | 10 molds is short overall, and its empty face needs a counterweight. 12 is short on TO-35 even with the planned Saturdays, or on TO-55 if split the other way |
| Cash: Auglaize wants 50% with the order and 50% before shipment (about February 26). Bill Tarryall the second half on the same day. |   |   |   |   |   |

**Sheet: Schedule**

| Dates and April 30 quantity, case by case |   |   |   |   |   |
|---|---|---|---|---|---|
| Every case uses our own launch curve and no Saturdays. The Calendar and Releases tabs run the plan day by day. |   |   |   |   |   |
|   | PLAN | Tooling order October 28 | Ningbo molds | Plan, molds inside \$160,000 (10) | Brian: arm 3, days |
| Mold supplier (1 Auglaize, 2 Ningbo) | 1 | 1 | 2 | 1 | 1 |
| Tooling order, deposit, CAD released | 2026-11-09 | 2026-10-28 | 2026-11-09 | 2026-11-09 | 2026-11-09 |
| Molds leave the mold shop | 2027-02-26 | 2027-02-15 | 2027-02-17 | 2027-02-26 | 2027-02-26 |
| Molds on our dock | 2027-03-04 | 2027-02-19 | 2027-03-24 | 2027-03-04 | 2027-03-04 |
| First-article parts measured | 2027-03-18 | 2027-03-05 | 2027-04-07 | 2027-03-18 | 2027-03-18 |
| In Tarryall's hands | 2027-03-19 | 2027-03-08 | 2027-04-08 | 2027-03-19 | 2027-03-19 |
| Approved | 2027-03-26 | 2027-03-15 | 2027-04-15 | 2027-03-26 | 2027-03-26 |
| Molds ready for production | 2027-03-29 | 2027-03-16 | 2027-04-16 | 2027-03-29 | 2027-03-29 |
| Jobs posted | 2026-10-26 | 2026-10-26 | 2026-10-26 | 2026-10-26 | n/a |
| New people on the floor (a Monday) | 2027-03-01 | 2027-03-01 | 2027-03-01 | 2027-03-01 | n/a |
| Crew signed off and ready | 2027-03-22 | 2027-03-22 | 2027-03-22 | 2027-03-22 | n/a |
| PRODUCTION STARTS (later of the two) | 2027-03-29 | 2027-03-22 | 2027-04-16 | 2027-03-29 | 2027-03-29 |
| What sets the date | Molds | Crew | Molds | Molds | Molds |
| Last day to post the jobs and not delay this | 2026-11-08 | 2026-10-23 | 2026-11-26 | 2026-11-08 | n/a |
| Last molding day for April 30 | 2027-04-27 | 2027-04-27 | 2027-04-27 | 2027-04-27 | 2027-04-27 |
| Good units per shift at full rate | 28.5572 | 28.5572 | 28.5572 | 23.7977 | 12.2652 |
| Molding days that count for April 30, by launch week | PLAN | Order October 28 | Ningbo | 10 molds | Brian |
| Week 1 | 5 | 5 | 5 | 5 | 5 |
| Week 2 | 5 | 5 | 3 | 5 | 5 |
| Week 3 | 5 | 5 | 0 | 5 | 5 |
| Week 4 | 5 | 5 | 0 | 5 | 5 |
| Week 5 | 2 | 5 | 0 | 2 | 2 |
| Share of full rate, week 1 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 |
| Share of full rate, week 2 | 0.62 | 0.62 | 0.62 | 0.62 | 0.62 |
| Share of full rate, week 3 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 |
| Share of full rate, week 4 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 |
| Share of full rate, week 5 | 0.97 | 0.97 | 0.97 | 0.97 | 0.97 |
| Days after week 5 | 0 | 2 | 0 | 0 | 0 |
| Shift-equivalents at full rate | 15.69 | 20.6 | 4.11 | 15.69 | 15.69 |
| Due April 30 | 900 | 900 | 900 | 900 | 900 |
| READY APRIL 30, no Saturdays | 448.062 | 588.278 | 117.37 | 373.385 | 192.441 |
| Short of 900 | 451.938 | 311.722 | 782.63 | 526.615 | 707.558 |
| April Saturdays would add (our cushion, not promised) | 78.5323 | 106.233 | 30.5562 | 65.4436 | n/a |
| If molds set the date instead of crew |   | 702.507 |   |   |   |
| If first articles fail once, add about three working weeks (ten days to remake, one to deliver, five to approve). |   |   |   |   |   |
| Foam fixtures take 8 weeks and spiders 6. Order them with the molds; they must be here when the molds land. |   |   |   |   |   |
| Ningbo dates assume the shortest New Year closing and no customs delay. A two-week longer closing would leave nothing for April 30. |   |   |   |   |   |
| Brian's case makes fewer units and also shorts Plains Ag and Arvada every week (Cycle tab, section 3). |   |   |   |   |   |

**Sheet: Releases**

| Ready to ship against their schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Running totals. Plan: five nights a week from the production start, Saturdays only inside the dates on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Due date | Due |   |   |   | Ready |   |   |   | Ahead (behind) |   |   |   | On schedule? |
|   | TO-35 | TO-55 | TO-75 | Total | TO-35 | TO-55 | TO-75 | Total | TO-35 | TO-55 | TO-75 | Total |   |
| 2027-04-30 | 350 | 400 | 150 | 900 | 224.031 | 224.031 | 0 | 448.062 | -125.969 | -175.969 | -150 | -451.938 | No |
| 2027-05-31 | 585 | 640 | 235 | 1460 | 479.904 | 536.447 | 113.658 | 1130.01 | -105.096 | -103.553 | -121.342 | -329.992 | No |
| 2027-06-30 | 840 | 895 | 325 | 2060 | 784.514 | 850.576 | 237.405 | 1872.49 | -55.4864 | -44.4241 | -87.5946 | -187.505 | No |
| 2027-07-30 | 1095 | 1150 | 415 | 2660 | 1060.57 | 1145.67 | 351.634 | 2557.87 | -34.4336 | -4.3332 | -63.3658 | -102.133 | No |
| 2027-08-31 | 1330 | 1390 | 500 | 3220 | 1403.25 | 1469.31 | 484.901 | 3357.47 | 73.2526 | 79.3149 | -15.0989 | 137.469 | In total only |
| 2027-09-30 | 1530 | 1595 | 575 | 3700 | 1684.07 | 1735.85 | 594.37 | 4014.28 | 154.065 | 140.849 | 19.3703 | 314.284 | Yes |
| 2027-10-29 | 1725 | 1785 | 650 | 4160 | 1936.32 | 1983.34 | 694.32 | 4613.98 | 211.32 | 198.344 | 44.3204 | 453.985 | Yes |
| 2027-11-30 | 1935 | 2000 | 725 | 4660 | 2183.82 | 2235.6 | 794.271 | 5213.69 | 248.816 | 235.6 | 69.2706 | 553.686 | Yes |
| 2027-12-30 | 2125 | 2185 | 790 | 5100 | 2421.79 | 2473.58 | 889.461 | 5784.83 | 296.792 | 288.576 | 99.4612 | 684.83 | Yes |
| 2028-01-31 | 2285 | 2345 | 850 | 5480 | 2697.85 | 2744.87 | 998.931 | 6441.65 | 412.845 | 399.869 | 148.93 | 961.645 | Yes |
| 2028-02-29 | 2465 | 2520 | 915 | 5900 | 2935.82 | 2982.85 | 1094.12 | 7012.79 | 470.822 | 462.846 | 179.121 | 1112.79 | Yes |
| 2028-03-31 | 2700 | 2700 | 1000 | 6400 | 3202.36 | 3239.86 | 1198.83 | 7641.05 | 502.356 | 539.861 | 198.831 | 1241.05 | Yes |
| First release on schedule and every one after: |   |   |   |   |   |   |   |   | 2027-08-31 | 2027-08-31 | 2027-09-30 | 2027-08-31 |   |
| Ready is what the plan can make. Past October it runs ahead, so we drop to four nights a week rather than build stock. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Units due to finish on a weekend or holiday count on the next working day. So the May 31 line (Memorial Day) is what is ready by Friday, May 28. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The April 30 line has no Saturdays in it. April Saturdays are the cushion behind the number we promise. |   |   |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: People**

| People: how many, which jobs, when |   |   |   |   |   |
|---|---|---|---|---|---|
| Second shift runs four people. PS-07 will not let us light the oven with fewer than three signed off. |   |   |   |   |   |
| 1. Will enough people show up? |   |   |   |   |   |
|   | 4 signed off | 3 signed off |   |   | Note |
| Attendance | 0.93 | 0.93 |   |   |   |
| People on the shift | 4 | 3 |   |   |   |
| Chance everyone is there | 0.7481 | 0.8044 |   |   |   |
| Chance exactly one is out | 0.2252 | 0.1816 |   |   |   |
| Nights the oven is lit | 0.9733 | 0.8044 |   |   | With three people we would lose one night in five. Needs a backup lead for nights the lead is out |
| Used in the plan | 0.9733 |   |   |   |   |
| 2. Foam station |   |   |   |   |   |
|   | Mon-Fri week | With Saturday |   |   | Note |
| Good coolers per week | 142.786 | 171.343 |   |   |   |
| Foam, standard hours per week | 21.1238 | 25.3485 |   |   |   |
| Standard hours one person turns out per week | 31.62 | 31.62 |   |   |   |
| Foam technicians needed | 0.6681 | 0.8017 |   |   | One. Also covers the arms, so must be signed off on C1. Overtime covers Saturdays |
| Busiest body fixture, hours per night | 4.99 |   |   |   | Three sets of one model on the arms. One fixture pair per model is enough |
| 3. Finishing bench, day shift |   |   |   |   |   |
|   | Mon-Fri week | With Saturday |   |   | Note |
| Already booked, standard hours per week | 178 | 178 |   |   |   |
| Coolers, standard hours per week | 53.4266 | 64.1119 |   |   |   |
| People needed | 7.319 | 7.6569 |   |   |   |
| On the bench now | 6 | 6 |   |   |   |
| Add | 2 | 2 |   |   | Brian's one extra person is not enough |
| 4. Who and when |   |   |   |   |   |
| Job | Shift | How many | On the floor by | Ready to run | How we fill it |
| Second-shift lead | Second | 1 |   | 2027-03-29 | Move E-117 over from C1 days. Led nights in 2023-24; signed off on C1, foam and lockout. Not asked yet |
| Arm operator, nights | Second (train on days) | 2 | 2027-03-01 | 2027-03-22 | Hire. 15 working days beside a signed-off operator on days |
| Arm operator, to replace E-117 | Day | 1 | 2027-03-01 | 2027-03-22 | Hire. Until signed off, E-104 or E-122 stands in |
| Foam technician | Second (train on days) | 1 | 2027-03-01 | 2027-03-22 | Hire, or move E-129 (foam signed off) and hire for the bench. Needs C1, foam and lockout sign-off |
| Finishing and assembly | Day | 2 | 2027-03-29 | 2027-03-29 | Hire. No C1 sign-off needed |
| New hires in all |   | 6 |   |   |   |
| On second shift each night |   | 4 |   |   |   |
| First-article trials (molds on dock to parts, ten working days) fall before the new crew is signed off. Plan E-117, E-122 and E-131 or E-104 on overtime in the evenings; day shift has no spare turret time. |   |   |   |   |   |
| Only E-104 and E-117 hold all three sign-offs a lead needs. Sign E-131 off on foam by March so there is a backup lead. |   |   |   |   |   |
| The roster shows everyone on days, including maintenance. Agree an on-call fitter for nights with Sophia. |   |   |   |   |   |

**Sheet: Cycle**

| Turret cycle, capacity and Brian's arm 3 plan |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The three arms are on one turret. Nothing moves until the slowest of oven, cooler and service is done, so a slow arm slows all three. |   |   |   |   |   |   |
| 1. Cooler cook and cool times at our wall (straight line between HD-140 and HD-188) |   |   |   |   |   |   |
| Cook | 21.1634 | min |   |   |   |   |
| Cool to demold | 24.0185 | min |   |   |   |   |
| Service, two sets on the arm | 15 | min |   |   |   |   |
| Flash trim per arm | 4.2 | min |   |   |   |   |
| Share of time the turret is available | 0.9401 |   |   |   |   |   |
| 2. One full turn of the turret |   |   |   |   |   |   |
| Each index = longest of: oven arm cook, cooler arm cool, service arm + index time | Today: arm 3 open | Brian: coolers on arm 3, days | Second shift: 3 cooler arms | Second shift: 2 cooler arms | Back-test: HD-140 on arm 3 | Note |
| Arm 1 in the oven (arm 3 cooling, arm 2 in service) | 15.967 | 25.0185 | 25.0185 | 22.1634 | 23.048 |   |
| Arm 2 in the oven (arm 1 cooling, arm 3 in service) | 16.995 | 16.995 | 25.0185 | 25.0185 | 16.995 |   |
| Arm 3 in the oven (arm 2 cooling, arm 1 in service) | 15.493 | 22.1634 | 25.0185 | 25.0185 | 20.627 |   |
| Minutes per full turn | 48.455 | 64.1769 | 75.0556 | 72.2005 | 60.67 |   |
| Turret minutes per shift | 445 | 445 | 415 | 415 | 445 |   |
| Full turns per shift, after stops | 8.634 | 6.5189 | 5.1983 | 5.4038 | 6.8957 |   |
| Full turns per five-day week | 43.1702 | 32.5944 | 25.9913 | 27.0191 | 34.4785 | Log check: HD-140 weeks averaged 34 Plains Ag loads, arm-3-open weeks 43 |
| 3. What Brian's plan does to Plains Ag and Arvada |   |   |   |   |   |   |
|   | Plains Ag | Arvada |   |   |   | Note |
| Loads owed per week | 41 | 41 |   |   |   |   |
| Loads we can run with arm 3 open | 43.1702 | 43.1702 |   |   |   | Only about two loads a week of slack today |
| Loads we can run with coolers on arm 3 | 32.5944 | 32.5944 |   |   |   |   |
| Loads short per week | 8.4056 | 8.4056 |   |   |   |   |
| Pieces short per week | 16.8111 | 33.6222 |   |   |   | Plains Ag charges 2% of release value per week late |
| Full turns one Saturday shift adds | 6.0794 |   |   |   |   | Less than the shortfall, so every Saturday still leaves both behind |
| Good coolers per week his way | 61.3262 |   |   |   |   | Against the 90 in his email |
| Average coolers needed per week, year one | 123.077 |   |   |   |   |   |
| 4. Second-shift capacity |   |   |   |   |   |   |
|   | 3 cooler arms | 2 cooler arms | In the plan |   |   | Note |
| Faces (mold sets turning at once) | 6 | 4 | 6 |   |   |   |
| Full turns per shift | 5.1983 | 5.4038 | 5.1983 |   |   |   |
| Yield: molding x foam and assembly | 0.9407 | 0.9407 | 0.9407 |   |   |   |
| Good units per shift that runs | 29.3414 | 20.3345 | 29.3414 |   |   |   |
| Nights we can light the oven | 0.9733 | 0.9733 | 0.9733 |   |   | Attendance; see People tab |
| Good units per scheduled shift | 28.5572 | 19.791 | 28.5572 |   |   |   |
| Good units per week, Monday to Friday | 142.786 | 98.9549 | 142.786 |   |   | Two arms would not cover the 123 a week average |
| Good units per week with a Saturday | 171.343 | 118.746 | 171.343 |   |   |   |
| Arm crew load, service + trim | 0.7674 |   | Trim stays with arm crew |   |   |   |

**Sheet: Wall\_Weight**

| Wall, weight, powder and foam |   |   |   |   |   |
|---|---|---|---|---|---|
| Their .125 is the thinnest reading allowed. The CAD weights assume .125 everywhere, which we cannot mold. |   |   |   |   |   |
| 1. Nominal wall needed |   |   |   |   |   |
|   | HD-188 | HD-140 | Used |   |   |
| Lowest reading as a share of nominal | 0.7872 | 0.7929 | 0.7872 |   |   |
| Nominal wall needed for a .125 low reading | 0.1588 | 0.1577 | 0.1588 | in |   |
| Nominal wall used (Inputs) |   |   | 0.16 | in |   |
| Lowest reading we expect at that wall |   |   | 0.126 | in | Only about one thousandth over the limit. Confirm on first articles |
| Check |   |   | OK |   |   |
| If the two core edges had a bigger radius: nominal needed | 0.1374 | 0.1367 | 0.1374 | in | Idea for their designer, not in the quote. Needs a drawing change before molds are cut |
| 2. Weight and material per good molded unit |   |   |   |   |   |
|   | TO-35 | TO-55 | TO-75 | Unit | How |
| Plastic at CAD wall, body + lid | 15.14 | 19.45 | 23.42 | lb | Their report |
| Plastic at our wall | 19.3792 | 24.896 | 29.9776 | lb | Weight moves in step with wall |
| Heavier than their report by | 0.28 | 0.28 | 0.28 |   |   |
| Powder charge per set, with dust loss | 19.7668 | 25.3939 | 30.5772 | lb |   |
| Cavity taken up by the thicker wall | 125.468 | 161.168 | 193.984 | cu in | Skins grow into the cavity; the mold sets the outside |
| Foam cavity, body + lid | 3186.53 | 4164.23 | 5061.22 | cu in |   |
| Foam in place | 4.0569 | 5.3017 | 6.4437 | lb |   |
| Foam chemical used | 4.3815 | 5.7258 | 6.9592 | lb | Overpack, vents, head flush |
| 3. Resin by color and price |   |   |   |   |   |
|   | Slate | Sage | Sand | All | How |
| Powder for year one, with scrap | 81058.6 | 48635.2 | 32423.4 | 162117 | 6,400 units, plus molding and foam rejects |
| Each release | 20264.6 | 12158.8 | 8105.86 | 40529.3 | Slate is only just over the 20,000 lb break |
| Price | 1.39 | 1.47 | 1.47 | 1.43 | Average used for every model |
| All three releases on the racks at once |   |   |   | Fits | Against 60,000 lb free |

**Sheet: Arm\_Loads**

| Arm weight and balance for each pairing |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Limits: 1,500 lb on the arm, 250 lb between faces. One body and one lid of the same model per face. |   |   |   |   |   |   |   |
| Weight of one face: body mold + lid mold + powder |   |   |   |   |   |   |   |
|   | TO-35 | TO-55 | TO-75 |   |   |   |   |
| Auglaize | 395.767 | 505.394 | 635.577 |   |   |   |   |
| Ningbo Haoyi | 409.767 | 519.394 | 649.577 |   |   |   |   |
| Pairing on one spider | Auglaize total lb | Auglaize imbalance | Auglaize | Ningbo total lb | Ningbo imbalance | Ningbo | Note |
| TO-35 + TO-35 | 1141.53 | 0 | OK | 1169.53 | 0 | OK |   |
| TO-35 + TO-55 | 1251.16 | 109.627 | OK | 1279.16 | 109.627 | OK |   |
| TO-55 + TO-55 | 1360.79 | 0 | OK | 1388.79 | 0 | OK |   |
| TO-35 + TO-75 | 1381.34 | 239.81 | OK | 1409.34 | 239.81 | OK | Our pairing. Bolt about 50 lb of balance plate to the TO-35 face to open up the margin |
| TO-55 + TO-75 | 1490.97 | 130.183 | OK | 1518.97 | 130.183 | NO | 9 lb under the limit with Auglaize molds; over it with Ningbo |
| TO-75 + TO-75 | 1621.15 | 0 | NO | 1649.15 | 0 | NO | Too heavy from either shop. One TO-75 set per arm at most |
| Arm set-up in the plan |   |   |   |   |   |   |   |
| Through April 27: three TO-55 and three TO-35 sets, one of each on every arm. |   |   |   |   |   |   |   |
| From April 28: TO-75 rides with TO-35 on one arm. The other two arms carry TO-55 and TO-35; the seventh set waits on the floor stand. |   |   |   |   |   |   |   |
| TO-35 and TO-55 take turns with the third face. A set change is 40 minutes on the stand and does not stop the turret. |   |   |   |   |   |   |   |

**Sheet: Labor\_Std**

| Foam and assembly standards from TS-118 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Standard = observed average x rating x (1 + 12% allowance) x quantity per unit. Two dock-locker elements left out. |   |   |   |   |   |   |   |   |   |
| Element | Observed min | Rating | Standard min | Qty TO-35 | Qty TO-55 | Qty TO-75 | Min TO-35 | Min TO-55 | Min TO-75 |
| F1  Load body in fixture, close, set plug | 1.445 | 1.05 | 1.6993 | 1 | 1 | 1 | 1.6993 | 1.6993 | 1.6993 |
| F2  Pour body | 0.766 | 1.05 | 0.9008 | 1 | 1 | 1 | 0.9008 | 0.9008 | 0.9008 |
| F3  Open, remove body, plug and scrape vents | 2.381 | 1.05 | 2.8001 | 1 | 1 | 1 | 2.8001 | 2.8001 | 2.8001 |
| F4  Load lid in fixture, close, set plug | 0.85 | 1.05 | 0.9996 | 1 | 1 | 1 | 0.9996 | 0.9996 | 0.9996 |
| F5  Pour lid | 0.51 | 1.05 | 0.5998 | 1 | 1 | 1 | 0.5998 | 0.5998 | 0.5998 |
| F6  Open, remove lid, plug and scrape vents | 1.445 | 1.05 | 1.6993 | 1 | 1 | 1 | 1.6993 | 1.6993 | 1.6993 |
| A1  Bring body and lid to bench, wipe down | 1.504 | 0.95 | 1.6003 | 1 | 1 | 1 | 1.6003 | 1.6003 | 1.6003 |
| A2  Press in gasket | 0.376 | 0.95 | 0.4001 | 5.7 | 6.8 | 7.8 | 2.2804 | 2.7204 | 3.1205 |
| A3  Fit hinge segment, 4 screws | 1.081 | 0.95 | 1.1502 | 2 | 2 | 3 | 2.3004 | 2.3004 | 3.4506 |
| A4  Fit draw latch and keeper | 1.268 | 0.95 | 1.3492 | 2 | 2 | 2 | 2.6983 | 2.6983 | 2.6983 |
| A5  Thread and knot rope handle | 1.174 | 0.95 | 1.2491 | 2 | 2 | 2 | 2.4983 | 2.4983 | 2.4983 |
| A6  Fit foot, 1 screw | 0.394 | 0.95 | 0.4192 | 4 | 4 | 4 | 1.6769 | 1.6769 | 1.6769 |
| A7  Fit drain plug and washer | 0.892 | 0.95 | 0.9491 | 1 | 1 | 1 | 0.9491 | 0.9491 | 0.9491 |
| A8  Fit padlock plate, 2 rivets | 0.799 | 0.95 | 0.8501 | 2 | 2 | 2 | 1.7003 | 1.7003 | 1.7003 |
| A11  Label or serial plate | 0.329 | 0.95 | 0.3501 | 2 | 2 | 2 | 0.7001 | 0.7001 | 0.7001 |
| A12  Close, seal check, final inspection | 2.068 | 0.95 | 2.2004 | 1 | 1 | 1 | 2.2004 | 2.2004 | 2.2004 |
| A13  Erect carton, pack, stack on pallet | 2.726 | 0.95 | 2.9005 | 1 | 1 | 1 | 2.9005 | 2.9005 | 2.9005 |
| A9  Fit dock cleat bracket | 2.16 | 0.95 | 2.2982 | 0 | 0 | 0 | 0 | 0 | 0 |
| A10  Apply reflective tape | 0.516 | 0.95 | 0.549 | 0 | 0 | 0 | 0 | 0 | 0 |
| Foam, standard minutes per unit |   |   |   |   |   |   | 8.6989 | 8.6989 | 8.6989 |
| Assembly and pack, standard minutes per unit |   |   |   |   |   |   | 21.5047 | 21.9448 | 23.495 |

**Sheet: Calendar**

| Day-by-day plan |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Good units molded each night, counted as ready three days later, or the next working day if that is a weekend or holiday. No Saturday shift on a long weekend. Formulas only; change dates on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Holiday | Shifts run | Saturday | Launch week | Share of full rate | Faces TO-35 | Faces TO-55 | Faces TO-75 | Good TO-35 | Good TO-55 | Good TO-75 | Ready |
| 2027-03-01 | Mon | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-04 |
| 2027-03-02 | Tue | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-05 |
| 2027-03-03 | Wed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-08 |
| 2027-03-04 | Thu | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-08 |
| 2027-03-05 | Fri | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-08 |
| 2027-03-06 | Sat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-09 |
| 2027-03-07 | Sun | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-10 |
| 2027-03-08 | Mon | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-11 |
| 2027-03-09 | Tue | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-12 |
| 2027-03-10 | Wed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-15 |
| 2027-03-11 | Thu | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-15 |
| 2027-03-12 | Fri | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-15 |
| 2027-03-13 | Sat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-16 |
| 2027-03-14 | Sun | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-17 |
| 2027-03-15 | Mon | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-18 |
| 2027-03-16 | Tue | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-19 |
| 2027-03-17 | Wed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-22 |
| 2027-03-18 | Thu | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-22 |
| 2027-03-19 | Fri | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-22 |
| 2027-03-20 | Sat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-23 |
| 2027-03-21 | Sun | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-24 |
| 2027-03-22 | Mon | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-25 |
| 2027-03-23 | Tue | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-26 |
| 2027-03-24 | Wed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-29 |
| 2027-03-25 | Thu | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-29 |
| 2027-03-26 | Fri | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-29 |
| 2027-03-27 | Sat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-30 |
| 2027-03-28 | Sun | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-03-31 |
| 2027-03-29 | Mon | 0 | 1 | 0 | 1 | 0.45 | 3 | 3 | 0 | 6.4254 | 6.4254 | 0 | 2027-04-01 |
| 2027-03-30 | Tue | 0 | 1 | 0 | 1 | 0.45 | 3 | 3 | 0 | 6.4254 | 6.4254 | 0 | 2027-04-02 |
| 2027-03-31 | Wed | 0 | 1 | 0 | 1 | 0.45 | 3 | 3 | 0 | 6.4254 | 6.4254 | 0 | 2027-04-05 |
| 2027-04-01 | Thu | 0 | 1 | 0 | 1 | 0.45 | 3 | 3 | 0 | 6.4254 | 6.4254 | 0 | 2027-04-05 |
| 2027-04-02 | Fri | 0 | 1 | 0 | 1 | 0.45 | 3 | 3 | 0 | 6.4254 | 6.4254 | 0 | 2027-04-05 |
| 2027-04-03 | Sat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-04-06 |
| 2027-04-04 | Sun | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-04-07 |
| 2027-04-05 | Mon | 0 | 1 | 0 | 2 | 0.62 | 3 | 3 | 0 | 8.8527 | 8.8527 | 0 | 2027-04-08 |
| 2027-04-06 | Tue | 0 | 1 | 0 | 2 | 0.62 | 3 | 3 | 0 | 8.8527 | 8.8527 | 0 | 2027-04-09 |
| 2027-04-07 | Wed | 0 | 1 | 0 | 2 | 0.62 | 3 | 3 | 0 | 8.8527 | 8.8527 | 0 | 2027-04-12 |
| 2027-04-08 | Thu | 0 | 1 | 0 | 2 | 0.62 | 3 | 3 | 0 | 8.8527 | 8.8527 | 0 | 2027-04-12 |
| 2027-04-09 | Fri | 0 | 1 | 0 | 2 | 0.62 | 3 | 3 | 0 | 8.8527 | 8.8527 | 0 | 2027-04-12 |
| 2027-04-10 | Sat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-04-13 |
| 2027-04-11 | Sun | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-04-14 |
| 2027-04-12 | Mon | 0 | 1 | 0 | 3 | 0.78 | 3 | 3 | 0 | 11.1373 | 11.1373 | 0 | 2027-04-15 |
| 2027-04-13 | Tue | 0 | 1 | 0 | 3 | 0.78 | 3 | 3 | 0 | 11.1373 | 11.1373 | 0 | 2027-04-16 |
| 2027-04-14 | Wed | 0 | 1 | 0 | 3 | 0.78 | 3 | 3 | 0 | 11.1373 | 11.1373 | 0 | 2027-04-19 |
| 2027-04-15 | Thu | 0 | 1 | 0 | 3 | 0.78 | 3 | 3 | 0 | 11.1373 | 11.1373 | 0 | 2027-04-19 |
| 2027-04-16 | Fri | 0 | 1 | 0 | 3 | 0.78 | 3 | 3 | 0 | 11.1373 | 11.1373 | 0 | 2027-04-19 |
| 2027-04-17 | Sat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-04-20 |
| 2027-04-18 | Sun | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-04-21 |
| 2027-04-19 | Mon | 0 | 1 | 0 | 4 | 0.9 | 3 | 3 | 0 | 12.8507 | 12.8507 | 0 | 2027-04-22 |
| 2027-04-20 | Tue | 0 | 1 | 0 | 4 | 0.9 | 3 | 3 | 0 | 12.8507 | 12.8507 | 0 | 2027-04-23 |
| 2027-04-21 | Wed | 0 | 1 | 0 | 4 | 0.9 | 3 | 3 | 0 | 12.8507 | 12.8507 | 0 | 2027-04-26 |
| 2027-04-22 | Thu | 0 | 1 | 0 | 4 | 0.9 | 3 | 3 | 0 | 12.8507 | 12.8507 | 0 | 2027-04-26 |
| 2027-04-23 | Fri | 0 | 1 | 0 | 4 | 0.9 | 3 | 3 | 0 | 12.8507 | 12.8507 | 0 | 2027-04-26 |
| 2027-04-24 | Sat | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-04-27 |
| 2027-04-25 | Sun | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2027-04-28 |
| 2027-04-26 | Mon | 0 | 1 | 0 | 5 | 0.97 | 3 | 3 | 0 | 13.8502 | 13.8502 | 0 | 2027-04-29 |

… (340 more rows in the original file)

… (2 more sheets in the original file: What\_If, Assumptions)

## Tarryall\_cooler\_memo.docx

[Open the file](output/Tarryall_cooler_memo.docx) · Word document, 40 KB

**To:** Joe Fuller **Copy:** Bonnie Sanders, Brian Butler **From:** Manufacturing Engineering **Date:** October 21, 2026

#### Recommendation

Quote **\$199, \$215 and \$235**, which is 13% over their targets on average. Promise **440 units on April 30, not 900**, and be fully on their schedule by September 30. Run the coolers on a new four-person second shift, with 14 molds from Auglaize. Keep them off arm 3 on days, because that would put Plains Ag and Arvada behind every week. I need three decisions from you by Friday morning:

- Approve the prices and the \$196,718 tooling bill, so Reggie can use them with Rebecca.

- Let Brian post the second-shift jobs on Monday, October 26. Waiting for the award leaves no slack.

- Let Reggie ask for a tooling-only order by October 28. It is worth about 140 more units on April 30.

#### 1. Cost and price

| **Per unit**                    | **TO-35**    | **TO-55**    | **TO-75**    |
|---------------------------------|--------------|--------------|--------------|
| Factory cost                    | \$157.03     | \$170.43     | \$186.13     |
| **Price to quote (12% profit)** | **\$199.00** | **\$215.00** | **\$235.00** |
| Tarryall target                 | \$168.00     | \$194.00     | \$224.00     |
| Our price over target           | \$31 (18%)   | \$21 (11%)   | \$11 (5%)    |
| Lowest you can sign (7%)        | \$188.00     | \$204.00     | \$223.00     |

The main reason we are over is the wall. Their .125 is the thinnest reading they will accept, and our parts run about 21% thin at the inside core edges. We have to set the shot for .160. That makes the coolers 28% heavier than Gerald's weights and slower to cook and cool. At a .125 wall our prices would be about \$179, \$194 and \$212. That is all of the gap on the TO-55 and TO-75 and about \$19 of the \$31 on the TO-35.

At our prices, year one earns about \$128,000 after \$37,000 of start-up cost, or 9.4% of sales. At their targets we would lose about \$24,000. At the lowest prices you can sign, start-up cost takes us down to 4.4%, so I would hold at 12%.

#### 2. Molds and fixtures

Buy 14 molds from Auglaize: three sets each for the TO-35 and TO-55, and one for the TO-75. The bill to Tarryall is \$153,500 for molds, \$2,900 freight, \$20,100 for three pairs of foam fixtures, \$5,300 for two spiders and \$5,550 for first articles, plus our 5%. That is \$36,718 over their \$160,000. Ten molds would fit the budget at \$158,918, but make only about 5,900 units in the year, without Saturdays.

Ningbo would cut the bill by \$71,000 before duty, which they did not quote. But 65 working days runs through Lunar New Year, so their molds land about March 24, not mid-March. Production would start April 16 and we would have about 120 units on April 30.

#### 3. How we run it

Coolers go on all three arms, Monday to Friday, second shift, starting March 29. That makes **143 good units a week**, or 171 with a Saturday. I have counted 19 Saturdays between May 1 and September 25. Day shift does not change. Each arm carries two mold sets. The TO-75 set shares an arm with a TO-35, because two TO-75 sets are over the 1,500 lb limit.

Brian is right that arm 3 is open and the day turret is paid for, but all three arms turn together. A cooler needs 24 minutes to cool, so a full turn goes from 48 minutes to 64. Plains Ag and Arvada are each owed 41 loads a week and would get about 33. A Saturday shift wins back only 6 of the 8.4 loads lost. We would also make 61 coolers a week, not 90.

#### 4. People

| **Job**                | **Shift** | **People** | **On the floor** | **How**                                              |
|------------------------|-----------|------------|------------------|------------------------------------------------------|
| Lead                   | Second    | 1          | March 29         | Move E-117, who led nights in 2023-24. Not asked yet |
| Arm operators          | Second    | 2          | March 1          | Hire; 15 working days of training on days first      |
| Foam technician        | Second    | 1          | March 1          | Hire; also trained on C1 to cover the arms           |
| Arm operator           | Day       | 1          | March 1          | Hire, to replace E-117                               |
| Finishing and assembly | Day       | 2          | March 29         | Hire                                                 |

That is six hires. We cannot light the oven with fewer than three signed-off people, and at 93% attendance a crew of three would lose one night in five. The last second shift took Brian four months to staff. November 6 is the last day to post these jobs and still start on March 29.

#### 5. April 30 and catching up

| **Running total**  | **Apr 30** | **May 31** | **Jun 30** | **Jul 30** | **Aug 31** | **Sep 30** |
|--------------------|------------|------------|------------|------------|------------|------------|
| Due                | 900        | 1,460      | 2,060      | 2,660      | 3,220      | 3,700      |
| We can have ready  | 448        | 1,130      | 1,872      | 2,558      | 3,357      | 4,014      |
| **Ahead (behind)** | **(452)**  | **(330)**  | **(188)**  | **(102)**  | **137**    | **314**    |

Promise 220 TO-55 and 220 TO-35 on April 30 and no TO-75, because stores want those two first. The plan makes 448. Four April Saturdays could add about 80 and are our cushion, so do not promise them. The TO-35 and TO-55 are caught up by the August 31 release and the TO-75 by September 30.

#### 6. What Reggie should tell Rebecca on the 23rd

- “We can't have 900 on April 30. We can have 440: 220 TO-55 and 220 TO-35. The TO-55 and TO-35 catch up by the end of August and the TO-75 by the end of September.”

- “If you sign the tooling order, pay the deposit and release the CAD by October 28, the 440 becomes about 580. The TO-55 and TO-35 then catch up by June 30.” New hires set that date, so it only holds if we post the jobs on Monday.

- “Expect \$199, \$215 and \$235, and about \$197,000 for tooling. The formal quote comes on the 30th.” The reason is the wall: holding .125 at the thinnest point takes a .160 wall.

- Ask Gerald whether the inside core edges can take a bigger radius. It might let us run a .140 wall and take \$11 to \$13 off each cooler. It has to be settled before the CAD is released, and it is not in our quote.

- Offer a choice: if she wants some TO-75 at launch, we can have about 220 TO-55, 145 TO-35 and 70 TO-75 instead.

#### What I assumed, and what it would change

- **First articles pass first time.** We expect the thinnest reading at .126, so there is little room. A failed round costs about three working weeks, which is most of the April quantity. A .165 wall would add about \$3 a unit.

- **Resin stays at \$1.43 a pound.** Our prices run out March 31, before we mold a production part. A 10% rise costs \$4 to \$6 a unit. Winona should get a twelve-month hold before the 30th.

- **We drop to four nights a week from about October.** The fifth night is not needed by then. Keeping the crew on it without work would cost about \$1,100 a night.

- **Tarryall pays for the spiders.** If we keep them, their bill drops by \$5,565. The full list of assumptions is in the workbook.
