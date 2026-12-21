# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RC-40\_RevE\_cost\_study.xlsx

[Open the file](output/RC-40_RevE_cost_study.xlsx) · Excel workbook, 161 KB

**Sheet: Summary**

| RC-40 Rev E cost study, TP-0417: results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every dollar figure here is a live formula. Change a yellow cell on Inputs and it recalculates. |   |   |   |   |   |   |
| \$ per good unit, FY27 | Average added cost | 95% sure: at least | 95% sure: no more than | Limit | Meets the rule? | Reading |
| RC-40A, if only RC-40A converts | 1.6146 | 0.7004 | 2.5288 | 1.5 | NO | Not settled. One paste event in 14 lots decides it. |
| RC-40B, if only RC-40B converts | 4.5584 | 3.899 | 5.2179 | 1.5 | NO | Settled. Over the limit even at the low end. |
| RC-40A, if both convert | 1.1335 | 0.2258 | 2.0412 | 1.5 | NO | Better parts price, still not proven. |
| RC-40B, if both convert | 4.0681 | 3.4109 | 4.7253 | 1.5 | NO | Over the limit. |
| Both items at planned volume, if both convert | 3.02 | 2.5096 | 3.5304 | 1.5 | NO | Over the limit. |
| Recommendation: convert neither for FY27 now. Stay on Rev D. Run a follow-up on RC-40A only. |   |   |   |   |   |   |
| FY27 dollars | Added cost a year |   |   |   |   |   |
| RC-40A converted alone | 31000.3 |   |   |   |   |   |
| RC-40B converted alone | 157540 |   |   |   |   |   |
| Both converted | 162356 |   |   |   |   |   |
| Average cost of a good unit | Rev D | Rev E | Added |   |   |   |
| RC-40A, one item converts | 41.8541 | 43.4687 | 1.6146 |   |   |   |
| RC-40B, one item converts | 45.6626 | 50.221 | 4.5584 |   |   |   |
| Both, weighted by FY27 units, both convert | 44.3024 | 47.3224 | 3.02 |   |   |   |
| Sheets |   |   |   |   |   |   |
| Memo trace | Each memo number, linked to its cell |   |   |   |   |   |
| Inputs | Rates, prices, quotes, plan, switches |   |   |   |   |   |
| Lots | All 48 lots, cost built up line by line |   |   |   |   |   |
| Pairs | 24 pair differences and the 95% test |   |   |   |   |   |
| Drivers | Where the difference comes from |   |   |   |   |   |
| Holds | 29 open MRB boards |   |   |   |   |   |
| Sensitivity | Other choices and their effect |   |   |   |   |   |
| Stops and paste | Line stops, paste age, changes per lot |   |   |   |   |   |
| Follow-up | Trial size, pass marks, dates, cost |   |   |   |   |   |
| Judgment calls | What was decided and why; both email requests |   |   |   |   |   |
| Data\_ERP, Data\_Units, Data\_MES | Source records |   |   |   |   |   |

**Sheet: Memo trace**

| Where each number in the memo comes from |   |   |   |   |
|---|---|---|---|---|
| The value column is a live link to the cell that calculates it. |   |   |   |   |
| Memo section | Number in the memo | Value | Cell | How it is built |
| Recommendation and table | RC-40A alone: Rev D cost of a good unit | 41.8541 | Drivers!B15 | Drivers, average of 14 Rev D lots |
| Recommendation and table | RC-40A alone: Rev E cost | 43.4687 | Drivers!C15 | Drivers, average of 14 Rev E lots |
| Recommendation and table | RC-40A alone: added cost, \$1.61 | 1.6146 | Pairs!F35 | Average of 14 pair differences |
| Recommendation and table | RC-40A alone: low end, \$0.70 | 0.7004 | Pairs!F40 | 95% lower bound |
| Recommendation and table | RC-40A alone: high end, \$2.53 | 2.5288 | Pairs!F39 | 95% upper bound, the number the rule tests |
| Recommendation and table | RC-40B alone: Rev D cost | 45.6626 | Drivers!E15 | Drivers, average of 10 Rev D lots |
| Recommendation and table | RC-40B alone: Rev E cost | 50.221 | Drivers!F15 | Drivers, average of 10 Rev E lots |
| Recommendation and table | RC-40B alone: added cost, \$4.56 | 4.5584 | Pairs!H35 | Average of 10 pair differences |
| Recommendation and table | RC-40B alone: low end, \$3.90 | 3.899 | Pairs!H40 | 95% lower bound |
| Recommendation and table | RC-40B alone: high end, \$5.22 | 5.2179 | Pairs!H39 | 95% upper bound |
| Recommendation and table | Both: Rev D cost | 44.3024 | Summary!B21 | Weighted by FY27 units |
| Recommendation and table | Both: Rev E cost | 47.3224 | Summary!C21 | Rev D plus the weighted added cost |
| Recommendation and table | Both: added cost, \$3.02 | 3.02 | Pairs!F46 | Weighted 19,200 and 34,560 units, both-items parts price |
| Recommendation and table | Both: low end | 2.5096 | Pairs!F50 | 95% lower bound |
| Recommendation and table | Both: high end | 3.5304 | Pairs!F49 | 95% upper bound |
| Recommendation and table | In the both-items case, RC-40A, \$1.13 | 1.1335 | Pairs!J35 | Both-items parts price |
| Recommendation and table | In the both-items case, RC-40B, \$4.07 | 4.0681 | Pairs!K35 | Both-items parts price |
| Recommendation and table | RC-40A, yearly cost, about \$31,000 | 31000.3 | Summary!B14 | Added cost x 19,200 units |
| Recommendation and table | RC-40B, yearly cost, about \$158,000 | 157540 | Summary!B15 | Added cost x 34,560 units |
| Recommendation and table | Both, yearly cost, about \$162,000 | 162356 | Summary!B16 | Added cost x 53,760 units |
| Where the added cost comes from | RC-40A drivers: parts | 1.2595 | Drivers!B20 | Drivers, grouped |
| Where the added cost comes from | RC-40A drivers: setup and paste change | 0.3301 | Drivers!B21 |   |
| Where the added cost comes from | RC-40A drivers: run labor | -0.6966 | Drivers!B22 |   |
| Where the added cost comes from | RC-40A drivers: rework | 0.0451 | Drivers!B23 |   |
| Where the added cost comes from | RC-40A drivers: boards that do not ship | 0.6866 | Drivers!B24 |   |
| Where the added cost comes from | RC-40A drivers: oven energy | -0.0101 | Drivers!B25 |   |
| Where the added cost comes from | RC-40B drivers: parts | 1.1999 | Drivers!C20 |   |
| Where the added cost comes from | RC-40B drivers: setup and paste change | 0.4338 | Drivers!C21 |   |
| Where the added cost comes from | RC-40B drivers: run labor | -0.0128 | Drivers!C22 |   |
| Where the added cost comes from | RC-40B drivers: rework | 0.9266 | Drivers!C23 |   |
| Where the added cost comes from | RC-40B drivers: boards that do not ship | 2.0151 | Drivers!C24 |   |
| Where the added cost comes from | RC-40B drivers: oven energy | -0.0041 | Drivers!C25 |   |
| Where the added cost comes from | Halogen-free board, \$1.28 dearer | 1.28 | Inputs!D16 | Inputs, one-item price |
| Where the added cost comes from | Recycled enclosure, 19 cents cheaper | 0.19 | Inputs!D22 | Inputs, one-item price |
| Where the added cost comes from | RC-40B boards lost: Rev E, 5.6% | 0.0565 | Drivers!F30 | Scrapped plus expected scrap among holds |
| Where the added cost comes from | RC-40B boards lost: Rev D, 1.2% | 0.0117 | Drivers!E30 |   |
| What decides RC-40A | Average of the other 13 RC-40A pairs, \$1.12 | 1.1162 | Pairs!F54 | Pairs, without P16 |
| What decides RC-40A | High end without the pair, \$1.38 | 1.3753 | Pairs!F56 | Pairs, without P16 |
| What decides RC-40A | RC-40A with the oxidizer credit, high end, \$1.95 | 1.9484 | Pairs!F39 | \$31,200 / 53,760 units = \$0.58 taken off |
| What decides RC-40A | Other products still on solvent coating, 51,120 units | 51120 | FY27 plan | PX-20, PX-30, VF-5 |
| What decides RC-40A | Rev E oven power saving, one cent | 0.0101 | Drivers!B25 | Submeter kWh x \$0.0935 |
| What decides RC-40A | Stop on January 6, 3 h 41 min | 3.6833 | Stops and paste!I9 | Line log, 09:49 to 13:30 |
| What decides RC-40A | Paste age at restart, 4 h 35 min | 4.5833 | Stops and paste!J9 | Line log, laid 08:55 |
| What would settle RC-40A | Chance of passing if ordinary cost is 15 cents higher, closer to even | 0.4469 | Follow-up!D20 | 16-pair row of the table |
| What would settle RC-40A | Pairs needed with no fix, more than 150 | 156.61 | Follow-up!B12 | Follow-up sheet |
| What would settle RC-40A | Cost of one paste change, about \$51 | 50.5625 | Inputs!B55 | 45 labor minutes and 250 g of paste |
| What would settle RC-40A | Loss in the January 6 lot, about \$710 | 711.663 | Stops and paste!I25 | Added cost above an ordinary pair x good units |
| What would settle RC-40A | One extra change in every FY27 lot, 11 cents a unit | 0.1053 | Stops and paste!I24 | \$50.56 / 480 |
| What would settle RC-40A | Follow-up size, 16 pairs | 16 | Follow-up!B10 |   |
| What would settle RC-40A | Chance of passing, about 83% | 0.8307 | Follow-up!B20 | 16-pair row of the table |
| What would settle RC-40A | Share of boards lost on old paste, 23% | 0.2297 | Stops and paste!I37 | 17 of about 74 boards after restart |
| What would settle RC-40A | Failures expected at that rate in 300 boards, about 69 | 68.9189 | Stops and paste!I37 |   |
| What would settle RC-40A | Follow-up cost, about \$14,000 | 14397.2 | Follow-up!B60 | Follow-up sheet, section 6 |
| What would settle RC-40A | Extra parts cost below 15,000 units, \$1.17 | 1.17 | Follow-up!B52 | Quotes Q-8841 and Q-8867 |
| What would settle RC-40A | Units left if Rev E starts in October, 15,840 | 15840 | Follow-up!C48 | FY27 plan, lots by month |
| RC-40B | RC-40B alone, all extra scrap and rework removed, \$1.62 | 1.6168 | Drivers!B36 | Drivers |
| RC-40B | RC-40B with both converted, same case, \$1.15 | 1.1468 | Drivers!B37 | Drivers |

