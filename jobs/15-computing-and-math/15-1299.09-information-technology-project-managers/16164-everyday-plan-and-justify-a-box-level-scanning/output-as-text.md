# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Box\_Scanning\_Cost\_Benefit\_Workbook.xlsx

[Open the file](output/Box_Scanning_Cost_Benefit_Workbook.xlsx) · Excel workbook, 96 KB

**Sheet: Summary**

| Box-level scanning: cost-benefit summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Costera Floral Imports, Inc.  \|  Capital Review Committee, March 12, 2026  \|  Prepared under FIN-014 Rev. 4  \|  US dollars, before income tax |   |   |   |   |   |
| Decision | Core system | Production option | Basis |   |   |
| Recommendation | Approve | Do not order |   |   |   |
| One-time cost, with contingency | 428582 | 59229.7 | Year 0: everything up to full go-live |   |   |
| of which purchases | 302059 | 44273.9 |   |   |   |
| of which internal project time | 87561.7 | 9571.24 |   |   |   |
| of which contingency | 38962 | 5384.51 | 10% of all one-time cost |   |   |
| Recurring cost, Year 1 | 120533 | 13776 | Includes 8 hours a week of internal support for the core |   |   |
| Hard benefits, Year 1 | 252413 | 9584.1 | 60% adoption |   |   |
| Hard benefits, Year 3 onward | 374796 | 15973.5 | Full adoption |   |   |
| Net present value, Years 0 to 5 | 385701 | -61959.7 | Test: above zero |   |   |
| Payback, months from full go-live | 27.6997 | None in 5 years | Test: 36 or less |   |   |
| Five-year ROI | 0.5892 | -0.463 | Report only |   |   |
| Meets both FIN-014 tests? | Yes | No |   |   |   |
| Soft benefits at full adoption, a year (not in the tests) | 86992.8 | 6994.73 | Regular hours freed, no payroll change |   |   |
| Amount requested | 428582 | Core system only, contingency included |   |   |   |
| Core system: five-year cash flow |   |   |   |   |   |
|   | Hard benefits | One-time and recurring cost | Net cash flow | Cumulative |   |
| Year 0 | 0 | 428582 | -428582 | -428582 |   |
| Year 1 | 252413 | 120533 | 131880 | -296702 |   |
| Year 2 | 344200 | 123822 | 220378 | -76323.7 |   |
| Year 3 | 374796 | 127242 | 247554 | 171230 |   |
| Year 4 | 374796 | 148278 | 226518 | 397748 |   |
| Year 5 | 374796 | 134499 | 240297 | 638044 |   |
| Total | 1,721,001.35 | 1,082,956.89 | 638044 |   |   |
| Sensitivity |   |   |   |   |   |
| Case | Core: NPV | Core: payback, months | Option: NPV | Option: payback, months | Core meets both tests? |
| Base case | 385701 | 27.6997 | -61959.7 | None in 5 years | Yes |
| (a) Hard benefits 25% lower every year | 55751.9 | 42.471 | -75690.9 | None in 5 years | No |
| (b) One-time cost 20% higher, after contingency | 299984 | 31.8548 | -73805.6 | None in 5 years | Yes |
| (c) Six-month slip: 50% of Year 1 hard benefits lost | 269915 | 33.8175 | -66356 | None in 5 years | Yes |
| (d) BoxTrak notice missed; one more year paid | 372077 | 28.4196 | n/a | n/a | Yes |
| Hard benefits could fall by this much before NPV reaches zero | 0.2922 |   |   |   |   |
| Hard benefits could fall by this much before payback passes 36 months | 0.1763 |   |   |   |   |
| Workbook checks | OK |   |   |   |   |
| Blue figures on cream are inputs. Everything else is calculated. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |
|---|---|---|---|---|
| Change a blue figure on a cream cell and every other sheet follows. Amounts in US dollars. |   |   |   |   |
| Financial conventions |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Discount rate | 0.09 | a year | FIN-014 Rev. 4, 3.3 | Year 0 not discounted; Years 1 to 5 as year-end amounts |
| Contingency on one-time cost | 0.1 | of one-time | FIN-014 Rev. 4, 3.6 | Internal time included; not applied to recurring cost |
| Payback limit | 36 | months | FIN-014 Rev. 4, 4.2 | Counted from full go-live, undiscounted |
| Sensitivity (a): hard benefits lower by | 0.25 | every year | FIN-014 Rev. 4, 5(a) |   |
| Sensitivity (b): one-time cost higher by | 0.2 | after contingency | FIN-014 Rev. 4, 5(b) |   |
| Sensitivity (c): Year 1 hard benefits lost | 0.5 | of Year 1 | FIN-014 Rev. 4, 5(c) | Six-month slip; recurring cost unchanged |
| Sales tax, Florida and Miami-Dade | 0.07 | of hardware | Tracewell quote Q-26-0187 Rev. 2, A2 and B | Already inside the wireless prices |
| Weeks in a year | 52 | weeks | Labor\_Rates\_and\_Internal\_Effort.xlsx, note A18 | Also used for the weekly time-study hours |
| Adoption of the agreed improvements |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Year 1 | 0.6 | of full reduction | Workshop notes, Feb 19, 2026, section 3 | Applies to core and Production alike. Does not apply to the keyer, BoxTrak, scanner repairs or tally forms. |
| Year 2 | 0.9 | of full reduction | Workshop notes, Feb 19, 2026, section 3 |   |
| Year 3 | 1 | of full reduction | Workshop notes, Feb 19, 2026, section 3 |   |
| Year 4 | 1 | of full reduction | Workshop notes, Feb 19, 2026, section 3 |   |
| Year 5 | 1 | of full reduction | Workshop notes, Feb 19, 2026, section 3 |   |
| Reduction at full adoption, against 2025 |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Receiving overtime hours | 0.3 | reduction | Workshop notes, Feb 19, 2026, section 3 | Owner: J. Hicks |
| Inventory Control overtime hours | 0.4 | reduction | Workshop notes, Feb 19, 2026, section 3 | Owner: J. Hicks |
| Shipping overtime hours | 0.2 | reduction | Workshop notes, Feb 19, 2026, section 3 | Owner: J. Hicks |
| Credits for mis-ships | 0.6 | reduction | Workshop notes, Feb 19, 2026, section 3 | Owner: M. Yazzie. Codes MS and WRG |
| Credits for short ships | 0.5 | reduction | Workshop notes, Feb 19, 2026, section 3 | Owner: M. Yazzie. Code SH |
| Dumps: aged out | 0.12 | reduction | Workshop notes, Feb 19, 2026, section 3 | Owner: J. Hicks |
| Dumps: unlocated / written off | 0.5 | reduction | Workshop notes, Feb 19, 2026, section 3 | Owner: J. Hicks |
| Regular hours: cycle counting | 0.5 | reduction | Workshop notes, Feb 19, 2026, section 3 | Soft benefit. Owner: J. Hicks |
| Regular hours: searching for boxes | 0.6 | reduction | Workshop notes, Feb 19, 2026, section 3 | Soft benefit. Owner: J. Hicks |
| Regular hours: tally reconciliation | 0.7 | reduction | Workshop notes, Feb 19, 2026, section 3 | Soft benefit. Owner: J. Hicks |
| Production option: bouquet stem over-use | 0.15 | reduction | Workshop notes, Feb 19, 2026, section 3 | Owner: A. Boudreaux |
| Production option: usage write-up hours | 0.6 | reduction | Workshop notes, Feb 19, 2026, section 3 | Soft benefit. Owner: A. Boudreaux |
| Labor rates, 2026 |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Receiving: average base rate | 19.1 | \$ per hour | Labor\_Rates\_and\_Internal\_Effort.xlsx, Labor rates | Finance, A. Baker, Feb 17, 2026 |
| Inventory Control: average base rate | 21.4 | \$ per hour | Labor\_Rates\_and\_Internal\_Effort.xlsx, Labor rates |   |
| Shipping: average base rate | 19.85 | \$ per hour | Labor\_Rates\_and\_Internal\_Effort.xlsx, Labor rates |   |
| Production: average base rate | 18.25 | \$ per hour | Labor\_Rates\_and\_Internal\_Effort.xlsx, Labor rates |   |
| On-cost on regular hours | 0.365 | of base | Labor\_Rates\_and\_Internal\_Effort.xlsx, Labor rates | Used for soft benefits |
| On-cost on overtime hours | 0.112 | of base x 1.5 | Labor\_Rates\_and\_Internal\_Effort.xlsx, Labor rates | Used for overtime savings |
| Overtime multiple | 1.5 | x base | Labor\_Rates\_and\_Internal\_Effort.xlsx, Labor rates |   |
| Time study, regular hours a week |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Cycle counting (Inventory Control) | 46 | hours a week | Cooler\_Baseline\_2025.xlsx, Time study | Observed Oct 6 to 24, 2025 |
| Searching for boxes (Shipping) | 38 | hours a week | Cooler\_Baseline\_2025.xlsx, Time study |   |
| Tally reconciliation (Receiving) | 21 | hours a week | Cooler\_Baseline\_2025.xlsx, Time study |   |
| Bouquet line usage write-up (Production) | 9 | hours a week | Cooler\_Baseline\_2025.xlsx, Time study |   |
| Costs that stop at full go-live, 2025 spend |   |   |   |   |
| Item | Value | Unit | Source | Note |
| BoxTrak maintenance and support | 14850 | \$ a year | Cooler\_Baseline\_2025.xlsx, Agency &amp; BoxTrak | Paid Nov 1 for the year ahead. The Nov 1, 2026 payment is avoided only if written notice is received by Sep 1, 2026. |
| Batch scanner repairs | 5730 | \$ a year | Cooler\_Baseline\_2025.xlsx, Agency &amp; BoxTrak |   |
| Three-part tally forms | 4616.4 | \$ a year | Cooler\_Baseline\_2025.xlsx, Agency &amp; BoxTrak |   |
| Recurring cost |   |   |   |   |
| Item | Value | Unit | Source | Note |
| StemTrace subscription, first year | 78000 | \$ a year | Tracewell quote Q-26-0187 Rev. 2, A3 | Billed yearly in advance from full go-live |
| Device care | 96 | \$ per handheld | Tracewell quote Q-26-0187 Rev. 2, A3 and B |   |
| Production module subscription, first year | 13200 | \$ a year | Tracewell quote Q-26-0187 Rev. 2, B |   |
| Yearly increase on Tracewell recurring charges | 0.04 | a year | Tracewell quote Q-26-0187 Rev. 2, D2 | Compounds from Year 2 |
| Devices covered by the subscription | 50 | devices | Tracewell quote Q-26-0187 Rev. 2, A3 |   |

