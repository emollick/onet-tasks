# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Watering\_Options\_Workbook.xlsx

[Open the file](output/Watering_Options_Workbook.xlsx) · Excel workbook, 178 KB

**Sheet: Summary**

| Watering: what the numbers say |   |   |   |
|---|---|---|---|
| Workbook behind the June 18, 2026 memo. Every number on this page is pulled from the sheets behind it. |   |   |   |
|   | Now (June, Sept) | July and August | Where to check it |
| Crew hours a week on watering, as we do it today | 68.7018 | 95.5088 | Where the time goes; Options |
| Crew hours a week, recommended plan | 34.4619 | 48.7641 | Options |
| Crew hours back a week | 34.2399 | 46.7447 | Options |
| Worth a week at \$26.40 (time, not cash) | 903.933 | 1234.06 | Options |
| Full round done at: today | 15:41 | 18:42 | Options |
| Full round done at: recommended | 09:41 | 11:27 | Options |
| Crew hours back a week, low-cost option | 23.3484 | 31.4267 | Options |
| Crew hours back a week, step 1 (before the new tank arrives) | 8.9615 | 8.2944 | What if |
| Recommended, July/August hours compared with this June |   | 19.9377 | Options. The July saving in row 7 is against what July would take with today's rig. |
| Money |   |   |   |
|   | Recommended | Low-cost | Where to check it |
| Cost | 3976 | 934 | Options |
| Left under the \$6,000 limit | 2024 | 5066 | Options |
| Crew hours back, June 24 to September 26 | 515.105 | 390.258 | Season payback |
| How to check the math |   |   |   |
| 1. Where the time goes: the ride-along added up, and the model tested against the timed days and the log. |   |   |   |
| 2. Inputs: every time, price, weight and water rate, with its source. Change one and everything else follows. |   |   |   |
| 3. Load by load: each tank of water worked through the route, including the 9:00 curb and the 8:30 dock deadline. |   |   |   |
| 4. Rounds: adds those up per round. Options, Season payback and What if read from it. |   |   |   |
| What I assumed (orange on Inputs) |   |   |   |
| - Hook up at the dock takes 5 minutes a fill. Not timed yet. |   |   |   |
| - \$100 for rated straps and hardware, and 40 lb for hose and fittings. Neither is on a sheet or the quote. |   |   |   |
| - The first tank is filled at Tivoli St after the round or overnight, as now. A 195 gal fill there runs about 35 minutes. |   |   |   |
| - Set up time per stop stays the same with the new rig. The lighter wand may beat that; I did not count it. |   |   |   |
| - \$26.40 is per person per hour. |   |   |   |
| Model checks passing | 60 of 60 |   |   |

**Sheet: Where the time goes**

| Where the time goes today |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Keoni's ride-along, June 8 to 10. Minutes for the two-person crew; multiply by 2 for crew hours. Paid time only (30 min lunch left out). |   |   |   |   |   |   |   |
| Minutes, crew of 2 | Mon 6/8 full | Wed 6/10 full | Average full | Share of full | Tue 6/9 baskets | Share of basket | What it tells us |
| Water running (trigger on) | 164.3 | 164.2 | 164.25 | 0.3583 | 72.6 | 0.3136 | Pump gives 2 gallons a minute. Baskets can take 4. |
| Refill: driving to Tivoli St and back | 72.6 | 68.5 | 70.55 | 0.1539 | 30.9 | 0.1335 | Five trips on a full day, two on a basket day. |
| Refill: at the hose bib | 58.7 | 58.9 | 58.8 | 0.1283 | 20.1 | 0.0868 | 5.5 gallons a minute. Refills together are over a quarter of the day. |
| Set up at each stop | 92.2 | 95.4 | 93.8 | 0.2046 | 47.8 | 0.2065 | Half again as long per stop after 9:00. |
| Waiting on a blocked curb | 19.1 | 21.7 | 20.4 | 0.0445 | 8.6 | 0.0371 | Every wait was after 9:00. |
| Prep and put away | 20 | 18.3 | 19.15 | 0.0418 | 19.1 | 0.0825 |   |
| Drive to first stop and home | 12.1 | 12.1 | 12.1 | 0.0264 | 11.8 | 0.051 |   |
| Paid break | 15 | 15 | 15 | 0.0327 | 15 | 0.0648 |   |
| Small stuff | 4.5 | 4.2 | 4.35 | 0.0095 | 5.6 | 0.0242 | Questions from shop owners, re-hung baskets. |
| Total paid minutes | 458.5 | 458.3 | 458.4 | 1 | 231.5 | 1 |   |
| Crew hours (x 2 people) | 15.2833 | 15.2767 | 15.28 |   | 7.7167 |   |   |
| Crew hours a week (3 full + 3 basket) |   |   | 68.99 |   |   |   | Timed days only |
| Before and after 9:00 |   |   |   |   |   |   |   |
|   | Before 9:00 | After 9:00 |   |   |   |   |   |
| Stops timed | 54 | 170 |   |   |   |   |   |
| Set up per stop, min | 0.7574 | 1.1441 |   |   |   |   |   |
| Waiting per stop, min | 0 | 0.2906 |   |   |   |   |   |
| Flow at the wand, gpm | 1.9846 | 1.997 |   |   |   |   |   |
| Does the model match the real days? |   |   |   |   |   |   |   |
| Paid minutes per round | Timed | Log average | Model | Model vs timed | Model vs log |   |   |
| Full round | 458.4 | 465.6 | 461.483 | 0.0067 | -0.0088 |   |   |
| Basket-only round | 231.5 | 234.1 | 225.534 | -0.0258 | -0.0366 |   |   |
| The log covers 20 rounds since May 20. The model rebuilds each round from the averages on the Inputs sheet; it lands within about 4% of both. |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Options**