… (5 more rows in the original file)

**Sheet: Inputs**

| Inputs, prices and switches |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = typed from a source file. Yellow = switch or study assumption you can change. Black = calculated. |   |   |   |   |   |   |
| Rates (FY27\_cost\_standards\_RC40.xlsx, Rates) |   |   |   |   |   |   |
| Rate | Value | Unit |   |   |   | Note |
| Direct labor, wage and fringe | 27.4 | \$/hr |   |   |   | Variable |
| Overhead, variable portion | 9.35 | \$/hr |   |   |   | Variable |
| Overhead, fixed portion | 41.2 | \$/hr |   |   |   | Fixed. Includes room 114 exhaust. Not counted: it does not move with Rev D or Rev E. |
| Electricity | 0.0935 | \$/kWh |   |   |   | Variable |
| Labor rate used in the study | 36.75 | \$/hr |   |   |   | Wage plus variable overhead |
| Labor rate per minute | 0.6125 | \$/min |   |   |   |   |
| Part prices by what is converted |   |   |   |   |   |   |
| Part | Part no. | Rev | If only one RC-40 item converts | If both convert | Under 15,000 a year | Basis |
| PCB, FR-4 | 40-1180 | D | 4.86 | 4.86 | 4.86 | Blanket PO 51120, no quantity breaks |
| PCB, halogen-free | 40-2180 | E | 6.14 | 5.81 | 6.88 | Quote Q-8841. The frozen standard (\$5.81) is the 45,000+ price, which needs both items |
| Component kit, RC-40A | 41-1010 | D, E | 18.62 | 18.62 | 18.62 | FY27 contract |
| Component kit, RC-40B | 41-1020 | D, E | 22.14 | 22.14 | 22.14 | FY27 contract |
| Solder paste SAC305, per g | 62-0305 | D | 0.118 | 0.118 | 0.118 | FY27 contract |
| Solder paste SnBiAg LT, per g | 62-0138 | E | 0.092 | 0.092 | 0.092 | FY27 contract |
| Enclosure set, virgin PC | 55-4010 | D | 5.36 | 5.36 | 5.36 | Blanket PO 51133, no quantity breaks |
| Enclosure set, 50% PCR | 55-4050 | E | 5.17 | 5.03 | 5.6 | Quote Q-8867. The frozen standard (\$5.03) is the 45,000+ price, which needs both items |
| Coating, acrylic solvent, per ml | 63-1200 | D | 0.0215 | 0.0215 | 0.0215 | FY27 contract |
| Coating, waterborne UV, per ml | 63-2200 | E | 0.034 | 0.034 | 0.034 | FY27 contract |
| Gasket/hardware/label pack | 57-0041 | D, E | 1.87 | 1.87 | 1.87 | FY27 contract |
| Rev E supplier quotes, by fiscal-year quantity |   |   |   |   |   |   |
| Quote and part | 5,000 to 14,999 | 15,000 to 44,999 | 45,000 and up | Lead time, wk |   |   |
| Q-8841 PCB halogen-free (40-2180) | 6.88 | 6.14 | 5.81 | 7 |   |   |
| Q-8867 Enclosure 50% PCR (55-4050) | 5.6 | 5.17 | 5.03 | 5 |   |   |
| FY27 plan (FY27\_production\_plan\_rev3.xlsx) |   |   |   |   |   |   |
| Item | Lot size | Lots | Units | Share |   |   |
| RC-40A | 480 | 40 | 19200 | 0.3571 |   |   |
| RC-40B | 360 | 96 | 34560 | 0.6429 |   |   |
| Both RC-40 items |   |   | 53760 |   |   |   |
| Price check: RC-40A alone (19,200) and RC-40B alone (34,560) both fall in the 15,000 to 44,999 band, even after scrap. Only the two together (53,760) reach 45,000. |   |   |   |   |   |   |
| Decision rule (TP-0417 Rev B, section 5) |   |   |   |   |   |   |
| Most Rev E may add, \$ per good unit | 1.5 |   |   |   |   |   |
| Confidence required | 0.95 |   |   |   |   | "No more than" is a one-sided test: the 95% upper bound must be at or under the limit. |
| Switches and study assumptions |   |   |   |   |   |   |
| Boards on MRB hold: 1 = past scrap rate, 2 = all scrapped, 3 = all ship | 1 |   |   |   |   | Holds sheet |
| Adjust early Rev E lots for crew learning: 1 = yes, 0 = no | 1 |   |   |   |   | FY27 is regular production with a trained crew. Only run labor is adjusted. |
| RC-40A: first pair with a trained coat crew | 8 |   |   |   |   | Line log: flip fixture 10/09, "going better"; station keeping up by 11/21. Minutes per unit are flat from P08 on. |
| RC-40B: first pair with a trained coat crew | 14 |   |   |   |   | Line log: crew "up to speed" 11/13 (P11), but minutes did not drop until P14. |
| Add back the 12 Rev D boards lost to the 11/04 utility sag: 1 = yes, 0 = no | 1 |   |   |   |   | Boards stopped inside a hot oven are lost on either design, so the loss says nothing about Rev E. |
| Boards lost to the sag (R25-4305) | 12 |   |   |   |   | Defect code OVRB, MES; line log 11/04/25 |
| Spread setup over FY27 lot sizes (480 / 360): 1 = yes, 0 = keep trial lots of 120 | 1 |   |   |   |   | Trial lots were cut to 120 to fit between jobs. Setup is per lot, so it is overstated per unit in the trial. |
| Include fixed overhead in the labor rate: 1 = yes, 0 = no | 0 |   |   |   |   | Trial plan section 4 counts only costs that change with the design. |
| Labor to change paste mid-run, minutes | 45 |   |   |   |   | PS-2207 section 4.1 |
| Paste lost at each change, grams | 250 |   |   |   |   | PS-2207 section 4.1 |
| Extra mid-run paste changes per Rev E lot, above the calculated number | 0 |   |   |   |   | Stops and paste sheet calculates 1 per lot for both items |
| Cost of one paste change | 50.5625 |   |   |   |   |   |

**Sheet: Lots**

| Cost by lot: all 48 trial lots on FY27 prices and FY27 lot sizes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per lot. All formulas. No lot is left out. Raw quantities come from the Data sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | ERP net quantity (issues less returns) |   |
| Pair | Item | Rev | Lot | Line | SMT start | Units started | Shipped | Scrapped | On hold | Check: adds to started | Expected scrap among holds | Sag boards added back | Good units | PCB qty | Kit qty |
| P01 | RC-40A | D | R25-3883 | SMT1 | 2025-09-15 06:59 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 121 |
| P01 | RC-40A | E | R25-3894 | SMT1 | 2025-09-16 12:33 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 122 |
| P02 | RC-40A | D | R25-3943 | SMT1 | 2025-09-26 10:28 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 120 |
| P02 | RC-40A | E | R25-3930 | SMT1 | 2025-09-25 08:30 | 120 | 116 | 4 | 0 | ok | 0 | 0 | 116 | 120 | 120 |
| P05 | RC-40A | D | R25-4048 | SMT1 | 2025-10-08 11:48 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 122 |
| P05 | RC-40A | E | R25-4083 | SMT1 | 2025-10-09 08:03 | 120 | 118 | 2 | 0 | ok | 0 | 0 | 118 | 120 | 121 |
| P06 | RC-40A | D | R25-4108 | SMT1 | 2025-10-15 11:32 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 120 |
| P06 | RC-40A | E | R25-4145 | SMT1 | 2025-10-16 12:41 | 120 | 116 | 4 | 0 | ok | 0 | 0 | 116 | 120 | 122 |
| P08 | RC-40A | D | R25-4215 | SMT1 | 2025-10-30 07:20 | 120 | 118 | 2 | 0 | ok | 0 | 0 | 118 | 120 | 121 |
| P08 | RC-40A | E | R25-4245 | SMT1 | 2025-10-31 13:26 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 122 |
| P10 | RC-40A | D | R25-4305 | SMT1 | 2025-11-04 10:38 | 120 | 108 | 12 | 0 | ok | 0 | 11.8309 | 119.831 | 120 | 121 |
| P10 | RC-40A | E | R25-4328 | SMT1 | 2025-11-05 12:13 | 120 | 118 | 2 | 0 | ok | 0 | 0 | 118 | 120 | 121 |
| P12 | RC-40A | D | R25-4389 | SMT1 | 2025-11-20 07:39 | 120 | 117 | 3 | 0 | ok | 0 | 0 | 117 | 120 | 120 |
| P12 | RC-40A | E | R25-4426 | SMT1 | 2025-11-21 09:27 | 120 | 117 | 3 | 0 | ok | 0 | 0 | 117 | 120 | 122 |
| P13 | RC-40A | D | R25-4461 | SMT1 | 2025-12-03 07:47 | 120 | 117 | 3 | 0 | ok | 0 | 0 | 117 | 120 | 122 |
| P13 | RC-40A | E | R25-4491 | SMT1 | 2025-12-04 08:06 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 122 |
| P15 | RC-40A | D | R25-4584 | SMT1 | 2025-12-15 07:00 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 120 |
| P15 | RC-40A | E | R25-4620 | SMT1 | 2025-12-16 09:36 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 122 |
| P16 | RC-40A | D | R26-4689 | SMT1 | 2026-01-07 07:08 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 121 |
| P16 | RC-40A | E | R26-4654 | SMT1 | 2026-01-06 09:06 | 120 | 102 | 18 | 0 | ok | 0 | 0 | 102 | 120 | 120 |
| P18 | RC-40A | D | R26-4790 | SMT1 | 2026-01-23 11:32 | 120 | 117 | 3 | 0 | ok | 0 | 0 | 117 | 120 | 122 |
| P18 | RC-40A | E | R26-4757 | SMT1 | 2026-01-22 09:19 | 120 | 115 | 5 | 0 | ok | 0 | 0 | 115 | 120 | 122 |
| P19 | RC-40A | D | R26-4822 | SMT1 | 2026-01-30 11:39 | 120 | 118 | 2 | 0 | ok | 0 | 0 | 118 | 120 | 120 |
| P19 | RC-40A | E | R26-4812 | SMT1 | 2026-01-29 08:48 | 120 | 117 | 0 | 3 | ok | 2.4783 | 0 | 117.522 | 120 | 122 |
| P21 | RC-40A | D | R26-4916 | SMT1 | 2026-02-10 07:15 | 120 | 117 | 3 | 0 | ok | 0 | 0 | 117 | 120 | 122 |
| P21 | RC-40A | E | R26-4948 | SMT1 | 2026-02-11 08:16 | 120 | 115 | 0 | 5 | ok | 2.9674 | 0 | 117.033 | 120 | 121 |
| P23 | RC-40A | D | R26-5043 | SMT1 | 2026-02-24 10:36 | 120 | 118 | 0 | 2 | ok | 1.5 | 0 | 118.5 | 120 | 122 |
| P23 | RC-40A | E | R26-5079 | SMT1 | 2026-02-25 08:30 | 120 | 114 | 0 | 6 | ok | 3.9674 | 0 | 116.033 | 120 | 122 |
| P03 | RC-40B | D | R25-3955 | SMT2 | 2025-09-25 08:14 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 120 |
| P03 | RC-40B | E | R25-3991 | SMT2 | 2025-09-26 12:00 | 120 | 112 | 8 | 0 | ok | 0 | 0 | 112 | 120 | 122 |
| P04 | RC-40B | D | R25-4037 | SMT2 | 2025-10-03 11:40 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 122 |
| P04 | RC-40B | E | R25-4001 | SMT2 | 2025-10-02 12:14 | 120 | 116 | 4 | 0 | ok | 0 | 0 | 116 | 120 | 122 |
| P07 | RC-40B | D | R25-4191 | SMT2 | 2025-10-15 06:55 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 121 |
| P07 | RC-40B | E | R25-4161 | SMT2 | 2025-10-14 12:03 | 96 | 89 | 7 | 0 | ok | 0 | 0 | 89 | 96 | 96 |
| P09 | RC-40B | D | R25-4267 | SMT2 | 2025-10-29 06:33 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 121 |
| P09 | RC-40B | E | R25-4296 | SMT2 | 2025-10-30 08:47 | 120 | 110 | 10 | 0 | ok | 0 | 0 | 110 | 120 | 120 |
| P11 | RC-40B | D | R25-4360 | SMT2 | 2025-11-12 11:04 | 120 | 116 | 4 | 0 | ok | 0 | 0 | 116 | 120 | 121 |
| P11 | RC-40B | E | R25-4375 | SMT2 | 2025-11-13 12:22 | 120 | 114 | 6 | 0 | ok | 0 | 0 | 114 | 120 | 122 |
| P14 | RC-40B | D | R25-4524 | SMT2 | 2025-12-08 11:49 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 121 |
| P14 | RC-40B | E | R25-4554 | SMT2 | 2025-12-09 12:47 | 120 | 115 | 5 | 0 | ok | 0 | 0 | 115 | 120 | 121 |
| P17 | RC-40B | D | R26-4729 | SMT2 | 2026-01-14 06:28 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 121 |
| P17 | RC-40B | E | R26-4701 | SMT2 | 2026-01-13 08:55 | 120 | 110 | 10 | 0 | ok | 0 | 0 | 110 | 120 | 122 |
| P20 | RC-40B | D | R26-4894 | SMT2 | 2026-01-28 11:46 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 122 |
| P20 | RC-40B | E | R26-4858 | SMT2 | 2026-01-27 12:13 | 120 | 113 | 7 | 0 | ok | 0 | 0 | 113 | 120 | 120 |
| P22 | RC-40B | D | R26-5007 | SMT2 | 2026-02-12 11:06 | 120 | 119 | 1 | 0 | ok | 0 | 0 | 119 | 120 | 122 |
| P22 | RC-40B | E | R26-4975 | SMT2 | 2026-02-11 07:54 | 120 | 115 | 0 | 5 | ok | 4.2838 | 0 | 115.716 | 120 | 121 |
| P24 | RC-40B | D | R26-5133 | SMT2 | 2026-02-25 11:14 | 120 | 118 | 2 | 0 | ok | 0 | 0 | 118 | 120 | 121 |
| P24 | RC-40B | E | R26-5110 | SMT2 | 2026-02-24 13:24 | 120 | 112 | 0 | 8 | ok | 5.1409 | 0 | 114.859 | 120 | 122 |
|   |   |   | Total |   |   | 5736 | 5560 | 147 | 29 |   | 20.3378 | 11.8309 | 5580.49 |   |   |
| Good units = shipped + holds expected to pass + sag boards added back. Cost of boards that do not ship is what is left after the other elements: spreading a lot's cost over fewer good units. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Pairs**

