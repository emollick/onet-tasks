# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OH-IN\_route\_truck\_financial\_impact.xlsx

[Open the file](output/OH-IN_route_truck_financial_impact.xlsx) · Excel workbook, 452 KB

**Sheet: Summary**

| Ohio and Indiana branches: stay LTL or run route trucks |   |   |   |   |   |
|---|---|---|---|---|---|
| Financial impact, 12 months from October 5, 2026. Volume at the last 52 weeks, diesel at plan. Pre-tax. |   |   |   |   |   |
| The route trucks save \$47,800 in the first year and \$90,000 a year after that. |   |   |   |   |   |
| The one-time costs pay back in 5.6 months, against the 18-month guideline. The proposal's rough figure was \$307,000; it left out truck fuel, other truck charges, freight that stays LTL and the smaller Maumee Central discount. |   |   |   |   |   |
| What we save, by route |   |   |   |   |   |
| 12 months | Route 1<br>Lake Erie | Route 2<br>I-75 / Columbus | Route 3<br>Indiana | Account-<br>wide\* | Total |
| Stay LTL | 320227 | 266216 | 226005 | 0 | 812448 |
| Route trucks, running cost | 235888 | 274750 | 172350 | 39464.2 | 722453 |
| Ongoing annual saving | 84338.6 | -8533.99 | 53655 | -39464.2 | 89995.4 |
| One-time costs | 5150 | 12550 | 5150 | 19360 | 42210 |
| First-year saving | 79188.6 | -21084 | 48505 | -58824.2 | 47785.4 |
| \*Lost discount on our Michigan and vendor inbound freight, plus system setup and load bars. No single route causes these. |   |   |   |   |   |
| If diesel or volume changes |   |   |   |   |   |
| Case | Stay LTL | Route trucks,<br>running cost | Ongoing<br>saving | First-year<br>saving | Payback,<br>months |
| Plan: diesel \$3.80, volume 100% | 812448 | 722453 | 89995.4 | 47785.4 | 5.6283 |
| Diesel \$4.50, volume 100% | 833289 | 740754 | 92535 | 50325 | 5.4738 |
| Diesel \$3.80, volume 90% | 731204 | 706923 | 24280.7 | -17929.3 | 20.861 |
| Both: diesel \$4.50, volume 90% | 749960 | 724890 | 25069.8 | -17140.2 | 20.2044 |
| What drives it |   |   |   |   |   |
| Proposal: LTL paid, less truck miles and stops | 307007 | \$751,907 paid in the last 52 weeks, less about \$445,000 |   |   |   |
| LTL costs more if we stay | 39045.9 | Maumee Central rates go up 5.2% either way; fuel at plan diesel |   |   |   |
| Truck fuel surcharge | -63099.9 | All 146,744 miles, loaded and empty |   |   |   |
| Liftgate, layover, tolls | -68172 | Every run needs a liftgate; Routes 2 and 3 are overnight runs |   |   |   |
| HOTs and overflow still going LTL | -50697.4 | 99 HOTs, and 23 orders past the 26 floor spots |   |   |   |
| Discount lost on other freight | -39464.2 | Account drops from 72.0% to 70.0% off when this freight leaves |   |   |   |
| Dock and branch labor | -18336.1 | 3.5 hours to load each truck; early openings at Toledo and Findlay |   |   |   |
| Carrying cost on added branch stock | -16288 | Branches hold \$101,800 more, at 16% a year |   |   |   |
| Ongoing annual saving | 89995.4 |   |   |   |   |
| Before you sign |   |   |   |   |   |
| 1. Route 1 alone gets nearly the same result with less risk. It would save \$85,300 a year (\$60,800 in the first year) and still save \$59,100 a year at 10% lower volume, because about \$804,000 of freight would stay on Maumee Central (\$765,000 at the lower volume). The 72% discount needs \$750,000, so … |   |   |   |   |   |
| 2. Volume is the risk, not diesel. The trucks are billed full or not. The first-year saving is gone if branch volume drops about 7%, and the ongoing saving at about 14%. At 90% volume, payback is 20.9 months against a guideline of 18. We can leave on 60 days' notice, but the letter does not promise … |   |   |   |   |   |
| 3. Route 2 loses \$8,500 a year against staying LTL. Its trucks would average 13.5 of 26 spots. Dropping only Route 2 takes the total ongoing saving to \$80,800 a year, because its freight would then ship LTL at the lower discount. |   |   |   |   |   |
| 4. Cash. The branches need \$101,800 of added stock in the first month or so. It is not in the saving or the payback. Net of it, the first year uses about \$54,000 of cash. |   |   |   |   |   |
| 5. Not counted: detention. One billed quarter hour at every stop would cost \$20,800 a year. Also not counted: any drop in freight claims (\$9,640 last year), because there is no evidence for an amount. |   |   |   |   |   |
| 6. Cargo liability is capped at \$100,000 a load. An average Indiana truck would carry about \$103,500 of stock at cost. Get the limit raised or the gap insured. |   |   |   |   |   |
| 7. Dates: Maumee Central needs our volume decision by September 18. The truck quote expires September 30. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change the blue cells on yellow. Everything else in the workbook recalculates from here. |   |   |   |   |   |   |
| 1. Cases |   |   |   |   |   |   |
|   | Case 1 | Case 2 | Case 3 | Case 4 |   | Source / note |
| Case name | Base case | Diesel high | Volume -10% | Both |   | Case 1 is the plan. Each case has its own sheet. |
| On-highway diesel, \$/gal | 3.8 | 4.5 | 3.8 | 4.5 |   | FY27 planning rates: plan \$3.80, high case \$4.50. Keep between 3.50 and 4.759 (the range both carrier tables cover). |
| Branch volume, % of last 52 weeks | 1 | 1 | 0.9 | 0.9 |   | Sales is calling volume flat. Scales orders, pieces, LTL charges and added stock. Scheduled runs are billed regardless. |
| 2. Finance planning rates |   |   |   |   |   |   |
| DC hourly labor, loaded, \$/hour | 33.5 |   |   |   |   | FY27 planning rates |
| Branch labor outside posted hours, \$/hour | 36.75 |   |   |   |   | FY27 planning rates. Toledo and Findlay receive before opening. |
| Inventory carrying cost, per year | 0.16 |   |   |   |   | FY27 planning rates, on average inventory at cost |
| Payback guideline, months | 18 |   |   |   |   | FY27 planning rates. One-time cost / ongoing annual saving; stock build excluded. |
| Project expense limit | 50000 |   |   |   |   | FY27 planning rates. Under this, one-time costs are expensed in the year spent. |
| 3. Maumee Central LTL (renewal letter, Aug 14, 2026) |   |   |   |   |   |   |
| Class rate increase, Oct 5, 2026 | 0.052 |   |   |   |   | Every lane. Assumed to raise the minimum charge too. |
| Discount behind the last-12-month figures | 0.72 |   |   |   |   | Used to turn other-freight net linehaul back into gross |
| Discount tier | Net linehaul at least | Discount |   |   |   |   |
| Tier 1 (current) | 750000 | 0.72 |   |   |   | Tier is set on expected net linehaul for the whole account, before fuel and accessorials. |
| Tier 2 | 350000 | 0.7 |   |   |   |   |
| Tier 3 | 0 | 0.675 |   |   |   |   |
| Other freight on the account | Net linehaul, 12 mo |   |   |   |   |   |
| Michigan customer direct | 315452 |   |   |   |   | Stays on Maumee Central either way. Held flat in every case. |
| Vendor inbound (collect) | 96460.2 |   |   |   |   |   |
| Total other freight, net at old rates | 411912 |   |   |   |   |   |
| Total other freight, gross at new rates | 1,547,613.92 |   |   |   |   |   |
| 4. Shiawassee Valley route trucks (quote SV-26-0493) |   |   |   |   |   |   |
| Linehaul, \$/mile | 2.58 |   |   |   |   | All round-trip miles. Firm for 12 months. |
| Stop-off, \$/stop after the first | 85 |   |   |   |   |   |
| Liftgate trailer, \$/run | 65 |   |   |   |   | Sandusky, Lima and Kokomo have no dock, so every run needs one |
| Driver layover, \$/run | 290 |   |   |   |   | Routes 2 and 3 |
| Detention, \$/hour | 80 |   |   |   |   | After 45 free minutes per stop |
| Floor spots per trailer | 26 |   |   |   |   | Proposal. Nothing double-stacks. |
| Maximum load, lb | 43000 |   |   |   |   | Quote, liftgate trailer |
| Route | 1 Lake Erie | 2 I-75 / Columbus | 3 Indiana |   |   |   |
| Delivery stops per run | 4 | 4 | 4 |   |   | Elyria (57) is served through Bedford Heights |
| Round-trip miles | 500 | 583 | 656 |   |   | Legs in the quote add to these totals |
| Runs per week | 2 | 2 | 1 |   |   | Proposal |
| Weeks billed | 52 | 52 | 52 |   |   | Holiday runs slide; none are dropped |
| Layover on this route? (1 = yes) | 0 | 1 | 1 |   |   | Quote |
| Tolls, \$/run | 58 | 0 | 0 |   |   | Quote, at cost |
| Before-opening deliveries per run | 1 | 1 | 0 |   |   | Toledo (1) and Findlay (2) |
| Runs per year | 104 | 104 | 52 |   |   | 104 / 104 / 52, as quoted |
| 5. Labor time (Willie's note, Aug 14) |   |   |   |   |   |   |
| DC minutes per LTL shipment | 25 |   |   |   |   | HOT or standard, any size |
| DC hours per route truck | 3.5 |   |   |   |   | Does not change with how full it is |
| Branch hours per before-opening delivery | 1 |   |   |   |   | One person, one hour early |
| 6. One-time costs (proposal) |   |   |   |   |   |   |
| Item | 1 Lake Erie | 2 I-75 / Columbus | 3 Indiana | Shared | Total |   |
| Electric pallet jacks (Sandusky, Lima, Kokomo) | 5150 | 5150 | 5150 | 0 | 15450 | \$15,450 quote split evenly, one jack per route |
| Route setup in the WMS/TMS | 0 | 0 | 0 | 14500 | 14500 |   |
| Dock bumpers, plate, lighting (Findlay) | 0 | 7400 | 0 | 0 | 7400 |   |
| Load bars, straps, blankets (Flint DC) | 0 | 0 | 0 | 4860 | 4860 |   |
| Total one-time | 5150 | 12550 | 5150 | 19360 | 42210 |   |
| 7. Added branch stock at cost (Amber's numbers, Aug 13) |   |   |   |   |   |   |
| Branch | Route | Cycle stock | Safety stock | Total | Usage / working day |   |
| Toledo | 1 | 3300 | 4200 | 7500 | 8300 |   |
| Sandusky | 1 | 0 | 2400 | 2400 | 4700 |   |
| Bedford Heights | 1 | 7600 | 6300 | 13900 | 12600 |   |
| Akron | 1 | 0 | 2800 | 2800 | 5600 |   |
| Findlay | 2 | 0 | 2200 | 2200 | 4300 |   |

… (36 more rows in the original file)

**Sheet: Fuel tables**

| Carrier fuel surcharge tables |   |   |   |
|---|---|---|---|
| Lower bound of each diesel band. Transcribed from the Maumee Central letter and quote SV-26-0493. |   |   |   |
| Diesel from, \$/gal | LTL, % of net linehaul | Diesel from, \$/gal | Truck, \$/mile |
| 3.4 | 0.255 | 3.5 | 0.38 |
| 3.5 | 0.26 | 3.56 | 0.39 |
| 3.6 | 0.265 | 3.62 | 0.4 |
| 3.7 | 0.27 | 3.68 | 0.41 |
| 3.8 | 0.275 | 3.74 | 0.42 |
| 3.9 | 0.28 | 3.8 | 0.43 |
| 4 | 0.285 | 3.86 | 0.44 |
| 4.1 | 0.29 | 3.92 | 0.45 |
| 4.2 | 0.295 | 3.98 | 0.46 |
| 4.3 | 0.3 | 4.04 | 0.47 |
| 4.4 | 0.305 | 4.1 | 0.48 |
| 4.5 | 0.31 | 4.16 | 0.49 |
| 4.6 | 0.315 | 4.22 | 0.5 |
| 4.7 | 0.32 | 4.28 | 0.51 |
| 4.8 | 0.325 | 4.34 | 0.52 |
| Table ends at 4.899 |   | 4.4 | 0.53 |
|   |   | 4.46 | 0.54 |
|   |   | 4.52 | 0.55 |
|   |   | 4.58 | 0.56 |
|   |   | 4.64 | 0.57 |
|   |   | 4.7 | 0.58 |
|   |   | Table ends at 4.759 |   |

**Sheet: Base case**

| Plan: diesel and volume at plan |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stay LTL against route trucks, 12 months from October 5, 2026. Positive savings favor the route trucks. |   |   |   |   |   |   |
| Diesel, \$/gal | 3.8 |   |   |   |   |   |
| Branch volume, % of last 52 weeks | 1 |   |   |   |   |   |
| LTL fuel surcharge, % of net linehaul | 0.275 |   |   |   |   |   |
| Truck fuel surcharge, \$/mile | 0.43 |   |   |   |   |   |
|   | 1 Lake Erie | 2 I-75 / Columbus | 3 Indiana | Account-wide | Total | How it is figured |
| Volumes |   |   |   |   |   |   |
| LTL shipments if we stay | 589 | 522 | 429 |   | 1540 | History count; billing corrections are not shipments |
| LTL gross charges at new rates | 839398 | 694140 | 593040 |   | 2,126,578.43 | Tariff charges last 52 weeks + increase |
| LTL accessorials | 12340 | 11122 | 8302 |   | 31764 | Liftgate, guaranteed, reweigh as billed. No increase. |
| HOT shipments, still LTL | 40 | 26 | 33 |   | 99 |   |
| HOT gross charges | 23471.6 | 15572.1 | 20395.4 |   | 59439 |   |
| HOT accessorials | 4502 | 2860 | 3759 |   | 11121 |   |
| Standard orders that do not fit, still LTL | 7 | 1 | 15 |   | 23 | Whole orders past 26 spots, in release order (LTL\_DETAIL) |
| Overflow gross charges | 14766.5 | 1586.51 | 26656.2 |   | 43009.2 |   |
| Overflow accessorials | 0 | 0 | 390 |   | 390 |   |
| Truck runs | 104 | 104 | 52 |   | 260 | Billed whatever the load |
| Truck miles | 52000 | 60632 | 34112 |   | 146744 |   |
| Maumee Central discount tier (whole account) |   |   |   |   |   |   |
| Gross on the account if we stay | 3,674,192.35 |   |   |   |   |   |
| Discount if we stay | 0.72 |   |   |   |   |   |
| Expected net linehaul if we stay | 1,028,773.86 |   |   |   |   |   |
| Gross left on the account with route trucks | 1,650,062.13 | Michigan, vendor inbound, HOTs and overflow |   |   |   |   |
| Discount with route trucks | 0.7 |   |   |   |   |   |
| Expected net linehaul with route trucks | 495019 |   |   |   |   |   |
| Stay LTL |   |   |   |   |   |   |
| LTL linehaul after discount | 235032 | 194359 | 166051 | 0 | 595442 |   |
| LTL fuel surcharge | 64633.7 | 53448.8 | 45664.1 | 0 | 163747 |   |
| LTL accessorials | 12340 | 11122 | 8302 | 0 | 31764 |   |
| DC dock labor | 8221.46 | 7286.25 | 5988.12 | 0 | 21495.8 | 25 minutes per shipment |
| Total cost, stay LTL | 320227 | 266216 | 226005 | 0 | 812448 |   |
| Route trucks |   |   |   |   |   |   |
| Truck linehaul | 134160 | 156431 | 88009 | 0 | 378600 |   |
| Truck fuel surcharge | 22360 | 26071.8 | 14668.2 | 0 | 63099.9 |   |
| Stop-off charges | 26520 | 26520 | 13260 | 0 | 66300 | First stop is included |
| Liftgate trailer | 6760 | 6760 | 3380 | 0 | 16900 |   |
| Driver layover | 0 | 30160 | 15080 | 0 | 45240 |   |
| Tolls | 6032 | 0 | 0 | 0 | 6032 |   |
| Detention | 0 | 0 | 0 | 0 | 0 | Zero in the base case; see Risks not in number |
| HOT orders still LTL | 13479.9 | 8816.32 | 11560.2 | 0 | 33856.4 | At the discount the account would then have |
| Overflow still LTL | 5648.18 | 606.84 | 10586 | 0 | 16841 |   |
| Discount lost on Michigan and vendor inbound freight |   |   |   | 39464.2 | 39464.2 | Lower discount on freight that is not moving, with fuel |
| DC dock labor, route trucks | 12194 | 12194 | 6097 | 0 | 30485 | 3.5 hours per truck |
| DC dock labor, HOTs and overflow | 656.042 | 376.875 | 670 | 0 | 1702.92 |   |
| Branch labor before opening | 3822 | 3822 | 0 | 0 | 7644 | Toledo and Findlay |
| Carrying cost on added branch stock | 4256 | 2992 | 9040 | 0 | 16288 | Full 12 months; the build is in the first month or so |
| Less: claims reduction |   |   |   | 0 | 0 | Zero in the base case |
| Total cost, route trucks | 235888 | 274750 | 172350 | 39464.2 | 722453 |   |
| Result |   |   |   |   |   |   |
| Ongoing annual saving | 84338.6 | -8533.99 | 53655 | -39464.2 | 89995.4 |   |
| One-time costs | 5150 | 12550 | 5150 | 19360 | 42210 | Expensed in year one while the total is under the \$50,000 limit |
| First-year saving | 79188.6 | -21084 | 48505 | -58824.2 | 47785.4 |   |
| Payback, months |   |   |   |   | 5.6283 | One-time costs / ongoing annual saving |
| Added branch stock (cash, not in the saving) | 26600 | 18700 | 56500 | 0 | 101800 | Shown separately, per the payback guideline |
| Account-wide: costs no single route causes. The discount tier is set on the whole account, and the system setup and load bars serve all three routes. |   |   |   |   |   |   |

**Sheet: Diesel high**

| Diesel at the high case |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stay LTL against route trucks, 12 months from October 5, 2026. Positive savings favor the route trucks. |   |   |   |   |   |   |
| Diesel, \$/gal | 4.5 |   |   |   |   |   |
| Branch volume, % of last 52 weeks | 1 |   |   |   |   |   |
| LTL fuel surcharge, % of net linehaul | 0.31 |   |   |   |   |   |
| Truck fuel surcharge, \$/mile | 0.54 |   |   |   |   |   |
|   | 1 Lake Erie | 2 I-75 / Columbus | 3 Indiana | Account-wide | Total | How it is figured |
| Volumes |   |   |   |   |   |   |
| LTL shipments if we stay | 589 | 522 | 429 |   | 1540 | History count; billing corrections are not shipments |
| LTL gross charges at new rates | 839398 | 694140 | 593040 |   | 2,126,578.43 | Tariff charges last 52 weeks + increase |
| LTL accessorials | 12340 | 11122 | 8302 |   | 31764 | Liftgate, guaranteed, reweigh as billed. No increase. |
| HOT shipments, still LTL | 40 | 26 | 33 |   | 99 |   |
| HOT gross charges | 23471.6 | 15572.1 | 20395.4 |   | 59439 |   |
| HOT accessorials | 4502 | 2860 | 3759 |   | 11121 |   |
| Standard orders that do not fit, still LTL | 7 | 1 | 15 |   | 23 | Whole orders past 26 spots, in release order (LTL\_DETAIL) |
| Overflow gross charges | 14766.5 | 1586.51 | 26656.2 |   | 43009.2 |   |
| Overflow accessorials | 0 | 0 | 390 |   | 390 |   |
| Truck runs | 104 | 104 | 52 |   | 260 | Billed whatever the load |
| Truck miles | 52000 | 60632 | 34112 |   | 146744 |   |
| Maumee Central discount tier (whole account) |   |   |   |   |   |   |
| Gross on the account if we stay | 3,674,192.35 |   |   |   |   |   |
| Discount if we stay | 0.72 |   |   |   |   |   |
| Expected net linehaul if we stay | 1,028,773.86 |   |   |   |   |   |
| Gross left on the account with route trucks | 1,650,062.13 | Michigan, vendor inbound, HOTs and overflow |   |   |   |   |
| Discount with route trucks | 0.7 |   |   |   |   |   |
| Expected net linehaul with route trucks | 495019 |   |   |   |   |   |
| Stay LTL |   |   |   |   |   |   |
| LTL linehaul after discount | 235032 | 194359 | 166051 | 0 | 595442 |   |
| LTL fuel surcharge | 72859.8 | 60251.4 | 51475.8 | 0 | 184587 |   |
| LTL accessorials | 12340 | 11122 | 8302 | 0 | 31764 |   |
| DC dock labor | 8221.46 | 7286.25 | 5988.12 | 0 | 21495.8 | 25 minutes per shipment |
| Total cost, stay LTL | 328453 | 273019 | 231817 | 0 | 833289 |   |
| Route trucks |   |   |   |   |   |   |
| Truck linehaul | 134160 | 156431 | 88009 | 0 | 378600 |   |
| Truck fuel surcharge | 28080 | 32741.3 | 18420.5 | 0 | 79241.8 |   |
| Stop-off charges | 26520 | 26520 | 13260 | 0 | 66300 | First stop is included |
| Liftgate trailer | 6760 | 6760 | 3380 | 0 | 16900 |   |
| Driver layover | 0 | 30160 | 15080 | 0 | 45240 |   |
| Tolls | 6032 | 0 | 0 | 0 | 6032 |   |
| Detention | 0 | 0 | 0 | 0 | 0 | Zero in the base case; see Risks not in number |
| HOT orders still LTL | 13726.3 | 8979.83 | 11774.4 | 0 | 34480.5 | At the discount the account would then have |
| Overflow still LTL | 5803.22 | 623.499 | 10865.9 | 0 | 17292.6 |   |
| Discount lost on Michigan and vendor inbound freight |   |   |   | 40547.5 | 40547.5 | Lower discount on freight that is not moving, with fuel |
| DC dock labor, route trucks | 12194 | 12194 | 6097 | 0 | 30485 | 3.5 hours per truck |
| DC dock labor, HOTs and overflow | 656.042 | 376.875 | 670 | 0 | 1702.92 |   |
| Branch labor before opening | 3822 | 3822 | 0 | 0 | 7644 | Toledo and Findlay |
| Carrying cost on added branch stock | 4256 | 2992 | 9040 | 0 | 16288 | Full 12 months; the build is in the first month or so |
| Less: claims reduction |   |   |   | 0 | 0 | Zero in the base case |
| Total cost, route trucks | 242010 | 281600 | 176597 | 40547.5 | 740754 |   |
| Result |   |   |   |   |   |   |
| Ongoing annual saving | 86443.2 | -8581.1 | 55220.4 | -40547.5 | 92535 |   |
| One-time costs | 5150 | 12550 | 5150 | 19360 | 42210 | Expensed in year one while the total is under the \$50,000 limit |
| First-year saving | 81293.2 | -21131.1 | 50070.4 | -59907.5 | 50325 |   |
| Payback, months |   |   |   |   | 5.4738 | One-time costs / ongoing annual saving |
| Added branch stock (cash, not in the saving) | 26600 | 18700 | 56500 | 0 | 101800 | Shown separately, per the payback guideline |
| Account-wide: costs no single route causes. The discount tier is set on the whole account, and the system setup and load bars serve all three routes. |   |   |   |   |   |   |

**Sheet: Volume -10%**

| Branch volume 10% lower |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stay LTL against route trucks, 12 months from October 5, 2026. Positive savings favor the route trucks. |   |   |   |   |   |   |
| Diesel, \$/gal | 3.8 |   |   |   |   |   |
| Branch volume, % of last 52 weeks | 0.9 |   |   |   |   |   |
| LTL fuel surcharge, % of net linehaul | 0.275 |   |   |   |   |   |
| Truck fuel surcharge, \$/mile | 0.43 |   |   |   |   |   |
|   | 1 Lake Erie | 2 I-75 / Columbus | 3 Indiana | Account-wide | Total | How it is figured |
| Volumes |   |   |   |   |   |   |
| LTL shipments if we stay | 530.1 | 469.8 | 386.1 |   | 1386 | History count; billing corrections are not shipments |
| LTL gross charges at new rates | 755459 | 624726 | 533736 |   | 1,913,920.59 | Tariff charges last 52 weeks + increase |
| LTL accessorials | 11106 | 10009.8 | 7471.8 |   | 28587.6 | Liftgate, guaranteed, reweigh as billed. No increase. |
| HOT shipments, still LTL | 36 | 23.4 | 29.7 |   | 89.1 |   |
| HOT gross charges | 21124.4 | 14014.9 | 18355.8 |   | 53495.1 |   |
| HOT accessorials | 4051.8 | 2574 | 3383.1 |   | 10008.9 |   |
| Standard orders that do not fit, still LTL | 1.8 | 0 | 8.1 |   | 9.9 | Whole orders past 26 spots, in release order (LTL\_DETAIL) |
| Overflow gross charges | 3607.75 | 0 | 13584.6 |   | 17192.4 |   |
| Overflow accessorials | 0 | 0 | 70.2 |   | 70.2 |   |
| Truck runs | 104 | 104 | 52 |   | 260 | Billed whatever the load |
| Truck miles | 52000 | 60632 | 34112 |   | 146744 |   |
| Maumee Central discount tier (whole account) |   |   |   |   |   |   |
| Gross on the account if we stay | 3,461,534.51 |   |   |   |   |   |
| Discount if we stay | 0.72 |   |   |   |   |   |
| Expected net linehaul if we stay | 969230 |   |   |   |   |   |
| Gross left on the account with route trucks | 1,618,301.46 | Michigan, vendor inbound, HOTs and overflow |   |   |   |   |
| Discount with route trucks | 0.7 |   |   |   |   |   |
| Expected net linehaul with route trucks | 485490 |   |   |   |   |   |
| Stay LTL |   |   |   |   |   |   |
| LTL linehaul after discount | 211528 | 174923 | 149446 | 0 | 535898 |   |
| LTL fuel surcharge | 58170.3 | 48103.9 | 41097.7 | 0 | 147372 |   |
| LTL accessorials | 11106 | 10009.8 | 7471.8 | 0 | 28587.6 |   |
| DC dock labor | 7399.31 | 6557.62 | 5389.31 | 0 | 19346.2 | 25 minutes per shipment |
| Total cost, stay LTL | 288204 | 239595 | 203405 | 0 | 731204 |   |
| Route trucks |   |   |   |   |   |   |
| Truck linehaul | 134160 | 156431 | 88009 | 0 | 378600 |   |
| Truck fuel surcharge | 22360 | 26071.8 | 14668.2 | 0 | 63099.9 |   |
| Stop-off charges | 26520 | 26520 | 13260 | 0 | 66300 | First stop is included |
| Liftgate trailer | 6760 | 6760 | 3380 | 0 | 16900 |   |
| Driver layover | 0 | 30160 | 15080 | 0 | 45240 |   |
| Tolls | 6032 | 0 | 0 | 0 | 6032 |   |
| Detention | 0 | 0 | 0 | 0 | 0 | Zero in the base case; see Risks not in number |
| HOT orders still LTL | 12131.9 | 7934.69 | 10404.2 | 0 | 30470.8 | At the discount the account would then have |
| Overflow still LTL | 1379.97 | 0 | 5266.33 | 0 | 6646.29 |   |
| Discount lost on Michigan and vendor inbound freight |   |   |   | 39464.2 | 39464.2 | Lower discount on freight that is not moving, with fuel |
| DC dock labor, route trucks | 12194 | 12194 | 6097 | 0 | 30485 | 3.5 hours per truck |
| DC dock labor, HOTs and overflow | 527.625 | 326.625 | 527.625 | 0 | 1381.88 |   |
| Branch labor before opening | 3822 | 3822 | 0 | 0 | 7644 | Toledo and Findlay |
| Carrying cost on added branch stock | 3830.4 | 2692.8 | 8136 | 0 | 14659.2 | Full 12 months; the build is in the first month or so |
| Less: claims reduction |   |   |   | 0 | 0 | Zero in the base case |
| Total cost, route trucks | 229718 | 272912 | 164828 | 39464.2 | 706923 |   |
| Result |   |   |   |   |   |   |
| Ongoing annual saving | 58486.1 | -33317.7 | 38576.5 | -39464.2 | 24280.7 |   |
| One-time costs | 5150 | 12550 | 5150 | 19360 | 42210 | Expensed in year one while the total is under the \$50,000 limit |
| First-year saving | 53336.1 | -45867.7 | 33426.5 | -58824.2 | -17929.3 |   |
| Payback, months |   |   |   |   | 20.861 | One-time costs / ongoing annual saving |
| Added branch stock (cash, not in the saving) | 23940 | 16830 | 50850 | 0 | 91620 | Shown separately, per the payback guideline |
| Account-wide: costs no single route causes. The discount tier is set on the whole account, and the system setup and load bars serve all three routes. |   |   |   |   |   |   |

**Sheet: Both**

| High diesel and 10% lower volume |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stay LTL against route trucks, 12 months from October 5, 2026. Positive savings favor the route trucks. |   |   |   |   |   |   |
| Diesel, \$/gal | 4.5 |   |   |   |   |   |
| Branch volume, % of last 52 weeks | 0.9 |   |   |   |   |   |
| LTL fuel surcharge, % of net linehaul | 0.31 |   |   |   |   |   |
| Truck fuel surcharge, \$/mile | 0.54 |   |   |   |   |   |
|   | 1 Lake Erie | 2 I-75 / Columbus | 3 Indiana | Account-wide | Total | How it is figured |
| Volumes |   |   |   |   |   |   |
| LTL shipments if we stay | 530.1 | 469.8 | 386.1 |   | 1386 | History count; billing corrections are not shipments |
| LTL gross charges at new rates | 755459 | 624726 | 533736 |   | 1,913,920.59 | Tariff charges last 52 weeks + increase |
| LTL accessorials | 11106 | 10009.8 | 7471.8 |   | 28587.6 | Liftgate, guaranteed, reweigh as billed. No increase. |
| HOT shipments, still LTL | 36 | 23.4 | 29.7 |   | 89.1 |   |
| HOT gross charges | 21124.4 | 14014.9 | 18355.8 |   | 53495.1 |   |
| HOT accessorials | 4051.8 | 2574 | 3383.1 |   | 10008.9 |   |
| Standard orders that do not fit, still LTL | 1.8 | 0 | 8.1 |   | 9.9 | Whole orders past 26 spots, in release order (LTL\_DETAIL) |
| Overflow gross charges | 3607.75 | 0 | 13584.6 |   | 17192.4 |   |
| Overflow accessorials | 0 | 0 | 70.2 |   | 70.2 |   |
| Truck runs | 104 | 104 | 52 |   | 260 | Billed whatever the load |
| Truck miles | 52000 | 60632 | 34112 |   | 146744 |   |
| Maumee Central discount tier (whole account) |   |   |   |   |   |   |
| Gross on the account if we stay | 3,461,534.51 |   |   |   |   |   |
| Discount if we stay | 0.72 |   |   |   |   |   |
| Expected net linehaul if we stay | 969230 |   |   |   |   |   |
| Gross left on the account with route trucks | 1,618,301.46 | Michigan, vendor inbound, HOTs and overflow |   |   |   |   |
| Discount with route trucks | 0.7 |   |   |   |   |   |
| Expected net linehaul with route trucks | 485490 |   |   |   |   |   |
| Stay LTL |   |   |   |   |   |   |
| LTL linehaul after discount | 211528 | 174923 | 149446 | 0 | 535898 |   |
| LTL fuel surcharge | 65573.8 | 54226.2 | 46328.3 | 0 | 166128 |   |
| LTL accessorials | 11106 | 10009.8 | 7471.8 | 0 | 28587.6 |   |
| DC dock labor | 7399.31 | 6557.62 | 5389.31 | 0 | 19346.2 | 25 minutes per shipment |
| Total cost, stay LTL | 295607 | 245717 | 208635 | 0 | 749960 |   |
| Route trucks |   |   |   |   |   |   |
| Truck linehaul | 134160 | 156431 | 88009 | 0 | 378600 |   |
| Truck fuel surcharge | 28080 | 32741.3 | 18420.5 | 0 | 79241.8 |   |
| Stop-off charges | 26520 | 26520 | 13260 | 0 | 66300 | First stop is included |
| Liftgate trailer | 6760 | 6760 | 3380 | 0 | 16900 |   |
| Driver layover | 0 | 30160 | 15080 | 0 | 45240 |   |
| Tolls | 6032 | 0 | 0 | 0 | 6032 |   |
| Detention | 0 | 0 | 0 | 0 | 0 | Zero in the base case; see Risks not in number |
| HOT orders still LTL | 12353.7 | 8081.85 | 10596.9 | 0 | 31032.5 | At the discount the account would then have |
| Overflow still LTL | 1417.85 | 0 | 5408.97 | 0 | 6826.81 |   |
| Discount lost on Michigan and vendor inbound freight |   |   |   | 40547.5 | 40547.5 | Lower discount on freight that is not moving, with fuel |
| DC dock labor, route trucks | 12194 | 12194 | 6097 | 0 | 30485 | 3.5 hours per truck |
| DC dock labor, HOTs and overflow | 527.625 | 326.625 | 527.625 | 0 | 1381.88 |   |
| Branch labor before opening | 3822 | 3822 | 0 | 0 | 7644 | Toledo and Findlay |
| Carrying cost on added branch stock | 3830.4 | 2692.8 | 8136 | 0 | 14659.2 | Full 12 months; the build is in the first month or so |
| Less: claims reduction |   |   |   | 0 | 0 | Zero in the base case |
| Total cost, route trucks | 235698 | 279729 | 168916 | 40547.5 | 724890 |   |
| Result |   |   |   |   |   |   |
| Ongoing annual saving | 59909.9 | -34012.1 | 39719.4 | -40547.5 | 25069.8 |   |
| One-time costs | 5150 | 12550 | 5150 | 19360 | 42210 | Expensed in year one while the total is under the \$50,000 limit |
| First-year saving | 54759.9 | -46562.1 | 34569.4 | -59907.5 | -17140.2 |   |
| Payback, months |   |   |   |   | 20.2044 | One-time costs / ongoing annual saving |
| Added branch stock (cash, not in the saving) | 23940 | 16830 | 50850 | 0 | 91620 | Shown separately, per the payback guideline |
| Account-wide: costs no single route causes. The discount tier is set on the whole account, and the system setup and load bars serve all three routes. |   |   |   |   |   |   |

**Sheet: Route options**

| Which routes to move |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every combination of the three routes, with the discount tier reset for what stays on Maumee Central. Routes not moved stay LTL. |   |   |   |   |   |   |   |   |   |   |   |
| Base case |   |   |   |   |   |   |   |   |   |   |   |
| Routes moved | R1 | R2 | R3 | Net linehaul left on Maumee | Discount | Stay LTL | With routes moved | Ongoing saving | One-time | First-year saving | Added stock |
| All three (the proposal) | 1 | 1 | 1 | 495019 | 0.7 | 812448 | 722453 | 89995.4 | 42210 | 47785.4 | 101800 |
| Route 1 only | 1 | 0 | 0 | 804449 | 0.72 | 812448 | 727135 | 85313.6 | 24510 | 60803.6 | 26600 |
| Route 3 only | 0 | 0 | 1 | 875897 | 0.72 | 812448 | 757594 | 54854.8 | 24510 | 30344.8 | 56500 |
| Route 2 only | 0 | 1 | 0 | 839219 | 0.72 | 812448 | 820545 | -8096.45 | 31910 | -40006.5 | 18700 |
| Routes 1 and 3 | 1 | 0 | 1 | 698113 | 0.7 | 812448 | 731620 | 80828.8 | 29660 | 51168.8 | 83100 |
| Routes 1 and 2 | 1 | 1 | 0 | 658815 | 0.7 | 812448 | 791230 | 21217.9 | 37060 | -15842.1 | 45300 |
| Routes 2 and 3 | 0 | 1 | 1 | 735367 | 0.7 | 812448 | 828196 | -15747.8 | 37060 | -52807.8 | 75200 |
| Diesel high |   |   |   |   |   |   |   |   |   |   |   |
| Routes moved | R1 | R2 | R3 | Net linehaul left on Maumee | Discount | Stay LTL | With routes moved | Ongoing saving | One-time | First-year saving | Added stock |
| All three (the proposal) | 1 | 1 | 1 | 495019 | 0.7 | 833289 | 740754 | 92535 | 42210 | 50325 | 101800 |
| Route 1 only | 1 | 0 | 0 | 804449 | 0.72 | 833289 | 745844 | 87445 | 24510 | 62935 | 26600 |
| Route 3 only | 0 | 0 | 1 | 875897 | 0.72 | 833289 | 776836 | 56453.1 | 24510 | 31943.1 | 56500 |
| Route 2 only | 0 | 1 | 0 | 839219 | 0.72 | 833289 | 841420 | -8131.55 | 31910 | -40041.5 | 18700 |
| Routes 1 and 3 | 1 | 0 | 1 | 698113 | 0.7 | 833289 | 750359 | 82929.6 | 29660 | 53269.6 | 83100 |
| Routes 1 and 2 | 1 | 1 | 0 | 658815 | 0.7 | 833289 | 811512 | 21776.9 | 37060 | -15283.1 | 45300 |
| Routes 2 and 3 | 0 | 1 | 1 | 735367 | 0.7 | 833289 | 849189 | -15900.4 | 37060 | -52960.4 | 75200 |
| Volume -10% |   |   |   |   |   |   |   |   |   |   |   |
| Routes moved | R1 | R2 | R3 | Net linehaul left on Maumee | Discount | Stay LTL | With routes moved | Ongoing saving | One-time | First-year saving | Added stock |
| All three (the proposal) | 1 | 1 | 1 | 485490 | 0.7 | 731204 | 706923 | 24280.7 | 42210 | -17929.3 | 91620 |
| Route 1 only | 1 | 0 | 0 | 764626 | 0.72 | 731204 | 672087 | 59116.8 | 24510 | 34606.8 | 23940 |
| Route 3 only | 0 | 0 | 1 | 828727 | 0.72 | 731204 | 691813 | 39391 | 24510 | 14881 | 50850 |
| Route 2 only | 0 | 1 | 0 | 798230 | 0.72 | 731204 | 764164 | -32960.3 | 31910 | -64870.3 | 16830 |
| Routes 1 and 3 | 1 | 0 | 1 | 668704 | 0.7 | 731204 | 689536 | 41667.9 | 29660 | 12007.9 | 74790 |
| Routes 1 and 2 | 1 | 1 | 0 | 636029 | 0.7 | 731204 | 759110 | -27906 | 37060 | -64966 | 40770 |
| Routes 2 and 3 | 0 | 1 | 1 | 704708 | 0.7 | 731204 | 784673 | -53469.6 | 37060 | -90529.6 | 67680 |
| Shared one-time costs (system setup, load bars) are carried in full in every combination. A smaller start might need less. |   |   |   |   |   |   |   |   |   |   |   |
| Shiawassee Valley quoted the three routes together. Any smaller combination needs their confirmation that the rates hold. |   |   |   |   |   |   |   |   |   |   |   |
| Maumee Central sets the tier on the volume we expect. A combination near \$750,000 needs Jeanette Coleman to confirm the 72% discount before anyone relies on it. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Walk from proposal**

| From the proposal's rough saving to this one |   |   |
|---|---|---|
| Base case. Positive amounts help the route trucks. |   |   |
| Step | Amount | Why |
| Proposal: LTL paid, less truck mileage and stop charges | 307007 | \$751,907 paid less about \$445,000 |
| LTL costs more next year if we stay | 39045.9 | Rates up 5.2%, fuel surcharge restated at the plan diesel price |
| Truck fuel surcharge | -63099.9 | Left out of the proposal; every mile, loaded or empty |
| Liftgate, layover, tolls | -68172 | Left out of the proposal; also detention if an input is entered |
| HOT orders and overflow that still go LTL | -50697.4 | Proposal counted all LTL spend as going away |
| Smaller discount on Michigan and vendor inbound freight | -39464.2 | Account drops to a lower tier when the branch freight leaves |
| DC and branch labor | -18336.1 | 3.5 dock hours a truck against 25 minutes a shipment, plus early openings at Toledo and Findlay |
| Carrying cost on added branch stock | -16288 | Finance rate on the added stock; includes any claims reduction entered |
| Ongoing annual saving | 89995.4 |   |
| One-time costs | -42210 |   |
| First-year saving | 47785.4 |   |

**Sheet: Risks not in number**

| Risks and upsides not in the number |   |   |   |
|---|---|---|---|
| Each dollar effect is a what-if, not a forecast. Base case amounts. |   |   |   |
| Item | What to know | Annual effect on saving | Basis |
| Detention | Shiawassee bills \$80 an hour after 45 free minutes at each stop. Branch crews do the unloading, three of the branches have no dock, and nobody has timed it. The base case has none. | -20800 | One billed quarter hour at every stop, all 1,040 stops |
| More HOT orders | The proposal assumes HOTs hold. South Bend, Indianapolis and Fort Wayne go from a delivery every 1.7 to 2.5 days to once a week, and inventory planning expects more HOTs if the safety stock is not built. | -42713.1 | Ten more HOTs a month at the average HOT cost |
| Route 1 needs a layover | Route 1 is quoted as a same-day run: 500 miles and four stops. That is roughly 10 hours of driving in a 14-hour duty day. Slow unloading could push it to two days. | -30160 | Layover on every Route 1 run; carrier does not expect this |
| Cargo liability on Route 3 | The quote limits cargo liability to \$100,000 a load. Five days of usage at the Indiana branches is above that before a busy week. Ask for a higher limit or cover the gap. | 103500 | Average Route 3 load at cost. This is a load value, not a saving effect. |
| Cargo liability on Route 1 | The Friday truck carries three days of releases, close to the same \$100,000 limit. | 93600 | Average Friday Route 1 load at cost. Load value, not a saving effect. |
| Getting out | Either side can end the truck agreement on 60 days notice. Linehaul is firm for 12 months only. The Maumee Central letter does not say we would get the 72% discount back if the freight returned. | Not priced | Ask Jeanette Coleman |
| Fewer freight claims | We paid \$9,640 in claims the carrier would not cover. Less handling should help, but there is no evidence for an amount, so none is counted. | 9640 | Upper limit, if every claim went away |
| Elyria and Bedford Heights as one order | Before Elyria closed, both branches were shipped on the same day 44 times as two LTL shipments. Those would go as one now, at a better weight break, so the LTL cost is a little high. | -5900 | Estimate from Bedford Heights rates in the history. Fixed figure, not linked. |
| One-time cost overrun | The total is expensed in year one only while it stays under the project expense limit. | 7790 | Room before the limit. Not a saving effect. |

**Sheet: Truck loads**

| What each truck would have carried |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Last 52 weeks of standard orders put on the proposed schedule. Holiday runs are shown on their nominal day. Volume is at 100% except where marked. |   |   |   |   |   |   |   |
|   | 1 Lake Erie | 2 I-75 / Columbus | 3 Indiana |   |   |   |   |
| Runs | 104 | 104 | 52 |   |   |   |   |
| Average spots released | 17.1923 | 13.4904 | 22.5962 |   |   |   |   |
| Average spots on truck | 16.8846 | 13.4615 | 21.5 |   |   |   |   |
| Average fill | 0.6494 | 0.5178 | 0.8269 |   |   |   |   |
| Most spots released | 31 | 27 | 36 |   |   |   |   |
| Runs over 26 spots | 7 | 1 | 10 |   |   |   |   |
| Heaviest load, lb | 28836 | 26734 | 32829 |   |   |   |   |
| Route | Nominal departure | Run key | Spots released | Weight, lb | Spots on truck (base case) | Spots left for LTL (base case) | Spots left for LTL (vol. -10%) |
| 1 | 2025-08-05 | 145874 | 18 | 16693 | 18 | 0 | 0 |
| 1 | 2025-08-08 | 145877 | 21 | 18774 | 21 | 0 | 0 |
| 1 | 2025-08-12 | 145881 | 23 | 20527 | 23 | 0 | 0 |
| 1 | 2025-08-15 | 145884 | 12 | 9649 | 12 | 0 | 0 |
| 1 | 2025-08-19 | 145888 | 19 | 16911 | 19 | 0 | 0 |
| 1 | 2025-08-22 | 145891 | 24 | 21259 | 24 | 0 | 0 |
| 1 | 2025-08-26 | 145895 | 16 | 15070 | 16 | 0 | 0 |
| 1 | 2025-08-29 | 145898 | 18 | 16854 | 18 | 0 | 0 |
| 1 | 2025-09-02 | 145902 | 9 | 7468 | 9 | 0 | 0 |
| 1 | 2025-09-05 | 145905 | 22 | 19924 | 22 | 0 | 0 |
| 1 | 2025-09-09 | 145909 | 15 | 14003 | 15 | 0 | 0 |
| 1 | 2025-09-12 | 145912 | 21 | 18671 | 21 | 0 | 0 |
| 1 | 2025-09-16 | 145916 | 27 | 24569 | 22 | 5 | 0 |
| 1 | 2025-09-19 | 145919 | 16 | 13930 | 16 | 0 | 0 |
| 1 | 2025-09-23 | 145923 | 21 | 19163 | 21 | 0 | 0 |
| 1 | 2025-09-26 | 145926 | 27 | 24826 | 23 | 4 | 0 |
| 1 | 2025-09-30 | 145930 | 19 | 16187 | 19 | 0 | 0 |
| 1 | 2025-10-03 | 145933 | 22 | 19334 | 22 | 0 | 0 |
| 1 | 2025-10-07 | 145937 | 15 | 12731 | 15 | 0 | 0 |
| 1 | 2025-10-10 | 145940 | 20 | 17532 | 20 | 0 | 0 |
| 1 | 2025-10-14 | 145944 | 20 | 18934 | 20 | 0 | 0 |
| 1 | 2025-10-17 | 145947 | 17 | 14973 | 17 | 0 | 0 |
| 1 | 2025-10-21 | 145951 | 16 | 14451 | 16 | 0 | 0 |
| 1 | 2025-10-24 | 145954 | 27 | 23160 | 21 | 6 | 0 |
| 1 | 2025-10-28 | 145958 | 14 | 11122 | 14 | 0 | 0 |
| 1 | 2025-10-31 | 145961 | 19 | 17326 | 19 | 0 | 0 |
| 1 | 2025-11-04 | 145965 | 18 | 15930 | 18 | 0 | 0 |
| 1 | 2025-11-07 | 145968 | 11 | 10190 | 11 | 0 | 0 |
| 1 | 2025-11-11 | 145972 | 19 | 18493 | 19 | 0 | 0 |
| 1 | 2025-11-14 | 145975 | 19 | 17248 | 19 | 0 | 0 |
| 1 | 2025-11-18 | 145979 | 15 | 13561 | 15 | 0 | 0 |
| 1 | 2025-11-21 | 145982 | 21 | 20160 | 21 | 0 | 0 |
| 1 | 2025-11-25 | 145986 | 16 | 13180 | 16 | 0 | 0 |
| 1 | 2025-11-28 | 145989 | 12 | 10649 | 12 | 0 | 0 |
| 1 | 2025-12-02 | 145993 | 8 | 7280 | 8 | 0 | 0 |
| 1 | 2025-12-05 | 145996 | 26 | 24708 | 26 | 0 | 0 |
| 1 | 2025-12-09 | 146000 | 18 | 16670 | 18 | 0 | 0 |
| 1 | 2025-12-12 | 146003 | 18 | 16558 | 18 | 0 | 0 |
| 1 | 2025-12-16 | 146007 | 15 | 13896 | 15 | 0 | 0 |
| 1 | 2025-12-19 | 146010 | 16 | 14510 | 16 | 0 | 0 |
| 1 | 2025-12-23 | 146014 | 14 | 12676 | 14 | 0 | 0 |
| 1 | 2025-12-26 | 146017 | 5 | 4691 | 5 | 0 | 0 |
| 1 | 2025-12-30 | 146021 | 12 | 11313 | 12 | 0 | 0 |
| 1 | 2026-01-02 | 146024 | 11 | 10654 | 11 | 0 | 0 |
| 1 | 2026-01-06 | 146028 | 13 | 11421 | 13 | 0 | 0 |
| 1 | 2026-01-09 | 146031 | 19 | 15992 | 19 | 0 | 0 |
| 1 | 2026-01-13 | 146035 | 14 | 12126 | 14 | 0 | 0 |
| 1 | 2026-01-16 | 146038 | 12 | 10828 | 12 | 0 | 0 |
| 1 | 2026-01-20 | 146042 | 19 | 16901 | 19 | 0 | 0 |

… (211 more rows in the original file)

**Sheet: LTL\_DETAIL**

| PRO | BOL | SHIP\_DATE | BR | CITY | ST | ZIP | SVC | SPOTS | WEIGHT\_LB | CLASS | GROSS\_CHG | DISC | NET\_LINEHAUL | FSC\_PCT | FSC\_CHG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418206717 | K733110 | 2025-08-04 | 51 | Toledo | OH | 43612 | STD | 4 | 3348 | 77.5 | 1247.46 | 0.72 | 349.29 | 0.27 | 94.31 |
| 418206720 | K733115 | 2025-08-04 | 57 | Elyria | OH | 44035 | STD | 3 | 2868 | 85 | 1376.64 | 0.72 | 385.46 | 0.27 | 104.07 |
| 418206744 | K733117 | 2025-08-04 | 52 | Bedford Heights | OH | 44146 | STD | 3 | 3079 | 92.5 | 1599.23 | 0.72 | 447.78 | 0.27 | 120.9 |
| 418206782 | K733119 | 2025-08-04 | 63 | Dayton | OH | 45414 | STD | 3 | 2737 | 77.5 | 1271.61 | 0.72 | 356.05 | 0.27 | 96.13 |
| 418206793 | K733120 | 2025-08-04 | 71 | South Bend | IN | 46619 | STD | 3 | 2430 | 100 | 1263.11 | 0.72 | 353.67 | 0.27 | 95.49 |
| 418206845 | K733123 | 2025-08-04 | 73 | Indianapolis | IN | 46203 | STD | 2 | 1595 | 92.5 | 1003.6 | 0.72 | 281.01 | 0.27 | 75.87 |
| 418206850 | K733128 | 2025-08-04 | 74 | Fort Wayne | IN | 46808 | STD | 2 | 1505 | 70 | 659.58 | 0.72 | 184.68 | 0.27 | 49.86 |
| 418206929 | K733129 | 2025-08-05 | 53 | Sandusky | OH | 44870 | STD | 1 | 889 | 100 | 607.26 | 0.72 | 170.03 | 0.27 | 45.91 |
| 418207006 | K733131 | 2025-08-05 | 54 | Akron | OH | 44312 | STD | 5 | 4863 | 77.5 | 2259.35 | 0.72 | 632.62 | 0.27 | 170.81 |
| 418207066 | K733136 | 2025-08-05 | 62 | Lima | OH | 45804 | STD | 2 | 1831 | 85 | 912.57 | 0.72 | 255.52 | 0.27 | 68.99 |
| 418207130 | K733141 | 2025-08-05 | 72 | Kokomo | IN | 46902 | STD | 2 | 1795 | 100 | 1169.95 | 0.72 | 327.59 | 0.27 | 88.45 |
| 418207211 | K733147 | 2025-08-06 | 51 | Toledo | OH | 43612 | STD | 4 | 3787 | 92.5 | 1625.76 | 0.72 | 455.21 | 0.27 | 122.91 |
| 418207249 | K733153 | 2025-08-06 | 57 | Elyria | OH | 44035 | HOT | 1 | 775 | 85 | 520 | 0.72 | 145.6 | 0.27 | 39.31 |
| 418207338 | K733155 | 2025-08-06 | 52 | Bedford Heights | OH | 44146 | STD | 3 | 2821 | 85 | 1382.29 | 0.72 | 387.04 | 0.27 | 104.5 |
| 418207430 | K733159 | 2025-08-06 | 63 | Dayton | OH | 45414 | STD | 3 | 2587 | 85 | 1306.43 | 0.72 | 365.8 | 0.27 | 98.77 |
| 418207434 | K733160 | 2025-08-06 | 72 | Kokomo | IN | 46902 | STD | 3 | 2493 | 70 | 1104.15 | 0.72 | 309.16 | 0.27 | 83.47 |
| 418207442 | K733165 | 2025-08-06 | 72 | Kokomo | IN | 46902 | HOT | 1 | 782 | 85 | 523.55 | 0.72 | 146.59 | 0.27 | 39.58 |
| 418207525 | K733170 | 2025-08-07 | 57 | Elyria | OH | 44035 | STD | 4 | 3307 | 70 | 1365.13 | 0.72 | 382.24 | 0.27 | 103.2 |
| 418207611 | K733176 | 2025-08-07 | 52 | Bedford Heights | OH | 44146 | STD | 4 | 3107 | 77.5 | 1400.64 | 0.72 | 392.18 | 0.27 | 105.89 |
| 418207635 | K733178 | 2025-08-07 | 61 | Findlay | OH | 45840 | STD | 2 | 1622 | 92.5 | 808.77 | 0.72 | 226.46 | 0.27 | 61.14 |
| 418207692 | K733183 | 2025-08-07 | 64 | Columbus | OH | 43207 | STD | 3 | 3190 | 85 | 1595 | 0.72 | 446.6 | 0.27 | 120.58 |
| 418207744 | K733187 | 2025-08-07 | 71 | South Bend | IN | 46619 | STD | 3 | 2831 | 77.5 | 1198.08 | 0.72 | 335.46 | 0.27 | 90.57 |
| 418207782 | K733188 | 2025-08-07 | 74 | Fort Wayne | IN | 46808 | STD | 4 | 3698 | 100 | 1901.33 | 0.72 | 532.37 | 0.27 | 143.74 |
| 418207787 | K733190 | 2025-08-08 | 51 | Toledo | OH | 43612 | STD | 3 | 2511 | 77.5 | 935.6 | 0.72 | 261.97 | 0.27 | 70.73 |
| 418207880 | K733192 | 2025-08-08 | 53 | Sandusky | OH | 44870 | STD | 2 | 1726 | 70 | 773.05 | 0.72 | 216.45 | 0.27 | 58.44 |
| 418207917 | K733197 | 2025-08-08 | 54 | Akron | OH | 44312 | STD | 4 | 3366 | 125 | 2277.77 | 0.72 | 637.78 | 0.27 | 172.2 |
| 418207969 | K733203 | 2025-08-08 | 62 | Lima | OH | 45804 | STD | 1 | 679 | 92.5 | 520 | 0.72 | 145.6 | 0.27 | 39.31 |
| 418207996 | K733208 | 2025-08-08 | 63 | Dayton | OH | 45414 | STD | 3 | 2776 | 85 | 1401.88 | 0.72 | 392.53 | 0.27 | 105.98 |
| 418208040 | K733213 | 2025-08-08 | 64 | Columbus | OH | 43207 | STD | 3 | 2715 | 85 | 1357.5 | 0.72 | 380.1 | 0.27 | 102.63 |
| 418208125 | K733219 | 2025-08-08 | 73 | Indianapolis | IN | 46203 | STD | 3 | 2437 | 100 | 1459.52 | 0.72 | 408.67 | 0.27 | 110.34 |
| 418208156 | K733223 | 2025-08-11 | 51 | Toledo | OH | 43612 | STD | 5 | 4798 | 70 | 1671.14 | 0.72 | 467.92 | 0.27 | 126.34 |
| 418208169 | K733227 | 2025-08-11 | 57 | Elyria | OH | 44035 | STD | 3 | 2784 | 85 | 1336.32 | 0.72 | 374.17 | 0.27 | 101.03 |
| 418208186 | K733230 | 2025-08-11 | 52 | Bedford Heights | OH | 44146 | STD | 6 | 5342 | 92.5 | 2330.69 | 0.72 | 652.59 | 0.27 | 176.2 |
| 418208196 | K733232 | 2025-08-11 | 61 | Findlay | OH | 45840 | STD | 2 | 2081 | 85 | 874.02 | 0.72 | 244.73 | 0.27 | 66.08 |
| 418208246 | K733236 | 2025-08-11 | 63 | Dayton | OH | 45414 | STD | 4 | 3620 | 100 | 2065.75 | 0.72 | 578.41 | 0.27 | 156.17 |
| 418208264 | K733241 | 2025-08-11 | 71 | South Bend | IN | 46619 | STD | 2 | 2073 | 92.5 | 1010.79 | 0.72 | 283.02 | 0.27 | 76.42 |
| 418208356 | K733243 | 2025-08-11 | 73 | Indianapolis | IN | 46203 | STD | 5 | 4256 | 77.5 | 2075.23 | 0.72 | 581.06 | 0.27 | 156.89 |
| 418208376 | K733249 | 2025-08-12 | 53 | Sandusky | OH | 44870 | STD | 2 | 1678 | 85 | 873.9 | 0.72 | 244.69 | 0.27 | 66.07 |
| 418208472 | K733252 | 2025-08-12 | 62 | Lima | OH | 45804 | STD | 2 | 2092 | 85 | 930.94 | 0.72 | 260.66 | 0.27 | 70.38 |
| 418208480 | K733255 | 2025-08-12 | 64 | Columbus | OH | 43207 | STD | 5 | 4739 | 85 | 2369.5 | 0.72 | 663.46 | 0.27 | 179.13 |
| 418208510 | K733256 | 2025-08-12 | 72 | Kokomo | IN | 46902 | STD | 2 | 1900 | 92.5 | 1161.68 | 0.72 | 325.27 | 0.27 | 87.82 |
| 418208600 | K733260 | 2025-08-12 | 74 | Fort Wayne | IN | 46808 | STD | 2 | 1602 | 70 | 702.09 | 0.72 | 196.59 | 0.27 | 53.08 |
| 418208629 | K733266 | 2025-08-13 | 51 | Toledo | OH | 43612 | STD | 3 | 2639 | 85 | 1068.8 | 0.72 | 299.26 | 0.27 | 80.8 |
| 418208686 | K733270 | 2025-08-13 | 52 | Bedford Heights | OH | 44146 | STD | 3 | 2313 | 70 | 974.7 | 0.72 | 272.92 | 0.27 | 73.69 |
| 418208747 | K733273 | 2025-08-13 | 63 | Dayton | OH | 45414 | STD | 3 | 2317 | 85 | 1170.09 | 0.72 | 327.63 | 0.27 | 88.46 |
| 418208758 | K733278 | 2025-08-13 | 73 | Indianapolis | IN | 46203 | STD | 3 | 3014 | 125 | 2140.54 | 0.72 | 599.35 | 0.27 | 161.82 |
| 418208810 | K733282 | 2025-08-14 | 57 | Elyria | OH | 44035 | STD | 2 | 1641 | 77.5 | 811.63 | 0.72 | 227.26 | 0.27 | 61.36 |
| 418208853 | K733286 | 2025-08-14 | 52 | Bedford Heights | OH | 44146 | STD | 2 | 1378 | 92.5 | 801.62 | 0.72 | 224.45 | 0.27 | 60.6 |
| 418208924 | K733289 | 2025-08-14 | 61 | Findlay | OH | 45840 | STD | 2 | 1369 | 85 | 643.98 | 0.72 | 180.31 | 0.27 | 48.68 |
| 418208987 | K733293 | 2025-08-14 | 64 | Columbus | OH | 43207 | STD | 5 | 4243 | 100 | 2397.29 | 0.72 | 671.24 | 0.27 | 181.23 |
| 418209040 | K733294 | 2025-08-14 | 71 | South Bend | IN | 46619 | STD | 3 | 2645 | 92.5 | 1289.7 | 0.72 | 361.12 | 0.27 | 97.5 |
| 418209066 | K733300 | 2025-08-14 | 72 | Kokomo | IN | 46902 | HOT | 1 | 729 | 100 | 551.51 | 0.72 | 154.42 | 0.27 | 41.69 |
| 418209105 | K733302 | 2025-08-14 | 73 | Indianapolis | IN | 46203 | STD | 2 | 1994 | 70 | 1017.93 | 0.72 | 285.02 | 0.27 | 76.96 |
| 418209195 | K733306 | 2025-08-14 | 74 | Fort Wayne | IN | 46808 | STD | 2 | 1786 | 77.5 | 837.33 | 0.72 | 234.45 | 0.27 | 63.3 |
| 418209210 | K733307 | 2025-08-15 | 51 | Toledo | OH | 43612 | STD | 3 | 3016 | 92.5 | 1294.77 | 0.72 | 362.54 | 0.27 | 97.89 |
| 418209302 | K733311 | 2025-08-15 | 53 | Sandusky | OH | 44870 | STD | 4 | 3233 | 77.5 | 1383.08 | 0.72 | 387.26 | 0.27 | 104.56 |
| 418209379 | K733312 | 2025-08-15 | 54 | Akron | OH | 44312 | STD | 3 | 2670 | 70 | 1159.58 | 0.72 | 324.68 | 0.27 | 87.66 |
| 418209433 | K733316 | 2025-08-15 | 62 | Lima | OH | 45804 | STD | 3 | 2874 | 92.5 | 1355.67 | 0.72 | 379.59 | 0.27 | 102.49 |
| 418209487 | K733318 | 2025-08-15 | 63 | Dayton | OH | 45414 | STD | 1 | 1072 | 92.5 | 642.7 | 0.72 | 179.96 | 0.27 | 48.59 |

… (1,488 more rows and more columns in the original file)

… (2 more sheets in the original file: Notes, Checks)
