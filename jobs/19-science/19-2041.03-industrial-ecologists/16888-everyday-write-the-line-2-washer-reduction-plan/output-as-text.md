# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Line2\_Washer\_Numbers\_FY27.xlsx

[Open the file](output/Line2_Washer_Numbers_FY27.xlsx) · Excel workbook, 54 KB

**Sheet: Summary**

| Line 2 washer reduction plan, FY27: the numbers |   |   |   |   |   |
|---|---|---|---|---|---|
| Backs up the Word plan. Every figure below is a live formula; change Inputs and it all follows. |   |   |   |   |   |
| Goal | Today | Plan | Change | Goal | Where to look |
| Washer water, gal per 1,000 sq ft | 750.514 | 213.796 | -0.7151 | -50% or more | Baseline, Savings |
| Cleaner + phosphate, \$/yr | 25198.2 | 18291.5 | -0.2741 | -20% or more | Baseline, Savings |
| Stage 1 gas, therms/yr | 18797.2 | 13572.5 | -0.278 | what we can get | Baseline |
| Stage 4 final rinse, uS/cm | 336.49 | 335.58 | -0.0027 | no worse | Rinse model |
| Stage 1 dumps per year | 11.9949 | 7.1031 | -0.4078 |   | Bath life |
| Discharge to sewer, gal/day | 18091.7 | 4556.04 | -0.7482 |   | Permit |
| Money | \$ |   |   |   | Where to look |
| Water and sewer saved per year | 32291.1 |   |   |   | Savings |
| Gas saved per year | 5120.23 |   |   |   | Savings |
| Cleaner + phosphate saved per year | 6906.68 |   |   |   | Savings |
| Hauling saved per year | 3991.72 |   |   |   | Savings |
| Cash saved per year | 48309.7 |   |   |   | Savings |
| Installed cost | 10950 |   |   |   | Savings, Inputs |
| Simple payback, years | 0.2267 |   |   |   | Limit is 2 years |
| Capital left in the \$18,000 | 7050 |   |   |   | Covers FY27 until the January review |
| Evaporator: yearly gas bill | 117199 |   |   |   | Options |
| Evaporator: most it could save per year | 7497.44 |   |   |   | Options |
| Checks | Result |   |   |   | What it tests |
| Savings add up to today less plan, gal/ksf | ok |   |   |   | Savings sheet against What-if sheet |
| Rinse model matches winter readings | ok |   |   |   | Stage 2 and Stage 4 both within 2% |
| Stage 4 at or under 350 | ok |   |   |   | Rep's control ceiling |
| Stage 2 at or under 700 alarm | ok |   |   |   | Alarm set below the rep's 800 |
| City meters agree with FM-2 | ok |   |   |   | Meter average against outfall flow on 1/21/26 |
| All Part B metals and phosphorus under limit | ok |   |   |   | With no credit for lower load |
| Cost within capital and approval limit | ok |   |   |   | \$18,000 and \$25,000 |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = number typed in from a source file. Yellow fill = assumption or plan setting, change it and everything follows. Black = formula. |   |   |   |
| Item | Value | Unit | Source / note |
| FY27 plan and prices |   |   |   |
| Line 2 surface to be coated, FY27 | 5200 | ksf | FY27\_planning\_costs (K. Pruitt 4/9/26). 1 ksf = 1,000 sq ft |
| Natural gas, delivered | 0.98 | \$/therm | FY27\_planning\_costs |
| KF 2210 cleaner | 13.4 | \$/gal | FY27\_planning\_costs |
| IP 540 iron phosphate | 15.1 | \$/gal | FY27\_planning\_costs |
| Spent bath hauling | 0.68 | \$/gal | FY27\_planning\_costs, incl. truck |
| Labor per bath dump | 6 | hr | FY27\_planning\_costs (Floyd) |
| Labor, loaded | 41 | \$/hr | FY27\_planning\_costs |
| Water, from July 1, 2026 | 3.42 | \$/1,000 gal | City rate notice 3/16/26. Base charges left out: they do not change with use |
| Sewer, from July 1, 2026 | 8.15 | \$/1,000 gal | City rate notice. Billed on metered WATER, no credit for evaporation or hauling |
| Water + sewer | 11.57 | \$/1,000 gal | Every metered gallon saved is worth this |
| Water + sewer, rates now | 10.29 | \$/1,000 gal | City rate notice, \$3.08 + \$7.21. Used only for the May-June Stage 2 valve test on the Options sheet |
| Finishing capital not yet committed, FY27 | 18000 | \$ | FY27\_planning\_costs. Nothing more until the January review |
| Latoya approval limit | 25000 | \$ | FY27\_planning\_costs |
| Payback limit, process projects | 2 | years | FY27\_planning\_costs, simple payback |
| Installed prices (Billy, walkdown notes 4/8/26) |   |   |   |
| Solenoid valve and relay, per rinse stage | 690 | \$ |   |
| Transfer pump, strainer, level switch, 35 ft pipe | 5900 | \$ | Tanks must be empty. 5 weeks for the pump |
| Conductivity controller and probe, Stage 4 | 3150 | \$ | Tank must be empty |
| Conductivity monitor with alarm light, Stage 2 | 1240 | \$ | Tank must be empty |
| Tilt hangers, 140 at \$21 | 2940 | \$ |   |
| Belt skimmer fittings | 180 | \$ | Plus half a day of Billy's time (4 hr x \$41 = \$164), not in the cash cost |
| Wastewater evaporator | 86400 | \$ | Salesman's figure |
| Evaporator gas use | 0.13 | therm/gal | Salesman's rating, per gallon boiled off |
| Washer and bath facts |   |   |   |
| Stage 1 working volume | 1200 | gal | FD-2204 Rev C |
| Stage 2 / Stage 4 working volume, each | 600 | gal | FD-2204 Rev C |
| Stage 3 working volume | 900 | gal | FD-2204 Rev C |
| Stage 3 phosphate concentration | 0.03 | vol/vol | 27 gal recharge in 900 gal. Petrov measured 3.02% on 3/24/26 |
| Stage 4 rinse maximum | 450 | uS/cm | IFC report SR-26-0318 |
| Stage 4 highest control point | 350 | uS/cm | IFC report: set no higher than 350. Plan uses this as the ceiling |
| Stage 2 rinse maximum | 1000 | uS/cm | IFC report |
| Stage 2 highest control point | 800 | uS/cm | IFC report: set no higher than 800 |
| Minimum rinse overflow, parts in washer | 2 | gpm | IFC report |
| Stage 1 dump point, total/free alkalinity | 2.5 | ratio | IFC report |
| Stage 1 dump point, oil | 0.5 | % vol | IFC report |
| Plan settings and assumptions |   |   |   |
| Stage 4 rinse flow, new setting | 4 | gpm | Set so Stage 4 stays at today's conductivity (see Rinse model) |
| Valve off-delay after conveyor stops | 10 | min | Walkdown notes |
| Conveyor stops per operating day | 10 | per day | ASSUMED: 5 per shift (breaks, lunch, color changes, end of shift). Nobody has counted. At 20 a day, water rises only about 16 gal/ksf |
| Share of the tested tilt-hanger benefit we get | 1 |   | 100% = all gates hang as in tests 4-6. Try 67% |
| Oil density, for the permit check | 0.9 | kg/L | ASSUMED, typical for mill oil and lubes |

**Sheet: Baseline**