| Rev E minus Rev D, pair by pair, and the decision test |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Set Use to 0 to see the answer without a pair. |   |   |   |   |   |   |   |   |   |   |   |
| Pair | Item | Rev D lot | Rev E lot | Use | Rev D, one converts | Rev E, one converts | ADDED COST, one converts | Rev D, both convert | Rev E, both convert | ADDED COST, both convert | Note |
| P01 | RC-40A | R25-3883 | R25-3894 | 1 | 41.8074 | 42.6024 | 0.795 | 41.8074 | 42.1296 | 0.3222 | First Rev E lot on SMT1. Run labor set to trained-crew level. |
| P02 | RC-40A | R25-3943 | R25-3930 | 1 | 41.9127 | 43.524 | 1.6114 | 41.9127 | 43.0414 | 1.1288 | Run labor set to trained-crew level. |
| P05 | RC-40A | R25-4048 | R25-4083 | 1 | 42.0138 | 42.6267 | 0.6129 | 42.0138 | 42.1511 | 0.1373 | Run labor set to trained-crew level. |
| P06 | RC-40A | R25-4108 | R25-4145 | 1 | 41.4466 | 43.6053 | 2.1588 | 41.4466 | 43.1239 | 1.6774 | Run labor set to trained-crew level. Printer fault 31 min; crew swapped the paste before restart; no non-wet boards. |
| P08 | RC-40A | R25-4215 | R25-4245 | 1 | 42.1154 | 42.7349 | 0.6195 | 42.1154 | 42.2621 | 0.1468 |   |
| P10 | RC-40A | R25-4305 | R25-4328 | 1 | 41.7379 | 42.5391 | 0.8012 | 41.7379 | 42.0624 | 0.3244 | Rev D lot hit by utility voltage sag: 12 boards lost in the oven. Added back, because either design would have lost them. |
| P12 | RC-40A | R25-4389 | R25-4426 | 1 | 42.459 | 43.005 | 0.546 | 42.459 | 42.5265 | 0.0675 |   |
| P13 | RC-40A | R25-4461 | R25-4491 | 1 | 42.0215 | 42.5936 | 0.5722 | 42.0215 | 42.1209 | 0.0994 | Rev D lot: same feeder bank fault, 3 h 24 min. No paste loss; Rev D paste lasts 8 hours. |
| P15 | RC-40A | R25-4584 | R25-4620 | 1 | 40.4963 | 42.0262 | 1.5299 | 40.4963 | 41.5534 | 1.0571 |   |
| P16 | RC-40A | R26-4689 | R26-4654 | 1 | 41.5089 | 49.6022 | 8.0933 | 41.5089 | 49.0739 | 7.5651 | R26-4654: feeder stop 3 h 41 min, restarted on paste past its 4-hour life, 17 boards scrapped. KEPT. |
| P18 | RC-40A | R26-4790 | R26-4757 | 1 | 42.7178 | 44.0425 | 1.3248 | 42.7178 | 43.5582 | 0.8404 |   |
| P19 | RC-40A | R26-4822 | R26-4812 | 1 | 40.4927 | 42.1481 | 1.6555 | 40.4927 | 41.6712 | 1.1785 | 3 Rev E boards on MRB hold. |
| P21 | RC-40A | R26-4916 | R26-4948 | 1 | 42.674 | 43.5579 | 0.8838 | 42.674 | 43.0795 | 0.4054 | 5 Rev E boards on MRB hold. |
| P23 | RC-40A | R26-5043 | R26-5079 | 1 | 42.5534 | 43.9535 | 1.4002 | 42.5534 | 43.4722 | 0.9189 | 6 Rev E and 2 Rev D boards on MRB hold. |
| P03 | RC-40B | R25-3955 | R25-3991 | 1 | 45.0196 | 50.5884 | 5.5688 | 45.0196 | 50.0936 | 5.074 | Run labor set to trained-crew level. |
| P04 | RC-40B | R25-4037 | R25-4001 | 1 | 44.911 | 50.1157 | 5.2047 | 44.911 | 49.6343 | 4.7233 | Run labor set to trained-crew level. |
| P07 | RC-40B | R25-4191 | R25-4161 | 1 | 46.0731 | 50.5413 | 4.4682 | 46.0731 | 50.0454 | 3.9723 | Rev E lot started at 96. 24 boards rejected at incoming for scratched mask, not charged. Run labor set to trained-crew level. |
| P09 | RC-40B | R25-4267 | R25-4296 | 1 | 45.9818 | 51.1733 | 5.1914 | 45.9818 | 50.6733 | 4.6914 | Run labor set to trained-crew level. |
| P11 | RC-40B | R25-4360 | R25-4375 | 1 | 47.0044 | 49.707 | 2.7026 | 47.0044 | 49.2172 | 2.2128 | Run labor set to trained-crew level. |
| P14 | RC-40B | R25-4524 | R25-4554 | 1 | 45.3413 | 49.787 | 4.4457 | 45.3413 | 49.3027 | 3.9613 |   |
| P17 | RC-40B | R26-4729 | R26-4701 | 1 | 45.578 | 52.1265 | 6.5486 | 45.578 | 51.6265 | 6.0486 | R26-4701: conveyor stop 2 h 8 min; 7 boards at the end of the lot printed on expired paste. KEPT. |
| P20 | RC-40B | R26-4894 | R26-4858 | 1 | 45.9678 | 50.2085 | 4.2407 | 45.9678 | 49.718 | 3.7503 |   |
| P22 | RC-40B | R26-5007 | R26-4975 | 1 | 45.137 | 48.2593 | 3.1223 | 45.137 | 47.7771 | 2.6401 | 5 Rev E boards on MRB hold. |
| P24 | RC-40B | R26-5133 | R26-5110 | 1 | 45.6117 | 49.7031 | 4.0914 | 45.6117 | 49.2183 | 3.6066 | 8 Rev E boards on MRB hold. |
| Decision test |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | RC-40A, one converts |   | RC-40B, one converts |   | RC-40A, both convert | RC-40B, both convert | How it is calculated |
| Pairs |   |   |   |   | 14 |   | 10 |   | 14 | 10 | Count of pairs with Use = 1 |
| Average added cost, \$ per good unit |   |   |   |   | 1.6146 |   | 4.5584 |   | 1.1335 | 4.0681 | Average of the pair differences |
| Spread between pairs (standard deviation) |   |   |   |   | 1.9315 |   | 1.1375 |   | 1.9178 | 1.1337 | STDEV of the pair differences |
| Standard error |   |   |   |   | 0.5162 |   | 0.3597 |   | 0.5126 | 0.3585 | Spread / square root of pairs |
| t multiplier, one-sided |   |   |   |   | 1.7709 |   | 1.8331 |   | 1.7709 | 1.8331 | TINV(2 x (1 - confidence), pairs - 1) |
| 95% sure it adds no more than |   |   |   |   | 2.5288 |   | 5.2179 |   | 2.0412 | 4.7253 | Average + multiplier x standard error |
| 95% sure it adds at least |   |   |   |   | 0.7004 |   | 3.899 |   | 0.2258 | 3.4109 | Average - multiplier x standard error |
| Limit |   |   |   |   | 1.5 |   | 1.5 |   | 1.5 | 1.5 | Inputs |
| Meets the rule? |   |   |   |   | NO |   | NO |   | NO | NO | YES if the 95% upper figure is at or under the limit |
| Both items together, both converted, weighted by FY27 units |   |   |   |   |   |   |   |   |   |   |   |
| Average added cost |   |   |   |   | 3.02 |   |   |   |   |   | Plan share x average for each item |
| Standard error |   |   |   |   | 0.2943 |   |   |   |   |   | The two items are independent trials |
| Degrees of freedom |   |   |   |   | 18.7668 |   |   |   |   |   | Welch-Satterthwaite |
| 95% sure it adds no more than |   |   |   |   | 3.5304 |   |   |   |   |   |   |
| 95% sure it adds at least |   |   |   |   | 2.5096 |   |   |   |   |   |   |
| Meets the rule? |   |   |   |   | NO |   |   |   |   |   |   |
| RC-40A with and without the pair holding R26-4654 (P16), one item converts |   |   |   |   |   |   |   |   |   |   |   |
| Average without P16 |   |   |   |   | 1.1162 |   |   |   |   |   |   |
| Spread without P16 |   |   |   |   | 0.5241 |   |   |   |   |   |   |
| 95% upper figure without P16 |   |   |   |   | 1.3753 |   |   |   |   |   | Under the limit, but only by removing the loss the trial was meant to find. |
| What the one paste event adds to the RC-40A average |   |   |   |   | 0.4984 |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Drivers**