| Options side by side |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prices from quote 26-1183. Times from the Rounds sheet. Crew hours = minutes x 2 people / 60. |   |   |   |   |   |   |
|   | A. Change nothing | B. 6:00 start only | C. Low-cost: new pump on the old tank | D. RECOMMENDED: 200 gal skid in the F-250 | E. 325 gal skid, part filled | F. 500 gal trailer |
| What it is |   |   |   |   |   |   |
| Truck and tank | Ranger, 65 gal | Ranger, 65 gal | Ranger, 65 gal | F-250, 200 gal | F-250, 325 gal tank filled only to the weight limit | F-250 pulling trailer |
| Pump, flow used at the basket | Old 12 V, 2 gpm | Old 12 V, 2 gpm | New 12 V, dialed to 4 gpm | 12 V, dialed to 4 gpm | Gas, dialed to 4 gpm | Gas, dialed to 4 gpm |
| Roll-out time | 07:30 | 06:00 | 06:00 | 06:00 | 06:45 | 06:45 |
| Where we fill | Tivoli St | Tivoli St | Dock to 8:30, then Tivoli | Dock to 8:30, then Tivoli | Tivoli (dock shuts before it runs dry) | Tivoli (dock shuts before it runs dry) |
| In hand |   | Any day | In stock | 8 to 10 business days | In stock | 4 to 5 weeks |
| What it costs |   |   |   |   |   |   |
| Tank, pump or trailer | 0 | 0 | 438 | 3380 | 4860 | 9900 |
| Basket wand | 0 | 0 | 189 | 189 | 189 | 189 |
| Fill kit with backflow preventer | 0 | 0 | 212 | 212 | 212 | 212 |
| Delivery | 0 | 0 | 95 | 95 | 95 | 95 |
| Straps and hardware (my allowance) | 0 | 0 | 0 | 100 | 100 | 0 |
| Total | 0 | 0 | 934 | 3976 | 5456 | 10396 |
| Left under the \$6,000 limit | 6000 | 6000 | 5066 | 2024 | 544 | -4396 |
| Can we use it |   |   |   |   |   |   |
| Truck weight against the sticker | OK | OK | OK | OK, 257 lb to spare | Full tank is 951 lb over. Must stop at 211 gal | Tow rating and hitch not on our sheet |
| Pump allowed before 7:00? | Yes, electric | Yes, electric | Yes, electric | Yes, electric | No, gas | No, gas |
| Now (May, June, September water rates) |   |   |   |   |   |   |
| Full round, paid minutes | 461.483 | 445.461 | 304.812 | 221.364 | 263.126 | 212.754 |
| Full round done at (with lunch if past noon) | 15:41 | 13:55 | 11:04 | 09:41 | 11:08 | 10:17 |
| Refills on a full round (dock + Tivoli) | 0 + 5 | 0 + 5 | 3 + 2 | 1 + 0 | 0 + 1 | 0 + 0 |
| Basket round, paid minutes | 225.534 | 207.022 | 148.722 | 123.256 | 123.256 | 123.256 |
| Basket round done at | 11:15 | 09:27 | 08:28 | 08:03 | 08:48 | 08:48 |
| Crew hours a week on watering | 68.7018 | 65.2483 | 45.3534 | 34.4619 | 38.6381 | 33.6009 |
| Crew hours back a week | 0 | 3.4535 | 23.3484 | 34.2399 | 30.0636 | 35.1009 |
| Worth, at \$26.40 | 0 | 91.1734 | 616.397 | 903.933 | 793.68 | 926.663 |
| Share of option D's hours | 0 | 0.1009 | 0.6819 | 1 | 0.878 | 1.0251 |
| July and August water rates |   |   |   |   |   |   |
| Full round, paid minutes | 642.925 | 631.548 | 451.699 | 327.385 | 374.28 | 293.789 |
| Full round done at (with lunch if past noon) | 18:42 | 17:01 | 14:01 | 11:27 | 13:29 | 11:38 |
| Refills on a full round (dock + Tivoli) | 0 + 8 | 0 + 8 | 3 + 5 | 1 + 1 | 0 + 2 | 0 + 1 |
| Basket round, paid minutes | 312.163 | 299.217 | 189.122 | 160.256 | 171.477 | 147.256 |
| Basket round done at | 13:12 | 10:59 | 09:09 | 08:40 | 09:36 | 09:12 |
| Crew hours a week on watering | 95.5088 | 93.0764 | 64.0821 | 48.7641 | 54.5757 | 44.1045 |
| Crew hours back a week | 0 | 2.4323 | 31.4267 | 46.7447 | 40.9331 | 51.4043 |
| Worth, at \$26.40 | 0 | 64.2139 | 829.664 | 1234.06 | 1080.63 | 1357.07 |
| Share of option D's hours | 0 | 0.052 | 0.6723 | 1 | 0.8757 | 1.0997 |
| July/August hours compared with what watering takes this June | -26.807 | -24.3746 | 4.6197 | 19.9377 | 14.1261 | 24.5973 |
| Verdict |   |   |   |   |   |   |
|   | Cannot hold in July: a full round runs past the workday. | Worth doing, free, but not enough alone. | Good fallback. Fixes most of June. In July full days run to about 2 pm and weeding is nearly back where it is now. | Does the job, fits the truck, fits the budget. | Costs more, saves less. Cannot pump before 7:00, and one careless fill puts the truck over the sticker. | Over the limit. Would not start work until late July. Needs more curb than we have after 9:00. |
| Not shown above: planter reservoir inserts |   |   |   |   |   |   |
| 40 planters x \$64 = | 2560 | plus delivery. They go under the soil and our planters were planted May 18 to 20, so this is a spring 2027 job. Bring it back for the fall budget. |   |   |   |   |
| With option D, planters cost us | 16.713 | crew hours a week in July/August. Cutting from 3 waterings a week to about 1 would free roughly two-thirds of that (rough estimate, needs a trial). |   |   |   |   |
| One person instead of two is not an option: the insurance carrier requires two whenever the truck stops in a curb or travel lane. |   |   |   |   |   |   |
| D counts Mon/Wed/Fri full rounds as we run them today. Splitting the planters across all six days does better in July; see the What if sheet. |   |   |   |   |   |   |

**Sheet: Truck weights**

| Truck weights: what each truck can carry |   |   |   |   |   |
|---|---|---|---|---|---|
| Rule: nothing goes in a truck over the door sticker. Water is 8.34 lb a gallon; tanks weighed full. |   |   |   |   |   |
| Pounds | Ranger + 65 gal (today) | Ranger + 200 gal skid | F-250 + 200 gal skid | F-250 + 325 gal skid, full | Ranger on litter run |
| Door sticker: people and cargo | 1260 | 1260 | 3240 | 3240 | 1260 |
| Less liftgate and toolbox | 0 | 0 | -485 | -485 | 0 |
| Room to work with | 1260 | 1260 | 2755 | 2755 | 1260 |
| Two people with gear | 400 | 400 | 400 | 400 | 400 |
| Cones, signs, hand tools | 60 | 60 | 60 | 60 | 60 |
| Hose, fill kit, wand, straps (allowance) | 40 | 40 | 40 | 40 | 0 |
| Empty tank and pump | 70 | 330 | 330 | 495 | 0 |
| Tank size, gallons | 65 | 200 | 200 | 325 | 0 |
| Water | 542.1 | 1668 | 1668 | 2710.5 | 0 |
| Litter bags and brooms, bad day | 0 | 0 | 0 | 0 | 500 |
| Total load | 1112.1 | 2498 | 2498 | 3705.5 | 960 |
| Pounds to spare (minus = over) | 147.9 | -1238 | 257 | -950.5 | 300 |
| Verdict | Fits | TOO HEAVY | Fits | TOO HEAVY | Fits |
| Bed length, F-250 (inches) |   |   |   |   |   |
| 8 ft bed | 96 |   |   |   |   |
| Less crossbed toolbox | -20 |   |   |   |   |
| WS-200E skid length | -68 |   |   |   |   |
| Left over | 8 |   |   |   |   |
| Before we order: tape the width between the wheel wells (the skid is 46 in wide). Our sheet does not give it. Before the first route: weigh the F-250 loaded. |   |   |   |   |   |

**Sheet: Season payback**