| Baseline rates, and FY27 if nothing changes |   |   |   |
|---|---|---|---|
| Per-ksf rates come from the 26 logged weeks. FY27 = rate x planned ksf. |   |   |   |
| Item | Value | Unit | How |
| Line rates |   |   |   |
| Production rate | 1.662 | ksf/hr | Total ksf / conveyor hours |
| Production per operating day | 25.7535 | ksf/day |   |
| FY27 operating days | 201.915 | days | Planned ksf / ksf per day |
| FY27 conveyor hours | 3128.68 | hr |   |
| FY27 rinse-valve hours, as run today | 4239.21 | hr | Valves stay open through every stop |
| FY27 rinse-valve hours on the interlock | 3465.2 | hr | Conveyor hours + 10 min after each stop |
| Stage 2 flow when open | 8.0303 | gpm | Meter / valve hours. Rotameter is set at 8 |
| Stage 4 flow when open | 5.9844 | gpm | Rotameter is set at 6 |
| Share of rinse water run with conveyor stopped | 0.262 |   |   |
| Water, gal per ksf |   |   |   |
| Stage 2 rinse | 392.795 | gal/ksf | WM-2 |
| Stage 4 rinse | 292.722 | gal/ksf | WM-4 |
| Bath fill, Stages 1 and 3 | 48.019 | gal/ksf | WM-1. Make-up at 145 F plus dump refills (below) |
| RO feed, Stage 5 | 16.9774 | gal/ksf | WM-5, no change in the plan |
| Washer water today, all four meters | 750.514 | gal/ksf | Baseline for the 50% goal, at the 145 F setting |
| Check: raw log average including the 3 trial weeks | 749.318 | gal/ksf | Lower only because the three 130 F weeks used less make-up |
| Bath make-up at 145 F | 44.559 | gal/ksf | Dump refills taken out |
| Bath make-up at 130 F (trial weeks) | 34.5548 | gal/ksf | Less evaporation. Trial weeks 2/16, 2/23, 3/2 |
| Gas, Stage 1 burner |   |   |   |
| Gas at 145 F | 3.6148 | therm/ksf | 23 weeks |
| Gas at 130 F | 2.6101 | therm/ksf | 3 trial weeks |
| Check: gas per burner hour, 130 F against 145 F | 0.2742 | lower | Same answer by a second route |
| Chemicals and dumps |   |   |   |
| Cleaner added by pump | 0.105 | gal/ksf |   |
| Phosphate added by pump | 0.1578 | gal/ksf |   |
| Cleaner per Stage 1 recharge | 24 | gal |   |
| Phosphate per Stage 3 recharge | 27 | gal |   |
| Stage 1 dumps in FY27 at today's rate | 11.9949 | per year | 6 in the 26 logged weeks. (The 10/2 dump was before the log starts) |
| Stage 3 dumps in FY27 | 3.9983 | per year | Quarterly. Left alone, per the rep |
| FY27 cost if nothing changes |   |   |   |
| Water and sewer | 45153.9 | \$/yr |   |
| Stage 1 gas | 18421.3 | \$/yr |   |
| Cleaner | 11176.2 | \$/yr | Pumped + recharges |
| Phosphate | 14022 | \$/yr | Pumped + recharges |
| Cleaner + phosphate | 25198.2 | \$/yr | Baseline for the 20% goal |
| Bath hauling | 12234.8 | \$/yr |   |
| Total | 101008 | \$/yr | Labor not included |

**Sheet: Drag-out**

| Drag-out: bath carried out of Stage 1 on the parts |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| James's March tests. Gallons = 600 x (end - start) / (bath - average Stage 2). Petrov: the same parts carry the same volume out of Stage 3. |   |   |   |   |   |   |   |   |   |
| Test | Date | Part family | How hung | Sq ft | Stage 1 uS/cm | Stage 2 start | Stage 2 end | Bath carried, gal | Drag-out, gal/ksf |
| 1 | 2026-03-17 | Gates &amp; tube panels | flat / level, as now | 1400 | 12530 | 401 | 547 | 7.2661 | 5.1901 |
| 2 | 2026-03-17 | Gates &amp; tube panels | flat / level, as now | 1440 | 12420 | 386 | 530 | 7.2229 | 5.0159 |
| 3 | 2026-03-17 | Gates &amp; tube panels | flat / level, as now | 1290 | 12580 | 395 | 528 | 6.585 | 5.1046 |
| 4 | 2026-03-17 | Gates &amp; tube panels | 10 deg tilt, one corner low | 1310 | 12430 | 391 | 468 | 3.8498 | 2.9388 |
| 5 | 2026-03-18 | Gates &amp; tube panels | 10 deg tilt, one corner low | 1160 | 12620 | 404 | 476 | 3.5468 | 3.0576 |
| 6 | 2026-03-18 | Gates &amp; tube panels | 10 deg tilt, one corner low | 1430 | 12400 | 404 | 489 | 4.2665 | 2.9836 |
| 7 | 2026-03-18 | Sheeted panels &amp; chute sides | vertical, as now | 1150 | 12560 | 402 | 456 | 2.6708 | 2.3225 |
| 8 | 2026-03-18 | Sheeted panels &amp; chute sides | vertical, as now | 1440 | 12620 | 398 | 464 | 3.2488 | 2.2561 |
| 9 | 2026-03-19 | Small parts on racks | racks, as now | 1400 | 12530 | 400 | 481 | 4.02 | 2.8714 |
| 10 | 2026-03-19 | Small parts on racks | racks, as now | 1220 | 12410 | 396 | 467 | 3.5564 | 2.9151 |
|   |   | Part family | How hung | Winter ksf | Drag-out now | Drag-out, plan |   |   |   |
|   |   | Gates &amp; tube panels | flat now, 10 deg tilt in plan | 1756.5 | 5.1035 | 2.9933 |   |   |   |
|   |   | Sheeted panels &amp; chute sides | vertical, no change | 573.9 | 2.2893 | 2.2893 |   |   |   |
|   |   | Small parts on racks | racks, no change | 270.7 | 2.8932 | 2.8932 |   |   |   |
|   |   | Weighted by the winter part mix |   | 2601.1 | 4.2526 | 2.8276 |   |   |   |
|   |   | Reduction |   |   |   | 0.3351 |   |   |   |
|   |   | Gates alone |   |   |   | 0.4135 |   |   |   |

**Sheet: Rinse model**

| Rinse model: what conductivity each rinse settles at |   |   |   |
|---|---|---|---|
| Balance on each rinse: salts carried in on parts = salts carried out + salts in overflow. No fitted numbers; checked below against the winter readings. |   |   |   |
| Item | Value | Unit | How |
| Winter average readings (49 checks) |   |   |   |
| Stage 1 bath | 12481.4 | uS/cm |   |
| Stage 3 bath | 6505.92 | uS/cm |   |
| Stage 2 rinse, measured | 393.592 | uS/cm |   |
| Stage 4 rinse, measured | 336.49 | uS/cm |   |
| City water | 214.755 | uS/cm |   |
| Does the model match today? |   |   |   |
| Bath carried over, parts as hung now | 0.1178 | gpm | Drag-out x ksf/hr / 60 |
| Stage 4 predicted at today's flow | 336.202 | uS/cm |   |
| Stage 2 predicted at today's flow | 392.097 | uS/cm |   |
| Stage 4 model error | -0.0009 |   |   |
| Stage 2 model error | -0.0038 |   |   |
| Plan: tilt hangers, Stage 4 at the new flow, Stage 4 overflow pumped to Stage 2, no city water to Stage 2 |   |   |   |
| Bath carried over, gates tilted | 0.0783 | gpm |   |
| Stage 4 | 335.58 | uS/cm | Ceiling 350. Same as today, so the final rinse is no dirtier |
| Stage 2 | 568.846 | uS/cm | Ceiling 800, limit 1,000. Higher than today but well inside |
| Lowest Stage 4 flow that holds 350 | 3.5652 | gpm | 4 gpm leaves a small margin |
| Cleaner salts carried on into Stage 3, today | 0.7674 | index | Stage 2 salts that came from cleaner x volume carried over |
| Cleaner salts carried on into Stage 3, plan | 0.6778 | index | Lower than today, even though Stage 2 reads higher, because gates carry less over |
| What if |   |   |   |
| Stage 4, a run of nothing but tilted gates | 342.518 | uS/cm | Still under 350 |
| Stage 2, a run of nothing but tilted gates | 589.04 | uS/cm | Still under the 700 alarm |
| Stage 4, all gates hung flat by mistake | 429.513 | uS/cm | Over 350, still under the 450 limit |
| Stage 2, all gates hung flat by mistake | 840.922 | uS/cm | Would light the 700 alarm |
| Stage 4 at 4 gpm with gates still flat (normal mix) | 394.729 | uS/cm | Over 350. This is why hangers go in BEFORE the flow comes down |
| Stage 4 at today's flow after hangers are in | 296.032 | uS/cm | What James should see before June 8. Go-ahead figure in the plan is 300 |
| Stage 4 at 4 gpm if it reads exactly 300 beforehand | 342.291 | uS/cm | Shows 300 is a safe go-ahead figure |
| Stage 2 on city-water backup at 3 gpm (pump down) | 526.873 | uS/cm |   |
| Pump or valve fails: minutes for Stage 2 to reach 700 | 84.3376 | min | Stage 2 stops getting fresh water and climbs |
| Pump or valve fails: hours for Stage 2 to reach 1,000 | 4.6208 | hr | Twice-a-week hand readings would miss this, the light will not |
| Valve fails: Stage 4 when the Stage 2 light comes on | 403.513 | uS/cm | One light on Stage 2 catches a Stage 4 valve failure before 450 |