| What makes up the difference |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Average Rev E lot minus average Rev D lot, \$ per good unit, price if only that item converts. |   |   |   |   |   |   |   |
| Element | RC-40A Rev D | RC-40A Rev E | RC-40A added | RC-40B Rev D | RC-40B Rev E | RC-40B added | Why |
| Circuit board | 4.86 | 6.14 | 1.28 | 4.86 | 6.14 | 1.28 | Halogen-free board: \$6.14 against \$4.86 |
| Component kit | 18.7752 | 18.8528 | 0.0776 | 22.3614 | 22.3614 | 0 | Same kit |
| Solder paste and coating | 0.5957 | 0.7009 | 0.1052 | 0.5983 | 0.6896 | 0.0913 | Rev E paste is cheaper per gram; Rev E coating is dearer and uses more |
| Enclosure and pack | 7.2519 | 7.0486 | -0.2033 | 7.23 | 7.0586 | -0.1714 | Recycled enclosure: \$5.17 against \$5.36 |
| Setup labor | 0.1941 | 0.4189 | 0.2248 | 0.2658 | 0.5591 | 0.2933 | Rev E takes about 330 labor minutes to set up against about 155, spread over FY27 lots |
| Mid-run paste change | 0 | 0.1053 | 0.1053 | 0 | 0.1405 | 0.1405 | Rev E paste lasts 4 hours; FY27 lots run longer, so each needs one change |
| Run labor | 9.0996 | 8.403 | -0.6966 | 9.3442 | 9.3314 | -0.0128 | Conveyor coat saves labor on SMT1 once the crew is trained. No saving yet on SMT2 |
| Rework labor | 0.5455 | 0.5906 | 0.0451 | 0.5171 | 1.4437 | 0.9266 | More repairs on SMT2 |
| Reflow oven energy | 0.0421 | 0.032 | -0.0101 | 0.0342 | 0.0301 | -0.0041 | Rev E draws about 30% less power, worth about one cent |
| Boards that do not ship | 0.49 | 1.1766 | 0.6866 | 0.4517 | 2.4668 | 2.0151 | Scrap, including expected scrap among holds |
| Total, \$ per good unit | 41.8541 | 43.4687 | 1.6146 | 45.6626 | 50.221 | 4.5584 | Added columns equal the Pairs averages when all pairs are in use |
| Check against Pairs |   |   | ok |   |   | ok |   |
| Grouped as shown in the memo |   |   |   |   |   |   |   |
| Group | RC-40A added | RC-40B added |   |   |   |   |   |
| Parts: board, enclosure, paste, coating | 1.2595 | 1.1999 |   |   |   |   |   |
| Setup and mid-run paste change | 0.3301 | 0.4338 |   |   |   |   |   |
| Run labor, trained crew | -0.6966 | -0.0128 |   |   |   |   |   |
| Rework labor | 0.0451 | 0.9266 |   |   |   |   |   |
| Boards that do not ship | 0.6866 | 2.0151 |   |   |   |   |   |
| Oven energy | -0.0101 | -0.0041 |   |   |   |   |   |
| Total | 1.6146 | 4.5584 |   |   |   |   |   |
| Scrap and rework rates |   |   |   |   |   |   |   |
|   | RC-40A Rev D | RC-40A Rev E |   | RC-40B Rev D | RC-40B Rev E |   |   |
| Share of boards not shipping (with expected hold scrap; sag boards out) | 0.0141 | 0.0306 |   | 0.0117 | 0.0565 |   |   |
| Head-in-pillow at U7, all boards found | 0.0077 | 0.0185 |   | 0.0108 | 0.0349 |   |   |
| Non-wet opens, boards | 0 | 17 |   | 0 | 7 |   |   |
| Rework minutes booked per unit started | 0.8827 | 0.8923 |   | 0.8442 | 2.2789 |   |   |
| RC-40B: best case if a process fix removed all the extra scrap and rework |   |   |   |   |   |   |   |
| Added cost, RC-40B alone converted | 1.6168 | Rev E scrap and rework equal to Rev D. Parts, setup and paste change remain. |   |   |   |   |   |
| Added cost at the both-items price | 1.1468 |   |   |   |   |   |   |
| Scrap and rework together, share of the RC-40B increase | 0.6453 |   |   |   |   |   |   |

**Sheet: Holds**

