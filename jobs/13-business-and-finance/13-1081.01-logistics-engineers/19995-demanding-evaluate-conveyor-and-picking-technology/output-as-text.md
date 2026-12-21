# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Pack\_and\_pick\_analysis.xlsx

[Open the file](output/Pack_and_pick_analysis.xlsx) · Excel workbook, 77 KB

**Sheet: Summary**

| Pack-and-pick technology decision: the numbers |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| For Melissa Burke and Yolanda Gilbert. Reads from the other sheets. Change Inputs, not this page. |   |   |   |   |   |   |
| Option | One-time cost | Net yearly saving | Payback, months | Inside 36 months? | Payback at 2027 volume | Effect on the trailer |
| Third bench + new PC for M1 (do now) | 8040 | 71442.7 | 1.3505 | Yes | 0.8693 | Ends the misses: 0 of 1,765 in the ten-day replay |
| W: cluster picking (only if carts work in all five zones; test, decide June 2) | 49300 | 20253.3 | 29.2101 | Yes | 20.3661 | None |
| S after the bench (decline) | 342968 | 52400.4 | 78.5417 | No | 76.1215 | None left to fix |
| S on its own (decline) | 342968 | 124983 | 32.9294 | Yes | 24.7639 | Ends them only with 2 in. rollers and a new layout |
| A: pick conveyor (decline) | 723396 | 132017 | 65.7548 | No | 59.7933 | None. Cannot be finished in one piece before Lent 2027 |
| A + S together (decline) | 1,013,784.32 | 257000 | 47.3362 | No | 39.0702 | As S |
| Growth rate in use | 0.025 |   |   |   |   |   |
| Capital plan | 650000 |   |   |   |   |   |
| Cartons a day: 2 benches / 3 benches | 1116.79 | 1675.18 |   |   |   |   |
| Busiest day: 2025 / 2027 / 2031 | 1482 | 1557.03 | 1718.67 |   |   |   |
| Checks not OK | 0 |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |
| Inputs | Growth, labor rates, prices and other assumptions. Yellow cells can be changed |   |   |   |   |   |
| Payback | Cost, saving, payback, other cases, and the path from vendor figures to ours |   |   |   |   |   |
| Growth | 2025 to 2031: busiest day, misses, net savings and paybacks as volume grows |   |   |   |   |   |
| Growth basis | Why 2.5% and not 39% or 20% |   |   |   |   |   |
| Bottleneck | Ten days of the log by step, station capacity, replay results |   |   |   |   |   |
| Days 2025 | Daily cartons and hours behind the savings |   |   |   |   |   |
| Cartons | Conveyor and cart fit by carton size |   |   |   |   |   |
| W trial | November trial, like for like, and the pass mark for a second trial |   |   |   |   |   |
| Layout | Drawing PO-101 checks |   |   |   |   |   |
| Checks | Reconciliations |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: change the yellow cells, everything else follows |   |   |   |   |
|---|---|---|---|---|
| Every yellow cell is named. Formulas on the other sheets use the names shown in column D. |   |   |   |   |
| Input | Value | Unit | Name | Source / note |
| Growth and limits |   |   |   |   |
| Yearly growth in cartons, lines and hours | 0.025 | per year | growth | File 02. Full-year cartons 2025 v 2024 +2.5%. Lent-aligned: +5.7% then +1.0% (sheet Growth basis) |
| FIN-07 payback limit | 36 | months | limit\_m | FIN-07 section 2 |
| 2026 capital plan for this project | 650000 | \$ | cap\_plan | Handover note |
| Labor rates, effective Jan 1, 2026 |   |   |   |   |
| Order picker, base wage | 19.1 | \$/h | w\_pick | File 04, Rates 2026 |
| Shipping clerk, base wage | 19.75 | \$/h | w\_clerk | File 04, Rates 2026 |
| Burden factor | 1.33 | x | burden | File 04, Rates 2026 |
| Agency temp, bill rate, any position | 24.5 | \$/h | r\_agency | File 04, Rates 2026 |
| Order picker, loaded | 25.403 | \$/h | r\_pick | Calculated |
| Shipping clerk, loaded | 26.2675 | \$/h | r\_clerk | Calculated |
| Shipping clerk, overtime hour | 33.18 | \$/h | r\_clerk\_ot | File 04: 1.5 x base plus 12% payroll tax |
| Paid hours in a full-time year | 2080 | h | fte | File 04 |
| Upgrade charges, account 5240 |   |   |   |   |
| 2025 actual | 78019 | \$ | upg\_2025 | File 10, F. Carr. Nothing else is booked to 5240 |
| Average per carton | 30.1 | \$/carton | upg\_rate | File 10. 2,592 x \$30.10 = \$78,019 |
| Manifest and pack stations |   |   |   |   |
| Manifest benches today | 2 | benches | benches | File 04, Roster |
| Clerk span 07:45 to 17:15, less 1 hour of breaks | 8.5 | h per bench | net\_h | File 04, Roster. Bench stops when the clerk is out |
| Manifest work per carton | 50.8 | s | man\_s | File 01, mean of 12,649 first labels |
| Gap between cartons | 3.9 | s | man\_gap | File 01, mean gap at the bench |
| Reprints, spread over all cartons | 0.1 | s | man\_rep | File 01: 86 reprints |
| Pack benches at peak | 9 | benches | packers | File 04, Roster |
| Pack work per carton, including 5 s gap | 155.6 | s | pack\_s | File 01, mean 150.6 s + 5 s |
| Pack working time 07:30 to 17:00, less 1 hour of breaks | 8.5 | h per bench | pack\_h | One hour of overtime on the heaviest days; 15 minutes left for the last cartons |
| Recommended: third manifest bench |   |   |   |   |
| Complete bench: table, PC, scale, printer, scanner | 7150 | \$ | b\_bench | File 11, J. Bell |
| New PC for bench M1 | 890 | \$ | b\_pc | File 11, J. Bell. M1 freezes about once a week |
| Extra software station | 95 | \$/month | b\_sw | File 11, J. Bell. No setup fee |
| Staff the third bench on days above | 1000 | cartons | b\_days | Judgment. Two benches clear about 1,118; 1,000 leaves margin for a wrong forecast |
| Option A: zone-routing pick conveyor |   |   |   |   |
| Price, installed | 588400 | \$ | a\_price | File 06, section 4 |
| Powered roller | 640 | ft | a\_ft | File 06, section 1 |
| Electrical feed | 41200 | \$ | a\_elec | File 11, Lakeshore Electric |
| Service agreement | 17800 | \$/year | a\_serv | File 06, section 4 |
| Walking removed: travel between zones | 24.6 | s/line | a\_walk | File 04, time study. Walking inside a zone (20.1 s) stays |
| Total time per line on paper | 94.9 | s/line | a\_tot | File 04, time study |
| Regular picker positions given up | 2 | positions | a\_pos | Judgment. The most the slowest days allow (checked on Payback) |
| Option S: in-line weigh, label and sort |   |   |   |   |
| Price, installed | 278900 | \$ | s\_price | File 06, section 4 |
| Powered roller | 118 | ft | s\_ft | File 06 and drawing sheet 2 |
| Electrical feed | 18600 | \$ | s\_elec | File 11, Lakeshore Electric |
| Compressor and dryer | 7900 | \$ | s\_air | File 11, D. Thompson |
| Service agreement | 8900 | \$/year | s\_serv | File 06, section 4 |
| Both Tinkers Creek options |   |   |   |   |
| Roller spacing we would order (4, 3 or 2) | 2 | in. | roller | 4 in. is the quoted standard. Nothing under 12 in. long rides on it |
| Adder, 3 in. centers | 41 | \$/ft | add3 | File 06, section 4 |
| Adder, 2 in. centers | 84 | \$/ft | add2 | File 06, section 4 |
| Freight, share of price | 0.04 | of price | frt | File 06, section 4 (estimate) |
| Tallyroom material-handling interface | 16500 | \$ | iface | Files 07 and 11. One fee covers A and S |
| Discount if A and S are bought together | 0.04 | off both | disc | File 06, section 4 |
| Option W: cluster picking |   |   |   |   |
| Implementation and training | 19000 | \$ | w\_impl | File 07: \$16,400 + \$2,600 |
| Handheld set and cluster cart, each pair | 2100 | \$ | w\_unit | File 07: \$1,120 + \$980 |
| Number of pairs | 14 | pairs | w\_n | File 07 |
| Freight | 900 | \$ | w\_frt | File 07 (estimate) |
| Module subscription | 850 | \$/month | w\_sub | File 07. May rise 7% a year; 36-month term |