… (5 more rows in the original file)

**Sheet: Quotes**

| Supplier prices |   |   |   |   |
|---|---|---|---|---|
| Quantities and unit prices as quoted. Totals are calculated here and tied to the quotations on the Checks sheet. |   |   |   |   |
| Tracewell A1. Core services (fixed price) |   |   |   |   |
| Item | Qty | Unit price | Amount | Source |
| Discovery and solution design | 1 | 18400 | 18400 | Quote A1 |
| Configuration | 1 | 46500 | 46500 | Quote A1 |
| ERP integration | 1 | 38000 | 38000 | Quote A1 |
| Administrator and train-the-trainer sessions | 1 | 9600 | 9600 | Quote A1 |
| On-site support, pilot and rollout, 12 days | 1 | 14400 | 14400 | Quote A1 |
| Supplier project management | 1 | 11000 | 11000 | Quote A1 |
| Travel, fixed | 1 | 6500 | 6500 | Quote A1 |
| Total |   |   | 144400 |   |
| Tracewell A2. Core hardware |   |   |   |   |
| Item | Qty | Unit price | Amount | Source |
| CT-60C cold-rated handheld | 44 | 1485 | 65340 | Quote A2 |
| CT-CR4 four-bay charging cradle | 11 | 310 | 3410 | Quote A2 |
| CT-BAT spare battery, low-temperature | 44 | 62 | 2728 | Quote A2 |
| LP-4T industrial label printer | 8 | 1120 | 8960 | Quote A2 |
| Sales tax |   |   | 5630.66 | Quote A2 |
| Freight |   |   | 640 | Quote A2 |
| Total |   |   | 86708.7 |   |
| Wireless in Coolers 1, 2 and 3 and the dock (tax and freight included) |   |   |   |   |
| Item | Qty | Unit price | Amount | Source |
| Cold-rated access points | 26 | 1190 | 30940 | P. Flores email, Feb 23, 2026 |
| Sealed enclosures with heaters | 26 | 265 | 6890 | P. Flores email, Feb 23, 2026 |
| Cable drops, low-temperature jacket | 26 | 345 | 8970 | P. Flores email, Feb 23, 2026 |
| PoE switches, 24-port | 2 | 4150 | 8300 | P. Flores email, Feb 23, 2026 |
| Scissor lift rental, weeks | 5 | 690 | 3450 | P. Flores email, Feb 23, 2026 |
| Installer, night work, fixed price | 1 | 12400 | 12400 | P. Flores email, Feb 23, 2026 |
| Total |   |   | 70950 |   |
| Tracewell B. Production option: services |   |   |   |   |
| Item | Qty | Unit price | Amount | Source |
| Configuration, recipe load and training | 1 | 31500 | 31500 | Quote B |
| Total |   |   | 31500 |   |
| Tracewell B. Production option: hardware |   |   |   |   |
| Item | Qty | Unit price | Amount | Source |
| CT-60C cold-rated handheld | 6 | 1485 | 8910 | Quote B |
| CT-CR4 four-bay charging cradle | 2 | 310 | 620 | Quote B |
| LP-4T industrial label printer | 2 | 1120 | 2240 | Quote B |
| Sales tax |   |   | 823.9 | Quote B |
| Freight |   |   | 180 | Quote B |
| Total |   |   | 12773.9 |   |
| Left out: the December 2025 radio survey (\$6,800.00), already paid from the 2025 IT budget (FIN-014, 3.1). |   |   |   |   |

**Sheet: Baseline**

| 2025 baseline |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monthly figures copied from Cooler\_Baseline\_2025.xlsx. Credits are calculated from the Credit memos sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Boxes received | Overtime: Receiving (h) | Overtime: Inventory Control (h) | Overtime: Shipping (h) | Dumps: aged out | Dumps: unlocated / written off | Night tally keyer (assignment A) | Bouquet stems: standard | Bouquet stems: actual | Bouquet stems: over-use | Credits: mis-ship (MS + WRG) | Credits: short ship (SH) | Month start |
| Jan | 66480 | 824.5 | 148 | 652.25 | 38412.6 | 5218.4 | 3960 | 214300 | 224720 | 10420 | 11716.3 | 9885.14 | 2025-01-01 |
| Feb | 71215 | 1012.25 | 176.5 | 806.5 | 61930.2 | 8944.75 | 4125 | 296850 | 312530 | 15680 | 13318.5 | 9077.25 | 2025-02-01 |
| Mar | 50342 | 468 | 92.25 | 371.75 | 29874.1 | 3861.2 | 3465 | 148200 | 155415 | 7215 | 9716.04 | 4298.29 | 2025-03-01 |
| Apr | 57908 | 742.75 | 131 | 574 | 36218.4 | 5402.1 | 3630 | 231640 | 243530 | 11890 | 11123.4 | 6663.35 | 2025-04-01 |
| May | 61377 | 918.5 | 158.75 | 731.25 | 52706.8 | 7316.85 | 3877.5 | 312480 | 328720 | 16240 | 11548.7 | 10315 | 2025-05-01 |
| Jun | 44126 | 402.25 | 84.5 | 318.5 | 27415.3 | 3277.5 | 3465 | 121760 | 127795 | 6035 | 5254.33 | 4695.68 | 2025-06-01 |
| Jul | 38054 | 318 | 71.25 | 247.25 | 24188.9 | 2684.3 | 3547.5 | 98450 | 103320 | 4870 | 5144.38 | 5406.05 | 2025-07-01 |
| Aug | 37419 | 296.75 | 66 | 238 | 22967.4 | 2411.95 | 3465 | 94320 | 98730 | 4410 | 4306.87 | 7277.11 | 2025-08-01 |
| Sep | 41263 | 371.5 | 79.5 | 296.5 | 25731.2 | 2930.6 | 3465 | 109870 | 115195 | 5325 | 7332.85 | 5189.93 | 2025-09-01 |
| Oct | 45187 | 448 | 90.25 | 352.75 | 28640.7 | 3518.25 | 3630 | 126540 | 132730 | 6190 | 9841.88 | 6329.37 | 2025-10-01 |
| Nov | 50731 | 588.25 | 112 | 461 | 31882.5 | 4472.7 | 3300 | 172310 | 181070 | 8760 | 8915.66 | 6747.98 | 2025-11-01 |
| Dec | 48896 | 561.5 | 104.75 | 437.25 | 34096.2 | 4109.35 | 3712.5 | 188760 | 198215 | 9455 | 8653.7 | 11140.1 | 2025-12-01 |
| Total 2025 | 612998 | 6952.25 | 1314.75 | 5487 | 414064 | 54147.9 | 43642.5 | 2115480 | 2221970 | 106490 | 106873 | 87025.2 |   |
| Oct to Mar | 332851 | 3902.5 | 723.75 | 3081.5 | 224836 | 30124.7 | 22192.5 | 1146960 | 1204680 | 57720 | 62162.1 | 47478.1 |   |
| "Oct to Mar" is the six calendar months matching the first six months after full go-live. It is the baseline for the 6-month report. Claims keyer (assignment B) is not affected and is left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Credit memos**