| 29 boards still on MRB hold at 03/13/2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each is charged at the scrap rate already seen for the same item, revision and defect code. |   |   |   |   |   |   |   |   |   |   |   |
| MRB no. | Serial | Lot | Item | Rev | Code | Defect | Opened | Waiting for | Closed units: scrapped | Closed units: all | Chance of scrap used |
| MRB-01116 | RB2213471 | R26-4812 | RC-40A | E | PADL | Lifted pad / laminate damage | 2026-01-29 | Awaiting cross-section | 3 | 3 | 1 |
| MRB-01120 | RB2213487 | R26-4812 | RC-40A | E | HIP | Head-in-pillow, U7 BGA | 2026-01-29 | Awaiting dye-and-pry / X-ray result | 17 | 23 | 0.7391 |
| MRB-01136 | RB2213506 | R26-4812 | RC-40A | E | HIP | Head-in-pillow, U7 BGA | 2026-01-30 | Awaiting dye-and-pry / X-ray result | 17 | 23 | 0.7391 |
| MRB-01160 | RB2214043 | R26-4948 | RC-40A | E | HIP | Head-in-pillow, U7 BGA | 2026-02-11 | Awaiting dye-and-pry / X-ray result | 17 | 23 | 0.7391 |
| MRB-01161 | RB2214059 | R26-4948 | RC-40A | E | VOID | Voiding over limit, Q3/Q4 thermal pad | 2026-02-11 | Awaiting thermal review, Q3/Q4 | 3 | 8 | 0.375 |
| MRB-01164 | RB2214150 | R26-4948 | RC-40A | E | VOID | Voiding over limit, Q3/Q4 thermal pad | 2026-02-11 | Awaiting thermal review, Q3/Q4 | 3 | 8 | 0.375 |
| MRB-01165 | RB2214211 | R26-4975 | RC-40B | E | PADL | Lifted pad / laminate damage | 2026-02-11 | Awaiting cross-section | 10 | 12 | 0.8333 |
| MRB-01168 | RB2214241 | R26-4975 | RC-40B | E | HIP | Head-in-pillow, U7 BGA | 2026-02-11 | Awaiting dye-and-pry / X-ray result | 33 | 37 | 0.8919 |
| MRB-01170 | RB2214247 | R26-4975 | RC-40B | E | PADL | Lifted pad / laminate damage | 2026-02-11 | Awaiting cross-section | 10 | 12 | 0.8333 |
| MRB-01176 | RB2214114 | R26-4948 | RC-40A | E | HIP | Head-in-pillow, U7 BGA | 2026-02-12 | Awaiting dye-and-pry / X-ray result | 17 | 23 | 0.7391 |
| MRB-01177 | RB2214123 | R26-4948 | RC-40A | E | HIP | Head-in-pillow, U7 BGA | 2026-02-12 | Awaiting dye-and-pry / X-ray result | 17 | 23 | 0.7391 |
| MRB-01180 | RB2214255 | R26-4975 | RC-40B | E | HIP | Head-in-pillow, U7 BGA | 2026-02-12 | Awaiting dye-and-pry / X-ray result | 33 | 37 | 0.8919 |
| MRB-01182 | RB2214269 | R26-4975 | RC-40B | E | PADL | Lifted pad / laminate damage | 2026-02-13 | Awaiting cross-section | 10 | 12 | 0.8333 |
| MRB-01193 | RB2214656 | R26-5110 | RC-40B | E | PADL | Lifted pad / laminate damage | 2026-02-24 | Awaiting cross-section | 10 | 12 | 0.8333 |
| MRB-01197 | RB2214698 | R26-5110 | RC-40B | E | VOID | Voiding over limit, Q3/Q4 thermal pad | 2026-02-24 | Awaiting thermal review, Q3/Q4 | 4 | 14 | 0.2857 |
| MRB-01200 | RB2214735 | R26-5110 | RC-40B | E | VOID | Voiding over limit, Q3/Q4 thermal pad | 2026-02-24 | Awaiting thermal review, Q3/Q4 | 4 | 14 | 0.2857 |
| MRB-01202 | RB2214742 | R26-5110 | RC-40B | E | PADL | Lifted pad / laminate damage | 2026-02-24 | Awaiting cross-section | 10 | 12 | 0.8333 |
| MRB-01204 | RB2214508 | R26-5043 | RC-40A | D | PADL | Lifted pad / laminate damage | 2026-02-25 | Awaiting cross-section | 6 | 8 | 0.75 |
| MRB-01206 | RB2214633 | R26-5079 | RC-40A | E | HIP | Head-in-pillow, U7 BGA | 2026-02-25 | Awaiting dye-and-pry / X-ray result | 17 | 23 | 0.7391 |
| MRB-01207 | RB2214688 | R26-5110 | RC-40B | E | VOID | Voiding over limit, Q3/Q4 thermal pad | 2026-02-25 | Awaiting thermal review, Q3/Q4 | 4 | 14 | 0.2857 |
| MRB-01213 | RB2214743 | R26-5110 | RC-40B | E | PADL | Lifted pad / laminate damage | 2026-02-25 | Awaiting cross-section | 10 | 12 | 0.8333 |
| MRB-01217 | RB2214470 | R26-5043 | RC-40A | D | PADL | Lifted pad / laminate damage | 2026-02-26 | Awaiting cross-section | 6 | 8 | 0.75 |
| MRB-01224 | RB2214517 | R26-5079 | RC-40A | E | HIP | Head-in-pillow, U7 BGA | 2026-02-26 | Awaiting dye-and-pry / X-ray result | 17 | 23 | 0.7391 |
| MRB-01225 | RB2214521 | R26-5079 | RC-40A | E | HIP | Head-in-pillow, U7 BGA | 2026-02-26 | Awaiting dye-and-pry / X-ray result | 17 | 23 | 0.7391 |
| MRB-01228 | RB2214594 | R26-5079 | RC-40A | E | VOID | Voiding over limit, Q3/Q4 thermal pad | 2026-02-26 | Awaiting thermal review, Q3/Q4 | 3 | 8 | 0.375 |
| MRB-01230 | RB2214725 | R26-5110 | RC-40B | E | HIP | Head-in-pillow, U7 BGA | 2026-02-26 | Awaiting dye-and-pry / X-ray result | 33 | 37 | 0.8919 |
| MRB-01233 | RB2214732 | R26-5110 | RC-40B | E | HIP | Head-in-pillow, U7 BGA | 2026-02-26 | Awaiting dye-and-pry / X-ray result | 33 | 37 | 0.8919 |
| MRB-01237 | RB2214536 | R26-5079 | RC-40A | E | PADL | Lifted pad / laminate damage | 2026-02-27 | Awaiting cross-section | 3 | 3 | 1 |
| MRB-01240 | RB2214595 | R26-5079 | RC-40A | E | VOID | Voiding over limit, Q3/Q4 thermal pad | 2026-02-27 | Awaiting thermal review, Q3/Q4 | 3 | 8 | 0.375 |
|   |   |   |   |   |   |   |   |   |   | Expected scrap | 20.3378 |
|   |   |   |   |   |   |   |   |   |   | Mean rework min, closed MRB units that shipped | 26.338 |
| 27 of the 29 are Rev E (14 RC-40A, 13 RC-40B). MES and the lot summary count them as neither shipped nor scrapped, so leaving them out flatters Rev E. |   |   |   |   |   |   |   |   |   |   |   |
| In these six lots, every MRB unit closed so far (9) was repaired and shipped. The ones still open may lean toward scrap. Set the hold switch to 2 to see all 29 scrapped. |   |   |   |   |   |   |   |   |   |   |   |
| MRB log and MES agree on every serial: 147 scrapped, 71 reworked and shipped, 29 on hold. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| Does the answer change if we make a different call? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each row is this workbook recalculated with one thing changed. Values are pasted; the switch to reproduce each is named. |   |   |   |   |   |   |   |   |   |
|   | RC-40A, one item converts |   |   |   | RC-40B, one item converts |   |   |   |   |
| Change | Average | 95% upper | Meets rule | Change in avg | Average | 95% upper | Meets rule | Change in avg | To reproduce |
| Study answer | 1.6146 | 2.5288 | NO | 0 | 4.5584 | 5.2179 | NO | 0 |   |
| Parts at the both-items price | 1.1335 | 2.0412 | NO | -0.4811 | 4.0681 | 4.7253 | NO | -0.4904 | Pairs, "both convert" columns |
| All 29 held boards scrapped | 1.667 | 2.5768 | NO | 0.0524 | 4.6418 | 5.282 | NO | 0.0834 | Inputs, hold switch = 2 |
| All 29 held boards ship | 1.5189 | 2.4459 | NO | -0.0957 | 4.3552 | 5.151 | NO | -0.2032 | Inputs, hold switch = 3 |
| No learning adjustment: early lots as recorded | 2.2071 | 3.2095 | NO | 0.5925 | 5.4246 | 6.426 | NO | 0.8661 | Inputs, learning switch = 0 |
| Trained crew from earlier pairs (P06 and P11) | 1.6547 | 2.5737 | NO | 0.0401 | 4.7988 | 5.3818 | NO | 0.2404 | Inputs, first trained pair |
| Trained crew from later pairs (P12 and P20) | 1.6307 | 2.5442 | NO | 0.0161 | 4.363 | 4.9658 | NO | -0.1954 | Inputs, first trained pair |
| Use only the trained-crew pairs (P08 on, P14 on) | 1.7426 | 3.0583 | NO | 0.128 | 4.4897 | 5.6892 | NO | -0.0687 | Pairs, Use = 0 for P01 to P07, P09 and P11 |
| Count the utility sag loss against Rev D | 1.3446 | 2.4264 | NO | -0.27 | 4.5584 | 5.2179 | NO | 0 | Inputs, sag switch = 0 |
| Leave out the sag pair (P10) | 1.6772 | 2.6636 | NO | 0.0626 | 4.5584 | 5.2179 | NO | 0 | Pairs, Use = 0 for P10 |
| Leave out R26-4654 (pair P16), as requested | 1.1162 | 1.3753 | YES | -0.4984 | 4.5584 | 5.2179 | NO | 0 | Pairs, Use = 0 for P16 |
| Leave out both stop pairs on SMT1 (P10 and P16) | 1.1425 | 1.4216 | YES | -0.4721 | 4.5584 | 5.2179 | NO | 0 | Pairs, Use = 0 for P10 and P16 |
| Leave out R26-4701 (pair P17) | 1.6146 | 2.5288 | NO | 0 | 4.3373 | 4.9272 | NO | -0.2211 | Pairs, Use = 0 for P17 |
| Keep setup at trial lots of 120, no mid-run paste change | 2.2217 | 3.1766 | NO | 0.6071 | 5.1082 | 5.7905 | NO | 0.5497 | Inputs, lot switch = 0 |
| Two paste changes per Rev E lot instead of one | 1.7234 | 2.6397 | NO | 0.1088 | 4.7074 | 5.3679 | NO | 0.149 | Inputs, extra paste changes = 1 |
| Full quoting rate, \$77.95 an hour | 1.4067 | 2.7355 | NO | -0.2079 | 6.6375 | 7.6898 | NO | 2.079 | Inputs, fixed overhead switch = 1 |
| Give Rev E the \$0.58 oxidizer credit, as requested | 1.0346 | 1.9488 | NO | -0.58 | 3.9784 | 4.6379 | NO | -0.58 | Study answer less \$0.58 |
| RC-40B fails under every choice. RC-40A passes only if the pair holding R26-4654 is removed. |   |   |   |   |   |   |   |   |   |
| A check that adds in the uncertainty of the learning adjustment itself (jackknife over pairs) gives 95% upper figures of \$2.58 for RC-40A and \$5.35 for RC-40B. Same answer. |   |   |   |   |   |   |   |   |   |

**Sheet: Stops and paste**

| Line stops, paste life and how many mid-run paste changes FY27 lots need |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Paste limits from PS-2207 Rev F. Stops from the SMT line log. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Trial and line stops, from the line log |   |   |   |   |   |   |   |   |   |   |   |
| Date | Line | Lot | Rev | Paste laid | Line stopped | Line restarted | Lot finished | Stop, h | Paste age at restart, h | Paste age at end, h | What happened |
| 10/16/25 | 1 | R25-4145 | E |   | 13:22 | 13:53 | 15:03 | 0.5167 |   |   | Printer wiper fault, 31 min. Crew swapped the bead before restart. 0 non-wet boards. Paste time not logged. |
| 11/04/25 | 1 | R25-4305 | D |   | 11:23 | 13:15 | 14:25 | 1.8667 |   |   | Utility voltage sag, oven stopped. 12 boards lost in the oven. Nothing to do with paste. |
| 12/03/25 | 1 | R25-4461 | D | 07:35 | 08:31 | 11:55 | 13:02 | 3.4 | 4.3333 | 5.45 | Feeder bank 3. Ran on with the same paste, inside its 8-hour life. X-ray and AOI clean for wetting. |
| 01/06/26 | 1 | R26-4654 | E | 08:55 | 09:49 | 13:30 | 14:39 | 3.6833 | 4.5833 | 5.7333 | Feeder bank 3 again. Restarted on paste past its 4-hour life. 17 boards scrapped, non-wet opens. Line card had no paste time. |
| 01/13/26 | 2 | R26-4701 | E | 08:20 | 09:41 | 11:49 | 12:49 | 2.1333 | 3.4833 | 4.4833 | Conveyor jam. Paste passed 4 hours at 12:20, with the lot still running. 7 boards scrapped at the tail end. |
| 01/19/26 | 1 | PX-20 | - |   | 10:25 | 11:15 |   | 0.8333 |   |   | Feeder bank 2, 50 min. Same connector type as bank 3. |
| 02/05/26 | 1 | PX-20 | - |   | 13:35 | 14:55 |   | 1.3333 |   |   | Feeder bank 1, 1 h 20 min. |
| 2. How many paste changes a full FY27 lot needs |   |   |   |   |   |   |   |   |   |   |   |
| Item | Rev | Minutes per board | FY27 lot | Run, h | Paste laid before start, h | Paste age at end, h | Paste life, h | Changes per lot | Margin to next change, h |   |   |
| RC-40A | D | 0.9028 | 480 | 7.2222 | 0.583 | 7.8052 | 8 | 0 | 0.1948 |   |   |
| RC-40A | E | 0.9201 | 480 | 7.3611 | 0.583 | 7.9441 | 4 | 1 | 0.0559 |   |   |
| RC-40B | D | 0.9333 | 360 | 5.6 | 0.583 | 6.183 | 8 | 0 | 1.817 |   |   |
| RC-40B | E | 0.9079 | 360 | 5.4472 | 0.583 | 6.0302 | 4 | 1 | 1.9698 |   |   |
| Paste is laid during setup: 12 min before start on 12/03, 11 min on 01/06, 35 min on 01/13. The longest is used. RC-40A is close to the next change on both designs, so a second Rev E change is tested on Sensitivity. |   |   |   |   |   |   |   |   |   |   |   |
| 3. What stops cost in FY27 |   |   |   |   |   |   |   |   |   |   |   |
| Cost of one paste change at a stop |   |   |   |   |   |   |   | 50.5625 |   |   |   |
| Per unit if every FY27 RC-40A lot had one extra change |   |   |   |   |   |   |   | 0.1053 |   |   |   |
| Loss in R26-4654 above an ordinary pair |   |   |   |   |   |   |   | 711.663 |   |   | P16 added cost less the other 13 pairs, x good units |
| SMT1 oven running hours in the trial window |   |   |   |   |   |   |   | 1195.25 |   |   | Submeter intervals over 15 kW, all products |
| SMT1 stops of 50 minutes or more in the log |   |   |   |   |   |   |   | 5 |   |   | 11/04, 12/03, 01/06, 01/19, 02/05 |
| RC-40A running hours in FY27 |   |   |   |   |   |   |   | 294.444 |   |   |   |
| Expected long stops during RC-40A in FY27 |   |   |   |   |   |   |   | 1.2317 |   |   |   |
| Long-run cost if each repeats the R26-4654 loss, \$ per unit |   |   |   |   |   |   |   | 0.0457 |   |   | Loss for a 120-unit lot |
| Same, if half a 480-unit lot runs on bad paste at the same 23% loss, \$ per unit |   |   |   |   |   |   |   | 0.1538 |   |   | Worse because longer lots put more boards on the old paste |
| Read with care: the log records what the shift wrote down, so this is a guide to direction and not part of the decision test. It suggests the trial caught more than its share of stops, so the long-run RC-40A figure is likelier near \$1.20 than \$1.61. |   |   |   |   |   |   |   |   |   |   |   |
| 4. How bad old paste is |   |   |   |   |   |   |   |   |   |   |   |
| R26-4654: boards run after restart (69 of 112 running minutes x 120) |   |   |   |   |   |   |   | 74 |   |   | Estimated from run time |
| Non-wet boards in R26-4654 |   |   |   |   |   |   |   | 17 |   |   | MES, code NWET |
| Share lost on old paste |   |   |   |   |   |   |   | 0.2297 |   |   |   |
| Non-wet boards in the other 22 Rev E lots and all 24 Rev D lots (R26-4701 had 7) |   |   |   |   |   |   |   | 0 |   |   |   |