… (2 more rows in the original file)

**Sheet: Payback**

| Cost, saving and FIN-07 payback for each option |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| FIN-07 simple payback: one-time cost / net yearly saving. Current volume (2025). All cells are live. |   |   |   |   |   |   |
|   | Third bench (recommended) | A: pick conveyor | S on its own | S after the bench | A + S together | W: cluster picking |
| One-time cost |   |   |   |   |   |   |
| Equipment or software price | 8040 | 588400 | 278900 | 278900 | 832608 | 48400 |
| Freight | 0 | 23536 | 11156 | 11156 | 33304.3 | 900 |
| Power | 0 | 41200 | 18600 | 18600 | 59800 | 0 |
| Compressed air | 0 | 0 | 7900 | 7900 | 7900 | 0 |
| Tallyroom interface | 0 | 16500 | 16500 | 16500 | 16500 | 0 |
| Closer rollers so small cartons can ride | 0 | 53760 | 9912 | 9912 | 63672 | 0 |
| Total one-time cost | 8040 | 723396 | 342968 | 342968 | 1,013,784.32 | 49300 |
| Yearly saving |   |   |   |   |   |   |
| Regular positions given up: pickers | 0 | 105676 | 0 | 0 | 105676 | 0 |
| Regular positions given up: shipping clerks | 0 | 0 | 54636.4 | 54636.4 | 54636.4 | 0 |
| Agency picker hours | 0 | 44140.5 | 0 | 0 | 44140.5 | 30453.3 |
| Third-bench clerk no longer needed (agency) | 0 | 0 | 0 | 6664 | 0 | 0 |
| Clerk overtime after 17:15 | 1227.66 | 0 | 1227.66 | 0 | 1227.66 | 0 |
| Upgrade charges, 2025 actual | 78019 | 0 | 78019 | 0 | 78019 | 0 |
| Total yearly saving | 79246.7 | 149817 | 133883 | 61300.4 | 283700 | 30453.3 |
| New yearly cost |   |   |   |   |   |   |
| Service agreement or subscription | 1140 | 17800 | 8900 | 8900 | 26700 | 10200 |
| Added labor: agency clerk on the third bench | 6664 | 0 | 0 | 0 | 0 | 0 |
| Total new yearly cost | 7804 | 17800 | 8900 | 8900 | 26700 | 10200 |
| Result |   |   |   |   |   |   |
| Net yearly saving | 71442.7 | 132017 | 124983 | 52400.4 | 257000 | 20253.3 |
| Payback, months | 1.3505 | 65.7548 | 32.9294 | 78.5417 | 47.3362 | 29.2101 |
| Inside the FIN-07 limit? | Yes | No | Yes | No | No | Yes |
| Inside the 2026 capital plan? | Yes | No | Yes | Yes | No | Yes |
| With growth: payback at 2027 volume, months | 0.8693 | 59.7933 | 24.7639 | 76.1215 | 39.0702 | 20.3661 |
| Positions and hours behind the savings (FIN-07 section 3) |   |   |   |   |   |   |
|   | Third bench | A | S on its own | S after the bench | A + S | W |
| Regular positions given up | none | 2 order pickers | 1 shipping clerk | 1 shipping clerk | 2 pickers, 1 clerk | none |
| Agency picker hours taken off the bill, per year | 0 | 1801.65 | 0 | 0 | 1801.65 | 1242.99 |
| All agency picker hours in 2025 | 3488 |   |   |   |   |   |
| Most picker positions the slowest day (88 paid hours) can give up |   | 2 |   |   |   | 1 |
| Days the third bench is staffed, per year | 32 |   |   |   |   |   |
| Other cases |   |   |   |   |   |   |
| Case | One-time cost | Net yearly saving | Payback, months | What it shows |   |   |
| A, if every minute of between-zone walking came off the payroll | 723396 | 160416 | 54.1141 | Most generous case possible |   |   |
| A, agency hours only, no positions given up | 723396 | 49501.9 | 175.362 | If no one leaves |   |   |
| A, at the quoted 4 in. rollers | 669636 | 132017 | 60.8682 | Still over the capital plan; small cartons would need totes |   |   |
| S as quoted: 4 in. rollers, both clerks stay | 333056 | 70346.7 | 56.814 | Over half our cartons go to the exceptions bench |   |   |
| S on its own: cost headroom left before 36 months |   | 31981.2 |   | Column C = dollars left for the items nobody has priced |   |   |
| W, if one regular picker position also goes | 49300 | 52673.8 | 11.2314 | Saves 8.1 h on the slowest day against the 8.0 h needed; no slack |   |   |
| W, if only half our lines can go on carts | 49300 | 10544.2 | 56.1067 | Carts kept out of zone E |   |   |
| Third bench, if it stops only half the upgrades | 8040 | 32433.2 | 2.9747 | Still well inside the limit |   |   |
| From the vendor figure to ours |   |   |   |   |   |   |
| Step | Vendor | Ours |   | Why |   |   |
| A: share of picking time removed | 0.47 | 0.2592 |   | TCC counts walking inside a zone. The conveyor does not stop that |   |   |
| A: yearly saving before service | 323100 | 149817 |   | Two picker positions and agency hours, not every paid hour |   |   |
| S: clerk positions removed | 2 | 1 |   | One clerk stays for mailers, small light cartons, long candles, vestment boxes and crates |   |   |
| S: upgrade charges ended | 78000 | 0 |   | The third bench ends them first |   |   |
| W: share of hours removed | 0.375 | 0.1189 |   | Same pickers, same zones, cart build counted |   |   |
| W: share of all picking hours, after cartons that do not fit | 0.375 | 0.0917 |   | Cart cells are 19 x 13 x 12 in. |   |   |
| W: yearly saving before subscription | 257800 | 30453.3 |   | Only agency hours leave the bill; regular pickers stay |   |   |
| Not priced by anyone and not in the costs above. A and S: guards, crossovers and gates, building permits, floor repair, overtime to work around installation. S: moving the route clear of the Exit 4 aisle and panel LP-2, removing bench M2. W: any extra handhelds for agency pickers at peak, and 7% a … |   |   |   |   |   |   |

**Sheet: Growth**