| Season: hours back and payback, June 24 to September 26 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counts the actual rounds on the calendar. Assumes no rain days or holidays, for every option alike. |   |   |   |   |   |   |   |   |
| Stretch | From | To | Water rates | Full rounds | Basket rounds | Today, crew hrs | Recommended, crew hrs | Low-cost, crew hrs |
| Step 1: old rig, dock, 6:00 | 2026-06-24 | 2026-06-30 | Jun/Sep | 3 | 3 | 68.7018 | 59.7403 | 45.3534 |
| Step 1, July water rates | 2026-07-01 | 2026-07-07 | Jul/Aug | 3 | 3 | 95.5088 | 87.2143 | 64.0821 |
| New tank, July and August | 2026-07-08 | 2026-08-31 | Jul/Aug | 24 | 23 | 753.665 | 384.771 | 506.353 |
| New tank, September | 2026-09-01 | 2026-09-26 | Jun/Sep | 11 | 12 | 259.424 | 130.469 | 171.253 |
| Total |   |   |   | 41 | 41 | 1177.3 | 662.194 | 787.042 |
| Payback |   |   |   |   |   |   |   |   |
|   | Recommended | Low-cost | Difference |   |   |   |   |   |
| Cost | 3976 | 934 | 3042 |   |   |   |   |   |
| Crew hours back this season | 515.105 | 390.258 | 124.847 |   |   |   |   |   |
| Worth at \$26.40 | 13598.8 | 10302.8 | 3295.96 |   |   |   |   |   |
| Cost per crew hour back, first season | 7.7188 | 2.3933 |   |   |   |   |   |   |
| Weeks of July/August use to cover the cost | 3.2219 | 1.1258 |   |   |   |   |   |   |
| No payroll is saved. Nobody's hours are cut; the dollar figures are what the freed time is worth, all of it going to weeding and beds. |   |   |   |   |   |   |   |   |
| Low-cost is assumed to start June 24, since everything in it is in stock. The new tank is assumed in use from July 8 (ordered June 22, 10 business days, July 3 holiday). |   |   |   |   |   |   |   |   |
| In July "today" is what the round would take. The crew could not actually fit it in a normal day, so part of the July saving is baskets that would otherwise go dry or be watered on overtime. |   |   |   |   |   |   |   |   |

**Sheet: What if**

| What if: how the answer moves if an assumption is wrong |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
|   | Crew hrs/wk now | Crew hrs/wk Jul/Aug | Hours back now | Hours back Jul/Aug | Full round done, now | Full round done, Jul/Aug | What it means |
| Recommended plan as written | 34.4619 | 48.7641 | 34.2399 | 46.7447 | 09:41 | 11:27 | The numbers in the memo. |
| The garage dock falls through; all refills at Tivoli St | 37.5223 | 53.6651 | 31.1795 | 41.8437 | 10:11 | 12:34 | Still the right purchase. The dock adds a few hours; it does not carry the plan. |
| Dock fill runs half speed, hook up takes 10 min | 36.4214 | 51.9103 | 32.2804 | 43.5984 | 10:00 | 11:50 | Costs 2 to 3 hours a week. |
| Flow has to be held to 3 gpm | 39.3038 | 55.8524 | 29.398 | 39.6564 | 10:17 | 12:48 | Costs us 5 to 7 hours a week. Still well ahead. |
| We keep the 7:30 start | 39.4857 | 55.6345 | 29.2161 | 39.8743 | 12:31 | 14:16 | The dock closes before we run dry and we are back in the curb traffic. The 6:00 start is free hours. |
| Planters split: half Mon/Wed/Fri, half Tue/Thu/Sat | 34.8907 | 44.3129 | 33.8111 | 51.1958 | 08:54 | 09:41 | Every day the same. No gain in June. In July one dock fill covers the day and we finish before 10. Only about 10 gal to spare, so trial it first. Not counted in the memo. |
| Low-cost plan as written | 45.3534 | 64.0821 | 23.3484 | 31.4267 | 11:04 | 14:01 |   |
| Low-cost, dock falls through | 52.7195 | 73.0154 | 15.9823 | 22.4934 | 11:56 | 14:46 | Small tank needs the dock much more than the big one. |
| Low-cost, planters split | 40.6641 | 65.7016 | 28.0377 | 29.8071 | 09:23 | 11:28 | Adds about 5 hours a week in June. No help in July, when we need it. |
| Step 1 (6:00, dock, old rig) | 59.7403 | 87.2143 | 8.9615 | 8.2944 | 13:22 | 16:32 | What we get before the new tank comes. At July rates a full round is too long for one shift. |
| Step 1, planters split | 57.006 | 88.9873 | 11.6958 | 6.5214 | 10:45 | 13:54 | How we would get through July 1 to 7: each day about 7 paid hours instead of 10 every other day. |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = from your files. Orange = my assumption, change it here and everything follows. Black = calculated. |   |   |   |
| Money and crew | Value | Unit | Where it comes from |
| Crew time, loaded | 26.4 | \$/hour | Ingrid, ticket 26-0417. Read as per person per hour. |
| People on the watering truck | 2 | people | House rule: two people whenever the truck stops in a curb or travel lane. No exceptions. |
| Spending limit this season | 6000 | \$ | Ingrid, ticket 26-0417 |
| Full rounds a week (baskets + planters) | 3 | rounds | Planting inventory, Water rates: Mon, Wed, Fri |
| Basket-only rounds a week | 3 | rounds | Planting inventory, Water rates: Tue, Thu, Sat |
| Times measured on the ride-along | Value | Unit | Where it comes from |
| Set up per stop, before 9:00 | 0.7574 | min | Average of the stops timed before 9:00. Curb is open. |
| Set up per stop, 9:00 and after | 1.1441 | min | Average of the stops timed from 9:00 on. Hose walked around vans, cars over the curb line. |
| Waiting on blocked curbs, per stop after 9:00 | 0.2906 | min | All 13 waits happened after 9:00, none before |
| Flow at the wand today | 1.994 | gpm | Gallons / trigger time. The same morning and afternoon, so the pump is slow all day. |
| Drive to Tivoli St and back, per refill | 14.3333 | min | Average of 24 refill drives x 2 |
| Flow at the Tivoli St hose bib | 5.5 | gpm | Vehicle and equipment sheet |
| Hook up and unhook at Tivoli St, per refill | 1.9871 | min | Refill minutes less gallons / 5.5 gpm |
| Prep at the shop | 11.9667 | min | Average of 3 days |
| Drive to first stop plus home from last stop | 12 | min | Average of 3 days |
| of which drive to first stop | 5.6667 | min | Average of 3 days |
| Small stuff along the way | 4.7667 | min | Average of 3 days. Kept the same for every option. |
| Paid break | 15 | min | Ride-along codes. Counted inside the round for every option, so it never shows up as a saving. |
| Put away | 7.1667 | min | Average of 3 days |
| Lunch, unpaid | 30 | min | Ride-along codes. Added to the clock (not to hours) when a round runs past noon. |
| Curb fills up at | 09:00 | clock | Tailgate notes June 11; the ride-along timings agree |
| Ledger garage dock, 61 Orange St | Value | Unit | Where it comes from |
| Drive to the dock and back, per refill | 5 | min | Keoni, ride-along Codes sheet: round trip from anywhere we work |
| Flow at the dock | 15 | gpm | Chidi McCoy, June 15: 5 gallon bucket in 20 seconds |
| Hook up and unhook at the dock, per refill | 5 | min | My assumption, not timed. More than double the Tivoli figure, for pulling all the way in and hooking up the backflow preventer. |
| Out of the dock by | 08:30 | clock | Chidi McCoy: open 5:30 to 8:30, Mon to Sat, through end of September. Freight after that. |
| Water needed per watering | Value | Unit | Where it comes from |
| Basket: May, June, Sept | 1.5 | gal | Planting inventory, Water rates |
| Basket: July, Aug | 2.5 | gal | same |
| Planter 24 in: May, June, Sept | 3 | gal | same |
| Planter 24 in: July, Aug | 4.5 | gal | same |
| Planter 30 in: May, June, Sept | 5 | gal | same |
| Planter 30 in: July, Aug | 7.5 | gal | same |
| Planter 36 in: May, June, Sept | 8 | gal | same |
| Planter 36 in: July, Aug | 12 | gal | same |
| Basket poles (2 baskets each) | 48 | stops | Planting inventory |
| Baskets | 96 |   |   |
| Planters, 24 in | 16 | stops | Planting inventory |
| Planters, 30 in | 18 | stops | Planting inventory |
| Planters, 36 in | 6 | stops | Planting inventory |
| Planters, all sizes | 40 | stops |   |
| Basket-only round: May, June, Sept | 144 | gal | Count x rate |
| Full round: May, June, Sept | 330 | gal | Count x rate. June metered 327 and 328 gal, so the table holds up. |
| Basket-only round: July, Aug | 240 | gal | Count x rate |
| Full round: July, Aug | 519 | gal | Count x rate |
| Tanks and pumps | Value | Unit | Where it comes from |
| Tank now: usable | 62 | gal | Vehicle and equipment sheet |
| WS-200E: usable | 195 | gal | Quote line 1 |
| WT-500 trailer: usable | 485 | gal | Quote gives 500 only. Assumed 97% usable, like the other two tanks. |
| Most flow the baskets will take | 4 | gpm | Tailgate notes: anything over about 4 blew the mix out. New pumps get dialed down to this. |
| Trucks and loads | Value | Unit | Where it comes from |
| Water | 8.34 | lb/gal | Standard weight of fresh water |
| Ranger door sticker | 1260 | lb | Vehicle and equipment sheet |
| F-250 door sticker | 3240 | lb | same |
| F-250 liftgate + toolbox (comes off the sticker) | 485 | lb | same |
| Person with gear | 200 | lb | same |
| Cones, signs, hand tools | 60 | lb | same |