**Sheet: Bath life**

| Stage 1 bath life: dump on titration, not the calendar |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each titration placed against the surface cleaned since the last dump. Trend lines are live SLOPE / INTERCEPT. |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |   |   |
| Trend, all 50 titrations |   |   |   |   |   |   |   |   |   |
| T/F rise | 0.0014 | per ksf |   |   |   |   |   |   |   |
| T/F, fresh bath | 1.1745 |   |   |   |   |   |   |   |   |
| Fit, R squared | 0.9822 |   | A straight line fits well. 130 F weeks fall on the same line |   |   |   |   |   |   |
| Oil rise | 0.0004 | % per ksf |   |   |   |   |   |   |   |
| Oil, fresh bath | 0.0255 | % vol |   |   |   |   |   |   |   |
| Highest T/F reached on the 4-week calendar | 1.8548 |   | Holiday stretch, 5+ weeks. Dump point is 2.5 |   |   |   |   |   |   |
| Highest oil reached | 0.23 | % vol | Dump point is 0.50 |   |   |   |   |   |   |
| Surface cleaned per bath now | 433.517 | ksf |   |   |   |   |   |   |   |
| Life to the dump point, straight-line, parts hung as now |   |   |   |   |   |   |   |   |   |
| T/F reaches 2.5 at | 920.51 | ksf | T/F gets there first |   |   |   |   |   |   |
| Oil reaches 0.50% at | 1081.09 | ksf |   |   |   |   |   |   |   |
| Allowance for less natural bleed once gates drain better (Petrov, SR-26-0318) |   |   |   |   |   |   |   |   |   |
| Extra T/F rise | 0.0004 | per ksf | Average rise over a bath x drag-out no longer leaving / tank volume |   |   |   |   |   |   |
| Plan bath life | 732.074 | ksf | Used in the plan. Skimmer gets no credit here |   |   |   |   |   |   |
| Plan bath life in normal 4-day weeks | 7.1066 | weeks | 4 weeks today |   |   |   |   |   |   |
| Stage 1 dumps in FY27, plan | 7.1031 | per year |   |   |   |   |   |   |   |
| Same, straight-line with no allowance | 5.649 | per year | What we may see if bleed matters less |   |   |   |   |   |   |
| Oil rise with the same allowance | 0.0006 | % per ksf |   |   |   |   |   |   |   |
| Oil when the bath reaches T/F 2.5, no skimmer | 0.4295 | % vol | Used in the oil and grease check on the Permit sheet |   |   |   |   |   |   |
| Date | Last dump | Free mL | Total mL | T/F | Oil % vol | Bath temp F | ksf since dump | Cleaner % vol | Log remark |
| 2025-10-06 | 2025-10-02 | 6.3 | 7.6 | 1.2063 | 0.02 | 146 | 0 | 2.02 | fresh bath, dumped 10/2 |
| 2025-10-08 | 2025-10-02 | 6 | 7.4 | 1.2333 | 0.05 | 143 | 51.1 | 1.95 |   |
| 2025-10-13 | 2025-10-02 | 6.3 | 8.4 | 1.3333 | 0.08 | 146 | 102.2 | 2.02 |   |
| 2025-10-15 | 2025-10-02 | 6.2 | 8.7 | 1.4032 | 0.09 | 145 | 155.55 | 2 |   |
| 2025-10-20 | 2025-10-02 | 6.4 | 9.7 | 1.5156 | 0.13 | 147 | 208.9 | 2.06 |   |
| 2025-10-22 | 2025-10-02 | 6.2 | 9.7 | 1.5645 | 0.15 | 147 | 262.5 | 2 |   |
| 2025-10-27 | 2025-10-02 | 6.2 | 10.2 | 1.6452 | 0.16 | 145 | 316.1 | 2 |   |
| 2025-10-29 | 2025-10-02 | 6.5 | 11.2 | 1.7231 | 0.19 | 145 | 368.54 | 2.09 |   |
| 2025-11-03 | 2025-10-30 | 6.4 | 7.6 | 1.1875 | 0.03 | 146 | 26.22 | 2.05 | fresh bath, dumped 10/30 |
| 2025-11-05 | 2025-10-30 | 5.8 | 7.1 | 1.2241 | 0.05 | 144 | 78.72 | 1.88 |   |
| 2025-11-10 | 2025-10-30 | 6 | 8 | 1.3333 | 0.08 | 146 | 131.22 | 1.95 |   |
| 2025-11-12 | 2025-10-30 | 6 | 8.4 | 1.4 | 0.09 | 146 | 182.72 | 1.93 |   |
| 2025-11-17 | 2025-10-30 | 6 | 9 | 1.5 | 0.12 | 147 | 234.22 | 1.95 |   |
| 2025-11-19 | 2025-10-30 | 6 | 9.2 | 1.5333 | 0.14 | 146 | 286.27 | 1.93 |   |
| 2025-11-24 | 2025-10-30 | 6.2 | 10 | 1.6129 | 0.16 | 147 | 338.32 | 2.01 |   |
| 2025-11-26 | 2025-10-30 | 6.2 | 10.4 | 1.6774 | 0.18 | 146 | 390.453 | 1.99 |   |
| 2025-12-01 | 2025-11-26 | 6.4 | 7.5 | 1.1719 | 0.02 | 146 | 0 | 2.05 | fresh bath, dumped 11/26 |
| 2025-12-03 | 2025-11-26 | 6.2 | 7.6 | 1.2258 | 0.05 | 144 | 49.4 | 2.01 |   |
| 2025-12-08 | 2025-11-26 | 6.1 | 8.1 | 1.3279 | 0.08 | 146 | 98.8 | 1.97 |   |
| 2025-12-10 | 2025-11-26 | 6.4 | 8.8 | 1.375 | 0.09 | 143 | 150.25 | 2.05 |   |
| 2025-12-15 | 2025-11-26 | 6.3 | 9.5 | 1.5079 | 0.12 | 147 | 201.7 | 2.03 |   |
| 2025-12-17 | 2025-11-26 | 6.6 | 10 | 1.5152 | 0.13 | 145 | 255.3 | 2.14 |   |
| 2025-12-22 | 2025-11-26 | 6.2 | 10.1 | 1.629 | 0.17 | 146 | 308.9 | 2 |   |
| 2025-12-29 | 2025-11-26 | 6.2 | 10.7 | 1.7258 | 0.19 | 145 | 358.7 | 2.01 |   |
| 2026-01-05 | 2025-11-26 | 6.2 | 11.1 | 1.7903 | 0.21 | 143 | 410.5 | 2 |   |
| 2026-01-07 | 2025-11-26 | 6.2 | 11.5 | 1.8548 | 0.23 | 143 | 462.55 | 2.01 |   |
| 2026-01-12 | 2026-01-08 | 6.2 | 7.4 | 1.1935 | 0.03 | 144 | 0 | 1.99 | fresh bath, dumped 1/8 |
| 2026-01-14 | 2026-01-08 | 6.2 | 7.8 | 1.2581 | 0.05 | 143 | 48.5 | 2 |   |
| 2026-01-19 | 2026-01-08 | 6 | 8 | 1.3333 | 0.07 | 145 | 97 | 1.94 |   |
| 2026-01-21 | 2026-01-08 | 6.2 | 8.5 | 1.371 | 0.09 | 147 | 150.9 | 2.01 |   |
| 2026-01-26 | 2026-01-08 | 6 | 8.9 | 1.4833 | 0.13 | 146 | 204.8 | 1.92 |   |
| 2026-01-28 | 2026-01-08 | 6.3 | 9.7 | 1.5397 | 0.15 | 145 | 253.35 | 2.03 |   |
| 2026-02-02 | 2026-01-08 | 6 | 9.6 | 1.6 | 0.16 | 146 | 301.9 | 1.93 |   |
| 2026-02-04 | 2026-01-08 | 6.3 | 10.6 | 1.6825 | 0.18 | 143 | 353.45 | 2.03 |   |
| 2026-02-09 | 2026-02-05 | 6.2 | 7.3 | 1.1774 | 0.02 | 146 | 0 | 1.99 | fresh bath, dumped 2/5 |
| 2026-02-11 | 2026-02-05 | 6.1 | 7.7 | 1.2623 | 0.04 | 145 | 51.05 | 1.97 |   |