| Will it hold? Volume, trailer and paybacks to 2031 (sensitivity only) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| FIN-07 uses current volume. This sheet shows growth separately. Change the growth rate on Inputs. |   |   |   |   |   |   |   |
| Year | 2025 | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 |
| Ash Wednesday | 2025-03-05 | 2026-02-18 | 2027-02-10 | 2028-03-01 | 2029-02-14 | 2030-03-06 | 2031-02-26 |
| Volume factor against 2025 | 1 | 1.025 | 1.0506 | 1.0769 | 1.1038 | 1.1314 | 1.1597 |
| Cartons in the year | 192758 | 197577 | 202516 | 207579 | 212769 | 218088 | 223540 |
| Busiest day, cartons (2025 actual 1,482) | 1482 | 1519.05 | 1557.03 | 1595.95 | 1635.85 | 1676.75 | 1718.67 |
| Can each step clear the busiest day? |   |   |   |   |   |   |   |
| Short of the trailer that day: 2 benches | 365.212 | 402.262 | 440.238 | 479.164 | 519.062 | 559.959 | 601.877 |
| Short of the trailer that day: 3 benches | 0 | 0 | 0 | 0 | 0 | 1.5645 | 43.4832 |
| Short of the trailer that day: 3 benches, breaks covered | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Over pack capacity that day (9 benches, done by 17:00) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missed cartons in the year |   |   |   |   |   |   |   |
| 2 benches (scaled to the 2025 actual) | 2592 | 3225.13 | 3939.92 | 4746.12 | 5756.34 | 6868.48 | 8101.49 |
| 3 benches (or the pack limit, if lower) | 0 | 0 | 0 | 0 | 0 | 1.658 | 46.0822 |
| Option S, stopped only by the pack limit | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Days the third bench is staffed | 32 | 35 | 40 | 45 | 50 | 53 | 58 |
| Agency picker hours, if nothing changes | 3488 | 3968.8 | 4461.62 | 4966.76 | 5585.59 | 6332.43 | 7097.94 |
| Net yearly saving at that volume |   |   |   |   |   |   |   |
| Third bench | 71442.9 | 90175.3 | 110988 | 134595 | 164440 | 197767 | 233086 |
| A | 132017 | 138893 | 145179 | 150767 | 158970 | 169550 | 178433 |
| S on its own | 124983 | 144340 | 166194 | 190843 | 221729 | 255731 | 293428 |
| S after the bench | 52400.4 | 53025.2 | 54066.4 | 55107.7 | 56148.9 | 56823.6 | 59202 |
| A + S together | 257000 | 283233 | 311373 | 341610 | 380699 | 425281 | 471861 |
| W | 20253.3 | 25242.7 | 29048.3 | 32939 | 39044.7 | 45305.4 | 51674.8 |
| Payback in months, if every year ran at that volume |   |   |   |   |   |   |   |
| Third bench | 1.3504 | 1.0699 | 0.8693 | 0.7168 | 0.5867 | 0.4878 | 0.4139 |
| A | 65.7548 | 62.4997 | 59.7933 | 57.5773 | 54.6061 | 51.1987 | 48.6501 |
| S on its own | 32.9293 | 28.5133 | 24.7639 | 21.5655 | 18.5615 | 16.0936 | 14.026 |
| S after the bench | 78.5417 | 77.6163 | 76.1215 | 74.6832 | 73.2982 | 72.428 | 69.5182 |
| A + S together | 47.3362 | 42.9519 | 39.0702 | 35.612 | 31.9554 | 28.6056 | 25.7818 |
| W | 29.2101 | 23.4364 | 20.3661 | 17.9605 | 15.1518 | 13.0581 | 11.4485 |
| First Lent in which each limit is passed, at different growth rates |   |   |   |   |   |   |   |
| Yearly growth | 0.01 | 0.02 | 0.025 | 0.03 | 0.05 | 0.1 | 0.2 |
| 3 benches | after 2035 | 2032 | 2030 | 2030 | 2028 | 2027 | 2026 |
| 3 benches, breaks covered | after 2035 | after 2035 | 2035 | 2033 | 2030 | 2028 | 2027 |
| 9 pack benches | after 2035 | 2034 | 2033 | 2032 | 2029 | 2027 | 2026 |
| Busiest day in Lent 2027, cartons | 1511.79 | 1541.87 | 1557.03 | 1572.25 | 1633.9 | 1793.22 | 2134.08 |
| Busiest day in Lent 2031, cartons | 1573.17 | 1668.97 | 1718.67 | 1769.59 | 1986.02 | 2625.45 | 4425.23 |
| Misses are modeled as cartons above what the benches can clear each day, scaled to the 2,592 actually missed in 2025. Payback by year divides today's one-time cost by that year's net saving; it is not a cash-flow forecast. If "Over pack capacity" turns positive, a tenth pack station is needed as … |   |   |   |   |   |   |   |
| Chart data | 2025 | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 |
| Busiest day | 1482 | 1519.05 | 1557.03 | 1595.95 | 1635.85 | 1676.75 | 1718.67 |
| 2 benches | 1116.79 | 1116.79 | 1116.79 | 1116.79 | 1116.79 | 1116.79 | 1116.79 |
| 3 benches | 1675.18 | 1675.18 | 1675.18 | 1675.18 | 1675.18 | 1675.18 | 1675.18 |
| 9 pack benches | 1769.92 | 1769.92 | 1769.92 | 1769.92 | 1769.92 | 1769.92 | 1769.92 |

(1 chart on this sheet)

**Sheet: Growth basis**

| Where the growth rate comes from |   |   |   |   |   |
|---|---|---|---|---|---|
| File 02. The "39%" compares weeks before Ash Wednesday this year with a quiet two weeks last year. |   |   |   |   |   |
| Measure | 2024 | 2025 | 2026 | 2025 on 2024 | 2026 on 2025 |
| Ash Wednesday | 2024-02-14 | 2025-03-05 | 2026-02-18 |   |   |
| First ten working days of February, cartons (the 39%) | 12000 | 9121 | 12649 | -0.2399 | 0.3868 |
| Same ten working days before Ash Wednesday (16 to 5 days before), cartons | 11846 | 12522 | 12649 | 0.0571 | 0.0101 |
| Full year, cartons | 188138 | 192758 |   | 0.0246 |   |
| Full year, order lines | 717692 | 735247 |   | 0.0245 |   |
| May to December, cartons | 115870 | 119171 |   | 0.0285 |   |
| Two-year average, Lent-aligned |   |   | 0.0333 |   |   |
| The same February measure showed a 24% fall the year before, when Ash Wednesday moved from February 14 to March 5. Next year Ash Wednesday is February 10, so January and early February will again look like a surge. The log and daily file stop at February 13, 2026; in 2025 the busiest day came two … |   |   |   |   |   |

**Sheet: Bottleneck**