| Customer credit memos, 2025 |   |   |   |   |
|---|---|---|---|---|
| Every row of the 2025 export (customer details left out). The Baseline sheet counts POSTED only and treats WRG, the code used before Apr 1, 2025, as a mis-ship. |   |   |   |   |
| Credit memo | Issue date | Reason code | Credit amount | Status |
| CM48211 | 2025-01-01 | QL | 64.59 | POSTED |
| CM48212 | 2025-01-01 | SH | 77.86 | POSTED |
| CM48213 | 2025-01-01 | SH | 198.84 | POSTED |
| CM48214 | 2025-01-01 | WRG | 129.44 | POSTED |
| CM48215 | 2025-01-01 | QL | 90.82 | POSTED |
| CM48216 | 2025-01-01 | QL | 254.33 | POSTED |
| CM48217 | 2025-01-01 | SH | 614.31 | POSTED |
| CM48218 | 2025-01-02 | WRG | 144.47 | POSTED |
| CM48219 | 2025-01-02 | LT | 19.04 | POSTED |
| CM48220 | 2025-01-02 | WRG | 311.71 | POSTED |
| CM48221 | 2025-01-02 | QL | 31.99 | POSTED |
| CM48222 | 2025-01-03 | WRG | 155.3 | POSTED |
| CM48223 | 2025-01-03 | PR | 6.24 | POSTED |
| CM48224 | 2025-01-03 | QL | 19.61 | POSTED |
| CM48225 | 2025-01-03 | QL | 23.24 | POSTED |
| CM48226 | 2025-01-03 | SH | 119.87 | POSTED |
| CM48227 | 2025-01-04 | WRG | 112.74 | POSTED |
| CM48228 | 2025-01-04 | LT | 17.03 | POSTED |
| CM48229 | 2025-01-04 | QL | 319.21 | POSTED |
| CM48230 | 2025-01-04 | WRG | 220.88 | POSTED |
| CM48231 | 2025-01-04 | SH | 364.95 | POSTED |
| CM48232 | 2025-01-04 | SH | 777.52 | POSTED |
| CM48233 | 2025-01-06 | SH | 209.22 | POSTED |
| CM48234 | 2025-01-06 | LT | 377.18 | POSTED |
| CM48235 | 2025-01-06 | QL | 149.46 | POSTED |
| CM48236 | 2025-01-06 | SH | 45.68 | POSTED |
| CM48237 | 2025-01-06 | SH | 224.64 | POSTED |
| CM48238 | 2025-01-06 | WRG | 104.75 | POSTED |
| CM48239 | 2025-01-06 | WRG | 441.6 | POSTED |
| CM48240 | 2025-01-06 | DM | 550.81 | POSTED |
| CM48241 | 2025-01-06 | QL | 487.18 | POSTED |
| CM48242 | 2025-01-07 | SH | 219.94 | POSTED |
| CM48243 | 2025-01-07 | SH | 90.91 | POSTED |
| CM48244 | 2025-01-07 | QL | 128.18 | POSTED |
| CM48245 | 2025-01-07 | PR | 16.98 | POSTED |
| CM48246 | 2025-01-07 | SH | 156.34 | POSTED |
| CM48248 | 2025-01-07 | QL | 397.19 | POSTED |
| CM48249 | 2025-01-07 | LT | 16.53 | POSTED |
| CM48250 | 2025-01-07 | SH | 45.39 | POSTED |
| CM48251 | 2025-01-07 | LT | 512 | POSTED |
| CM48252 | 2025-01-07 | QL | 494.58 | POSTED |
| CM48253 | 2025-01-08 | LT | 120.11 | POSTED |
| CM48254 | 2025-01-08 | WRG | 157.16 | POSTED |
| CM48255 | 2025-01-08 | WRG | 192.37 | POSTED |
| CM48256 | 2025-01-08 | DM | 36.51 | VOID |
| CM48257 | 2025-01-08 | WRG | 46.5 | POSTED |
| CM48258 | 2025-01-09 | QL | 156.23 | POSTED |
| CM48259 | 2025-01-09 | DM | 100.91 | POSTED |
| CM48260 | 2025-01-09 | WRG | 141.58 | POSTED |
| CM48261 | 2025-01-09 | WRG | 156.53 | POSTED |
| CM48262 | 2025-01-09 | WRG | 368.83 | POSTED |
| CM48263 | 2025-01-09 | QL | 314.6 | POSTED |
| CM48264 | 2025-01-09 | PR | 19.13 | POSTED |
| CM48265 | 2025-01-09 | WRG | 1170.46 | POSTED |
| CM48266 | 2025-01-09 | WRG | 487.11 | POSTED |
| CM48267 | 2025-01-10 | QL | 72.01 | POSTED |
| CM48268 | 2025-01-10 | SH | 205.01 | POSTED |

… (1,427 more rows in the original file)

**Sheet: Internal time**

| Internal project time |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Hours agreed with each manager, Feb 19 to 23, 2026, at loaded rates (FIN-014, 3.5). Source: Labor\_Rates\_and\_Internal\_Effort.xlsx, Internal effort. |   |   |   |   |   |   |   |   |   |   |
| Role | Loaded rate | Design | Build and test | Pilot | Rollout | Post-go-live support | Core hours | Core cost | Production hours | Production cost |
| IT Project Manager (K. Henry) | 64.75 | 80 | 120 | 70 | 70 | 40 | 380 | 24605 | 30 | 1942.5 |
| Business systems analyst, ERP | 58.9 | 60 | 170 | 40 | 30 | 30 | 330 | 19437 | 60 | 3534 |
| Infrastructure lead (P. Flores) | 66.2 | 16 | 90 | 12 | 10 | 6 | 134 | 8870.8 | 0 | 0 |
| Service desk technician | 34.8 | 0 | 40 | 40 | 60 | 40 | 180 | 6264 | 12 | 417.6 |
| Director, Cooler Operations (J. Hicks) | 79.5 | 24 | 16 | 16 | 16 | 8 | 80 | 6360 | 0 | 0 |
| Shift leads (6) | 33.1 | 48 | 72 | 60 | 84 | 24 | 288 | 9532.8 | 0 | 0 |
| Quality and Claims Manager (M. Yazzie) | 56.4 | 12 | 10 | 8 | 6 | 4 | 40 | 2256 | 0 | 0 |
| Controller (A. Baker) | 62.1 | 6 | 12 | 4 | 4 | 4 | 30 | 1863 | 0 | 0 |
| Production Manager (A. Boudreaux) | 58.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 | 2332 |
| Floor staff in training: 62 people x 5 h | 27.01 | 0 | 0 | 85 | 225 | 0 | 310 | 8373.1 | 0 | 0 |
| Bouquet line staff in training: 18 people x 3 h | 24.91 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 54 | 1345.14 |
| Total |   | 246 | 530 | 335 | 505 | 156 | 1772 | 87561.7 | 196 | 9571.24 |
| Post-go-live support is one-time project effort, so it is held in Year 0 although it falls in the four weeks after full go-live. |   |   |   |   |   |   |   |   |   |   |

**Sheet: One-time cost**

| One-time cost (Year 0) |   |   |   |
|---|---|---|---|
| Everything spent once to reach full go-live, before income tax, sales tax included. |   |   |   |
| Item | Core system | Production option | Basis |
| Tracewell services | 144400 | 31500 | Quotes sheet |
| Tracewell hardware, with tax and freight | 86708.7 | 12773.9 | Quotes sheet |
| Wireless network, installed | 70950 | 0 | Quotes sheet. The bouquet room is already covered. |
| Purchases | 302059 | 44273.9 |   |
| Internal project time | 87561.7 | 9571.24 | Internal time sheet |
| Before contingency | 389620 | 53845.1 |   |
| Contingency | 38962 | 5384.51 | FIN-014, 3.6: on all one-time cost, internal time included |
| Total one-time cost | 428582 | 59229.7 |   |
| How the core one-time cost divides |   |   |   |
| Purchases (cash) | 302059 |   | Invoices to pay |
| Contingency on purchases (cash, if used) | 30205.9 |   |   |
| Most cash that could leave under this approval | 332265 |   |   |
| Internal time with its contingency (not a new payment) | 96317.9 |   | Salaries already in the budget |
| Total one-time cost | 428582 |   | Equals the total above |
| When the core purchases are billed |   |   |   |
| Payment | Amount | Expected invoice | Basis |
| Tracewell services, 30% on order | 43320 | Mar 13, 2026 | Quote D1 |
| Tracewell hardware, on shipment | 86708.7 | Late Apr 2026 | Quote D1: about six weeks after order |
| Wireless equipment and installation | 70950 | May to mid-Jun 2026 | P. Flores email. Payment terms not stated |
| Tracewell services, 40% on acceptance of testing | 57760 | Early Jul 2026 | Quote D1 |
| Tracewell services, 30% on full go-live | 43320 | Sep 28, 2026 | Quote D1 |
| Purchases | 302059 |   |   |
| First-year Tracewell recurring charges (a Year 1 cost, not in the total above) | 82224 | Sep 28, 2026 | Quote D2: billed yearly in advance at full go-live |
| Purchases billed before the pilot decision on Aug 11, 2026 | 258739 |   | Committed even if the project stops at the pilot |