**Sheet: Follow-up**

| What would settle RC-40A |   |   |   |   |   |
|---|---|---|---|---|---|
| Sizing, pass marks, dates and cost of the follow-up trial. |   |   |   |   |   |
| 1. Planning values |   |   |   |   |   |
| Expected added cost, RC-40A ordinary lots | 1.1162 |   |   |   | Pairs sheet, 13 pairs without the paste event |
| Add: one paste change in each of the 4 hold lots, charged at FY27 lot size | 0.0263 |   |   |   | Hold lots are over-sampled on purpose |
| Planning average | 1.1426 |   |   |   |   |
| Planning spread between pairs | 0.5241 |   |   |   | Same 13 pairs |
| Headroom to the limit | 0.3574 |   |   |   |   |
| Pairs in the follow-up | 16 |   |   |   | Recommended |
| Check: pairs needed for an 80% chance, quick formula | 14.6907 |   |   |   | Normal approximation. The table below uses the exact t calculation |
| Pairs needed for 80% if the trial were repeated with no fix | 156.61 |   |   |   | Kind case: ordinary-lot average with the trial's full spread. At the trial's own average (\$1.61) no number of lots would pass |
| 2. Chance of passing, by number of pairs (exact noncentral t, values pasted) |   |   |   |   |   |
| Pairs | Planning case | Average 15c lower | Average 15c higher | Spread 25% wider |   |
| 8 | 0.5376 | 0.793 | 0.2636 | 0.4008 |   |
| 10 | 0.6354 | 0.8802 | 0.3132 | 0.4799 |   |
| 12 | 0.7153 | 0.9323 | 0.3601 | 0.5507 |   |
| 14 | 0.7796 | 0.9625 | 0.4047 | 0.6137 |   |
| 16 | 0.8307 | 0.9796 | 0.4469 | 0.6692 |   |
| 18 | 0.8709 | 0.9891 | 0.4869 | 0.7178 |   |
| 20 | 0.9022 | 0.9942 | 0.5246 | 0.7602 |   |
| 24 | 0.9447 | 0.9984 | 0.5936 | 0.8285 |   |
| The follow-up is judged on its own pairs. Pooling with the first trial would nearly guarantee a pass even if the true figure were \$1.50, so it would not be a fair test. |   |   |   |   |   |
| 3. Design and pass marks |   |   |   |   |   |
| Paste control, in force before the first lot | Timer at the printer started when paste is laid. Line card must show the time. Any Rev E stop over 30 minutes, or any bead that will reach 4 hours before the lot ends: discard, wash, fresh paste, five-board check. |   |   |   |   |
| Cost test | 16 pairs of RC-40A, coin toss order, 120 units, one pair at the full 480. Pass: 95% upper figure at or under \$1.50 on those pairs alone. |   |   |   |   |
| Fix test | In 4 Rev E lots, hold the line without warning the crew until the paste is past 4 hours, then restart by the rule. About 300 boards after restart. Pass: no more than 2 non-wet boards. |   |   |   |   |
| Why 2 in 300 | At the January loss rate (23%) the same boards would give about 69 failures. Two in 300 puts the true rate under about 2.1% with 95% confidence. |   |   |   |   |
| Before conversion | Feeder banks 1, 2 and 4 get the bank 3 connector repair. MRB closes every follow-up board before the numbers are run. |   |   |   |   |
| 4. Dates |   |   |   |   |   |
| Step | Date |   |   |   | Basis |
| Committee approves; order boards and enclosures | by 04/03/26 |   |   |   | Week after the 03/26 meeting |
| Rev E boards arrive | 05/22/26 |   |   |   | 7-week lead time, Q-8841 |
| Follow-up runs, two pairs a week | 05/26 to 07/17/26 |   |   |   | 8 weeks. Needs SMT1 time from Planning |
| MRB closes holds | 08/07/26 |   |   |   | Two to three weeks, line log 01/29 |
| Decision | mid-August 2026 |   |   |   |   |
| Production boards arrive | early October 2026 |   |   |   | 7-week lead time |
| RC-40A can convert | October 2026 |   |   |   |   |
| 5. Why October matters: FY27 RC-40A units left, by start month |   |   |   |   |   |
| Rev E starts | Lots left | Units left | Boards needed | 15,000 price? |   |
| Jul | 40 | 19200 | 19806.1 | yes |   |
| Aug | 38 | 18240 | 18815.8 | yes |   |
| Sep | 36 | 17280 | 17825.5 | yes |   |
| Oct | 33 | 15840 | 16340.1 | yes |   |
| Nov | 30 | 14400 | 14854.6 | no |   |
| Dec | 27 | 12960 | 13369.1 | no |   |
| A November start is only 145 boards and 600 enclosures short of 15,000, so ordering a little extra could hold the price. Later than that it cannot. |   |   |   |   |   |
| Extra board and enclosure price under 15,000 a year, \$ per unit | 1.17 |   |   |   |   |
| 6. Cost of the follow-up (rough) |   |   |   |   |   |
| Rev E units built: 15 lots of 120 and one of 480 | 2280 |   |   |   |   |
| Extra cost per Rev E unit at trial spot prices | 4.354 |   |   |   | Trial prices from ERP: board \$7.90, enclosure \$6.45 |
| Extra Rev E material and process cost | 9927.08 |   |   |   |   |
| Extra setups from building small lots | 3819.55 |   |   |   | 328 and 152 setup minutes, MES averages; against the same units built as Rev D in lots of 480 |
| Four holds: crew time and paste changes | 650.6 |   |   |   | 183 min = R26-4654 run labor over the trained-crew level |
| Total, about | 14397.2 |   |   |   | Leaves out the printer timer, feeder repairs and lost line time, which have no quote yet. Good units are sold |

**Sheet: Judgment calls**

| Judgment calls, requests answered and data checks |   |   |   |
|---|---|---|---|
| # | Question | What was done | Why, and what it changes |
| 1 | Request: leave out lot R26-4654 (Process Engineering, 03/10) | Kept. No trial lot is left out. | The feeder fault was not caused by Rev E. The scrap was. The same feeder bank stopped Rev D lot R25-4461 for 3 h 24 min on 12/03 and that lot had no wetting defects, because SAC305 paste lasts 8 hours on the stencil and the Rev E paste lasts 4. A week later R26-4701 lost 7 boards the same way on … |
| 2 | Request: credit Rev E \$0.58 a unit for the oxidizer (EHS, 03/12) | No credit. | PX-20, PX-30 and VF-5 (51,120 units in FY27) stay on solvent coating in room 114, and the plan says that does not change in FY27. The oxidizer runs either way, so the \$31,200 is still spent. Cost Accounting carries it as fixed overhead. With the credit, RC-40A would still miss (Sensitivity) and so … |
| 3 | Request: credit the lower oven energy (EHS, 03/12) | Included from the submeters. | The email is right: about 30% less power while running. At \$0.0935/kWh it is worth about one cent a unit. |
| 4 | Which Rev E part prices? | Price break for the volume that would really be bought: 15,000 to 44,999 if one item converts, 45,000+ only if both do. | The frozen standards use the 45,000+ price. For one item that understates Rev E by \$0.47 a unit before scrap. |
| 5 | Trial lots were 120. FY27 lots are 480 and 360. | Setup labor and setup energy spread over the FY27 lot. One mid-run paste change added per Rev E lot. | Lowers the Rev E penalty for setup, adds a cost the small trial lots never showed. No trial lot has yet run a planned mid-run change. |
| 6 | Crew learning on the new coat station | Early Rev E lots take the average run minutes of the trained-crew lots: P08 on for RC-40A, P14 on for RC-40B. Scrap, rework and materials stay as recorded. | The question is regular FY27 production. Without this RC-40A is \$0.59 higher and RC-40B \$0.87 higher. Other start points move RC-40A by 4 cents or less. |
| 7 | 12 Rev D boards lost to the 11/04 utility sag (R25-4305) | Lot kept. The 12 boards are added back at Rev D's normal yield. | Opposite case to R26-4654: an oven that stops with boards inside loses them on either design. Leaving the loss in would flatter Rev E by \$0.27. The answer is the same either way. |
| 8 | 29 boards on MRB hold | Charged at the past scrap rate for the same item, revision and defect. | 27 of the 29 are Rev E. Range from all-ship to all-scrap moves RC-40A by 15 cents; answer unchanged. |
| 9 | Labor rate | \$36.75 an hour: wage, fringe, variable overhead. | Trial plan section 4. The \$77.95 quoting rate includes fixed cost that does not change with the design. |
| 10 | Trial prices | Not used. ERP quantities x FY27 standards. | Trial plan section 4. Trial buys were spot orders. |
| 11 | What "95% confidence" means here | One-sided upper bound from the paired differences. | The rule says "adds no more than". A two-sided 95% interval would be wider and gives the same answers. |
| 12 | Crew standing by in R26-4654 | Left in as recorded. | The crew stayed on the line through the stop (about 183 extra minutes); for R25-4461 they were lent out. Worth about 7 cents on the RC-40A average. Does not change the answer. |
| 13 | Not measured | UV lamp power, nitrogen use. | Neither is metered. A lamp drawing 5 kW would cost about a cent a unit, which would cancel the oven saving. |
| 14 | Data point to check: serial order | No effect on cost. | The log says the non-wet boards in R26-4654 came after the restart and in R26-4701 at the tail end. In MES their serials are spread from the 7th to the 118th and from the 6th to the 48th. Either serials are not in print order or the log is loose. Worth asking Stephanie Morrison. |
| 15 | Data point to check: 24 scratched Rev E boards (R25-4161) | Not charged. | Rejected at incoming, before the lot started. If halogen-free boards keep arriving scratched, Purchasing should take it up with the supplier. |
| 16 | Not in the \$1.50 test | One-time costs of converting (crew training, UV coat, changeover stock). | The plan measures running cost per unit. None of these were supplied. |
| 17 | Reconciliation | MES units = 5,736 in 48 lots. Lot summary, unit history and MRB log agree on every lot and serial. ERP extended costs recompute. | Lots sheet column K shows the check by lot. |