| What makes us miss the trailer: ten days of the carton log |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| File 01, February 2 to 13, 2026, reprints removed (86 rows). Times of day are the last carton through each step. Values taken from the log, not live. |   |   |   |   |   |   |   |   |   |
| Date | Cartons | Pickers | Last pick done | Last pack done | Last label done | Missed trailer, log | Missed trailer, daily summary (file 02) | Late cartons packed before 15:30 | Shortest wait of a late carton, pack to label (min) |
| 2026-02-02 | 1209 | 21 | 14:27 | 14:32 | 17:51 | 78 | 78 | 78 | 187 |
| 2026-02-03 | 1240 | 21 | 14:38 | 14:56 | 18:01 | 103 | 103 | 103 | 182 |
| 2026-02-04 | 1298 | 22 | 14:29 | 14:50 | 18:29 | 167 | 167 | 167 | 215 |
| 2026-02-05 | 1242 | 21 | 14:31 | 14:51 | 18:10 | 125 | 125 | 125 | 199 |
| 2026-02-06 | 1072 | 19 | 14:25 | 14:30 | 16:54 | 0 | 0 | 0 | none late |
| 2026-02-09 | 1389 | 23 | 14:38 | 15:02 | 19:12 | 259 | 259 | 259 | 220 |
| 2026-02-10 | 1442 | 23 | 14:49 | 15:25 | 08:54 next day | 423 | 423 | 423 | 245 |
| 2026-02-11 | 1268 | 22 | 14:30 | 14:47 | 08:03 next day | 297 | 297 | 297 | 246 |
| 2026-02-12 | 1312 | 23 | 14:34 | 14:50 | 19:08 | 246 | 246 | 246 | 233 |
| 2026-02-13 | 1177 | 20 | 14:38 | 14:48 | 17:47 | 67 | 67 | 67 | 178 |
| Total | 12649 |   |   |   |   | 1765 | 1765 | 1765 |   |
| February 10: shipping software was down 14:10 to 14:50. 187 cartons from the 10th and 11th were labeled the next morning. Every late carton came from the 12:10 wave. |   |   |   |   |   |   |   |   |   |
| Cartons a day each step can clear at peak staffing (live) |   |   |   |   |   |   |   |   |   |
| Step | Stations | Net hours | Seconds per carton | Cartons a day | Basis |   |   |   |   |
| Manifest, 2 benches today | 2 | 8.5 | 54.8 | 1116.79 | Log work time, gap and reprints |   |   |   |   |
| Manifest, 3 benches | 3 | 8.5 | 54.8 | 1675.18 | Same cycle |   |   |   |   |
| Manifest, 3 benches, breaks covered | 3 | 9.5 | 54.8 | 1872.26 | A trained relief clerk covers the hour of breaks |   |   |   |   |
| Pack, 9 benches, last carton by 17:00 | 9 | 8.5 | 155.6 | 1769.92 | All nine benches, one hour of overtime |   |   |   |   |
| Check: cartons labeled by 17:15 on the 27 days of 2024, 2025 and 2026 with 50 or more misses and no outage effect |   |   |   | 1116 | Mean of actual days, file 02 |   |   |   |   |
| Replay of the ten days, carton by carton (simulation results, not live) |   |   |   |   |   |   |   |   |   |
| Change tested | Missed in 10 days | Reading |   |   |   |   |   |   |   |
| As it was (actual 1,765) | 1840 | Replay within 5% of actual, so it is usable |   |   |   |   |   |   |   |
| Picking 26% faster (Option A at best) | 1837 | No help: cartons wait longer at the benches |   |   |   |   |   |   |   |
| Picking 12% faster (Option W) | 1832 | No help |   |   |   |   |   |   |   |
| Two benches, breaks covered | 593 | Cuts misses by two thirds, no equipment |   |   |   |   |   |   |   |
| Three benches | 0 | Clears every day, including the outage day |   |   |   |   |   |   |   |
| Option S as quoted, 4 in. rollers, one clerk | 1181 | Over half our cartons go to the one exceptions bench |   |   |   |   |   |   |   |
| Option S, 2 in. rollers, one clerk | 0 | Clears every day |   |   |   |   |   |   |   |
| Method: each order keeps its logged wave, pick time, pack time and label time. Pickers, pack benches and manifest benches work first in, first out, with the roster breaks. Larger days are built by drawing orders at random from the nine days with misses. Option S cartons that ride the rollers are … |   |   |   |   |   |   |   |   |   |
| Larger days with three benches (simulation, average of 20 runs, not live) |   |   |   |   |   |   |   |   |   |
| Cartons in day | Missed, 2 benches | Missed, 3 benches | Missed, 3 benches with breaks covered | Last pack done |   |   |   |   |   |
| 1200 | 75 | 0 | 0 | 14:28 |   |   |   |   |   |
| 1480 | 362 | 0 | 0 | 15:39 |   |   |   |   |   |
| 1560 | 438 | 0 | 0 | 16:01 |   |   |   |   |   |
| 1600 | 480 | 0 | 0 | 16:14 |   |   |   |   |   |
| 1680 | 563 | 9 | 0 | 16:37 |   |   |   |   |   |
| 1720 | 603 | 41 | 0 | 16:48 |   |   |   |   |   |
| 1800 | 682 | 120 | 16 | 17:11 |   |   |   |   |   |
| 1900 | 782 | 220 | 110 | 17:40 |   |   |   |   |   |

**Sheet: Days 2025**