… (14 more rows in the original file)

**Sheet: Savings**

| Savings by change, FY27 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Taken in installation order, so nothing is counted twice. All changes are in before the first FY27 production day (July 6, 2026). |   |   |   |   |   |   |   |   |   |   |
| Change | Water saved, gal/ksf | Water saved, gal/yr | Water + sewer \$ | Gas, therms | Gas \$ | Cleaner, gal | Phosphate, gal | Cleaner + phosphate \$ | Hauling \$ | Cash saved \$/yr |
| 1. Stage 1 to 130 F | 10.0041 | 52021.6 | 601.889 | 5224.72 | 5120.23 | 0 | 0 | 0 | 0 | 5722.12 |
| 2. Dump Stage 1 on titration, with skimmer | 1.1289 | 5870.18 | 67.918 | 0 | 0 | 117.403 | 0 | 1573.21 | 3991.72 | 5632.85 |
| 3. Stage 4 valve shuts with the conveyor | 53.446 | 277919 | 3215.53 | 0 | 0 | 0 | 0 | 0 | 0 | 3215.53 |
| 4a. Tilt hangers: chemicals | 0 | 0 | 0 | 0 | 0 | 147.518 | 222.3 | 5333.47 | 0 | 5333.47 |
| 4b. Stage 4 down to 4 gpm (hangers allow it) | 79.3439 | 412588 | 4773.65 | 0 | 0 | 0 | 0 | 0 | 0 | 4773.65 |
| 5. Stage 4 overflow feeds Stage 2, city water off | 392.795 | 2,042,535.85 | 23632.1 | 0 | 0 | 0 | 0 | 0 | 0 | 23632.1 |
| Total | 536.718 | 2,790,935.45 | 32291.1 | 5224.72 | 5120.23 | 264.922 | 222.3 | 6906.68 | 3991.72 | 48309.7 |
| Cost and payback | Cost \$ | Saves \$/yr | Payback, years |   | Note |   |   |   |   |   |
| 1. Stage 1 to 130 F | 0 | 5722.12 | - |   | Setpoint change |   |   |   |   |   |
| 2. Dump on titration, with skimmer | 180 | 5632.85 | 0.032 |   | Skimmer keeps oil and grease in hand. Also frees labor, below |   |   |   |   |   |
| 3. Stage 4 valve and relay | 690 | 3215.53 | 0.2146 |   |   |   |   |   |   |   |
| 4. Tilt hangers + 4 gpm | 2940 | 10107.1 | 0.2909 |   |   |   |   |   |   |   |
| 5. Transfer pump and pipe | 5900 | 23632.1 | 0.2497 |   | Tougher test on the Options sheet: still pays in about a year |   |   |   |   |   |
| 6. Stage 2 alarm light | 1240 | 0 | - |   | Saves nothing. Protects coating quality if pump or valve fails |   |   |   |   |   |
| Total | 10950 | 48309.7 | 0.2267 |   |   |   |   |   |   |   |
| Capital left in the \$18,000 | 7050 |   |   |   |   |   |   |   |   |   |
| Labor freed (fewer dumps), hr/yr | 29.3509 |   |   |   |   |   |   |   |   |   |
| worth, \$/yr (not in cash saved) | 1203.39 |   |   |   |   |   |   |   |   |   |
| Not claimed: slightly less Stage 1 make-up once gates carry less out; pump electricity (a small motor, no power price in the cost sheet); May-June 2026 savings; any saving on Stage 3 heat. |   |   |   |   |   |   |   |   |   |   |
| Cross-check: share of pumped chemical explained by drag-out today. The rest is used on the metal and soils, and the plan claims no saving on it. |   |   |   |   |   |   |   |   |   |   |
| Cleaner | 0.806 |   |   |   |   |   |   |   |   |   |
| Phosphate | 0.8084 |   |   |   |   |   |   |   |   |   |

**Sheet: Options**

| Options left out, and the evaporator |   |   |   |
|---|---|---|---|
| Each is tested against the plan, not against today, because that is the choice actually in front of us. |   |   |   |
| Item | Value | Unit | How |
| Wastewater evaporator |   |   |   |
| Discharge after the plan | 4556.04 | gal/day | Stage 4 flow on interlock + all RO feed (reject and seal dumps). Slightly high, on purpose |
| Discharge after the plan, year | 919931 | gal/yr |   |
| Gas to boil it | 119591 | therm/yr |   |
| compared with Stage 1 burner today | 6.3622 | times |   |
| Gas cost, after the plan | 117199 | \$/yr |   |
| Gas cost, at today's discharge | 465389 | \$/yr | If bought instead of the plan |
| Sewer bill saved as the City bills today | 0 | \$/yr | Sewer is charged on metered water in, so boiling it off saves nothing |
| Most it could save, with an approved deduct meter | 7497.44 | \$/yr |   |
| Yearly loss even in that best case | 109702 | \$/yr | Never pays back |
| Cost to boil / cost to sewer, per gallon | 15.6319 | times | 12.7 cents against 0.8 cents |
| Conductivity controller on Stage 4 |   |   |   |
| Average flow if controlled at 350 | 3.5652 | gpm | From Rinse model |
| Extra saving over a fixed 4 gpm | 1046.05 | \$/yr |   |
| Payback | 3.0113 | years | Fails the 2-year limit, and would run the final rinse dirtier than today |
| Second solenoid valve, on Stage 2 |   |   |   |
| Water saved May 18 to June 26 (6 weeks, 4 days each) | 44327.5 | gal | After that Stage 2 has no city water to shut off |
| Worth, at rates now | 456.13 | \$ | Less than the \$690 it costs. Shut HV-2 by hand until shutdown instead |
| Skip the pump: run Stage 2 on 2 gpm city water with its own valve |   |   |   |
| Stage 2 conductivity at 2 gpm | 677.05 | uS/cm | Allowed, under 800, but at the 2 gpm floor |
| Water per ksf that way | 293.762 | gal/ksf | Would also meet the 50% goal |
| Extra saving from the pump | 4811.08 | \$/yr |   |
| Payback on the extra cost (pump less second valve) | 1.0829 | years | Pump still passes the 2-year limit on the hardest comparison |
| Fallback if the pump is late: Stage 2 on 3 gpm city water, closed by hand at stops |   |   |   |
| Water per ksf that way | 333.745 | gal/ksf | Still beats the 50% goal |
| Cut from today | 0.5553 |   |   |
| RO reject to Stage 2 |   |   |   |
| RO reject available | 8.4887 | gal/ksf | Allowed by the rep, but Stage 4 overflow already gives Stage 2 all it needs. No saving |