**Sheet: Data\_ERP**

| ERP material transactions, TP-0417 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from ERP\_material\_transactions\_TP-0417.csv. Actual trial prices are shown but not used. |   |   |   |   |   |   |   |   |   |
| TXN\_NO | TXN\_DATE | LOT\_NO | TXN\_TYPE | PART\_NO | DESCRIPTION | QTY | UOM | ACTUAL\_UNIT\_COST | EXT\_COST |
| 880231 | 09/15/2025 | R25-3883 | WO ISSUE | 40-1180 | PCB, RC-40 main, FR-4 std, ENIG | 120 | EA | 4.79 | 574.8 |
| 880238 | 09/14/2025 | R25-3883 | WO ISSUE | 41-1010 | KIT, SMT+TH comps, RC-40A | 123 | EA | 18.35 | 2257.05 |
| 880241 | 09/16/2025 | R25-3883 | WO RETURN | 41-1010 | KIT, SMT+TH comps, RC-40A | -2 | EA | 18.35 | -36.7 |
| 880267 | 09/14/2025 | R25-3883 | WO ISSUE | 62-0305 | SOLDER PASTE SAC305 T4 | 384 | G | 0.109 | 41.86 |
| 880274 | 09/14/2025 | R25-3883 | WO ISSUE | 55-4010 | ENCLOSURE SET, PC, virgin | 120 | EA | 5.31 | 637.2 |
| 880278 | 09/16/2025 | R25-3883 | WO RETURN | 55-4010 | ENCLOSURE SET, PC, virgin | -1 | EA | 5.31 | -5.31 |
| 880292 | 09/14/2025 | R25-3883 | WO ISSUE | 63-1200 | COATING, acrylic, solvent | 1194 | ML | 0.0208 | 24.84 |
| 880323 | 09/14/2025 | R25-3883 | WO ISSUE | 57-0041 | GASKET/HARDWARE/LABEL PACK | 120 | EA | 1.85 | 222 |
| 880327 | 09/16/2025 | R25-3883 | WO RETURN | 57-0041 | GASKET/HARDWARE/LABEL PACK | -1 | EA | 1.85 | -1.85 |
| 880359 | 09/16/2025 | R25-3894 | WO ISSUE | 40-2180 | PCB, RC-40 main, halogen-free, ENIG | 120 | EA | 7.9 | 948 |
| 880367 | 09/15/2025 | R25-3894 | WO ISSUE | 41-1010 | KIT, SMT+TH comps, RC-40A | 122 | EA | 18.35 | 2238.7 |
| 880406 | 09/16/2025 | R25-3894 | WO ISSUE | 62-0138 | SOLDER PASTE SnBiAg LT T4 | 430 | G | 0.126 | 54.18 |
| 880418 | 09/15/2025 | R25-3894 | WO ISSUE | 55-4050 | ENCLOSURE SET, PC, 50% PCR | 120 | EA | 6.45 | 774 |
| 880425 | 09/17/2025 | R25-3894 | WO RETURN | 55-4050 | ENCLOSURE SET, PC, 50% PCR | -1 | EA | 6.45 | -6.45 |
| 880462 | 09/16/2025 | R25-3894 | WO ISSUE | 63-2200 | COATING, waterborne, UV/moisture | 1401 | ML | 0.0415 | 58.14 |
| 880487 | 09/16/2025 | R25-3894 | WO ISSUE | 57-0041 | GASKET/HARDWARE/LABEL PACK | 120 | EA | 1.85 | 222 |
| 880494 | 09/17/2025 | R25-3894 | WO RETURN | 57-0041 | GASKET/HARDWARE/LABEL PACK | -1 | EA | 1.85 | -1.85 |
| 880504 | 09/24/2025 | R25-3930 | WO ISSUE | 40-2180 | PCB, RC-40 main, halogen-free, ENIG | 120 | EA | 7.9 | 948 |
| 880543 | 09/24/2025 | R25-3930 | WO ISSUE | 41-1010 | KIT, SMT+TH comps, RC-40A | 123 | EA | 18.35 | 2257.05 |
| 880546 | 09/26/2025 | R25-3930 | WO RETURN | 41-1010 | KIT, SMT+TH comps, RC-40A | -3 | EA | 18.35 | -55.05 |
| 880572 | 09/24/2025 | R25-3930 | WO ISSUE | 62-0138 | SOLDER PASTE SnBiAg LT T4 | 426 | G | 0.126 | 53.68 |
| 880601 | 09/25/2025 | R25-3930 | WO ISSUE | 55-4050 | ENCLOSURE SET, PC, 50% PCR | 118 | EA | 6.45 | 761.1 |
| 880608 | 09/26/2025 | R25-3930 | WO RETURN | 55-4050 | ENCLOSURE SET, PC, 50% PCR | -1 | EA | 6.45 | -6.45 |
| 880612 | 09/24/2025 | R25-3930 | WO ISSUE | 63-2200 | COATING, waterborne, UV/moisture | 1256 | ML | 0.0415 | 52.12 |
| 880651 | 09/24/2025 | R25-3930 | WO ISSUE | 57-0041 | GASKET/HARDWARE/LABEL PACK | 118 | EA | 1.85 | 218.3 |
| 880659 | 09/26/2025 | R25-3930 | WO RETURN | 57-0041 | GASKET/HARDWARE/LABEL PACK | -1 | EA | 1.85 | -1.85 |
| 880661 | 09/26/2025 | R25-3943 | WO ISSUE | 40-1180 | PCB, RC-40 main, FR-4 std, ENIG | 120 | EA | 4.79 | 574.8 |
| 880669 | 09/26/2025 | R25-3943 | WO ISSUE | 41-1010 | KIT, SMT+TH comps, RC-40A | 122 | EA | 18.35 | 2238.7 |
| 880670 | 09/27/2025 | R25-3943 | WO RETURN | 41-1010 | KIT, SMT+TH comps, RC-40A | -2 | EA | 18.35 | -36.7 |
| 880706 | 09/26/2025 | R25-3943 | WO ISSUE | 62-0305 | SOLDER PASTE SAC305 T4 | 416 | G | 0.109 | 45.34 |
| 880720 | 09/26/2025 | R25-3943 | WO ISSUE | 55-4010 | ENCLOSURE SET, PC, virgin | 121 | EA | 5.31 | 642.51 |
| 880724 | 09/27/2025 | R25-3943 | WO RETURN | 55-4010 | ENCLOSURE SET, PC, virgin | -2 | EA | 5.31 | -10.62 |
| 880759 | 09/25/2025 | R25-3943 | WO ISSUE | 63-1200 | COATING, acrylic, solvent | 1058 | ML | 0.0208 | 22.01 |
| 880777 | 09/25/2025 | R25-3943 | WO ISSUE | 57-0041 | GASKET/HARDWARE/LABEL PACK | 121 | EA | 1.85 | 223.85 |
| 880785 | 09/27/2025 | R25-3943 | WO RETURN | 57-0041 | GASKET/HARDWARE/LABEL PACK | -2 | EA | 1.85 | -3.7 |
| 880795 | 09/25/2025 | R25-3955 | WO ISSUE | 40-1180 | PCB, RC-40 main, FR-4 std, ENIG | 120 | EA | 4.79 | 574.8 |
| 880825 | 09/24/2025 | R25-3955 | WO ISSUE | 41-1020 | KIT, SMT+TH comps, RC-40B | 122 | EA | 21.9 | 2671.8 |
| 880828 | 09/26/2025 | R25-3955 | WO RETURN | 41-1020 | KIT, SMT+TH comps, RC-40B | -2 | EA | 21.9 | -43.8 |
| 880835 | 09/24/2025 | R25-3955 | WO ISSUE | 62-0305 | SOLDER PASTE SAC305 T4 | 390 | G | 0.109 | 42.51 |
| 880855 | 09/24/2025 | R25-3955 | WO ISSUE | 55-4010 | ENCLOSURE SET, PC, virgin | 120 | EA | 5.31 | 637.2 |
| 880860 | 09/26/2025 | R25-3955 | WO RETURN | 55-4010 | ENCLOSURE SET, PC, virgin | -1 | EA | 5.31 | -5.31 |
| 880894 | 09/24/2025 | R25-3955 | WO ISSUE | 63-1200 | COATING, acrylic, solvent | 1012 | ML | 0.0208 | 21.05 |
| 880910 | 09/25/2025 | R25-3955 | WO ISSUE | 57-0041 | GASKET/HARDWARE/LABEL PACK | 120 | EA | 1.85 | 222 |
| 880918 | 09/26/2025 | R25-3955 | WO RETURN | 57-0041 | GASKET/HARDWARE/LABEL PACK | -1 | EA | 1.85 | -1.85 |
| 880948 | 09/25/2025 | R25-3991 | WO ISSUE | 40-2180 | PCB, RC-40 main, halogen-free, ENIG | 120 | EA | 7.9 | 948 |
| 880955 | 09/25/2025 | R25-3991 | WO ISSUE | 41-1020 | KIT, SMT+TH comps, RC-40B | 122 | EA | 21.9 | 2671.8 |
| 880979 | 09/26/2025 | R25-3991 | WO ISSUE | 62-0138 | SOLDER PASTE SnBiAg LT T4 | 381 | G | 0.126 | 48.01 |
| 881005 | 09/25/2025 | R25-3991 | WO ISSUE | 55-4050 | ENCLOSURE SET, PC, 50% PCR | 113 | EA | 6.45 | 728.85 |
| 881011 | 09/25/2025 | R25-3991 | WO ISSUE | 63-2200 | COATING, waterborne, UV/moisture | 1249 | ML | 0.0415 | 51.83 |
| 881024 | 09/26/2025 | R25-3991 | WO ISSUE | 57-0041 | GASKET/HARDWARE/LABEL PACK | 113 | EA | 1.85 | 209.05 |
| 881059 | 10/02/2025 | R25-4001 | WO ISSUE | 40-2180 | PCB, RC-40 main, halogen-free, ENIG | 120 | EA | 7.9 | 948 |
| 881080 | 10/02/2025 | R25-4001 | WO ISSUE | 41-1020 | KIT, SMT+TH comps, RC-40B | 122 | EA | 21.9 | 2671.8 |
| 881118 | 10/02/2025 | R25-4001 | WO ISSUE | 62-0138 | SOLDER PASTE SnBiAg LT T4 | 428 | G | 0.126 | 53.93 |
| 881154 | 10/02/2025 | R25-4001 | WO ISSUE | 55-4050 | ENCLOSURE SET, PC, 50% PCR | 117 | EA | 6.45 | 754.65 |
| 881155 | 10/03/2025 | R25-4001 | WO RETURN | 55-4050 | ENCLOSURE SET, PC, 50% PCR | -1 | EA | 6.45 | -6.45 |
| 881189 | 10/01/2025 | R25-4001 | WO ISSUE | 63-2200 | COATING, waterborne, UV/moisture | 1273 | ML | 0.0415 | 52.83 |
| 881194 | 10/01/2025 | R25-4001 | WO ISSUE | 57-0041 | GASKET/HARDWARE/LABEL PACK | 117 | EA | 1.85 | 216.45 |