| 2025 by working day: the hours and cartons the paybacks are built on |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to G are from file 02. H onward are formulas. FIN-07 asks for current volume, so 2025 is used as it stands. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Cartons | Lines | Missed trailer, actual | Picker paid hours | Manifest paid hours | Agency picker hours (over 12 regulars) | Missed, modeled with 2 benches | Hours A could save | Agency hours A removes | Hours W could save | Agency hours W removes | Third bench staffed (1 = yes) |
| Total |   | 192758 | 735247 | 2592 | 27064 | 4338 | 3488 | 2445.81 | 7015.54 | 1801.65 | 2469.44 | 1242.99 | 32 |
| 2025-01-02 | Thu | 580 | 2213 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-03 | Fri | 579 | 2143 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-06 | Mon | 727 | 2766 | 0 | 104 | 17 | 8 | 0 | 26.9589 | 8 | 9.5354 | 8 | 0 |
| 2025-01-07 | Tue | 680 | 2631 | 0 | 96 | 17 | 0 | 0 | 24.8851 | 0 | 8.8019 | 0 | 0 |
| 2025-01-08 | Wed | 658 | 2506 | 0 | 96 | 17 | 0 | 0 | 24.8851 | 0 | 8.8019 | 0 | 0 |
| 2025-01-09 | Thu | 604 | 2317 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-10 | Fri | 546 | 2083 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-13 | Mon | 677 | 2600 | 0 | 96 | 17 | 0 | 0 | 24.8851 | 0 | 8.8019 | 0 | 0 |
| 2025-01-14 | Tue | 705 | 2675 | 0 | 96 | 17 | 0 | 0 | 24.8851 | 0 | 8.8019 | 0 | 0 |
| 2025-01-15 | Wed | 651 | 2432 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-16 | Thu | 640 | 2499 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-17 | Fri | 566 | 2170 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-20 | Mon | 716 | 2618 | 0 | 104 | 17 | 8 | 0 | 26.9589 | 8 | 9.5354 | 8 | 0 |
| 2025-01-21 | Tue | 665 | 2466 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-22 | Wed | 688 | 2495 | 0 | 96 | 17 | 0 | 0 | 24.8851 | 0 | 8.8019 | 0 | 0 |
| 2025-01-23 | Thu | 660 | 2427 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-24 | Fri | 598 | 2304 | 0 | 88 | 17 | 0 | 0 | 22.8114 | 0 | 8.0684 | 0 | 0 |
| 2025-01-27 | Mon | 791 | 3011 | 0 | 112 | 17 | 16 | 0 | 29.0327 | 13.0327 | 10.2689 | 10.2689 | 0 |
| 2025-01-28 | Tue | 761 | 2944 | 0 | 104 | 17 | 8 | 0 | 26.9589 | 8 | 9.5354 | 8 | 0 |
| 2025-01-29 | Wed | 743 | 2863 | 0 | 104 | 17 | 8 | 0 | 26.9589 | 8 | 9.5354 | 8 | 0 |
| 2025-01-30 | Thu | 710 | 2716 | 0 | 96 | 17 | 0 | 0 | 24.8851 | 0 | 8.8019 | 0 | 0 |
| 2025-01-31 | Fri | 670 | 2649 | 0 | 96 | 17 | 0 | 0 | 24.8851 | 0 | 8.8019 | 0 | 0 |
| 2025-02-03 | Mon | 910 | 3472 | 0 | 128 | 17 | 32 | 0 | 33.1802 | 17.1802 | 11.7359 | 11.7359 | 0 |
| 2025-02-04 | Tue | 798 | 2970 | 0 | 112 | 17 | 16 | 0 | 29.0327 | 13.0327 | 10.2689 | 10.2689 | 0 |
| 2025-02-05 | Wed | 876 | 3277 | 0 | 120 | 17 | 24 | 0 | 31.1064 | 15.1064 | 11.0024 | 11.0024 | 0 |
| 2025-02-06 | Thu | 817 | 3132 | 0 | 112 | 17 | 16 | 0 | 29.0327 | 13.0327 | 10.2689 | 10.2689 | 0 |
| 2025-02-07 | Fri | 767 | 2998 | 0 | 104 | 17 | 8 | 0 | 26.9589 | 8 | 9.5354 | 8 | 0 |
| 2025-02-10 | Mon | 1031 | 3930 | 0 | 144 | 17 | 48 | 0 | 37.3277 | 21.3277 | 13.2028 | 13.2028 | 1 |
| 2025-02-11 | Tue | 999 | 3790 | 0 | 136 | 17 | 40 | 0 | 35.254 | 19.254 | 12.4693 | 12.4693 | 0 |
| 2025-02-12 | Wed | 1025 | 3981 | 0 | 144 | 17 | 48 | 0 | 37.3277 | 21.3277 | 13.2028 | 13.2028 | 1 |
| 2025-02-13 | Thu | 1023 | 3836 | 0 | 144 | 17 | 48 | 0 | 37.3277 | 21.3277 | 13.2028 | 13.2028 | 1 |
| 2025-02-14 | Fri | 875 | 3353 | 0 | 120 | 17 | 24 | 0 | 31.1064 | 15.1064 | 11.0024 | 11.0024 | 0 |
| 2025-02-17 | Mon | 1431 | 5474 | 326 | 184 | 21 | 88 | 314.212 | 47.6965 | 31.6965 | 15.1165 | 15.1165 | 1 |
| 2025-02-18 | Tue | 1247 | 4768 | 175 | 168 | 19.6 | 72 | 130.212 | 43.549 | 27.549 | 15.1165 | 15.1165 | 1 |
| 2025-02-19 | Wed | 1153 | 4394 | 23 | 160 | 17.4 | 64 | 36.2117 | 41.4752 | 25.4752 | 14.6698 | 14.6698 | 1 |
| 2025-02-20 | Thu | 1133 | 4460 | 0 | 160 | 17 | 64 | 16.2117 | 41.4752 | 25.4752 | 14.6698 | 14.6698 | 1 |
| 2025-02-21 | Fri | 1039 | 4032 | 0 | 144 | 17 | 48 | 0 | 37.3277 | 21.3277 | 13.2028 | 13.2028 | 1 |
| 2025-02-24 | Mon | 1361 | 5141 | 249 | 184 | 20.7 | 88 | 244.212 | 47.6965 | 31.6965 | 15.1165 | 15.1165 | 1 |
| 2025-02-25 | Tue | 1360 | 5171 | 230 | 184 | 20.6 | 88 | 243.212 | 47.6965 | 31.6965 | 15.1165 | 15.1165 | 1 |
| 2025-02-26 | Wed | 1341 | 5245 | 218 | 184 | 20.3 | 88 | 224.212 | 47.6965 | 31.6965 | 15.1165 | 15.1165 | 1 |
| 2025-02-27 | Thu | 1257 | 4743 | 139 | 168 | 19 | 72 | 140.212 | 43.549 | 27.549 | 15.1165 | 15.1165 | 1 |
| 2025-02-28 | Fri | 1200 | 4491 | 88 | 160 | 18.4 | 64 | 83.2117 | 41.4752 | 25.4752 | 14.6698 | 14.6698 | 1 |
| 2025-03-03 | Mon | 1482 | 5600 | 368 | 184 | 21 | 88 | 365.212 | 47.6965 | 31.6965 | 15.1165 | 15.1165 | 1 |
| 2025-03-04 | Tue | 1271 | 4819 | 258 | 168 | 21 | 72 | 154.212 | 43.549 | 27.549 | 15.1165 | 15.1165 | 1 |
| 2025-03-05 | Wed | 1310 | 5029 | 184 | 176 | 19.8 | 80 | 193.212 | 45.6228 | 29.6228 | 15.1165 | 15.1165 | 1 |
| 2025-03-06 | Thu | 1199 | 4466 | 95 | 168 | 18.5 | 72 | 82.2117 | 43.549 | 27.549 | 15.1165 | 15.1165 | 1 |
| 2025-03-07 | Fri | 1054 | 4052 | 0 | 144 | 17 | 48 | 0 | 37.3277 | 21.3277 | 13.2028 | 13.2028 | 1 |
| 2025-03-10 | Mon | 1279 | 4881 | 182 | 176 | 19.9 | 80 | 162.212 | 45.6228 | 29.6228 | 15.1165 | 15.1165 | 1 |
| 2025-03-11 | Tue | 1123 | 4259 | 21 | 152 | 17.3 | 56 | 6.2117 | 39.4015 | 23.4015 | 13.9363 | 13.9363 | 1 |
| 2025-03-12 | Wed | 1153 | 4285 | 34 | 160 | 17.5 | 64 | 36.2117 | 41.4752 | 25.4752 | 14.6698 | 14.6698 | 1 |
| 2025-03-13 | Thu | 1124 | 4268 | 2 | 152 | 17 | 56 | 7.2117 | 39.4015 | 23.4015 | 13.9363 | 13.9363 | 1 |
| 2025-03-14 | Fri | 984 | 3737 | 0 | 136 | 17 | 40 | 0 | 35.254 | 19.254 | 12.4693 | 12.4693 | 0 |
| 2025-03-17 | Mon | 1124 | 4281 | 0 | 160 | 17 | 64 | 7.2117 | 41.4752 | 25.4752 | 14.6698 | 14.6698 | 1 |
| 2025-03-18 | Tue | 1068 | 4092 | 0 | 152 | 17 | 56 | 0 | 39.4015 | 23.4015 | 13.9363 | 13.9363 | 1 |
| 2025-03-19 | Wed | 950 | 3627 | 0 | 128 | 17 | 32 | 0 | 33.1802 | 17.1802 | 11.7359 | 11.7359 | 0 |
| 2025-03-20 | Thu | 959 | 3668 | 0 | 136 | 17 | 40 | 0 | 35.254 | 19.254 | 12.4693 | 12.4693 | 0 |

… (197 more rows in the original file)

**Sheet: Cartons**