… (11 more rows in the original file)

**Sheet: Rounds**

| Rounds: one line per option, season and round |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Minutes for the crew of 2. Minutes by task are added up from the Load by load sheet. Settings for each option are in columns D to I. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Season | Round | Flow gpm | Usable gal | Start | Dock? 1=yes | Dock hook up min | Dock gpm | Stops | Gallons | Gal per stop | Prep | Drive out/home | Set up | Water |
| Today | Jun/Sep | Full | 1.994 | 62 | 07:30 | 0 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 94.119 | 165.495 |
| Today | Jun/Sep | Basket | 1.994 | 62 | 07:30 | 0 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 46.9256 | 72.2161 |
| Today | Jul/Aug | Full | 1.994 | 62 | 07:30 | 0 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 96.0218 | 260.279 |
| Today | Jul/Aug | Basket | 1.994 | 62 | 07:30 | 0 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 49.6145 | 120.36 |
| 6:00 start only | Jun/Sep | Full | 1.994 | 62 | 06:00 | 0 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 84.9708 | 165.495 |
| 6:00 start only | Jun/Sep | Basket | 1.994 | 62 | 06:00 | 0 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 72.2161 |
| 6:00 start only | Jul/Aug | Full | 1.994 | 62 | 06:00 | 0 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 89.5259 | 260.279 |
| 6:00 start only | Jul/Aug | Basket | 1.994 | 62 | 06:00 | 0 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 42.2227 | 120.36 |
| Step 1: 6:00 + dock, old rig | Jun/Sep | Full | 1.994 | 62 | 06:00 | 1 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 81.5015 | 165.495 |
| Step 1: 6:00 + dock, old rig | Jun/Sep | Basket | 1.994 | 62 | 06:00 | 1 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 72.2161 |
| Step 1: 6:00 + dock, old rig | Jul/Aug | Full | 1.994 | 62 | 06:00 | 1 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 88.4865 | 260.279 |
| Step 1: 6:00 + dock, old rig | Jul/Aug | Basket | 1.994 | 62 | 06:00 | 1 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 40.532 | 120.36 |
| Low-cost: new pump, old tank | Jun/Sep | Full | 4 | 62 | 06:00 | 1 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 75.1079 | 82.5 |
| Low-cost: new pump, old tank | Jun/Sep | Basket | 4 | 62 | 06:00 | 1 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 36 |
| Low-cost: new pump, old tank | Jul/Aug | Full | 4 | 62 | 06:00 | 1 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 84.4212 | 129.75 |
| Low-cost: new pump, old tank | Jul/Aug | Basket | 4 | 62 | 06:00 | 1 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 36.3556 | 60 |
| Recommended: 200 gal, F-250 | Jun/Sep | Full | 4 | 195 | 06:00 | 1 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 67.9718 | 82.5 |
| Recommended: 200 gal, F-250 | Jun/Sep | Basket | 4 | 195 | 06:00 | 1 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 36 |
| Recommended: 200 gal, F-250 | Jul/Aug | Full | 4 | 195 | 06:00 | 1 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 76.5343 | 129.75 |
| Recommended: 200 gal, F-250 | Jul/Aug | Basket | 4 | 195 | 06:00 | 1 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 36.3556 | 60 |
| 325 gal, part filled | Jun/Sep | Full | 4 | 201 | 06:45 | 1 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 79.9547 | 82.5 |
| 325 gal, part filled | Jun/Sep | Basket | 4 | 201 | 06:45 | 1 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 36 |
| 325 gal, part filled | Jul/Aug | Full | 4 | 201 | 06:45 | 1 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 87.5029 | 129.75 |
| 325 gal, part filled | Jul/Aug | Basket | 4 | 201 | 06:45 | 1 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 36.8179 | 60 |
| 500 gal trailer | Jun/Sep | Full | 4 | 485 | 06:45 | 1 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 73.904 | 82.5 |
| 500 gal trailer | Jun/Sep | Basket | 4 | 485 | 06:45 | 1 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 36 |
| 500 gal trailer | Jul/Aug | Full | 4 | 485 | 06:45 | 1 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 80.3463 | 129.75 |
| 500 gal trailer | Jul/Aug | Basket | 4 | 485 | 06:45 | 1 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 36.3556 | 60 |
| Rec, dock falls through | Jun/Sep | Full | 4 | 195 | 06:00 | 0 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 72.9607 | 82.5 |
| Rec, dock falls through | Jun/Sep | Basket | 4 | 195 | 06:00 | 0 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 36 |
| Rec, dock falls through | Jul/Aug | Full | 4 | 195 | 06:00 | 0 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 81.5202 | 129.75 |
| Rec, dock falls through | Jul/Aug | Basket | 4 | 195 | 06:00 | 0 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 36.3556 | 60 |
| Rec, dock fill twice as slow | Jun/Sep | Full | 4 | 195 | 06:00 | 1 | 10 | 7.5 | 88 | 330 | 3.75 | 11.9667 | 12 | 71.166 | 82.5 |
| Rec, dock fill twice as slow | Jun/Sep | Basket | 4 | 195 | 06:00 | 1 | 10 | 7.5 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 36 |
| Rec, dock fill twice as slow | Jul/Aug | Full | 4 | 195 | 06:00 | 1 | 10 | 7.5 | 88 | 519 | 5.8977 | 11.9667 | 12 | 79.6532 | 129.75 |
| Rec, dock fill twice as slow | Jul/Aug | Basket | 4 | 195 | 06:00 | 1 | 10 | 7.5 | 48 | 240 | 5 | 11.9667 | 12 | 36.3556 | 60 |
| Rec, flow only 3 gpm | Jun/Sep | Full | 3 | 195 | 06:00 | 1 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 73.064 | 110 |
| Rec, flow only 3 gpm | Jun/Sep | Basket | 3 | 195 | 06:00 | 1 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 48 |
| Rec, flow only 3 gpm | Jul/Aug | Full | 3 | 195 | 06:00 | 1 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 80.8923 | 173 |
| Rec, flow only 3 gpm | Jul/Aug | Basket | 3 | 195 | 06:00 | 1 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 36.3556 | 80 |
| Rec, keep 7:30 start | Jun/Sep | Full | 4 | 195 | 07:30 | 1 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 84.1712 | 82.5 |
| Rec, keep 7:30 start | Jun/Sep | Basket | 4 | 195 | 07:30 | 1 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 36 |
| Rec, keep 7:30 start | Jul/Aug | Full | 4 | 195 | 07:30 | 1 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 88.1434 | 129.75 |
| Rec, keep 7:30 start | Jul/Aug | Basket | 4 | 195 | 07:30 | 1 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 40.9768 | 60 |
| Rec, planters split | Jun/Sep | Full | 4 | 195 | 06:00 | 1 | 5 | 15 | 68 | 237 | 3.4853 | 11.9667 | 12 | 51.5037 | 59.25 |
| Rec, planters split | Jun/Sep | Basket | 4 | 195 | 06:00 | 1 | 5 | 15 | 68 | 237 | 3.4853 | 11.9667 | 12 | 51.5037 | 59.25 |
| Rec, planters split | Jul/Aug | Full | 4 | 195 | 06:00 | 1 | 5 | 15 | 68 | 379.5 | 5.5809 | 11.9667 | 12 | 52.6376 | 94.875 |
| Rec, planters split | Jul/Aug | Basket | 4 | 195 | 06:00 | 1 | 5 | 15 | 68 | 379.5 | 5.5809 | 11.9667 | 12 | 52.6376 | 94.875 |
| Low-cost, dock falls through | Jun/Sep | Full | 4 | 62 | 06:00 | 0 | 5 | 15 | 88 | 330 | 3.75 | 11.9667 | 12 | 81.5015 | 82.5 |
| Low-cost, dock falls through | Jun/Sep | Basket | 4 | 62 | 06:00 | 0 | 5 | 15 | 48 | 144 | 3 | 11.9667 | 12 | 36.3556 | 36 |
| Low-cost, dock falls through | Jul/Aug | Full | 4 | 62 | 06:00 | 0 | 5 | 15 | 88 | 519 | 5.8977 | 11.9667 | 12 | 86.8923 | 129.75 |
| Low-cost, dock falls through | Jul/Aug | Basket | 4 | 62 | 06:00 | 0 | 5 | 15 | 48 | 240 | 5 | 11.9667 | 12 | 39.3056 | 60 |
| Low-cost, planters split | Jun/Sep | Full | 4 | 62 | 06:00 | 1 | 5 | 15 | 68 | 237 | 3.4853 | 11.9667 | 12 | 51.5037 | 59.25 |
| Low-cost, planters split | Jun/Sep | Basket | 4 | 62 | 06:00 | 1 | 5 | 15 | 68 | 237 | 3.4853 | 11.9667 | 12 | 51.5037 | 59.25 |
| Low-cost, planters split | Jul/Aug | Full | 4 | 62 | 06:00 | 1 | 5 | 15 | 68 | 379.5 | 5.5809 | 11.9667 | 12 | 60.6156 | 94.875 |
| Low-cost, planters split | Jul/Aug | Basket | 4 | 62 | 06:00 | 1 | 5 | 15 | 68 | 379.5 | 5.5809 | 11.9667 | 12 | 60.6156 | 94.875 |
| Step 1, planters split | Jun/Sep | Full | 1.994 | 62 | 06:00 | 1 | 5 | 15 | 68 | 237 | 3.4853 | 11.9667 | 12 | 57.1624 | 118.856 |