**Sheet: Benefits**

| Benefits |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hard benefits reduce a payment or a loss. Soft benefits are regular hours freed with no change in payroll; they are shown and kept out of the tests (FIN-014, 3.7). |   |   |   |   |   |   |   |   |   |   |   |
| Core system: hard benefits, following the adoption curve |   |   |   |   |   |   |   |   |   |   |   |
| Benefit | 2025 baseline | Unit | Reduction | \$ per unit | Full-year value | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years |
| Receiving overtime | 6952.25 | hours | 0.3 | 31.86 | 66449.6 | 39869.8 | 59804.6 | 66449.6 | 66449.6 | 66449.6 | 299023 |
| Inventory Control overtime | 1314.75 | hours | 0.4 | 35.7 | 18774.6 | 11264.8 | 16897.2 | 18774.6 | 18774.6 | 18774.6 | 84485.8 |
| Shipping overtime | 5487 | hours | 0.2 | 33.11 | 36334.9 | 21800.9 | 32701.4 | 36334.9 | 36334.9 | 36334.9 | 163507 |
| Credits for mis-ships | 106873 | \$ | 0.6 | 1 | 64123.6 | 38474.2 | 57711.3 | 64123.6 | 64123.6 | 64123.6 | 288556 |
| Credits for short ships | 87025.2 | \$ | 0.5 | 1 | 43512.6 | 26107.6 | 39161.3 | 43512.6 | 43512.6 | 43512.6 | 195807 |
| Dumps: aged out | 414064 | \$ | 0.12 | 1 | 49687.7 | 29812.6 | 44719 | 49687.7 | 49687.7 | 49687.7 | 223595 |
| Dumps: unlocated / written off | 54147.9 | \$ | 0.5 | 1 | 27074 | 16244.4 | 24366.6 | 27074 | 27074 | 27074 | 121833 |
| Subtotal |   |   |   |   | 305957 | 183574 | 275361 | 305957 | 305957 | 305957 | 1,376,806.85 |
| Core system: hard benefits in full from full go-live |   |   |   |   |   |   |   |   |   |   |   |
| Benefit | 2025 baseline | Unit | Reduction | \$ per unit | Full-year value | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years |
| Night tally keyer (agency assignment A) | 43642.5 | \$ | 1 | 1 | 43642.5 | 43642.5 | 43642.5 | 43642.5 | 43642.5 | 43642.5 | 218212 |
| BoxTrak maintenance and support | 14850 | \$ | 1 | 1 | 14850 | 14850 | 14850 | 14850 | 14850 | 14850 | 74250 |
| Batch scanner repairs | 5730 | \$ | 1 | 1 | 5730 | 5730 | 5730 | 5730 | 5730 | 5730 | 28650 |
| Three-part tally forms | 4616.4 | \$ | 1 | 1 | 4616.4 | 4616.4 | 4616.4 | 4616.4 | 4616.4 | 4616.4 | 23082 |
| Subtotal |   |   |   |   | 68838.9 | 68838.9 | 68838.9 | 68838.9 | 68838.9 | 68838.9 | 344194 |
| Core system: total hard benefits |   |   |   |   | 374796 | 252413 | 344200 | 374796 | 374796 | 374796 | 1,721,001.35 |
| Core system: soft benefits (not in the tests) |   |   |   |   |   |   |   |   |   |   |   |
| Benefit | 2025 baseline | Unit | Reduction | \$ per unit | Full-year value | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years |
| Cycle counting | 2392 | hours | 0.5 | 29.21 | 34935.2 | 20961.1 | 31441.6 | 34935.2 | 34935.2 | 34935.2 | 157208 |
| Searching for boxes | 1976 | hours | 0.6 | 27.1 | 32129.8 | 19277.9 | 28916.8 | 32129.8 | 32129.8 | 32129.8 | 144584 |
| Tally reconciliation | 1092 | hours | 0.7 | 26.07 | 19927.9 | 11956.7 | 17935.1 | 19927.9 | 19927.9 | 19927.9 | 89675.6 |
| Total soft benefits, core |   |   |   |   | 86992.8 | 52195.7 | 78293.5 | 86992.8 | 86992.8 | 86992.8 | 391468 |
| Production option: hard benefit |   |   |   |   |   |   |   |   |   |   |   |
| Benefit | 2025 baseline | Unit | Reduction | \$ per unit | Full-year value | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years |
| Bouquet stem over-use | 106490 | \$ | 0.15 | 1 | 15973.5 | 9584.1 | 14376.1 | 15973.5 | 15973.5 | 15973.5 | 71880.8 |
| Production option: soft benefit (not in the tests) |   |   |   |   |   |   |   |   |   |   |   |
| Benefit | 2025 baseline | Unit | Reduction | \$ per unit | Full-year value | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years |
| Bouquet line usage write-up | 468 | hours | 0.6 | 24.91 | 6994.73 | 4196.84 | 6295.26 | 6994.73 | 6994.73 | 6994.73 | 31476.3 |

**Sheet: Core**

| Core system: five-year cash flow |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Three coolers and the dock. Year 0 is everything up to full go-live; Years 1 to 5 are the twelve-month periods after it. |   |   |   |   |   |   |   |
| Line | Year 0 | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Total |
| Hard benefits, following the adoption curve | 0 | 183574 | 275361 | 305957 | 305957 | 305957 | 1,376,806.85 |
| Hard benefits, in full from go-live | 0 | 68838.9 | 68838.9 | 68838.9 | 68838.9 | 68838.9 | 344194 |
| Total hard benefits | 0 | 252413 | 344200 | 374796 | 374796 | 374796 | 1,721,001.35 |
| One-time cost, with contingency | 428582 | 0 | 0 | 0 | 0 | 0 | 428582 |
| StemTrace subscription | 0 | 78000 | 81120 | 84364.8 | 87739.4 | 91249 | 422473 |
| Device care | 0 | 4224 | 4392.96 | 4568.68 | 4751.43 | 4941.48 | 22878.5 |
| Access point licenses | 0 | 3692 | 3692 | 3692 | 3692 | 3692 | 18460 |
| Box labels | 0 | 10114.5 | 10114.5 | 10114.5 | 10114.5 | 10114.5 | 50572.3 |
| Internal support time | 0 | 24502.4 | 24502.4 | 24502.4 | 24502.4 | 24502.4 | 122512 |
| Handheld replacement, with sales tax | 0 | 0 | 0 | 0 | 17478.5 | 0 | 17478.5 |
| Total recurring cost | 0 | 120533 | 123822 | 127242 | 148278 | 134499 | 654374 |
| Net cash flow | -428582 | 131880 | 220378 | 247554 | 226518 | 240297 | 638044 |
| Cumulative net cash flow | -428582 | -296702 | -76323.7 | 171230 | 397748 | 638044 |   |
| Discount factor | 1 | 0.9174 | 0.8417 | 0.7722 | 0.7084 | 0.6499 |   |
| Present value | -428582 | 120991 | 185488 | 191157 | 160471 | 156176 | 385701 |
| FIN-014 tests |   |   |   |   |   |   |   |
| Measure | Result | Required | Meets test? |   |   |   |   |
| Net present value, Years 0 to 5 | 385701 | Above zero | Yes |   |   |   |   |
| Simple payback, months from full go-live | 27.6997 | At most 36 | Yes |   |   |   |   |
| Five-year ROI, undiscounted | 0.5892 | Report only |   |   |   |   |   |
| Total cost, Years 0 to 5 | 1,082,956.89 |   |   |   |   |   |   |
| Soft benefits, shown for information |   | 52195.7 | 78293.5 | 86992.8 | 86992.8 | 86992.8 | 391468 |
| Commitment beyond the one-time cost |   |   |   |   |   |   |   |
| Tracewell recurring charges over the three-year initial term | 256670 | Quote D3: initial term is three years from full go-live |   |   |   |   |   |
| Year 1 recurring cost that is a new payment | 96030.5 | Recurring cost less internal support time |   |   |   |   |   |

**Sheet: Production**