| Which of our cartons can ride the conveyor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tinkers Creek checked the largest size and weight only. This adds the small end. Follows the roller spacing on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Description | Length in. | Width in. | Height in. | Weight low lb | Weight high lb | Shipped 2025 | Cartons in Feb log | Share under 1 lb (log) | Label time s (log) | Flat, firm bottom? (1 = yes) | Fits TCC maximum? (1 = yes) | Rides? (1 = yes) | 2025 cartons that ride | Feb log cartons to exceptions bench |
| PM1 | Padded/poly mailer 10 x 13 | 13 | 10 | 1.5 | 0.3 | 2.5 | 28575 | 1716 | 0.3001 | 31.5845 | 0 | 1 | 0 | 0 | 1716 |
| B08 | RSC 8 x 6 x 4 | 8 | 6 | 4 | 0.6 | 4 | 26731 | 1653 | 0.1016 | 47.7502 | 1 | 1 | 1 | 24014.2 | 168 |
| B10 | RSC 10 x 8 x 6 | 10 | 8 | 6 | 1 | 9 | 34405 | 2222 | 0 | 47.3929 | 1 | 1 | 1 | 34405 | 0 |
| B12 | RSC 12 x 10 x 8 | 12 | 10 | 8 | 2 | 16 | 31310 | 1936 | 0 | 48.2417 | 1 | 1 | 1 | 31310 | 0 |
| B14 | RSC 14 x 12 x 10 | 14 | 12 | 10 | 3 | 24 | 22880 | 1470 | 0 | 49.8197 | 1 | 1 | 1 | 22880 | 0 |
| B16 | RSC 16 x 12 x 12 | 16 | 12 | 12 | 4 | 30 | 16229 | 1094 | 0 | 50.6069 | 1 | 1 | 1 | 16229 | 0 |
| B18 | RSC 18 x 14 x 12 | 18 | 14 | 12 | 6 | 38 | 10556 | 688 | 0 | 53.5305 | 1 | 1 | 1 | 10556 | 0 |
| B24 | RSC 24 x 18 x 16 | 24 | 18 | 16 | 9 | 46 | 5787 | 344 | 0 | 56.8837 | 1 | 1 | 1 | 5787 | 0 |
| C20 | Candle case 20 x 10 x 8 (51% beeswax) | 20 | 10 | 8 | 12 | 34 | 4193 | 391 | 0 | 52.2046 | 1 | 1 | 1 | 4193 | 0 |
| V36 | Vestment / altar linen box 36 x 20 x 6 | 36 | 20 | 6 | 4 | 15 | 3937 | 261 | 0 | 77.5479 | 1 | 1 | 0 | 0 | 261 |
| L38 | Paschal candle carton 38 x 6 x 6 | 38 | 6 | 6 | 6 | 18 | 3092 | 407 | 0 | 89.7052 | 1 | 0 | 0 | 0 | 407 |
| L50 | Paschal candle carton 50 x 8 x 8 | 50 | 8 | 8 | 12 | 34 | 1623 | 256 | 0 | 99.625 | 1 | 0 | 0 | 0 | 256 |
| X99 | Statuary / brass crate, per item | 26 | 22 | 20 | 52 | 96 | 3440 | 211 | 0 | 106.962 | 1 | 0 | 0 | 0 | 211 |
| Total |   |   |   |   |   |   | 192758 | 12649 |   | 50.7601 |   |   |   | 149374 | 3019 |
| Inside TCC maximum size and weight, 2025 mix (TCC says 96%) |   |   |   |   |   |   | 0.9577 |   |   |   |   |   |   |   |   |
| Ride the rollers at the spacing on Inputs, 2025 mix |   |   |   |   |   |   | 0.7749 |   |   |   |   |   |   |   |   |
| Go to the exceptions bench, February mix |   |   |   |   |   |   | 0.2387 |   |   |   |   |   |   |   |   |
| Exceptions on the biggest day so far (1,482 cartons) |   |   |   |   |   |   | 353.716 |   |   |   |   |   |   |   |   |
| Average label time of an exception, s |   |   |   |   |   |   | 55.3309 |   |   |   |   |   |   |   |   |
| Load on one exceptions bench that day, share of its working time |   |   |   |   |   |   | 0.6858 |   |   |   |   |   |   |   |   |
| Shipping clerk positions Option S can really remove (one, if the load is under 85%) |   |   |   |   |   |   | 1 |   |   |   |   |   |   |   |   |
| Fits a cluster cart cell, 2025 cartons |   |   |   |   |   |   | 0.8307 |   |   |   |   |   |   |   |   |
| Roller spacing |   | Min. length in. | 2025 cartons that ride |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 in. |   | 12 | 0.4719 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 in. |   | 9 | 0.6503 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 in. |   | 6 | 0.7749 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rules used. At least three rollers must be under a carton, so length must be three times the spacing. Padded mailers have no firm bottom. TCC states 1 lb as the minimum weight. The 36 x 20 vestment box needs about 23 in. between frames in the 32-1/2 in. curve; TCC offers 22 in. The minimum carton … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: W trial**

| Cluster-picking trial, November 3 to 14, 2025, compared like for like |   |   |   |   |   |
|---|---|---|---|---|---|
| Same three pickers, same two zones, before and after, with the cart build counted. Lines and minutes are totals from file 03; rates are live. |   |   |   |   |   |
| Group | Lines | Minutes | Lines per hour | Seconds per line | Note |
| Trial pickers on paper, zone A, Oct 6 to 31 | 3872 | 4916.2 | 47.256 | 76.1808 |   |
| Trial pickers on paper, zone B, Oct 6 to 31 | 3271 | 4535.1 | 43.2758 | 83.1874 |   |
| Trial pickers on carts, zone A, trial | 5188 | 5232.8 | 59.4863 | 60.5181 |   |
| Trial pickers on carts, zone B, trial | 3954 | 4389.7 | 54.0447 | 66.6115 |   |
| Cart build and strip, booked separately (IND-12) |   | 1011.4 |   |   |   |
| Everyone else on paper, all zones, trial weeks | 25816 | 43535.2 | 35.5795 | 101.182 |   |
| Everyone else, zone A, October | 16880 | 23789 | 42.5743 | 84.5581 |   |
| Everyone else, zone A, trial weeks | 5273 | 7395.4 | 42.7806 | 84.1502 |   |
| Everyone else, zone B, October | 13367 | 20671.6 | 38.7982 | 92.7879 |   |
| Everyone else, zone B, trial weeks | 4533 | 6932.2 | 39.2343 | 91.7565 |   |
| Result | Value |   |   |   | Note |
| Vendor comparison: trial 57.0 against 35.6 lines per hour | 0.6022 |   |   |   | Best three pickers, easiest two zones, cart build left out |
| Vendor claim: fewer hours | 0.3758 |   |   |   |   |
| Paper, same pickers, trial zone mix, s per line | 79.2112 |   |   |   |   |
| Cart, picking only, s per line | 63.1536 |   |   |   |   |
| Cart build and strip, s per line | 6.6379 |   |   |   | Otis Johnson had it booked separately |
| Cart, all in, s per line | 69.7915 |   |   |   |   |
| Real reduction in time per line (used in Payback) | 0.1189 |   |   |   | Name: w\_gain |
| Same, after allowing for everyone else being a little faster in November | 0.1122 |   |   |   | Not used; slightly worse for W |
| How much of our picking could go on the carts? (file 01, order lines, February 2 to 13) |   |   |   |   |   |
| If carts work in these zones | Orders inside those zones | Lines on those orders | Lines, and every carton fits the cart | Agency hours saved a year | Payback, months |
| A and B only (what the trial showed) | 0.1019 | 0.0661 | 0.056 | 94.8306 | never |
| A to C | 0.3093 | 0.2528 | 0.212 | 359.002 | never |
| A to D | 0.6576 | 0.6144 | 0.482 | 816.221 | 60.3834 |
| A to E (Inputs default) | 1 | 1 | 0.771 | 1242.99 | 29.2101 |
| Trial trips stayed inside one zone. Our orders touch 2.9 zones on average, and each order goes straight into its own carton on the cart, so the cart has to reach every zone the order needs. The trial did not test that. |   |   |   |   |   |
| Hours reduction needed for a 36-month payback, agency hours only | 0.0763 |   |   |   | Share of paid hours on days with agency. Pass mark for the second trial |
| Picker paid hours on days with agency, 2025 | 14240 |   |   |   |   |
| Hours reduction at the Inputs settings | 0.0917 |   |   |   | Share on carts x trial gain |
| Share of lines on carts needed at the trial gain | 0.6419 |   |   |   |   |

**Sheet: Layout**

| Drawing checks: sheet 2 against sheet 1 |   |   |   |   |
|---|---|---|---|---|
| Coordinates read from the DXF, in feet from the south-west corner. |   |   |   |   |
| Check | On the drawing | Needed | Passes? | Comment |
| Exit aisle to Exit 4, clear width | Conveyor CP-3 crosses all 4 ft at x = 73.9 to 76.1, 30 in. high | 4 ft clear | No | Sheet 1 note 2: this aisle serves K1-K9, manifest and zones A-C. Next exit is 210 ft west. Sheet 2 shows no gate or crossover. |
| Clear space in front of 480 V panel LP-2, at label cabinet | 1.83 | 3.5 | No | 1 ft 10 in. shown by TCC. The electrical code normally asks for 3 ft, or 3 ft 6 in. facing grounded metal, at this voltage. D. Thompson or the electrician should confirm. |
| Same, at the conveyor itself | 3.4 | 3.5 | No | Removing the cabinet alone gives about 3 ft 5 in. |
| 36 x 20 vestment box through curve CP-2, width needed in. | 23 | 22 | No | Width between frames is 22 in. Before any side clearance. |
| Third bench, length in open floor ft | 8 | 14 | Yes | Open floor is x = 54 to 68, y = 25 to 35. It stays clear of the exit aisle (y = 18 to 22) and LP-2. |
| Third bench, depth with 5 ft behind ft | 7.5 | 10 | Yes | Floor box already has 4 data drops and 2 duplex 120 V outlets. |
| UPS loose-load staging | Lanes 1-3 sit on it | Kept or replaced | Open | Sheet 2 drops the staging area without saying where cartons go when a lane fills. |