… (3 more rows and more columns in the original file)

**Sheet: Load by load**

| Load by load: each tank of water through the route |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Works through the day one tank at a time, so it knows which stops fall after 9:00 and whether a refill can be finished before the dock closes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Dock fill would end" is when a fill at the garage would finish. If that is later than 8:30 the refill goes to Tivoli St instead. Blank lines are tanks not needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Season | Round | Tank no. | Gallons | Stops | Last tank dry | Refill where | Refill driving | Refill filling | Watering starts | Stops before 9:00 | Stops after 9:00 | Set up min | Water min | Waiting min |
| Today | Jun/Sep | Full | 1 | 62 | 16.5333 |   | Night before | 0 | 0 | 07:47 | 16.5333 | 0 | 12.5225 | 31.093 | 0 |
| Today | Jun/Sep | Full | 2 | 62 | 16.5333 | 08:31 | Tivoli | 14.3333 | 13.2598 | 08:58 | 0.439 | 16.0944 | 18.7463 | 31.093 | 4.6768 |
| Today | Jun/Sep | Full | 3 | 62 | 16.5333 | 09:53 | Tivoli | 14.3333 | 13.2598 | 10:20 | 0 | 16.5333 | 18.9161 | 31.093 | 4.8044 |
| Today | Jun/Sep | Full | 4 | 62 | 16.5333 | 11:15 | Tivoli | 14.3333 | 13.2598 | 11:43 | 0 | 16.5333 | 18.9161 | 31.093 | 4.8044 |
| Today | Jun/Sep | Full | 5 | 62 | 16.5333 | 12:38 | Tivoli | 14.3333 | 13.2598 | 13:05 | 0 | 16.5333 | 18.9161 | 31.093 | 4.8044 |
| Today | Jun/Sep | Full | 6 | 20 | 5.3333 | 14:00 | Tivoli | 14.3333 | 5.6235 | 14:20 | 0 | 5.3333 | 6.102 | 10.03 | 1.5498 |
| Today | Jun/Sep | Full | 7 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Full | 8 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Full | 9 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Full | 10 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Basket | 1 | 62 | 20.6667 |   | Night before | 0 | 0 | 07:47 | 20.6667 | 0 | 15.6531 | 31.093 | 0 |
| Today | Jun/Sep | Basket | 2 | 62 | 20.6667 | 08:34 | Tivoli | 14.3333 | 13.2598 | 09:01 | 0 | 20.6667 | 23.6451 | 31.093 | 6.0055 |
| Today | Jun/Sep | Basket | 3 | 20 | 6.6667 | 10:02 | Tivoli | 14.3333 | 5.6235 | 10:22 | 0 | 6.6667 | 7.6275 | 10.03 | 1.9373 |
| Today | Jun/Sep | Basket | 4 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Basket | 5 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Basket | 6 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Basket | 7 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Basket | 8 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Basket | 9 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jun/Sep | Basket | 10 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jul/Aug | Full | 1 | 62 | 10.5125 |   | Night before | 0 | 0 | 07:47 | 10.5125 | 0 | 7.9623 | 31.093 | 0 |
| Today | Jul/Aug | Full | 2 | 62 | 10.5125 | 08:26 | Tivoli | 14.3333 | 13.2598 | 08:54 | 1.5392 | 8.9734 | 11.4324 | 31.093 | 2.6076 |
| Today | Jul/Aug | Full | 3 | 62 | 10.5125 | 09:39 | Tivoli | 14.3333 | 13.2598 | 10:07 | 0 | 10.5125 | 12.0276 | 31.093 | 3.0548 |
| Today | Jul/Aug | Full | 4 | 62 | 10.5125 | 10:53 | Tivoli | 14.3333 | 13.2598 | 11:20 | 0 | 10.5125 | 12.0276 | 31.093 | 3.0548 |
| Today | Jul/Aug | Full | 5 | 62 | 10.5125 | 12:06 | Tivoli | 14.3333 | 13.2598 | 12:34 | 0 | 10.5125 | 12.0276 | 31.093 | 3.0548 |
| Today | Jul/Aug | Full | 6 | 62 | 10.5125 | 13:20 | Tivoli | 14.3333 | 13.2598 | 13:48 | 0 | 10.5125 | 12.0276 | 31.093 | 3.0548 |
| Today | Jul/Aug | Full | 7 | 62 | 10.5125 | 14:34 | Tivoli | 14.3333 | 13.2598 | 15:02 | 0 | 10.5125 | 12.0276 | 31.093 | 3.0548 |
| Today | Jul/Aug | Full | 8 | 62 | 10.5125 | 15:48 | Tivoli | 14.3333 | 13.2598 | 16:15 | 0 | 10.5125 | 12.0276 | 31.093 | 3.0548 |
| Today | Jul/Aug | Full | 9 | 23 | 3.8998 | 17:02 | Tivoli | 14.3333 | 6.1689 | 17:22 | 0 | 3.8998 | 4.4618 | 11.5345 | 1.1332 |
| Today | Jul/Aug | Full | 10 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jul/Aug | Basket | 1 | 62 | 12.4 |   | Night before | 0 | 0 | 07:47 | 12.4 | 0 | 9.3919 | 31.093 | 0 |
| Today | Jul/Aug | Basket | 2 | 62 | 12.4 | 08:28 | Tivoli | 14.3333 | 13.2598 | 08:55 | 1.3135 | 11.0865 | 13.6791 | 31.093 | 3.2216 |
| Today | Jul/Aug | Basket | 3 | 62 | 12.4 | 09:43 | Tivoli | 14.3333 | 13.2598 | 10:11 | 0 | 12.4 | 14.1871 | 31.093 | 3.6033 |
| Today | Jul/Aug | Basket | 4 | 54 | 10.8 | 11:00 | Tivoli | 14.3333 | 11.8053 | 11:26 | 0 | 10.8 | 12.3565 | 27.081 | 3.1384 |
| Today | Jul/Aug | Basket | 5 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jul/Aug | Basket | 6 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jul/Aug | Basket | 7 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jul/Aug | Basket | 8 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jul/Aug | Basket | 9 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| Today | Jul/Aug | Basket | 10 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 6:00 start only | Jun/Sep | Full | 1 | 62 | 16.5333 |   | Night before | 0 | 0 | 06:17 | 16.5333 | 0 | 12.5225 | 31.093 | 0 |
| 6:00 start only | Jun/Sep | Full | 2 | 62 | 16.5333 | 07:01 | Tivoli | 14.3333 | 13.2598 | 07:28 | 16.5333 | 0 | 12.5225 | 31.093 | 0 |
| 6:00 start only | Jun/Sep | Full | 3 | 62 | 16.5333 | 08:12 | Tivoli | 14.3333 | 13.2598 | 08:40 | 7.5622 | 8.9711 | 15.9917 | 31.093 | 2.6069 |
| 6:00 start only | Jun/Sep | Full | 4 | 62 | 16.5333 | 09:29 | Tivoli | 14.3333 | 13.2598 | 09:57 | 0 | 16.5333 | 18.9161 | 31.093 | 4.8044 |
| 6:00 start only | Jun/Sep | Full | 5 | 62 | 16.5333 | 10:52 | Tivoli | 14.3333 | 13.2598 | 11:19 | 0 | 16.5333 | 18.9161 | 31.093 | 4.8044 |
| 6:00 start only | Jun/Sep | Full | 6 | 20 | 5.3333 | 12:14 | Tivoli | 14.3333 | 5.6235 | 12:34 | 0 | 5.3333 | 6.102 | 10.03 | 1.5498 |
| 6:00 start only | Jun/Sep | Full | 7 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 6:00 start only | Jun/Sep | Full | 8 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 6:00 start only | Jun/Sep | Full | 9 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 6:00 start only | Jun/Sep | Full | 10 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 6:00 start only | Jun/Sep | Basket | 1 | 62 | 20.6667 |   | Night before | 0 | 0 | 06:17 | 20.6667 | 0 | 15.6531 | 31.093 | 0 |
| 6:00 start only | Jun/Sep | Basket | 2 | 62 | 20.6667 | 07:04 | Tivoli | 14.3333 | 13.2598 | 07:31 | 20.6667 | 0 | 15.6531 | 31.093 | 0 |
| 6:00 start only | Jun/Sep | Basket | 3 | 20 | 6.6667 | 08:18 | Tivoli | 14.3333 | 5.6235 | 08:38 | 6.6667 | 0 | 5.0494 | 10.03 | 0 |
| 6:00 start only | Jun/Sep | Basket | 4 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 6:00 start only | Jun/Sep | Basket | 5 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |
| 6:00 start only | Jun/Sep | Basket | 6 | 0 | 0 |   |   | 0 | 0 |   | 0 | 0 | 0 | 0 | 0 |