**Sheet: Permit**

| Permit IU-07 check, and the numbers for the City notice |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Less water means the same pollutants in less flow. "No credit" assumes the pollutant load does not drop at all. |   |   |   |   |   |   |   |   |
| Flow |   |   |   |   |   |   |   |   |
| Discharge, meters today | 18091.7 | gal/day |   |   |   |   |   |   |
| FM-2 on 1/21/26 | 17870 | gal/day |   |   |   |   |   |   |
| Discharge after the plan | 4556.04 | gal/day |   |   |   |   |   |   |
| Change in daily volume | -0.7482 | over 30%: 30-day written notice (D.1) |   |   |   |   |   |   |
| First step alone: valves shut at stops | -0.1782 | under 30%: may start inside the notice period |   |   |   |   |   |   |
| Flow on sample day | 18140 | 17870 |   |   |   |   |   |   |
| mg/L | July 23, 2025 | Jan 21, 2026 | Daily max | Monthly average | After plan, no credit | After plan, expected | Room under tightest limit (no credit) | OK? |
| Cadmium (reported &lt;) | 0.002 | 0.002 | 0.11 | 0.07 | 0.008 | 0.008 | 0.8862 | yes |
| Chromium | 0.008 | 0.011 | 2.77 | 1.71 | 0.0431 | 0.0431 | 0.9748 | yes |
| Copper | 0.021 | 0.018 | 3.38 | 2.07 | 0.0836 | 0.0836 | 0.9596 | yes |
| Lead (reported &lt;) | 0.005 | 0.005 | 0.69 | 0.43 | 0.0199 | 0.0199 | 0.9537 | yes |
| Nickel | 0.012 | 0.009 | 3.98 | 2.38 | 0.0478 | 0.0478 | 0.9799 | yes |
| Silver (reported &lt;) | 0.002 | 0.002 | 0.43 | 0.24 | 0.008 | 0.008 | 0.9668 | yes |
| Zinc | 0.21 | 0.25 | 2.61 | 1.48 | 0.9806 | 0.9806 | 0.3375 | yes |
| Cyanide (reported &lt;) | 0.01 | 0.01 | 1.2 | 0.65 | 0.0398 | 0.0398 | 0.9387 | yes |
| Phosphorus | 8.9 | 9.4 | 50 |   | 36.8693 | 24.5147 | 0.2626 | yes |
| Phosphorus "expected" takes the drag-out cut as a load cut, since phosphorus comes from the bath carried over. |   |   |   |   |   |   |   |   |
| Oil and grease: the one to watch |   |   |   |   |   |   |   |   |
| Oil and grease, Jan 21, 2026 | 8.3 | mg/L |   |   |   |   |   |   |
| Stage 1 oil that day | 0.09 | % vol |   | titration log |   |   |   |   |
| Of the 8.3, from Stage 1 drag-out | 5.1948 | mg/L |   | gal/day carried x oil x density / flow |   |   |   |   |
| Oil from other sources, load | 0.21 | kg/day |   | held the same after the plan |   |   |   |   |
| After plan, end of bath at T/F 2.5, no skimmer | 73.9652 | mg/L |   | limit 100 |   |   |   |   |
| After plan, if oil ran right up to 0.50% | 84.1035 | mg/L |   | limit 100 |   |   |   |   |
| After plan, average over a bath | 44.9065 | mg/L |   |   |   |   |   |   |
| Inside the limit but with far less room than today. So: run the skimmer, and take one oil and grease grab when a bath is past T/F 2.3. |   |   |   |   |   |   |   |   |
| pH (5.5 to 10.5 at all times) cannot be scaled this way. Less flow means less to buffer it, so watch the pH adjust tank closely in the first two weeks. |   |   |   |   |   |   |   |   |

**Sheet: What-if**

| How much can go wrong and still meet the goals? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a full live recalculation of the plan. Blue cells can be changed. |   |   |   |   |   |   |   |   |   |   |
| Case | Stops per day | Stage 4 gpm | Tilt benefit | Stage 1 dumps | Water gal/ksf | Water cut | Chemical spend cut | Cash saved \$/yr | Stage 4 uS/cm | Both goals met? |
| Plan | 10 | 4 | 1 | 7.1031 | 213.796 | 0.7151 | 0.2741 | 48309.7 | 335.58 | yes |
| Twice as many stops | 20 | 4 | 1 | 7.1031 | 229.328 | 0.6944 | 0.2741 | 47375.3 | 335.58 | yes |
| Hangers give two-thirds of the tested benefit | 10 | 4 | 0.667 | 7.1031 | 213.796 | 0.7151 | 0.2036 | 46533.7 | 355.403 | yes |
| Stage 1 still dumped 12 times a year | 10 | 4 | 1 | 12 | 214.926 | 0.7136 | 0.2116 | 42671.1 | 335.58 | yes |
| Stage 4 has to run at 5 gpm | 10 | 5 | 1 | 7.1031 | 253.779 | 0.6619 | 0.2741 | 45904.2 | 311.787 | yes |
| All of the above except the dumps | 20 | 5 | 0.667 | 7.1031 | 273.194 | 0.636 | 0.2036 | 42960.1 | 327.779 | yes |
| With the hangers at two-thirds, Stage 4 reads above 350 at 4 gpm; the June 8 go-ahead check in the plan catches that and holds the flow at 5 gpm. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Log**