| Production option: five-year cash flow |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The bouquet room on its own added cost and added benefit (FIN-014, section 6). |   |   |   |   |   |   |   |
| Line | Year 0 | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Total |
| Hard benefit: less stem over-use | 0 | 9584.1 | 14376.1 | 15973.5 | 15973.5 | 15973.5 | 71880.8 |
| One-time cost, with contingency | 59229.7 | 0 | 0 | 0 | 0 | 0 | 59229.7 |
| Production module subscription | 0 | 13200 | 13728 | 14277.1 | 14848.2 | 15442.1 | 71495.5 |
| Device care | 0 | 576 | 599.04 | 623.002 | 647.922 | 673.838 | 3119.8 |
| Total recurring cost | 0 | 13776 | 14327 | 14900.1 | 15496.1 | 16116 | 74615.3 |
| Net cash flow | -59229.7 | -4191.9 | 49.11 | 1073.38 | 477.373 | -142.471 | -61964.2 |
| Cumulative net cash flow | -59229.7 | -63421.6 | -63372.4 | -62299.1 | -61821.7 | -61964.2 |   |
| Discount factor | 1 | 0.9174 | 0.8417 | 0.7722 | 0.7084 | 0.6499 |   |
| Present value | -59229.7 | -3845.78 | 41.3349 | 828.845 | 338.183 | -92.5967 | -61959.7 |
| FIN-014 tests |   |   |   |   |   |   |   |
| Measure | Result | Required | Meets test? |   |   |   |   |
| Net present value, Years 0 to 5 | -61959.7 | Above zero | No |   |   |   |   |
| Simple payback, months from full go-live | None in 5 years | At most 36 | No |   |   |   |   |
| Five-year ROI, undiscounted | -0.463 | Report only |   |   |   |   |   |
| Total cost, Years 0 to 5 | 133845 |   |   |   |   |   |   |
| Soft benefits, shown for information |   | 4196.84 | 6295.26 | 6994.73 | 6994.73 | 6994.73 | 31476.3 |
| What the option would need in order to pass |   |   |   |   |   |   |   |
| Over-use reduction agreed at the workshop | 0.15 |   |   |   |   |   |   |
| Reduction at which net present value is zero | 0.3192 |   |   |   |   |   |   |
| Reduction at which payback is exactly 36 months | 0.384 |   |   |   |   |   |   |
| Net present value if the soft benefit were counted too | -37908.2 |   |   |   |   |   |   |
| Core and option together: net present value | 323741 | For information: FIN-014, section 6 does not let the core result carry the option. |   |   |   |   |   |

**Sheet: Sensitivity**

| Sensitivity |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each FIN-014 case rerun one at a time from the Core and Production cash flows. Case sizes are on the Inputs sheet. |   |   |   |   |   |   |   |   |   |
| Core system |   |   |   |   |   |   |   |   |   |
| Case: net cash flow by year | Year 0 | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | NPV | Payback, months | Both tests met? |
| Base case | -428582 | 131880 | 220378 | 247554 | 226518 | 240297 | 385701 | 27.6997 | Yes |
| (a) Hard benefits 25% lower every year | -428582 | 68777 | 134328 | 153855 | 132819 | 146598 | 55751.9 | 42.471 | No |
| (b) One-time cost 20% higher, after contingency | -514299 | 131880 | 220378 | 247554 | 226518 | 240297 | 299984 | 31.8548 | Yes |
| (c) Six-month slip: 50% of Year 1 hard benefits lost | -428582 | 5673.71 | 220378 | 247554 | 226518 | 240297 | 269915 | 33.8175 | Yes |
| (d) BoxTrak notice missed; one more year paid | -428582 | 117030 | 220378 | 247554 | 226518 | 240297 | 372077 | 28.4196 | Yes |
| Case (d) is added by the project, not required by FIN-014. |   |   |   |   |   |   |   |   |   |
| Fall in hard benefits at which net present value is zero | 0.2922 |   |   |   |   |   |   |   |   |
| Fall in hard benefits at which payback reaches 36 months | 0.1763 |   |   |   |   |   |   |   |   |
| Proof: net present value with hard benefits cut by that percentage | 0 |   |   |   |   |   |   |   |   |
| Production option |   |   |   |   |   |   |   |   |   |
| Case: net cash flow by year | Year 0 | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | NPV | Payback, months | Both tests met? |
| Base case | -59229.7 | -4191.9 | 49.11 | 1073.38 | 477.373 | -142.471 | -61959.7 | None in 5 years | No |
| (a) Hard benefits 25% lower every year | -59229.7 | -6587.93 | -3544.93 | -2920 | -3516 | -4135.85 | -75690.9 | None in 5 years | No |
| (b) One-time cost 20% higher, after contingency | -71075.6 | -4191.9 | 49.11 | 1073.38 | 477.373 | -142.471 | -73805.6 | None in 5 years | No |
| (c) Six-month slip: 50% of Year 1 hard benefits lost | -59229.7 | -8983.95 | 49.11 | 1073.38 | 477.373 | -142.471 | -66356 | None in 5 years | No |
| Fall in hard benefits at which net present value is zero | -1.1281 |   |   |   |   |   |   |   |   |
| Fall in hard benefits at which payback reaches 36 months | -1.5601 |   |   |   |   |   |   |   |   |
| A negative figure means hard benefits would have to rise by that percentage. |   |   |   |   |   |   |   |   |   |

**Sheet: Measures**

| Benefit measures for the 6- and 12-month reports |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Reported by J. Hicks, sponsor; compiled by A. Baker. Targets use Year 1 adoption. Six-month baseline is the same calendar months, October to March, of 2025. |   |   |   |   |   |   |   |   |
| Measure | Unit | 2025 baseline | Reduction at full adoption | 12-month target (Year 1) | Full-adoption target (Year 3 on) | 6-month baseline, Oct to Mar | 6-month target | Owner |
| Receiving overtime | hours | 6952.25 | 0.3 | 5700.85 | 4866.57 | 3902.5 | 3200.05 | J. Hicks |
| Inventory Control overtime | hours | 1314.75 | 0.4 | 999.21 | 788.85 | 723.75 | 550.05 | J. Hicks |
| Shipping overtime | hours | 5487 | 0.2 | 4828.56 | 4389.6 | 3081.5 | 2711.72 | J. Hicks |
| Credits for mis-ships | \$ | 106873 | 0.6 | 68398.5 | 42749.1 | 62162.1 | 39783.8 | M. Yazzie |
| Credits for short ships | \$ | 87025.2 | 0.5 | 60917.6 | 43512.6 | 47478.1 | 33234.7 | M. Yazzie |
| Dumps: aged out | \$ | 414064 | 0.12 | 384252 | 364377 | 224836 | 208648 | J. Hicks |
| Dumps: unlocated / written off | \$ | 54147.9 | 0.5 | 37903.6 | 27074 | 30124.7 | 21087.3 | J. Hicks |
| Cycle counting (soft) | h a week | 46 | 0.5 | 32.2 | 23 | 46 | 32.2 | J. Hicks |
| Searching for boxes (soft) | h a week | 38 | 0.6 | 24.32 | 15.2 | 38 | 24.32 | J. Hicks |
| Tally reconciliation (soft) | h a week | 21 | 0.7 | 12.18 | 6.3 | 21 | 12.18 | J. Hicks |
| Night tally keyer | \$ | 43642.5 | 1 | 0 | 0 | Stops at go-live | 0 | J. Hicks |
| BoxTrak, scanner repairs, tally forms | \$ | 25196.4 | 1 | 0 | 0 | Stops at go-live | 0 | D. Sanders |
| What the present way of working cost in 2025 |   |   |   |   |   |   |   |   |
| Item | Unit | 2025 quantity |   | 2025 cost, \$ |   |   |   | Basis |
| Overtime: Receiving, Inventory Control, Shipping | hours | 13754 |   | 450110 |   |   |   | 2025 hours at 2026 rates |
| Credits for mis-ships and short ships | \$ |   |   | 193898 |   |   |   | Posted only |
| Product aged out, unlocated or written off | \$ |   |   | 468212 |   |   |   | Landed cost |
| Night tally keyer | \$ |   |   | 43642.5 |   |   |   |   |
| BoxTrak, scanner repairs, tally forms | \$ |   |   | 25196.4 |   |   |   |   |
| Total |   |   |   | 1,181,059.03 |   |   |   |   |
| Rows marked soft come from three ordinary weeks in October 2025. Repeat the study over comparable weeks; do not compare with a holiday week. |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Checks)

## Box\_Scanning\_Implementation\_Plan.docx

[Open the file](output/Box_Scanning_Implementation_Plan.docx) · Word document, 201 KB

Capital request under FIN-014 Rev. 4, for the Capital Review Committee meeting of Thursday, March 12, 2026

**Sponsor:** Judy Hicks, Director, Cooler Operations **Budget holder:** Donna Sanders, Director of IT

**Project manager:** Kevin Henry **Supplier:** Tracewell Systems, Inc. (quote Q-26-0187, Rev. 2)

#### 1. Decisions requested

**Decision 1: approve the core system for the three coolers and the shipping dock. The amount requested is \$428,582.** It passes both FIN-014 tests: net present value is \$385,701 and the one-time cost is paid back about 28 months after full go-live.

**Decision 2: do not order the Production module for the bouquet room.** Judged by itself, as FIN-014 section 6 requires, it fails both tests. Its net present value is -\$61,960, and it does not pay back within five years.

Table 1. The two decisions against the FIN-014 tests