**Sheet: Checks**

| Reconciliations |   |   |   |
|---|---|---|---|
| Every line should read OK. |   |   |   |
| Check | This workbook | Source | Result |
| 2025 cartons: daily file against carton master | 192758 | 192758 | OK |
| 2025 missed cartons x \$30.10 against account 5240 | 78019.2 | 78019 | OK |
| 2025 picker paid hours against vendor basis | 27064 | 27064 | OK |
| Missed cartons, log against daily file, Feb 2-13 | 1765 | 1765 | OK |
| Cartons in log against daily file, Feb 2-13 | 12649 | 12649 | OK |
| Third bench net saving: Payback against Growth 2025 | 71442.7 | 71442.9 | OK |
| A net saving: Payback against Growth 2025 | 132017 | 132017 | OK |
| S alone net saving: Payback against Growth 2025 | 124983 | 124983 | OK |
| W net saving: Payback against Growth 2025 | 20253.3 | 20253.3 | OK |
| W one-time total against quote Q-20871 | 49300 | 49300 | OK |
| TCC 96% conveyable claim, maximum size only | 0.9577 | 0.96 | OK |
| Picker positions given up in A are possible on the slowest day | 2 | 2 | OK |
| Picker positions given up in W are possible on the slowest day | 0 | 1 | OK |
| Modeled misses in 2025 against actual (within 10%) | 2445.81 | 2592 | OK |
| Price and quantity checks will read CHECK if those inputs are changed on purpose. That is expected. |   |   |   |

## Report\_pack\_and\_pick\_decision.docx

[Open the file](output/Report_pack_and_pick_decision.docx) · Word document, 373 KB

To: Melissa Burke, VP Operations From: Logistics Engineering Date: February 26, 2026  
For the Capital Committee meeting of Tuesday, March 3, 2026

**Buy a third shipping bench now for \$8,040, decline both conveyors, and test cluster picking again before buying it.** You can approve the bench yourself, because it is under the \$10,000 line in FIN-07. Nothing needs capital on March 3. Hold about \$50,000 of the \$650,000 for cluster picking and release the rest.

We miss the trailer at the two manifest benches, where each carton is weighed and labeled. Picking is not the cause. In the first ten working days of February, all 1,765 late cartons were packed by 15:25, then waited about three hours or more for a label. At \$30.10 each, upgrading them to 2nd Day Air costs about \$53,000. Two benches clear about 1,120 cartons a day, and our busiest day so far was 1,482. Three benches clear about 1,675.

| **Option**                            | **Effect on the trailer**             | **One-time cost** | **Net saving a year**                 | **Payback (limit 36 months)**    | **Recommendation**                        |
|---------------------------------------|---------------------------------------|-------------------|---------------------------------------|----------------------------------|-------------------------------------------|
| **Third bench**, with a new PC for M1 | Ends the misses                       | \$8,040           | \$71,400                              | 1.4 months                       | **Buy now**                               |
| **W** Cluster picking                 | None                                  | \$49,300          | \$20,300, if carts work in every zone | 29 months, on the same condition | **Test again**, decide June 2             |
| **S** Weigh, label and sort           | None left to fix once the bench is in | \$343,000         | \$52,400                              | 79 months                        | **Decline**                               |
| **A** Pick conveyor                   | None                                  | \$723,400         | \$132,000                             | 66 months                        | **Decline**; also over the \$650,000 plan |

**It should hold.** Real growth is about 2.5% a year. The 39% for February is mostly Ash Wednesday falling two weeks earlier. At 2.5%, three benches clear the busiest day through Lent 2029. From 2030 someone also has to cover the clerks’ breaks on the biggest days, and that carries us through Lent 2031.

**If you are asked about S:** on its own, without the bench, it shows 33 months and would pass. But \$78,000 of its \$125,000 yearly saving is the air-upgrade charges, and the bench ends those for \$8,040. What is left for S to save is one clerk and some agency time.

**What W depends on:** the carts must be able to work in all five zones. The November trial covered two, with three of our best pickers. If carts cannot go into zones D and E, W never pays back.

| **By when**            | **What**                                                                               | **Who**                   |
|------------------------|----------------------------------------------------------------------------------------|---------------------------|
| Mon, March 2           | Approve and order the bench, the M1 computer and a third software license              | Melissa Burke, Jesse Bell |
| Tue, March 3           | Committee: decline A and S; W returns on June 2                                        | Melissa Burke             |
| April 6 to 10          | Set up and test the bench, after Easter as Otis Johnson asked                          | Jesse Bell, Otis Johnson  |
| April 13 to May 8      | Second W trial: all five zones, ordinary pickers, cart build timed                     | Otis Johnson              |
| Tue, June 2            | Committee decides on W. Last day to sign is July 17, to go live before the fall freeze | Melissa Burke             |
| Jan 25 to Feb 19, 2027 | Third clerk on every working day. Ash Wednesday is February 10                         | Otis Johnson              |

#### 1. What makes us miss the trailer

(picture: Two charts. On February 9 all cartons were packed by about 15:00 but labeling ran until 19:12. Across all working days since 2024, misses begin at about 1,120 cartons a day.)

*Figure 1. Left: cartons picked, packed and labeled on a day we missed 259. Right: misses start where two benches run out.*

On Monday, February 9, the last carton was packed at 15:02 and the last label went on at 19:12. The other days look the same. Both benches run without a gap from 07:45 and stop only for breaks. Each carton takes 55 seconds including the gap to the next one, and each bench has 8.5 working hours before 17:15. That gives about 1,120 cartons a day, and since 2024 we have not missed one on any day below that number.

The crew says it needs faster picking, and on the floor it feels that way. But every late carton came from the 12:10 wave, and that wave was picked by 14:50 even on the worst day. We replayed the ten days carton by carton to test each change. The replay gives 1,840 misses against 1,765 actual, so it is close enough to compare options.

| **Change**                            | **Missed in the ten days** | **Why**                                                                                 |
|---------------------------------------|----------------------------|-----------------------------------------------------------------------------------------|
| As it was (replay)                    | 1,840                      | Two benches                                                                             |
| A: picking 26% faster                 | 1,837                      | Cartons reach the same two benches sooner and wait longer                               |
| W: picking 12% faster                 | 1,832                      | Same                                                                                    |
| S as quoted, with one clerk           | 1,181                      | Only 47% of our cartons can ride the quoted rollers; the rest go to one manual bench    |
| S with closer rollers, with one clerk | 0                          | About 24% of February cartons still need the manual bench, which can cope               |
| Third bench                           | 0                          | Clears every day, including February 10, when shipping software was down for 40 minutes |

#### 2. What each option costs and saves here

Costs include what FIN-07 asks for: freight, power, air, the Tallyroom interface and the changes to standard equipment. Savings count only hours that leave the payroll or the agency bill, and 2025 charges as booked. Volume is 2025.