| Baseline: washer log, Oct 6, 2025 to Apr 3, 2026 (26 weeks) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Meter readings and usage copied from Floyd's log. Usage, totals and rates are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of | Op days | Conveyor hr | Rinse valves open hr | Gates &amp; tube ksf | Sheeted ksf | Small parts ksf | Total ksf | WM-2 reading | WM-4 reading | WM-1 reading | WM-5 reading | Stage 2 gal | Stage 4 gal | Bath fill gal | RO feed gal |
| Opening |   |   |   |   |   |   |   | 1184220 | 902610 | 338450 | 71280 |   |   |   |   |
| 2025-10-06 | 4 | 61.1 | 83.7 | 67.8 | 24.1 | 10.3 | 102.2 | 1224060 | 932310 | 342980 | 73060 | 39840 | 29700 | 4530 | 1780 |
| 2025-10-13 | 4 | 62.4 | 83.4 | 70.9 | 22.9 | 12.9 | 106.7 | 1263630 | 962390 | 347570 | 74770 | 39570 | 30080 | 4590 | 1710 |
| 2025-10-20 | 4 | 63.5 | 84.7 | 73.1 | 24.7 | 9.4 | 107.2 | 1303920 | 992870 | 352200 | 76510 | 40290 | 30480 | 4630 | 1740 |
| 2025-10-27 | 5 | 78.6 | 104.6 | 87.9 | 27.5 | 15.7 | 131.1 | 1354390 | 1030330 | 359200 | 78460 | 50470 | 37460 | 7000 | 1950 |
| 2025-11-03 | 4 | 62.8 | 83.5 | 72.3 | 23.5 | 9.2 | 105 | 1394480 | 1059990 | 363710 | 80240 | 40090 | 29660 | 4510 | 1780 |
| 2025-11-10 | 4 | 60.9 | 83.7 | 68.8 | 24.5 | 9.7 | 103 | 1435110 | 1089770 | 368320 | 81940 | 40630 | 29780 | 4610 | 1700 |
| 2025-11-17 | 4 | 61.5 | 83.3 | 71.6 | 23.1 | 9.4 | 104.1 | 1475590 | 1119610 | 372950 | 83640 | 40480 | 29840 | 4630 | 1700 |
| 2025-11-24 | 3 | 45.9 | 63.5 | 54.1 | 15.7 | 8.4 | 78.2 | 1506140 | 1142820 | 377620 | 85170 | 30550 | 23210 | 4670 | 1530 |
| 2025-12-01 | 4 | 60.5 | 83.4 | 69.4 | 22.4 | 7 | 98.8 | 1546730 | 1172900 | 382160 | 86860 | 40590 | 30080 | 4540 | 1690 |
| 2025-12-08 | 4 | 62.4 | 84.3 | 67.6 | 21.5 | 13.8 | 102.9 | 1587770 | 1203010 | 386860 | 88600 | 41040 | 30110 | 4700 | 1740 |
| 2025-12-15 | 4 | 63 | 84.6 | 74.6 | 24.6 | 8 | 107.2 | 1628750 | 1233170 | 392380 | 90300 | 40980 | 30160 | 5520 | 1700 |
| 2025-12-22 | 2 | 30.5 | 41.7 | 35 | 10.8 | 4 | 49.8 | 1649040 | 1247960 | 394650 | 91590 | 20290 | 14790 | 2270 | 1290 |
| 2025-12-29 | 2 | 31.2 | 42.2 | 34.8 | 12.2 | 4.8 | 51.8 | 1669510 | 1263010 | 396990 | 92810 | 20470 | 15050 | 2340 | 1220 |
| 2026-01-05 | 4 | 63.4 | 83.5 | 69.7 | 23.6 | 10.8 | 104.1 | 1709640 | 1292750 | 402810 | 94580 | 40130 | 29740 | 5820 | 1770 |
| 2026-01-12 | 4 | 60.6 | 84.6 | 68 | 19.6 | 9.4 | 97 | 1750300 | 1323050 | 407290 | 96240 | 40660 | 30300 | 4480 | 1660 |
| 2026-01-19 | 4 | 62.8 | 84 | 70.2 | 24 | 13.6 | 107.8 | 1790410 | 1353620 | 411850 | 97980 | 40110 | 30570 | 4560 | 1740 |
| 2026-01-26 | 4 | 60.2 | 84.6 | 64.4 | 19.8 | 12.9 | 97.1 | 1831380 | 1384080 | 416460 | 99730 | 40970 | 30460 | 4610 | 1750 |
| 2026-02-02 | 4 | 62.5 | 84.1 | 69.7 | 21.7 | 11.7 | 103.1 | 1872340 | 1414580 | 422150 | 101470 | 40960 | 30500 | 5690 | 1740 |
| 2026-02-09 | 4 | 63 | 84.6 | 68.1 | 23.4 | 10.6 | 102.1 | 1913380 | 1444620 | 426810 | 103170 | 41040 | 30040 | 4660 | 1700 |
| 2026-02-16 | 4 | 60.5 | 84.3 | 67.1 | 21.3 | 14.6 | 103 | 1954380 | 1475250 | 430330 | 104820 | 41000 | 30630 | 3520 | 1650 |
| 2026-02-23 | 4 | 63.6 | 84.1 | 72.6 | 23.9 | 9.9 | 106.4 | 1994830 | 1505110 | 433980 | 106560 | 40450 | 29860 | 3650 | 1740 |
| 2026-03-02 | 4 | 61.1 | 84.1 | 67.3 | 20.5 | 13.9 | 101.7 | 2035570 | 1535390 | 438760 | 108270 | 40740 | 30280 | 4780 | 1710 |
| 2026-03-09 | 4 | 60.6 | 83.6 | 67.3 | 22.3 | 9.3 | 98.9 | 2076090 | 1565730 | 443280 | 110050 | 40520 | 30340 | 4520 | 1780 |
| 2026-03-16 | 5 | 78.2 | 104.2 | 82 | 29.7 | 14.3 | 126 | 2125590 | 1603070 | 448950 | 112000 | 49500 | 37340 | 5670 | 1950 |
| 2026-03-23 | 4 | 61.2 | 84.3 | 71.2 | 23.4 | 6.5 | 101.1 | 2166060 | 1633350 | 454470 | 113760 | 40470 | 30280 | 5520 | 1760 |
| 2026-03-30 | 4 | 63 | 83.9 | 71 | 23.2 | 10.6 | 104.8 | 2205920 | 1664010 | 460240 | 115440 | 39860 | 30660 | 5770 | 1680 |
| Total | 101 | 1565 | 2120.5 | 1756.5 | 573.9 | 270.7 | 2601.1 |   |   |   |   | 1021700 | 761400 | 121790 | 44160 |

… (more columns in the original file)

**Sheet: Conductivity**

| Conductivity readings, uS/cm at 25 C |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied from Floyd's log. Handheld, taken with parts in the washer. |   |   |   |   |   |   |
| Date | Stage 1 bath | Stage 2 rinse | Stage 3 bath | Stage 4 rinse | Stage 5 seal | City water |
| 2025-10-07 | 12550 | 385 | 6410 | 329 | 135 | 216 |
| 2025-10-09 | 12670 | 389 | 6550 | 333 | 140 | 216 |
| 2025-10-14 | 12390 | 403 | 6660 | 348 | 130 | 218 |
| 2025-10-16 | 12540 | 388 | 6490 | 331 | 137 | 214 |
| 2025-10-21 | 12360 | 407 | 6500 | 348 | 120 | 218 |
| 2025-10-23 | 12500 | 397 | 6580 | 340 | 127 | 212 |
| 2025-10-28 | 12340 | 386 | 6480 | 332 | 141 | 215 |
| 2025-10-30 | 12550 | 387 | 6540 | 332 | 122 | 215 |
| 2025-11-04 | 12420 | 393 | 6400 | 333 | 138 | 212 |
| 2025-11-06 | 12430 | 397 | 6610 | 341 | 137 | 214 |
| 2025-11-11 | 12330 | 397 | 6630 | 343 | 131 | 215 |
| 2025-11-13 | 12400 | 393 | 6500 | 337 | 138 | 216 |
| 2025-11-18 | 12720 | 404 | 6500 | 341 | 141 | 215 |
| 2025-11-20 | 12570 | 396 | 6440 | 336 | 135 | 215 |
| 2025-11-25 | 12320 | 409 | 6510 | 350 | 126 | 218 |
| 2025-12-02 | 12640 | 394 | 6610 | 337 | 131 | 215 |
| 2025-12-04 | 12400 | 393 | 6500 | 336 | 125 | 212 |
| 2025-12-09 | 12590 | 385 | 6550 | 330 | 128 | 215 |
| 2025-12-11 | 12540 | 395 | 6460 | 336 | 138 | 215 |
| 2025-12-16 | 12310 | 404 | 6520 | 344 | 141 | 212 |
| 2025-12-18 | 12520 | 406 | 6590 | 345 | 138 | 212 |
| 2025-12-23 | 12580 | 389 | 6460 | 331 | 118 | 214 |
| 2025-12-30 | 12620 | 402 | 6490 | 340 | 138 | 214 |
| 2026-01-06 | 12440 | 395 | 6510 | 338 | 125 | 215 |
| 2026-01-08 | 12590 | 383 | 6490 | 327 | 135 | 212 |
| 2026-01-13 | 12290 | 392 | 6490 | 337 | 130 | 214 |
| 2026-01-15 | 12540 | 391 | 6540 | 335 | 130 | 214 |
| 2026-01-20 | 12270 | 389 | 6450 | 335 | 136 | 215 |
| 2026-01-22 | 12450 | 389 | 6460 | 333 | 126 | 215 |
| 2026-01-27 | 12570 | 392 | 6570 | 336 | 125 | 214 |
| 2026-01-29 | 12700 | 396 | 6460 | 336 | 139 | 218 |
| 2026-02-03 | 12370 | 397 | 6400 | 337 | 136 | 212 |
| 2026-02-05 | 12460 | 384 | 6490 | 330 | 137 | 215 |
| 2026-02-10 | 12440 | 390 | 6520 | 335 | 124 | 215 |
| 2026-02-12 | 12270 | 396 | 6460 | 340 | 126 | 218 |
| 2026-02-17 | 12700 | 401 | 6590 | 341 | 133 | 215 |
| 2026-02-19 | 12320 | 395 | 6500 | 339 | 140 | 216 |
| 2026-02-24 | 12620 | 390 | 6470 | 332 | 122 | 215 |
| 2026-02-26 | 12480 | 388 | 6490 | 333 | 123 | 215 |
| 2026-03-03 | 12480 | 402 | 6610 | 345 | 131 | 215 |
| 2026-03-05 | 12430 | 399 | 6480 | 340 | 122 | 216 |
| 2026-03-10 | 12360 | 389 | 6510 | 334 | 137 | 212 |
| 2026-03-12 | 12470 | 379 | 6530 | 327 | 125 | 214 |
| 2026-03-17 | 12320 | 391 | 6510 | 336 | 136 | 215 |
| 2026-03-19 | 12480 | 373 | 6430 | 320 | 124 | 212 |
| 2026-03-24 | 12620 | 397 | 6410 | 336 | 121 | 215 |
| 2026-03-26 | 12650 | 401 | 6450 | 340 | 133 | 218 |
| 2026-03-31 | 12520 | 390 | 6520 | 333 | 122 | 212 |
| 2026-04-02 | 12460 | 398 | 6470 | 340 | 118 | 218 |