… (544 more rows and more columns in the original file)

**Sheet: Ride-along data**

| Ride-along data |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from ride\_along\_june\_8-10.xlsx, three days stacked. Hour column added. |   |   |   |   |   |   |   |   |   |
| Day | Clock | Code | Block | Asset | Set up min | Water min | Other min | Gal | Note |
| Mon | 07:30 | PREP | Shop |   |   |   | 12.1 |   | Cones, wand, pump battery on. Tank filled yesterday pm |
| Mon | 07:42 | DRIVE | Shop to LIV |   |   |   | 5.6 |   |   |
| Mon | 07:47 | STOP | LIV | P-01 | 0.8 | 1.5 |   | 3 |   |
| Mon | 07:50 | STOP | LIV | T-01 | 0.7 | 4.1 |   | 8 |   |
| Mon | 07:54 | STOP | LIV | P-02 | 0.8 | 1.5 |   | 2.8 |   |
| Mon | 07:57 | STOP | LIV | T-02 | 0.9 | 1.7 |   | 3.2 |   |
| Mon | 07:59 | STOP | LIV | P-03 | 0.7 | 1.4 |   | 3 |   |
| Mon | 08:01 | STOP | LIV | T-03 | 0.7 | 1.5 |   | 3.1 |   |
| Mon | 08:04 | STOP | LIV | P-04 | 0.8 | 1.5 |   | 2.9 |   |
| Mon | 08:06 | STOP | LIV | T-04 | 0.7 | 2.5 |   | 4.9 |   |
| Mon | 08:09 | OTHER | LIV |   |   |   | 1.7 |   | shop owner asking about the baskets |
| Mon | 08:11 | STOP | LIV | P-05 | 0.6 | 1.6 |   | 3 |   |
| Mon | 08:13 | STOP | LIV | T-05 | 0.8 | 2.4 |   | 4.8 |   |
| Mon | 08:16 | STOP | LIV | P-06 | 0.9 | 1.4 |   | 2.9 |   |
| Mon | 08:18 | STOP | NPU | P-07 | 0.8 | 1.4 |   | 2.8 |   |
| Mon | 08:21 | STOP | NPU | T-06 | 0.8 | 4.1 |   | 7.8 |   |
| Mon | 08:26 | STOP | NPU | P-08 | 0.8 | 1.5 |   | 3 |   |
| Mon | 08:28 | STOP | NPU | T-07 | 0.6 | 2.5 |   | 5 |   |
| Mon | 08:31 | RFL-DRV | NPU to shop |   |   |   | 5.9 |   |   |
| Mon | 08:37 | REFILL | Shop |   |   |   | 12.6 | 60.2 | hose bib, incl. hook up |
| Mon | 08:49 | RFL-DRV | shop to NPU |   |   |   | 6.8 |   |   |
| Mon | 08:56 | STOP | NPU | P-09 | 0.6 | 1.4 |   | 2.8 |   |
| Mon | 08:58 | STOP | NPU | P-10 | 0.8 | 1.4 |   | 2.8 |   |
| Mon | 09:00 | STOP | NPU | T-08 | 1 | 1.6 |   | 3 |   |
| Mon | 09:03 | STOP | NPU | P-11 | 1.3 | 1.5 |   | 3 |   |
| Mon | 09:06 | STOP | NPU | T-09 | 1.3 | 2.7 |   | 5.1 |   |
| Mon | 09:10 | STOP | NPU | P-12 | 1.3 | 1.4 |   | 2.9 |   |
| Mon | 09:13 | STOP | NPU | P-13 | 1 | 1.4 |   | 2.9 |   |
| Mon | 09:15 | STOP | NPU | T-10 | 1.1 | 2.4 |   | 5 |   |
| Mon | 09:18 | STOP | NPU | P-14 | 1.2 | 1.4 |   | 2.8 |   |
| Mon | 09:21 | STOP | NPU | T-11 | 0.9 | 4.1 |   | 7.9 |   |
| Mon | 09:26 | WAIT | NPU |   |   |   | 3 |   | beer delivery, waited for him to pull out |
| Mon | 09:29 | STOP | NPU | P-15 | 1.2 | 1.6 |   | 3.2 |   |
| Mon | 09:32 | STOP | NPU | P-16 | 1 | 1.4 |   | 2.9 | car over the curb line |
| Mon | 09:34 | STOP | NPU | T-12 | 1.3 | 1.4 |   | 2.8 |   |
| Mon | 09:37 | BREAK | NPU |   |   |   | 15 |   |   |
| Mon | 09:52 | STOP | NPU | P-17 | 1 | 1.5 |   | 2.9 |   |
| Mon | 09:54 | STOP | NPU | T-13 | 1.3 | 4.2 |   | 8 | walked hose around a van |
| Mon | 10:00 | STOP | NPU | P-18 | 0.8 | 1.5 |   | 2.9 |   |
| Mon | 10:02 | RFL-DRV | NPL to shop |   |   |   | 8.2 |   |   |
| Mon | 10:10 | REFILL | Shop |   |   |   | 12.8 | 60.9 | hose bib, incl. hook up |
| Mon | 10:23 | RFL-DRV | shop to NPL |   |   |   | 7.4 |   |   |
| Mon | 10:31 | STOP | NPL | P-19 | 1 | 1.4 |   | 2.9 |   |
| Mon | 10:33 | STOP | NPL | T-14 | 1.1 | 2.5 |   | 5 |   |
| Mon | 10:37 | STOP | NPL | P-20 | 1.1 | 1.5 |   | 3 |   |
| Mon | 10:39 | STOP | NPL | T-15 | 1.3 | 1.4 |   | 2.9 |   |
| Mon | 10:42 | OTHER | NPL |   |   |   | 2.8 |   | re-seated the drip tray |
| Mon | 10:45 | STOP | NPL | P-21 | 1.1 | 1.4 |   | 2.8 |   |
| Mon | 10:47 | WAIT | NPL |   |   |   | 2.9 |   | box truck in the curb lane |
| Mon | 10:50 | STOP | NPL | T-16 | 1.1 | 2.6 |   | 5 |   |
| Mon | 10:54 | STOP | NPL | P-22 | 0.8 | 1.5 |   | 3 | walked hose around a van |
| Mon | 10:56 | STOP | NPL | T-17 | 1.3 | 2.4 |   | 5 |   |
| Mon | 11:00 | STOP | NPL | P-23 | 1.2 | 1.5 |   | 3 | walked hose around a van |
| Mon | 11:03 | STOP | NPL | T-18 | 1.5 | 1.4 |   | 2.8 |   |
| Mon | 11:05 | STOP | NPL | P-24 | 1.1 | 1.6 |   | 3.2 |   |
| Mon | 11:08 | STOP | NPL | T-19 | 1.2 | 2.6 |   | 5.1 |   |
| Mon | 11:12 | STOP | NPL | P-25 | 1.1 | 1.4 |   | 2.8 |   |