|                                             | **Third bench**         | **A**                               | **S after the bench**              | **W**              |
|---------------------------------------------|-------------------------|-------------------------------------|------------------------------------|--------------------|
| Equipment or software                       | \$8,040                 | \$588,400                           | \$278,900                          | \$48,400           |
| Freight                                     | incl.                   | \$23,536                            | \$11,156                           | \$900              |
| Power and compressed air                    | none                    | \$41,200                            | \$26,500                           | none               |
| Tallyroom interface                         | none                    | \$16,500                            | \$16,500                           | none               |
| Rollers close enough for our small cartons  | none                    | \$53,760                            | \$9,912                            | none               |
| **One-time cost**                           | **\$8,040**             | **\$723,396**                       | **\$342,968**                      | **\$49,300**       |
| Upgrade charges (account 5240)              | \$78,019                | 0                                   | 0                                  | 0                  |
| Labor                                       | \$1,228                 | \$149,817                           | \$61,300                           | \$30,453           |
| Service, subscription, added clerk          | -\$7,804                | -\$17,800                           | -\$8,900                           | -\$10,200          |
| **Net saving a year**                       | **\$71,443**            | **\$132,017**                       | **\$52,400**                       | **\$20,253**       |
| **Payback, months**                         | **1.4**                 | **65.8**                            | **78.5**                           | **29.2**           |
| Positions and hours behind the labor saving | 37 clerk overtime hours | 2 order pickers; 1,802 agency hours | 1 shipping clerk; 272 agency hours | 1,243 agency hours |

The bench needs a third clerk on days over 1,000 cartons: 32 days in 2025, at the agency rate. Bought together, A and S cost \$1,013,800 after the 4% discount and take 47 months.

##### Why these differ from the vendors’ figures

- **A: 1.8 years becomes 5.5.** Tinkers Creek counts 47% of picking time as walking removed. That includes walking inside a zone, which stays. Our time study puts walking between zones at 26%. Even if every one of those hours left the payroll, A would take 54 months.

- **S: one clerk goes, not two.** The proposal checks our largest cartons but not the smallest. Padded mailers, cartons under 1 lb, long candle cartons, vestment boxes and crates all still need a clerk at a bench. With the quoted 4 in. rollers both clerks have to stay, and S takes 57 months even without the bench.

- **W: the gain is 12%, not 37.5%.** Tallyroom compared three of our best pickers in our two easiest zones with everyone else in every zone, and left out building the carts. The same three people in the same two zones took 79.2 seconds a line on paper and 69.8 on the carts, cart build included.

- **W saves agency hours only.** About 77% of order lines are on orders whose cartons all fit a cart. The regular pickers stay on the payroll, so the saving is agency hours on the 112 days we used them.

W could pay back in about 11 months if you also gave up one regular picker position. On our slowest days that leaves almost no slack, so it is not in our figure.

#### 3. Will it hold next Lent, and for five years

**Yes, at the growth we actually see.** The 39% in February is nearly all calendar. Ash Wednesday fell on March 5 last year and February 18 this year, so this February’s rush was compared with two quiet weeks. Over the same ten working days before Ash Wednesday, cartons are up 1.0%. The year before, they were up 5.7%. Full-year cartons rose 2.5%, and we use that. The 20% in the Tinkers Creek proposal was our own guess, made from the same February comparison.

(picture: Line chart of busiest-day cartons to 2031 at 2.5, 5 and 20 percent growth against capacity of two benches, three benches and three benches with breaks covered.)

*Figure 2. Busiest day of each Lent against what we can label in a day.*

| **Lent**      | **Busiest day at 2.5%** | **Three benches clear it?**  | **What to do**                                                               |
|---------------|-------------------------|------------------------------|------------------------------------------------------------------------------|
| 2027          | 1,557                   | Yes, with about 120 to spare | Third clerk from January 25                                                  |
| 2028 and 2029 | 1,596 and 1,636         | Yes                          | Third clerk                                                                  |
| 2030 and 2031 | 1,677 and 1,719         | Only just, then no           | Also cover the clerks’ breaks on the biggest days; that holds to about 1,770 |

The margin is thin by 2031. At 3% a year the busiest day reaches 1,770 that Lent. At 5%, break cover is needed in 2028, and a fourth bench and a tenth pack bench in 2029. **Trigger: when the busiest day passes 1,600, plan the next step the summer after.** A bench costs about \$7,000, so waiting to see is cheap. At 20%, the nine pack benches would be over their limit by Lent 2027, and neither conveyor adds packing.

Growth does not rescue the conveyors. At 5% a year and Lent 2027 volume, A takes 55 months and S after the bench takes 74. The bench has two weak points: it needs a trained clerk, and if one bench fails on a peak day we are back to missing about 440 cartons. Train two people, and use the October peak as a rehearsal: three benches should label about 195 cartons an hour.

#### 4. What to settle with vendors before we sign

##### Bench and shipping software, before ordering

- The \$7,150 covers everything, delivered, and the third license is live by April 6 at \$95 a month.

- The shipping software vendor tells us before any certificate expires, and gives us a named contact for outages between 14:00 and 17:15. An expired certificate on their side caused the February 10 stop.

##### Tallyroom, before the June decision

- **Price held** to July 17. The quote ends on March 31.

- **Equipment for the second trial**, and what it costs, if anything.

- **Proof that carts work** in zones C, D and E and on orders with more than one carton. Orders touch 2.9 zones on average, and 15% have two or more cartons. The module must also know the carton size before picking starts.

- **Pass mark in the purchase order.** Total picker hours, cart build included, must fall by at least 7.6% across all orders. That is what a 36-month payback needs. If it does not, we can leave the 36-month term without penalty.

- **Enough carts for peak.** The quote has 14 sets; we run 23 pickers. Also ask for a cap on the 7% yearly price rise.

##### Tinkers Creek, only if S or A is ever reopened

The proposal lapses on March 18 and we should let it. The Option S drawing cannot be built as it stands.

(picture: Plan of the pack-out area showing the Option S conveyor crossing the exit aisle and crowding electrical panel LP-2, and the third bench fitting in the open floor.)

*Figure 3. Option S as drawn on PO-101 sheet 2, with the third bench added. West end of the room not shown.*

- **Exit aisle.** The conveyor crosses all 4 ft of it at 30 in. high, just short of Exit 4. The next exit is 210 ft away. We would need a route the fire authority accepts in writing.

- **Electrical panel.** The label cabinet leaves 1 ft 10 in. in front of LP-2. Code normally calls for 3 ft to 3 ft 6 in. at this voltage. Diane Thompson should confirm; she has not reviewed this sheet.

- **Our cartons.** A written minimum carton, with tests on mailers, the 8 in. box and the vestment box. The proposal says the minimum is "to be confirmed".

- **Performance.** Guaranteed rate, read rate and uptime, with acceptance after a full peak week. As written, first use counts as acceptance, 80% is paid before installation, and the parts-only warranty starts at shipment.

- **Unpriced work.** Guards, gates, crossovers, permits and floor repair are all ours.

Timing also rules A out for next Lent. Ordered on March 3, it would arrive in early September, with nine weeks of work to do and a floor freeze from late September to early December.

#### 5. What we assumed and what is still open

- **The data stops at February 13.** Last year’s busiest day was two days before Ash Wednesday. Please have someone check Monday, February 16 against 1,482.

- **Waiting until after Easter for the bench should cost little.** Last year the final miss came eight days after Ash Wednesday, which this year is today.

- **The third clerk is costed as agency** at \$24.50 an hour. A packer trained on the bench, with a temp filling the pack station, costs the same.

- **W is shown with everything going right.** It assumes the 12% gain holds for ordinary pickers and in zones nobody has tried. It clears the limit only if at least 64% of order lines can go on carts.

- **The carton tests for the conveyor are ours**: three rollers under every carton, a firm bottom and at least 1 lb.

- **Not counted:** lost customers. Two dealers complained in writing this month, and both have stayed.

The workbook, Pack_and_pick_analysis.xlsx, holds the detail. Growth, labor rates and prices are on its Inputs sheet, and the paybacks follow them.