## Line2\_Washer\_Plan\_FY27.docx

[Open the file](output/Line2_Washer_Plan_FY27.docx) · Word document, 94 KB

Burnt River Gate & Chute. For Latoya's approval, April 28, 2026. The math is in Line2_Washer_Numbers_FY27.xlsx.

#### What we are asking for

Approve six changes to the Line 2 washer for **\$10,950** installed. They save about **\$48,300 a year** and pay back in about three months. Every change is in place when the washer restarts on Monday, July 6, the first production day of FY27. The final rinse stays as clean as it is today.

|                                           | **Today** | **With the plan** | **Change**    | **Goal**            |
|-------------------------------------------|-----------|-------------------|---------------|---------------------|
| Washer water, gal per 1,000 sq ft         | 751       | 214               | **down 72%**  | down at least 50%   |
| Cleaner and phosphate, per year           | \$25,200  | \$18,300          | **down 27%**  | down at least 20%   |
| Stage 1 gas, therms per year              | 18,800    | 13,600            | **down 28%**  | whatever we can get |
| Final rinse (Stage 4) conductivity, uS/cm | 336       | 336               | **no change** | quality stays put   |

The cost fits the \$18,000 of finishing capital and leaves \$7,050 for the rest of FY27. "Today" is Floyd's log for October through March, carried to the 5,200 thousand sq ft planned for FY27, at the City rates that start July 1.

#### The evaporator: no

After this plan, boiling off the water that is left would burn about **\$117,000 of gas a year**, more than six times the gas the Stage 1 burner uses now. It would save nothing on the sewer bill, because the City bills sewer on the water we take in, not what we send out. Even with a City-approved deduct meter the most it could save is \$7,500 a year. It never pays back, and at \$86,400 it is far over the \$18,000 available. We also have no permit problem for it to solve: no exceedances this permit term, and the plan stays inside every limit.

#### What your signature covers

- **Spending \$10,950**, with orders out Wednesday, April 29. The pump takes 5 weeks, and June 29 to July 2 is the only time before fall that the rinse tanks can be empty. If the pump is ordered after May 22, we miss it.

- **Stage 1 stays at 130 F for good.** After the winter trial the setting went back to 145 because nobody decided. This decides it.

- **Stage 1 is dumped on the titration, not every 4 weeks.**

- **Written notice to the City by April 30.** The permit requires it 30 days before a change of more than 30% in daily flow. Ours drops about 75%.

| **Approval**                                          | **Signature** | **Date** |
|-------------------------------------------------------|---------------|----------|
| Latoya, plan and spending                             |               |          |
| James Fernandez, quality settings and go-ahead checks |               |          |

#### What changes, what it saves, what it costs

|     | **Change**                                     | **From**                       | **To**                                               | **Saves per year**                          | **Cost**     | **Payback**   |
|-----|------------------------------------------------|--------------------------------|------------------------------------------------------|---------------------------------------------|--------------|---------------|
| 1   | Stage 1 temperature                            | 145 F                          | 130 F                                                | \$5,700 (gas \$5,100, water \$600)          | none         | at once       |
| 2   | Stage 1 dump, with a belt skimmer              | every 4 weeks, about 12 a year | at T/F 2.5 or oil 0.50%, about 7 a year              | \$5,600 (hauling \$4,000, cleaner \$1,600)  | \$180        | under 1 month |
| 3   | Stage 4 water valve                            | open all shift                 | opens with the conveyor, shuts 10 min after it stops | \$3,200 (water)                             | \$690        | 3 months      |
| 4   | Tilt hangers for gates, then less Stage 4 flow | hung level, 6 gpm              | 10 degree tilt, one corner low, 4 gpm                | \$10,100 (chemicals \$5,300, water \$4,800) | \$2,940      | 4 months      |
| 5   | Stage 2 water supply                           | 8 gpm city water               | Stage 4 overflow, pumped                             | \$23,600 (water)                            | \$5,900      | 3 months      |
| 6   | Alarm light on Stage 2                         | none                           | comes on at 700 uS/cm                                | nothing; protects quality                   | \$1,240      | \-            |
|     | **Total**                                      |                                |                                                      | **\$48,300**                                | **\$10,950** | **3 months**  |

T/F is total alkalinity divided by free alkalinity, from Floyd's titration. Savings are counted in this order, so nothing is counted twice. Fewer dumps also free about 29 hours of labor a year, which is not in the dollars.

**Water per 1,000 sq ft, step by step**

(picture: Bar chart: washer water falls from 751 to 214 gallons per 1,000 square feet, below the goal of 375)

##### Why coating quality holds

- **130 F passed everything; 120 F did not.** All 42 panels at 130 F passed water-break, adhesion was 5B, and salt spray creep was 1.6 mm or less against a 3.0 mm limit. Rejects in the three trial weeks were 1.6 to 2.0%, inside the normal range. At 120 F, tube miters and small parts failed, so we stop at 130.

- **The final rinse is no dirtier.** Tilted gates carry 41% less bath out of each stage, so 4 gpm rinses as well as 6 gpm does now. A salt balance on James's drag-out tests predicts today's Stage 2 and Stage 4 readings within 1%, so we trust it for the new settings.

- **Stage 2 will read higher, about 570 against 394 today.** That is under the chemical supplier's 1,000 limit and 800 control point. Gates carry less of it over, so about 12% less cleaner reaches the phosphate.