… (242 more rows in the original file)

**Sheet: Log data**

| Watering log |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from watering\_log\_2026.xlsx. Paid minutes column added. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Round | Crew | Start | Done | Lunch min | Loads | Gal | High F | Notes | Paid min |
| 2026-05-20 | Wed | Full | HY/AM | 07:30 | 15:50 | 30 | 6 | 338 | 74 | First full round, baskets up Mon-Tue | 470 |
| 2026-05-21 | Thu | Bskt | HY/AM | 07:30 | 11:25 | 0 | 3 | 146 | 69 |   | 235 |
| 2026-05-22 | Fri | Full | HY/AM | 07:30 | 15:40 | 30 | 6 | 331 | 71 |   | 460 |
| 2026-05-23 | Sat | Bskt | HY/JV | 07:30 | 11:30 | 0 | 3 | 147 | 73 | Jeff in for Adam | 240 |
| 2026-05-25 | Mon | none |   |   |   |   |   |   | 77 | Memorial Day, no round |   |
| 2026-05-26 | Tue | Full | HY/AM | 07:30 | 15:55 | 30 | 6 | 342 | 79 | Mon round moved to Tue | 475 |
| 2026-05-27 | Wed | Bskt | HY/AM | 07:30 | 11:15 | 0 | 3 | 143 | 76 |   | 225 |
| 2026-05-28 | Thu | Full | HY/AM | 07:30 | 15:35 | 30 | 6 | 329 | 75 | Flipped the week b/c of holiday | 455 |
| 2026-05-29 | Fri | Bskt | HY/AM | 07:30 | 11:25 | 0 | 3 | 145 | 78 |   | 235 |
| 2026-05-30 | Sat | Bskt | AM/LR | 07:30 | 11:30 | 0 | 3 | 144 | 80 | Farmers mkt on Bway, long way round | 240 |
| 2026-06-01 | Mon | Full | HY/AM | 07:30 | 15:45 | 30 | 6 | 333 | 78 |   | 465 |
| 2026-06-02 | Tue | Bskt | HY/AM | 07:30 | 11:20 | 0 | 3 | 144 | 77 |   | 230 |
| 2026-06-03 | Wed | Full | HY/AM | 07:30 | 15:55 | 30 | 6 | 334 | 81 | Pump quit on Clinton, battery. Swapped w/ spare | 475 |
| 2026-06-04 | Thu | Bskt | HY/AM | 07:30 | 11:20 | 0 | 3 | 145 | 79 |   | 230 |
| 2026-06-05 | Fri | none |   |   |   |   |   |   | 66 | 1.1 in rain overnight + am, skipped |   |
| 2026-06-06 | Sat | Full | HY/AM | 07:30 | 15:30 | 30 | 6 | 330 | 74 | Fri full round done Sat | 450 |
| 2026-06-08 | Mon | Full | HY/AM | 07:30 | 15:38 | 30 | 6 | 327 | 80 | Keoni along | 458 |
| 2026-06-09 | Tue | Bskt | HY/AM | 07:30 | 11:21 | 0 | 3 | 145 | 82 | Keoni along | 231 |
| 2026-06-10 | Wed | Full | HY/AM | 07:30 | 15:38 | 30 | 6 | 328 | 84 | Keoni along | 458 |
| 2026-06-11 | Thu | Bskt | HY/AM | 07:30 | 11:25 | 0 | 3 | 146 | 86 |   | 235 |
| 2026-06-12 | Fri | Full | HY/AM | 07:30 | 16:10 | 30 | 7 | 372 | 91 | Hot. Gave baskets extra. Got to everything but late. Beds on N Pearl not weeded again | 490 |
| 2026-06-13 | Sat | Bskt | HY/JV | 07:30 | 11:30 | 0 | 3 | 150 | 88 |   | 240 |