|                                         | **Core system**       | **Production option** | **Test**          |
|-----------------------------------------|-----------------------|-----------------------|-------------------|
| **One-time cost, with 10% contingency** | **\$428,582**         | **\$59,230**          |                   |
| Recurring cost, Year 1                  | \$120,533             | \$13,776              |                   |
| Hard benefits, Year 1 / full adoption   | \$252,413 / \$374,796 | \$9,584 / \$15,974    |                   |
| Net present value, Years 0 to 5 at 9.0% | \$385,701             | -\$61,960             | Above zero        |
| Simple payback from full go-live        | 27.7 months           | None in 5 years       | 36 months or less |
| Five-year ROI                           | 58.9%                 | -46.3%                | Report only       |
| **Passes both tests?**                  | **Yes**               | **No**                |                   |

The request of \$428,582 is made up of \$302,059 in purchases, \$87,562 in internal time and \$38,962 in contingency. If all the contingency on purchases were used, \$332,265 would be paid out.

Approval also starts a three-year minimum term with Tracewell. Its recurring charges over that term come to \$256,670. They begin at full go-live, belong in the operating budgets, and are not part of the \$428,582.

##### Why the order has to follow this meeting

The plan finishes on September 28, four weeks before conversions must stop for Thanksgiving. That holds only if the working sessions with floor leads take place before the Mother's Day freeze opens on April 13. The last practical start is March 30, and the Tracewell quote expires on March 31. A decision taken at the April 9 meeting would push those sessions to May 11, and the dock could not be converted before Thanksgiving.

#### 2. Business need

The coolers received 612,998 boxes in 2025. The ERP does not show what has arrived until the paper tallies are keyed overnight. BoxTrak prints a sticker and takes a batch scan at the dock, but it does not know locations and does not check a box against the order. Pickers work from paper. When a box is not where the sheet says, they search or substitute.

Table 2. What the present way of working cost in 2025

| **Item**                                              | **2025**  | **Basis**                   |
|-------------------------------------------------------|-----------|-----------------------------|
| Overtime in Receiving, Inventory Control and Shipping | \$450,110 | 13,754 hours, at 2026 rates |
| Product aged out, unlocated or written off            | \$468,212 | Landed cost                 |
| Customer credits for mis-ships and short ships        | \$193,898 | Posted credit memos only    |
| Night tally keyer (agency)                            | \$43,643  | Assignment A                |
| BoxTrak maintenance, scanner repairs and tally forms  | \$25,196  | 2025 spend                  |

The trouble is worst when volume is highest. In February, the busiest month, location accuracy fell to 87.9% and 94.2% of orders shipped complete and correct. In August, the quietest, the figures were 93.4% and 97.2%. Scanning will not remove all of these costs. Section 7 counts only the share that the owners of each measure agreed to on February 19.

#### 3. Scope

Each box will be labeled at receiving and scanned at receipt, put-away, pick and truck load. The ERP is updated at each scan.

Table 3. What is included

| **In scope**                                                                         | **Not in scope**                                                                           |
|--------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| StemTrace software in Coolers 1, 2 and 3 and on the shipping dock                    | The bouquet room (the Production module, section 8)                                        |
| ERP integration for items, customers, orders, receipts and adjustments               | Any other change to the ERP                                                                |
| 44 cold-rated handhelds, 11 charging cradles, 44 spare batteries, 8 label printers   | Claims intake keying (agency assignment B), which continues                                |
| Wireless in the three coolers and the dock: 26 access points                         | Quality, late delivery, pricing and transit damage credits, which are not expected to move |
| Training for 62 floor staff, 5 hours each                                            | Any reduction in permanent positions: none is planned                                      |
| Retirement of BoxTrak, its batch scanners, the tally forms and the night tally keyer |                                                                                            |

**Full go-live** means that the dock is converted and BoxTrak is no longer used.

#### 4. Schedule around the holidays

All work in the coolers follows Ms. Hicks's calendar of February 16. During a freeze nothing goes live, no floor staff or shift leads are released for training or workshops, and no contractor works inside the coolers. Nothing converts in the 14 days before a freeze opens. Office work, remote supplier work and deliveries continue.

Durations are Tracewell's, with two weeks added: one for fixes and training before the pilot, and one for the decision after it.

Figure 1. Schedule for 2026. Dark pink marks a freeze; light pink marks the 14 days before one.