- **Order matters.** At 4 gpm with gates still hung level, Stage 4 would run about 395, over the supplier's 350. Hangers go in first.

- **One thing is new.** We have not run Stage 1 past T/F 1.85, or past about 1.7 at 130 F. James checks water-break panels (tube, and small parts with stamping lube) at 1.8, 2.1 and 2.4 on the first long bath. If one fails, we dump there and that becomes the dump point.

#### Considered and left out

- **Conductivity controller on Stage 4, \$3,150.** It saves only about \$1,000 a year beyond a fixed 4 gpm. That is a 3-year payback against our 2-year limit.

- **A second shut-off valve, on Stage 2, \$690.** It would save about \$460 before the shutdown, then have no water to shut off. Operators close HV-2 by hand until then.

- **Skipping the pump.** Stage 2 on 2 gpm of city water would still cut water about 61%. The pump's extra cost over that pays back in 1.1 years, so it stays in.

- **RO reject to Stage 2.** Allowed, but Stage 4 already supplies all Stage 2 needs.

#### Who does what, by when

| **When (2026)**           | **What**                                                                                                                                                                               | **Who**                   |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| Wed Apr 29                | Order valve and relay (2 weeks), pump set (5 weeks), alarm monitor (3 weeks). Start the 140 hangers in the weld shop (3 weeks).                                                        | Billy                     |
| Thu Apr 30                | Send written notice to Daniel Valdez at the City. The Permit sheet in the workbook has the flow and concentrations it must state.                                                      | Julie                     |
| Thu Apr 30                | Last calendar dump of Stage 1, so the new rule starts on a fresh bath.                                                                                                                 | Floyd                     |
| Mon May 4, 5 a.m. huddle  | **Stage 1 to 130 F. Dump on titration. Both rinse valves closed by hand at every stop**, one named operator per shift. Settings sheet goes up. Skimmer hung by May 8.                  | Floyd; Billy (skimmer)    |
| Fri May 15                | Fit the Stage 4 valve to the conveyor starter (MCC-6). Announce at the May 18 huddle. Flow stays at 6 gpm.                                                                             | Billy; Floyd              |
| May 18 to Jun 5           | Announce tilt hangers May 18, then swap bars over as they are made. All gates tilted by June 5.                                                                                        | Floyd; weld shop          |
| Mon Jun 8, huddle         | **Go-ahead check:** Stage 4 at or under 300 at 6 gpm with all gates tilted (we expect about 296). If yes, set Stage 4 to **4 gpm**. If no, go to 5 gpm and recheck how gates are hung. | James decides; Floyd sets |
| Fri Jun 12                | Confirm pump, fittings and monitor are on site.                                                                                                                                        | Billy                     |
| Late June                 | First titration dump likely due, and the quarterly Stage 3 dump. Book one truck if they line up.                                                                                       | Floyd                     |
| Jun 29 to Jul 2, shutdown | Rinse tanks empty: cut in the Stage 4 to Stage 2 line, weld the Stage 2 probe well, test with water. 2 days.                                                                           | Billy and helper          |
| Mon Jul 6, huddle         | **Start Stage 4 to Stage 2. Close HV-2.** Check pH at the adjust tank every shift for two weeks (permit range 5.5 to 10.5).                                                            | Floyd; Billy              |
| Tue Jul 21                | 24-hour composite at the manhole, all Part B items. Permit deadline is August 5. Ask the City whether it can double as our July self-monitoring sample.                                | Julie                     |
| Monthly from August       | One-page result against the table below. Review at the January capital meeting.                                                                                                        | Emeka                     |

James runs extra water-break checks for two weeks after each change.

**If the pump is late,** Billy still cuts in the fittings during shutdown. We restart on HV-2 at 3 gpm, closed by hand at stops, and still beat the 50% water goal.

**Build notes for Billy.** (1) Discharge the new line above the Stage 2 water line. The Stage 2 weir is 5 inches higher than Stage 4's, so a submerged end could siphon cleaner water back into the final rinse. (2) Leave the Stage 4 overflow to drain in place, and keep the HV-2 line as backup. (3) Give the Stage 4 valve a manual hold-open, for when the conveyor stops with parts inside.

#### How we'll know it's working

| **Measure**                                                 | **Today**   | **Expect from July** | **Act when**                         | **Then**                                                                                   |
|-------------------------------------------------------------|-------------|----------------------|--------------------------------------|--------------------------------------------------------------------------------------------|
| Water: WM-1, 2, 4 and 5 added, gal per 1,000 sq ft (weekly) | 751         | 214                  | over 250 two weeks running           | WM-2 should not move at all; if it does, HV-2 is open. Check that the Stage 4 valve shuts. |
| Cleaner pumped, gal per 1,000 sq ft                         | 0.105       | 0.077                | over 0.085, 4-week average           | Check gates are tilted.                                                                    |
| Phosphate pumped, gal per 1,000 sq ft                       | 0.158       | 0.115                | over 0.128, 4-week average           | Check gates are tilted.                                                                    |
| Stage 1 gas, therms per 1,000 sq ft                         | 3.6         | 2.6                  | over 2.9                             | Check the setpoint is still 130.                                                           |
| Stage 4 rinse, uS/cm                                        | 336         | about 336            | over 350                             | Check flow and hangers; raise to 5 gpm.                                                    |
| Coating rejects, weekly                                     | 1.5 to 2.1% | same                 | over 2.1%, or any failed water-break | Undo the latest change first, then look for the cause. James calls it.                     |

Floyd logs the same meters he does now. The 20% goal is judged on all cleaner and phosphate bought, recharges included, per 1,000 sq ft.

#### City permit

Flow to Outfall 002 falls from about 18,100 to 4,600 gal/day. The same pollutants in less water read higher, so we checked each one with no credit for a smaller load. Phosphorus could reach 37 mg/L (we expect about 25) against 50. Zinc could reach 1.0 against a monthly 1.48. The other metals stay far below their limits. The May steps cut flow by only about 18%, so they can start inside the 30-day notice period. The June 8 step falls after it.

**Oil and grease is the one to watch.** It was 8.3 mg/L in January. Near the end of a long bath it could reach roughly 75 to 85 against a limit of 100. That is why the skimmer is in the plan, and why Julie takes one extra oil and grease sample when the first bath after July 6 passes T/F 2.3. If it is over 75, we dump earlier.

#### What we assumed

- **Conveyor stops: 10 a day.** Nobody has counted. At 20 a day the water cut is still 69%.

- **140 hangers cover every gate bar in use.** If gates get only two-thirds of the tested benefit, chemicals still fall just over 20%.

- **Stage 1 dumps: about 7 a year.** The titration trend alone says 5.6. We allowed for soil building faster once gates carry less out.

- **Orders placed in May and June can draw on the FY27 \$18,000.** Kathleen to confirm before orders go out on April 29.

- Not in the totals: pump electricity, the lab bill for the extra samples, and savings before July 1.

LINE 2 WASHER SETTINGS

**Use each new setting from its start date. Until then, keep the old one.**

[TABLE]

**At every break, lunch, color change and stoppage**

- **From May 4:** close HV-2 and HV-4 by hand once the washer is empty. Open them when parts go back in.

- **From May 18:** HV-4 stays open, its valve does the job. HV-2 is still closed by hand until shutdown.

- **Conveyor stopped more than 10 minutes with parts inside:** hold the Stage 4 valve open, at least 2 gpm, until they are out.

- Run the belt skimmer on Stage 1 during breaks.

**Never**

- **Never** send Stage 2 water to Stage 4, or Stage 5 water to any other stage.

- **Never** put RO reject in Stage 1, 3 or 4.

- **Never** drain a spent Stage 1 or Stage 3 bath to the sewer. It goes to the haul tote.

Settings: Floyd. Quality: James. Repairs: Billy.