## Watering\_Recommendation\_Memo.docx

[Open the file](output/Watering_Recommendation_Memo.docx) · Word document, 100 KB

**MEMO**

**To:** Ingrid Bennett, Executive Director, for the Operations Committee on Monday, June 22  
**From:** Arthur Wells, Grounds Supervisor  
**Date:** June 18, 2026  
**Subject:** How we get watering done by mid-morning (ticket 26-0417)

**I recommend we put a 200-gallon tank and electric pump in the F-250, buy a lighter wand, refill at the Ledger garage on Orange St, and start watering at 6:00 am.** It costs \$3,976 of the \$6,000. Watering drops from 69 crew hours a week to 34 at June’s water needs. In July and August, when the plants take about 60% more water, it drops from 96 to 49. All of that time goes to weeding and beds, starting with the 62 tree pits on N Pearl and Broadway.

**I need two OKs by Monday:** the \$3,976, and the 6:00 start for Hassan and Adam. They both want it, and their hours stay the same.

#### Where the day goes

Keoni timed three rounds on June 8 to 10. This is a full round, baskets plus planters, which we run Monday, Wednesday and Friday. The July bars are worked out from what the plants drank the last two summers.

(picture: Paid hours for one full watering round: this June 7.7 today and 3.7 with the plan; July 10.7 today and 5.5 with the plan.)

Paid hours for the two-person crew, one full round. Double them for crew hours.

- **The tank is too small.** We bought it when we had 24 baskets. We now have 96, plus 40 planters. It runs dry five times on a full day, and each trip back to Tivoli St costs about 26 minutes.

- **The pump is slow.** It puts out 2 gallons a minute. The baskets can take 4 before the soil washes out.

- **The curb is gone after 9:00.** Each stop takes half again as long to set up, and every wait on a delivery truck came after 9:00.

#### What we buy and what we change

| **Buy (Helderberg quote 26-1183)**                                       | **Cost**    |
|--------------------------------------------------------------------------|-------------|
| 200-gallon tank with electric pump and hose reel (line 1)                | \$3,380     |
| Lighter basket wand, 2.6 lb against the 8.2 lb one they use now (line 5) | \$189       |
| Fill hose and backflow preventer, which the garage requires (line 6)     | \$212       |
| Delivery (line 8)                                                        | \$95        |
| Rated straps and hardware (my allowance, not on the quote)               | \$100       |
| **Total**                                                                | **\$3,976** |

- **Swap trucks.** A full 200-gallon tank is too heavy for the Ranger. The F-250 carries it with about 250 lb to spare. Leilani and Jeff take the Ranger for litter and are fine with that.

- **Refill at the garage.** Chidi McCoy has offered it free through September, 5:30 to 8:30 am, Monday to Saturday. One stop of about 20 minutes replaces five trips on a June full day. In July we also need one refill at Tivoli St.

- **Start at 6:00.** The curb is open, and we are out of the dock before 8:30. The pump is electric, so it meets our rule against gas engines before 7:00, which protects the apartments upstairs.

- **Keep two people on the truck,** trading the wand every block. Our insurance carrier requires two at every curb stop.

#### What we get back, and the cheaper option

|                                              | **Today**         | **Low-cost, \$934** | **Recommended, \$3,976** |
|----------------------------------------------|-------------------|---------------------|--------------------------|
| Watering, crew hours a week: June, September | 69                | 45                  | 34                       |
| **Crew hours back a week: June, September**  |                   | **23**              | **34**                   |
| Watering, crew hours a week: July, August    | 96                | 64                  | 49                       |
| **Crew hours back a week: July, August**     |                   | **31**              | **47**                   |
| Worth a week at \$26.40: June / July         |                   | \$616 / \$830       | \$904 / \$1,234          |
| Full round finished: June / July             | 3:40 pm / 6:40 pm | 11:05 am / 2:00 pm  | 9:40 am / 11:30 am       |

This is time, not cash; payroll does not change. The tank arrives as July begins, so the 47 comes first and the 34 applies again in September. The July figures compare with what July would take using today’s rig: about 48 hours a week each for Hassan and Adam, on watering alone. Measured against the 69 hours we spend now, the plan still leaves 20 more hours a week for weeding in July.

**The low-cost option** is a new pump on the old tank (\$438), with the same wand, garage refills and 6:00 start. It gets about two-thirds of the hours for a quarter of the money, and it is a sound fallback if you want to hold cash. I don’t recommend it because the small tank still runs dry eight times on a July full day. July watering would take 64 hours a week, only 5 fewer than now, so the weeding would slip again. The extra \$3,042 buys about 125 more crew hours this season, worth about \$3,300, and the tank is there next year. The 6:00 start alone is free but gives back only 2 to 4 hours a week.

#### Why not the rest of the quote

| **Option**                  | **Cost with extras** | **Why not**                                                                                                                                                           |
|-----------------------------|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 325-gallon tank (line 2)    | \$5,456              | Full, it puts the F-250 about 950 lb over its limit. Filled only to the limit, it holds about what the 200 does for \$1,480 more. Its gas pump can’t run before 7:00. |
| 500-gallon trailer (line 3) | \$10,396             | Over the \$6,000. Four to five weeks out. Gas pump, and 16 feet of trailer behind a truck at the curb.                                                                |
| Planter reservoirs (line 7) | \$2,560 for 40       | They go under the soil, and we planted in May. Worth a look in the fall budget for next spring.                                                                       |

#### When it happens

| **Date**       | **Step**                                                                                                                            |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Mon, June 22   | With your OK, I order the tank (8 to 10 business days). We pick up the wand and fill kit, both in stock.                            |
| Wed, June 24   | 6:00 start and first garage fill, using the Ranger and old tank. This gives back about 9 hours a week, and weeding the pits starts. |
| July 2 to 7    | Tank arrives. We fit it, weigh the loaded truck and swap trucks.                                                                    |
| By Wed, July 8 | New tank on the route. Every tree pit gets a first weeding within a week after that.                                                |
| Sat, Sept 26   | Last round before the baskets come down. The tank comes out for fall leaf work.                                                     |

#### What could change this

- **July 1 to 7 is the tight week.** Plants move to July water before the tank is here. We will spread the planters over six days and Jeff will fill in, but weeding will be thin. If the tank slips past July 7, I would ask to add the \$438 pump kit, which is in stock. That brings the total to \$4,414.

- **If the garage falls through,** we refill at Tivoli St and still get back 31 hours a week in June and 42 in July.

- **Two things to check:** the width between the F-250’s wheel wells, before we order (the tank is 46 inches wide), and my 5-minute estimate for hooking up at the garage, on the first fill.