(picture: Bar chart of project stages from March to October 2026 against the Mother's Day, Thanksgiving and Christmas freezes. All conversions finish by September 25; conversions must stop from October 26.)

Table 4. Stages, dates and how each fits the calendar

| **Stage**                                               | **Dates, 2026**  | **Lead**   | **Fit with the calendar**                                                                                                                   |
|---------------------------------------------------------|------------------|------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Place orders with Tracewell and the wireless contractor | Mar 13 to 20     | D. Sanders | Access points ship seven weeks after the order. An order on March 13 ships May 1, ready for the first permitted night.                      |
| Discovery and design                                    | Mar 23 to Apr 17 | K. Henry   | Floor-lead sessions run March 23 to April 3, before the freeze. The second week is Easter week, so times are by arrangement with Ms. Hicks. |
| Configuration and ERP integration                       | Apr 20 to Jun 19 | Tracewell  | Remote work, allowed during the Mother's Day freeze.                                                                                        |
| Wireless installation, nights                           | May 11 to Jun 12 | P. Flores  | Starts the day after the freeze: Cooler 3, then Cooler 1 (two weeks), Cooler 2 and the dock. Done before the Cooler 2 coil work.            |
| Acceptance testing                                      | Jun 22 to Jul 3  | K. Henry   | On site in Cooler 3, with nine working days. Leads are kept free for the count on June 27 and 28. July 3 is a holiday.                      |
| Fixes and pilot training                                | Jul 6 to 10      | K. Henry   | All 17 Cooler 3 staff are trained the week before they convert.                                                                             |
| **Pilot, Cooler 3**                                     | Jul 13 to Aug 7  | J. Hicks   | Overflow from the Cooler 2 coil work (July 13 to 24) goes to Cooler 1, not Cooler 3.                                                        |
| **Decision to proceed**                                 | Aug 11           | J. Hicks   | See section 5. Cooler 1 and receiving staff are trained August 12 to 14, after the decision.                                                |
| Cooler 1 and receiving                                  | Aug 17 to 28     | J. Hicks   | Cooler 2 staff are trained in the second week.                                                                                              |
| Cooler 2 (roses)                                        | Aug 31 to Sep 11 | J. Hicks   | Coil work is finished. Labor Day falls in the second week. Dock staff are trained September 8 to 11.                                        |
| Shipping dock                                           | Sep 14 to 25     | J. Hicks   | BoxTrak and tally forms stay in use until this step ends.                                                                                   |
| **Full go-live**                                        | Sep 28           | J. Hicks   | Four weeks before conversions must stop.                                                                                                    |
| Post-go-live support                                    | Sep 28 to Oct 23 | Tracewell  | Daily call. Ends before the closed period for Thanksgiving.                                                                                 |

##### The dates that cannot move

Table 5. Fixed dates and what happens if they are missed

| **Date** | **What must happen**                                                                | **If it is missed**                                                              |
|----------|-------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| Mar 30   | Latest start for discovery, so both weeks of floor-lead sessions finish by April 10 | Sessions wait until May 11 and the autumn window is lost                         |
| Mar 31   | Tracewell order signed                                                              | The quoted prices lapse                                                          |
| Sep 1    | BoxTrak has received written notice, 60 days before its term ends on October 31     | It renews for a year at \$14,850                                                 |
| Sep 8    | Last day on which the pilot decision can be "go"                                    | Six weeks of rollout no longer fit. Coolers 1 and 2 and the dock wait until 2027 |
| Oct 25   | Last day for any conversion. October 26 is 14 days before the Thanksgiving freeze   | The remaining areas wait until 2027                                              |

Between October 26 and February 14 the only days open for a conversion are December 24 to 27, so there is no fallback between Thanksgiving and Valentine's Day. The calendar ends in February 2027. If next spring follows this year's pattern, the Women's Day and Mother's Day freezes will leave only short gaps, and a missed autumn could cost more than six months.

**BoxTrak notice comes before the dock converts.** We propose to send it on Friday, August 28, only if the pilot has passed and Cooler 1 is running on scanning. Otherwise we let BoxTrak renew and accept the \$14,850. Before then we will ask the supplier what a short extension would cost if notice is given and the dock then slips.

#### 5. Moving from the pilot to the other coolers

Cooler 1 does not start because the calendar says so. It starts when Cooler 3 has met every level in Table 6. The levels are proposed by the project manager, as the workshop asked. They are measured over the last two weeks of the pilot, July 27 to August 7, once the first two weeks of learning are over.

Table 6. What must be true before Cooler 1 starts

| **Measure**                                   | **Level required**                                                                  | **Why this level**                                                                       | **Evidence from** |
|-----------------------------------------------|-------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|-------------------|
| 1\. Location accuracy in Cooler 3             | 97% or better in both weekly counts                                                 | All coolers: 93.0% to 93.4% in July and August 2025. This halves the errors.             | J. Hicks          |
| 2\. Cooler 3 order lines complete and correct | 98% or better, and no worse than Cooler 3 in June                                   | Whole orders, July and August 2025: 97.0% to 97.2%. We take a Cooler 3 baseline in June. | M. Yazzie         |
| 3\. Scans made                                | 98% of boxes scanned at receipt, put-away and pick                                  | Below this, the location record cannot be trusted.                                       | K. Henry          |
| 4\. ERP agreement                             | No receipt missing or posted twice; every difference cleared within one working day | Finance and sales rely on the ERP stock figure.                                          | A. Baker          |
| 5\. System and wireless                       | No open fault, and no loss of coverage, that stops work                             | Same network design goes into the other areas.                                           | P. Flores         |
| 6\. Peak volume                               | 5,100 boxes processed in a day in a system test, with no backlog                    | Twice the February 2025 daily average of 2,543. A July pilot cannot show this by itself. | K. Henry          |
| 7\. People                                    | All 17 trained; no overtime caused by scanning                                      | Overtime is one of the benefits we are buying.                                           | J. Hicks          |
| 8\. Way back                                  | Return to paper and BoxTrak rehearsed within one shift                              | Each area needs a safe exit.                                                             | K. Henry          |

**Who decides.** Ms. Hicks, as sponsor, decides on Tuesday, August 11, on evidence presented by Mr. Henry. The result is reported to Mr. Tidwell the same week. All eight levels must be met; a strong result on one does not offset a miss on another.

- **Go:** Cooler 1 starts Monday, August 17.

- **Hold:** the pilot continues while the fault is fixed, and the missed measures are taken again over two fresh weeks. There is room for four weeks of holding, to September 8.

- **Stop:** if the levels are not met by September 8, Cooler 3 goes back to the old process or stays as it is, at Ms. Hicks's choice. The other areas keep BoxTrak and paper through the holidays, and the Committee receives a revised plan.

By August 11, \$258,739 of the purchases will have been billed. Tracewell's last \$43,320 for services and all its recurring charges are not billed until full go-live.

**Between the later areas** the same measures 1 to 5 are checked in the second week of each conversion. Ms. Hicks confirms on the Friday before the next area starts.

##### What protects the holidays this time

For members who recall the 2023 ERP cutover, four features of this plan matter most:

- One area changes at a time, and each can return to the old process within a shift until the dock converts.

- The old and new processes run side by side until the last step. BoxTrak and the tally forms are not withdrawn early, and the BoxTrak server is kept ready until its term ends on October 31.

- No floor training, testing or conversion takes place during a freeze, and no conversion in the 14 days before one.

- From October 26 the system is left alone until after Valentine's Day, apart from fixes to faults that stop work.

#### 6. Who is responsible

Table 7. Roles and agreed project hours

| **Role**                          | **Responsibility**                                                                                      | **Core hours** |
|-----------------------------------|---------------------------------------------------------------------------------------------------------|----------------|
| Judy Hicks, sponsor               | Pilot decision, floor access and release of staff, overtime and dump benefits, reports to the Committee | 80             |
| Donna Sanders, budget holder      | Orders, use of contingency, BoxTrak notice                                                              | Not estimated  |
| Kevin Henry, project manager      | Schedule, testing, training plan, risks, pilot evidence, supplier coordination                          | 380            |
| Business systems analyst, ERP     | Integration and reconciliation; system administrator after go-live                                      | 330            |
| Piotr Flores, infrastructure lead | Wireless, handhelds and printers                                                                        | 134            |
| Mary Yazzie, Quality and Claims   | Order accuracy evidence; credit benefits                                                                | 40             |
| Adaeze Baker, Controller          | ERP agreement; compiles the benefit figures                                                             | 30             |
| Shift leads (6)                   | Design sessions, testing, coaching on the floor                                                         | 288            |
| Service desk technician           | Device setup and first-line support                                                                     | 180            |
| Floor staff (62)                  | Training, 5 hours each                                                                                  | 310            |
| Jeremy Coleman, Tracewell         | Supplier contact: software, integration, hardware, 12 days on site                                      | Quoted         |
| **Total internal hours**          |                                                                                                         | **1,772**      |

Mr. Henry will report progress, spending and use of contingency to Ms. Hicks, Ms. Sanders and Mr. Tidwell each month, and at once if a date in Table 5 is at risk.

#### 7. Cost and return of the core system

All figures come from the accompanying workbook, Box_Scanning_Cost_Benefit_Workbook.xlsx. Tables are rounded to the dollar, so a column may differ from its total by \$1.

##### One-time cost

Table 8. One-time cost (Year 0), US dollars

| **Item**                                   | **Amount**  | **Basis**                                        |
|--------------------------------------------|-------------|--------------------------------------------------|
| Tracewell services                         | 144,400     | Fixed price, quote A1                            |
| Handhelds, cradles, batteries and printers | 86,709      | Quote A2, with 7% sales tax and freight          |
| Wireless in the coolers and the dock       | 70,950      | P. Flores, February 23; tax and freight included |
| **Purchases**                              | **302,059** |                                                  |
| Internal project time                      | 87,562      | 1,772 hours at loaded rates                      |
| Contingency, 10%                           | 38,962      | On purchases and internal time                   |
| **Amount requested**                       | **428,582** |                                                  |

The December radio survey (\$6,800) is already paid and is left out. Services are billed 30% on order, 40% when testing is accepted and 30% at full go-live. Hardware is billed on shipment, in late April. The payment dates are in the workbook.

##### Hard benefits

Table 9. Hard benefits a year, US dollars

| **Benefit**                           | **2025 baseline** | **Reduction** | **Year 1**  | **Year 3 on** | **Owner**  |
|---------------------------------------|-------------------|---------------|-------------|---------------|------------|
| Receiving overtime                    | 6,952 hours       | 30%           | 39,870      | 66,450        | J. Hicks   |
| Inventory Control overtime            | 1,315 hours       | 40%           | 11,265      | 18,775        | J. Hicks   |
| Shipping overtime                     | 5,487 hours       | 20%           | 21,801      | 36,335        | J. Hicks   |
| Credits for mis-ships                 | \$106,873         | 60%           | 38,474      | 64,124        | M. Yazzie  |
| Credits for short ships               | \$87,025          | 50%           | 26,108      | 43,513        | M. Yazzie  |
| Dumps: aged out                       | \$414,064         | 12%           | 29,813      | 49,688        | J. Hicks   |
| Dumps: unlocated or written off       | \$54,148          | 50%           | 16,244      | 27,074        | J. Hicks   |
| Night tally keyer released            | \$43,643          | All           | 43,643      | 43,643        | J. Hicks   |
| BoxTrak, scanner repairs, tally forms | \$25,196          | All           | 25,196      | 25,196        | D. Sanders |
| **Total**                             |                   |               | **252,413** | **374,796**   |            |

The reductions are those agreed at the February 19 workshop, below the figures Tracewell quotes from other customers. Adoption is 60% in Year 1, 90% in Year 2 and 100% after that. The last two savings start in full at go-live. Mis-ship credits include the old code WRG, which was replaced on April 1, 2025. Voided memos are left out.

**Soft benefits** are worth a further \$86,993 a year at full adoption: regular hours now spent counting, searching and reconciling tallies. They go to quality checks and earlier truck loading. Payroll does not change, so they are kept out of the tests.

##### Five-year cash flow

Table 10. Core system cash flow, US dollars

|                                        | **Year 0**    | **Year 1**  | **Year 2**  | **Year 3**  | **Year 4**  | **Year 5**  | **Total**   |
|----------------------------------------|---------------|-------------|-------------|-------------|-------------|-------------|-------------|
| Hard benefits                          | \-            | 252,413     | 344,200     | 374,796     | 374,796     | 374,796     | 1,721,001   |
| One-time cost                          | 428,582       | \-          | \-          | \-          | \-          | \-          | 428,582     |
| Tracewell subscription and device care | \-            | 82,224      | 85,513      | 88,933      | 92,491      | 96,190      | 445,352     |
| Access point licenses                  | \-            | 3,692       | 3,692       | 3,692       | 3,692       | 3,692       | 18,460      |
| Box labels                             | \-            | 10,114      | 10,114      | 10,114      | 10,114      | 10,114      | 50,572      |
| Internal support, 8 hours a week       | \-            | 24,502      | 24,502      | 24,502      | 24,502      | 24,502      | 122,512     |
| Handheld replacement, 11 units         | \-            | \-          | \-          | \-          | 17,478      | \-          | 17,478      |
| **Net cash flow**                      | **(428,582)** | **131,880** | **220,378** | **247,554** | **226,518** | **240,297** | **638,044** |
| Cumulative                             | (428,582)     | (296,702)   | (76,324)    | 171,230     | 397,748     | 638,044     |             |

Years 1 to 5 are the twelve-month periods after September 28, 2026. Tracewell's charges rise 4% a year. Payback falls in Year 3, at 27.7 months. Total cost over the five years is \$1,082,957. Of the Year 1 recurring cost, \$96,030 is new payments that the operating budgets must carry.

##### How sure is the return?

Table 11. FIN-014 sensitivity cases, core system

| **Case**                                                | **Net present value** | **Payback, months** | **Both tests met?** |
|---------------------------------------------------------|-----------------------|---------------------|---------------------|
| Base case                                               | \$385,701             | 27.7                | Yes                 |
| \(a\) Hard benefits 25% lower in every year             | \$55,752              | 42.5                | No                  |
| \(b\) One-time cost 20% higher, after contingency       | \$299,984             | 31.9                | Yes                 |
| \(c\) Six-month slip: half of Year 1 hard benefits lost | \$269,915             | 33.8                | Yes                 |
| \(d\) BoxTrak notice missed (our addition)              | \$372,077             | 28.4                | Yes                 |

**Case (a) misses the payback test.** If hard benefits fell 25% short in every year, the project would still be worth \$55,752 but would take 42.5 months to pay back, against the limit of 36. Hard benefits could fall 17.6% before payback passes 36 months, and 29.2% before net present value reaches zero.

We recommend going ahead with that risk in view. The base case passes both tests, the planned reductions are the group's own figures, and \$68,839 a year of the benefit comes from contracts and purchases that simply stop. The first benefit report, at six months, will show whether the rest is on course.

#### 8. The Production module

The option would cost \$59,230 once, contingency included, and \$13,776 in its first year, rising 4% a year. In 2025 the bouquet room used \$106,490 of stems beyond what its recipes called for. The workshop agreed that the module could cut this by 15%, which is worth \$15,974 a year at full adoption. That barely covers the yearly charge and leaves almost nothing to repay the one-time cost. It fails in every sensitivity case.

Table 12. Production option, US dollars

|                             | **Year 0**   | **Year 1**  | **Year 2** | **Year 3** | **Year 4** | **Year 5** | **Total**    |
|-----------------------------|--------------|-------------|------------|------------|------------|------------|--------------|
| Hard benefit: less over-use | \-           | 9,584       | 14,376     | 15,974     | 15,974     | 15,974     | 71,881       |
| One-time cost               | 59,230       | \-          | \-         | \-         | \-         | \-         | 59,230       |
| Recurring cost              | \-           | 13,776      | 14,327     | 14,900     | 15,496     | 16,116     | 74,615       |
| **Net cash flow**           | **(59,230)** | **(4,192)** | **49**     | **1,073**  | **477**    | **(142)**  | **(61,964)** |

- Counting the line leads' write-up time as well (\$6,995 a year, a soft benefit) would still leave net present value at -\$37,908.

- To pass both tests the module would have to cut over-use by 38.4%, about two and a half times the agreed figure.

- Core and option together would still show a positive \$323,741. That is the core carrying the option, which FIN-014 does not allow, and it is \$61,960 less than the core earns alone.

**Nothing is lost by declining now.** If the core is ordered by March 31, 2026, Tracewell holds the option price until March 31, 2027. The bouquet room needs no new wireless, and six places remain in the 50-device subscription. We would bring the option back only if Ms. Boudreaux had evidence that a much larger cut is achievable. The last Committee meeting before the price lapses is March 11, 2027.

#### 9. Main risks

Table 13. Risks, responses and owners

| **Risk**                                                                                                                        | **Likelihood / effect** | **What we will do**                                                                                                                                  | **Owner**                |
|---------------------------------------------------------------------------------------------------------------------------------|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| The order is late and floor-lead sessions run into the Mother's Day freeze                                                      | Medium / High           | Have both orders ready to sign on March 13. Book the sessions with Ms. Hicks before the Committee meets.                                             | D. Sanders               |
| The pilot does not meet its levels                                                                                              | Medium / High           | Up to four weeks of holding are available. After September 8 the old process carries the holidays.                                                   | J. Hicks                 |
| Benefits arrive late or fall short. Payback allows a shortfall of only 17.6%                                                    | Medium / High           | One named owner for each measure. Monthly tracking from October; formal reports at 6 and 12 months.                                                  | J. Hicks                 |
| Receipts are posted twice while tallies and scans run side by side                                                              | Medium / High           | Tallies from converted areas are kept for checking but not keyed. Scans and ERP stock are compared daily.                                            | Business systems analyst |
| The pilot and rollout run in quiet months. The first holiday on the system is Thanksgiving and the true peak is Valentine's Day | Medium / High           | Test at twice the February average. Repeat the coverage check with full coolers in November.                                                         | K. Henry, P. Flores      |
| Staff on the added holiday shifts have not been trained                                                                         | Medium / Medium         | Train them by November 6 for Thanksgiving and by January 8 for Valentine's Day. Their hours are not in the estimate and would come from contingency. | J. Hicks                 |
| BoxTrak notice is missed, or is given and the dock then slips                                                                   | Low / Medium            | Notice on August 28 under the rule in section 4. Agree extension terms beforehand.                                                                   | D. Sanders               |
| ERP integration depends on one analyst                                                                                          | Medium / Medium         | Name a backup by April 17. Tracewell documents the integration at handover.                                                                          | D. Sanders               |
| Small items are not yet priced: rack location labels, and box labels used before go-live                                        | High / Low              | Price both in design and charge them to contingency. At 2025 volume, box labels from July to September would cost under \$2,000.                     | K. Henry                 |

#### 10. Measuring the benefits

Ms. Hicks will report actual results to the Committee at 6 and 12 months after full go-live: at the meetings of April 8 and October 14, 2027. Ms. Baker compiles the figures from the same sources as the baselines. The six-month report compares October to March with the same months of 2025, because half of the yearly figure would hide the Valentine's peak.

Table 14. Measures, baselines and targets

| **Measure**                               | **2025 baseline** | **12-month target** | **Full-adoption target** | **Oct to Mar baseline** | **6-month target** | **Owner**  |
|-------------------------------------------|-------------------|---------------------|--------------------------|-------------------------|--------------------|------------|
| Receiving overtime, hours                 | 6,952             | 5,701               | 4,867                    | 3,903                   | 3,200              | J. Hicks   |
| Inventory Control overtime, hours         | 1,315             | 999                 | 789                      | 724                     | 550                | J. Hicks   |
| Shipping overtime, hours                  | 5,487             | 4,829               | 4,390                    | 3,082                   | 2,712              | J. Hicks   |
| Credits for mis-ships, \$                 | 106,873           | 68,399              | 42,749                   | 62,162                  | 39,784             | M. Yazzie  |
| Credits for short ships, \$               | 87,025            | 60,918              | 43,513                   | 47,478                  | 33,235             | M. Yazzie  |
| Dumps: aged out, \$                       | 414,064           | 384,252             | 364,377                  | 224,836                 | 208,648            | J. Hicks   |
| Dumps: unlocated or written off, \$       | 54,148            | 37,904              | 27,074                   | 30,125                  | 21,087             | J. Hicks   |
| Night tally keyer, \$                     | 43,643            | 0                   | 0                        | Stops                   | 0                  | J. Hicks   |
| BoxTrak, repairs and forms, \$            | 25,196            | 0                   | 0                        | Stops                   | 0                  | D. Sanders |
| Cycle counting, hours a week (soft)       | 46.0              | 32.2                | 23.0                     | 46.0                    | 32.2               | J. Hicks   |
| Searching, hours a week (soft)            | 38.0              | 24.3                | 15.2                     | 38.0                    | 24.3               | J. Hicks   |
| Tally reconciliation, hours a week (soft) | 21.0              | 12.2                | 6.3                      | 21.0                    | 12.2               | J. Hicks   |

Targets for both reports use the 60% adoption planned for Year 1. Adoption will build through the year, so the six-month figures may run a little behind. Results will be shown as totals and per 1,000 boxes, so that a change in volume is not mistaken for a saving. Location accuracy and orders shipped complete and correct will be tracked monthly as early signs.

#### 11. Next steps and assumptions

Table 15. From approval to the start of design

| **By** | **Action**                                                                                                   | **Who**              |
|--------|--------------------------------------------------------------------------------------------------------------|----------------------|
| Mar 11 | Agree session times for March 23 to April 3 with the floor leads, including Easter week                      | K. Henry, J. Hicks   |
| Mar 13 | Sign the Tracewell order for section A only; place the wireless order                                        | D. Sanders           |
| Mar 20 | Ask BoxTrak for its notice address and extension terms, and the agency for its notice period on assignment A | D. Sanders           |
| Mar 23 | Project starts                                                                                               | K. Henry             |
| Apr 17 | Design signed off, with rack labels priced and an analyst backup named                                       | J. Hicks, D. Sanders |

**Assumptions to note**

- Internal support hours in the four weeks after go-live are one-time effort, so they are held in Year 0.

- BoxTrak maintenance is paid each November 1, so stopping it saves a full payment in Year 1, provided notice is given in time.

- Access point licenses are counted in Years 1 to 5. The first bill may come at installation in May, a few months before Year 1 starts.

- The order should state that no recurring charge or minimum term applies if the project stops at the pilot. The quote bills from full go-live but does not say this outright.