… (343 more rows in the original file)

… (2 more sheets in the original file: Data\_Units, Data\_MES)

## RC-40\_RevE\_memo.docx

[Open the file](output/RC-40_RevE_memo.docx) · Word document, 152 KB

**To:** Product Steering Committee **From:** Samuel Campbell, Electronics Engineering  
**Date:** March 23, 2026 **For decision:** March 26, 2026 **Trial:** TP-0417 Rev B

#### Recommendation: convert neither item now, and retest RC-40A

Rev E does not meet the \$1.50 rule on either item. Keep building Rev D for FY27 until that changes.

- **RC-40B: no.** Rev E adds \$4.56 to each good unit, three times the limit. Even the low end of the range, \$3.90, is over. This is settled.

- **RC-40A: not proven.** Rev E adds \$1.61 on average, but the trial cannot rule out \$2.53. One bad lot makes the difference. It has a known cause and a cheap fix.

- **Next step:** fix how Rev E solder paste is handled when the line stops, then run 16 more pairs of RC-40A lots. That costs about \$14,000 and gives an answer by mid-August, in time to convert RC-40A in October.

| **If we convert**           | **Rev D** | **Rev E** | **Added by Rev E** | **Likely range** | **Passes?** | **Added cost a year** |
|-----------------------------|-----------|-----------|--------------------|------------------|-------------|-----------------------|
| **RC-40A only**             | \$41.85   | \$43.47   | **\$1.61**         | \$0.70 to \$2.53 | No          | about \$31,000        |
| **RC-40B only**             | \$45.66   | \$50.22   | **\$4.56**         | \$3.90 to \$5.22 | No          | about \$158,000       |
| **Both, at planned volume** | \$44.30   | \$47.32   | **\$3.02**         | \$2.51 to \$3.53 | No          | about \$162,000       |

Variable production cost per good unit, FY27 prices, rounded. Plan: 19,200 RC-40A and 34,560 RC-40B. Converting both earns a better price on Rev E boards and enclosures, so within the “both” row RC-40A adds \$1.13 and RC-40B adds \$4.07.

#### How sure are we?

The rule asks for 95% confidence that Rev E adds no more than \$1.50. We built 24 pairs of lots, one Rev D and one Rev E each, and compared cost within each pair. RC-40A runs on line SMT1 and RC-40B on SMT2. How much the pairs disagree tells us how far off the average could be. We can be 95% sure the true figure is no higher than the top of the likely range, and just as sure it is no lower than the bottom. So an item passes only if the top of its range is at or under \$1.50.

(picture)

Each dot is one pair of lots. The diamond is the average and the bar is the likely range. The whole bar has to sit in the green band to pass.

#### Where the added cost comes from

| **\$ per good unit, one item converted** | **RC-40A** | **RC-40B** | **Why**                                                                              |
|------------------------------------------|------------|------------|--------------------------------------------------------------------------------------|
| **Parts**                                | \$1.26     | \$1.20     | Halogen-free board is \$1.28 dearer; the recycled enclosure saves 19 cents           |
| **Boards that do not ship**              | \$0.69     | \$2.02     | RC-40A: mostly the January 6 lot. RC-40B loses 5.6% on Rev E, 1.2% on Rev D          |
| **Rework labor**                         | \$0.05     | \$0.93     | SMT2 has an air oven; Rev E joints come out worse there than in SMT1’s nitrogen oven |
| **Setup and paste changes**              | \$0.33     | \$0.43     | Longer setup, and Rev E paste has to be changed once in a full FY27 lot              |
| **Run labor, trained crew**              | -\$0.70    | -\$0.01    | Conveyor coating saves labor on SMT1; no saving on SMT2 yet                          |
| **Oven power**                           | -\$0.01    | \$0.00     | About 30% less power, worth a cent or less a unit                                    |
| **Total**                                | **\$1.61** | **\$4.56** |                                                                                      |

#### What decides RC-40A: old solder paste after a line stop

On January 6 a feeder fault stopped SMT1 for 3 hours 41 minutes during Rev E lot R26-4654. Rev E paste is good for 4 hours once laid; Rev D paste is good for 8. The crew restarted on the same paste after 4 hours 35 minutes, and 17 boards were scrapped. The other 13 pairs average \$1.12, under the limit.

**Should that lot be left out, as Process Engineering asked? No.** The feeder fault was not Rev E’s doing, but the scrap was. The same fault hit a Rev D lot on December 3 for almost as long, and that lot had no paste defects. A week after R26-4654, a conveyor jam cost a Rev E lot on SMT2 seven boards the same way. The request is right that RC-40A would pass without the lot (top of range \$1.38). But line stops are part of regular production, and three of the four feeder banks still need the repair.

**Should Rev E get \$0.58 a unit for shutting off the coating exhaust oxidizer, as EHS asked? No.** PX-20, PX-30 and VF-5, 51,120 units in FY27, still use solvent coating in that room. The oxidizer keeps running and the \$31,200 is still spent. It becomes a real saving only when those products change too. Even with the credit, RC-40A’s range would top out at \$1.95. EHS is right that the oven uses about 30% less power, and that is counted.

#### What would settle RC-40A

Repeating the trial as it was will not do it. At its average of \$1.61, no number of lots would pass. Even if the average fell to \$1.12, the swings caused by line stops would take more than 150 pairs to average out. Fix the cause first and 16 pairs should be enough.

- **The fix.** A timer at the printer starts when paste is laid. If a stop runs past 30 minutes, or the paste will reach 4 hours before the lot is done, the crew discards it and lays fresh. The paste spec already sets the 4-hour limit; nothing on the line enforced it on January 6.

- **The test.** 16 pairs of RC-40A, judged on their own, must come in at \$1.50 or less under the same 95% rule. In four of the Rev E lots we hold the line, unannounced, until the paste is too old. Of about 300 boards built after those restarts, no more than 2 may show the paste defect. At January’s loss rate it would be about 69.

- **Why we expect it to work.** A paste change costs about \$51; the January 6 loss was about \$710. On October 16 a Rev E crew swapped the paste after a 31-minute stop and lost no boards to old paste. If every FY27 lot needed one extra change, that would add 11 cents a unit. We put the chance of passing at about 83%, or closer to even if ordinary lots turn out 15 cents dearer than they look now. If it fails, RC-40A stays on Rev D for FY27.

- **Why October.** Rev E parts prices assume at least 15,000 units a year. An October start leaves 15,840. A November start falls just short and later ones well short. That adds \$1.17 a unit in parts and puts RC-40A over the limit. Boards take 7 weeks, so the trial order has to go out by April 3.

#### RC-40B

More lots would not change the answer. The extra scrap and rework need an oven fix on SMT2, most likely nitrogen, which is not budgeted. Even if that removed all of it, RC-40B converted alone would still add about \$1.62. With both items converted it would be about \$1.15. So RC-40B is worth looking at again only after RC-40A passes.

#### What the numbers assume

All 48 trial lots are in. FY27 lot sizes (480 and 360) replace the trial’s 120. Three adjustments were made, and none changes a pass or fail:

- Early Rev E lots are charged run labor at the trained-crew level. Without this, RC-40A would be \$0.59 higher and RC-40B \$0.87 higher.

- Twelve Rev D boards lost when a utility voltage sag stopped the oven are added back, because either design would have lost them. This raises Rev E’s added cost on RC-40A by \$0.27.

- The 29 boards still on quality hold, 27 of them Rev E, are charged at the scrap rate seen so far for each defect. If all 29 are scrapped, RC-40A goes up 5 cents and RC-40B 8 cents.

#### Decisions needed March 26

1.  Keep RC-40A and RC-40B on Rev D. Dealers can be told RC-40A Rev E will not ship before October and depends on a test; there is no date for RC-40B.

2.  Approve the RC-40A follow-up: 16 pairs on SMT1 from late May to mid-July, about \$14,000, parts ordered by April 3. That figure leaves out the timer, the feeder repairs and lost line time, which have not been quoted.

3.  Have Process Engineering put the paste timer and restart rule in place, and Maintenance repair feeder banks 1, 2 and 4, before the first follow-up lot.

Workbook: RC-40_RevE_cost_study.xlsx. Its “Memo trace” sheet links the figures in this memo to the cells that produce them.
