# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Annex\_costume\_shop\_electrical\_estimate.xlsx

[Open the file](output/Annex_costume_shop_electrical_estimate.xlsx) · Excel workbook, 262 KB

**Sheet: Summary**

| Tubbs Street Annex, costume shop electrical: budget estimate |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Project ELO-26-118. FE-07 rev. 5. For Finance Committee, November 17, 2026. Preliminary, before bid drawings. |   |   |   |   |   |   |
| FE-07 step | Line | Phase 1: opening | Phase 2: steamer | Phase 3: cutter, printer | Alternate: EMB-2 | Total |
| 1 | Quoted gear | 22075 | 0 | 0 | 0 | 22075 |
| 1 | Unit book material | 33161.1 | 2251.28 | 852.786 | 46.3 | 36311.4 |
| 1 | 5% on unit book material | 1658.05 | 112.564 | 42.6393 | 2.315 | 1815.57 |
| 2 | Sales tax, 8.625% | 4907.12 | 203.882 | 77.2305 | 4.193 | 5192.42 |
| 3 | Contractor markup, 12% | 7416.15 | 308.128 | 116.719 | 6.337 | 7847.33 |
| 4 | Field hours, with height factor | 476.262 | 22.5375 | 10.3728 | 2.3241 | 511.496 |
| 4 | 10% layout, handling, testing, hours | 47.6262 | 2.2538 | 1.0373 | 0.2324 | 51.1496 |
| 4 | Labor at composite rate | 85262.7 | 4034.78 | 1856.99 | 416.072 | 91570.6 |
| 5 | MDP shutdown, one Sunday | 4768 | 0 | 0 | 0 | 4768 |
| 6 | Rentals and coring, with 5% | 3081.75 | 719.25 | 719.25 | 0 | 4520.25 |
| 7 | Permit and inspection | 4200 | 0 | 0 | 0 | 4200 |
|   | Subtotal, steps 1 to 7 | 166530 | 7629.89 | 3665.62 | 475.217 | 178301 |
| 8 | Contingency, 15% | 24979.5 | 1144.48 | 549.843 | 71.2826 | 26745.1 |
| 9 | Facilities administration, 4% | 7660.37 | 350.975 | 168.618 | 21.86 | 8201.83 |
|   | Total before rounding | 199170 | 9125.34 | 4384.08 | 568.36 | 213247 |
| 10 | BUDGET, rounded to \$500 | 199000 | 9000 | 4500 | 500 | 213000 |
|   | Hours are shown for checking and are not added to dollars. The grand total is rounded once, so it can differ from the sum of rounded phases by \$500. |   |   |   |   |   |
| Against the capital plan |   |   |   |   |   |   |
|   | Capital plan, electrical | 160000 |   |   |   |   |
|   | Phase 1 over the plan | 39000 |   |   |   |   |
|   | Everything on the list, over the plan | 53000 |   |   |   |   |
|   | Phase 1 with no contingency at all | 173191 |   |   |   |   |
| Long-lead release, if the Committee will not approve Phase 1 whole |   |   |   |   |   |   |
|   | Gear with tax and markup, Phase 1 | 26856.4 | T-1, CP-1, HP-1, both MDP breakers, freight. Part of Phase 1, not extra |   |   |   |
|   | Same, rounded up | 27000 |   |   |   |   |
|   | T-1 arrives if ordered November 18 | 2027-02-12 |   |   |   |   |
|   | T-1 arrives if ordered December 16 | 2027-03-12 | Misses March 1 |   |   |   |
| Service answer (400 A main) |   |   |   |   |   |   |
|   | Highest phase, opening, A | 374.01 | Fits |   |   |   |
|   | Highest phase, everything, lockout in place, A | 390.904 | Fits |   |   |   |
|   | Highest phase, everything, no lockout, A | 449.793 | Does not fit |   |   |   |
|   | Transformer T-1 loaded, everything with lockout | 0.7095 |   |   |   |   |
| Checks |   |   |   |   |   |   |
|   | One Sunday covers the MDP work | OK |   |   |   |   |
|   | Panel schedule ties to service load | OK |   |   |   |   |
|   | Takeoff material ties to Summary | OK |   |   |   |   |
|   | Takeoff field hours tie to Summary | OK |   |   |   |   |

**Sheet: Basis**

| Basis, assumptions and exclusions |   |
|---|---|
| Read this before pricing against the number. |   |
| Design |   |
| Supply voltage | The building is 240 V delta with a high leg on B (208 V to ground). The logger agrees: L2 reads 208 V to neutral. New 120 V circuits come from a new transformer (T-1) and never from the B phase. |
| What goes on 208Y/120 V (CP-1) | Both kettles, steamer, cutter and all 120 V loads. Kettles and steamer are fixed 208 V. The cutter needs a grounded wye or its warranty is void. |
| What goes on 240 V (HP-1) | BL-1 (9 kW instead of 12 kW on 208 V), PR-1 (75% heat on 208 V, the likely Harrison Street problem), AC-1 (230 V motor), and VP-1, EF-1, MAU-1, WE-1, PRN-1, which accept either. This keeps load off T-1. |
| Lockout | DT-1, a double-throw switch by the dye room door, feeds DK-2 or ST-1 but never both. Opal's 11/9 email accepts choosing between them. It also leaves DK-1 free when the steamer is on. |
| Existing load | CEC 220.87, 35 days of 15-minute averages. Dock heaters were off, so they are added. |
| Code basis | 2025 California Electrical Code (2023 NEC) with San Francisco amendments, assumed in force at permit. |
| HP-1 location | 109, not 101. The feeder length holds fault current under the 10 kAIC breakers, and 109 has three of its loads. |
| Dye room | PVC Schedule 80, fiberglass boxes, NEMA 4X nonmetallic switches and nonmetallic whips. Five cores through the west wall, one for ST-1 capped for June. |
| Quantities |   |
| Where they come from | Runs: measured on the DXF, square to the building, at 14 ft 6 in. See Routes. Counts: equipment list rev. 4 and its receptacle tab. Remark column on Takeoff gives the source of each line. |
| Allowances, not measured | 25 ft of MC per convenience receptacle. 12 h demolition and tracing. 15 trapeze hangers. 2 h steamer tie-in. 1 h EMB-2 tie-in. |
| FE-07 readings | Height factor is applied to conduit, fittings, boxes, hangers, sleeves and wire above 12 ft, not to devices or pendants. Freight is taxed with the gear. MDP breaker labor and MDP terminations are in the shutdown line only. Permit allowance is carried once, in Phase 1. |
| Added, not on Opal's list | One receptacle on the roof at MAU-1, required near rooftop heating equipment (CEC 210.63). |
| Phases |   |
| Phase 1 | Everything except ST-1, CUT-1, PRN-1 and EMB-2. Includes DT-1 and the capped steamer core. |
| Phase 2 | ST-1. Arrives June 14, 2027. Assumes the Phase 1 permit is kept open. |
| Phase 3 | CUT-1 and PRN-1. Grant money from July 1, 2027. Priced at FY27 rates, which end June 30, 2027. Ask whether the grant can pay for the hookup. |
| Alternate EMB-2 | Wish list, fall 2027. Priced because it is on the list. It shares the EMB-1 circuit and is already in the load numbers. |
| Not in the number |   |
| Pipe lagging | The abandoned heating pipe on the north wall and in 106 may have asbestos lagging, torn near 103. No sampling, removal or encapsulation is priced, and nobody has quoted it. Sample before work in 103 to 106. New mains stay about 24 ft away; only the WO-1, WO-2, KT-1 and sink-side receptacles come … |
| New service | Not needed. If it were: 14 to 18 months, and the last comparable job cost about \$310,000 in 2023. |
| By others | Stamped drawings (permit review may ask), patching and painting, roof flashing and curbs, gas, water and compressed air, mechanical controls beyond the EF-1/MAU-1 interlock, fire alarm, data. |
| Harrison Street | Disconnecting, moving and setting equipment is not priced. |
| Lighting | No new lighting. Existing dye room lights have not been checked for hose-down and steam, and their conduit may be the rusted pipe in the site notes. |
| To confirm |   |
| Utility | Available fault current at the MDP. File the load sheet. The planner said no new application fee if the main stays 400 A. |
| Patrick | Gear dimensions on the 101 east wall, coordination between the 400 A main and the 350 A feeder, starters (AC-1, VP-1, EF-1, MAU-1 may arrive with their own, which would be a credit), and 240 V starter coils, since HP-1 has no neutral. |
| Opal | Wall locations for convenience receptacles. That WE-1's drive is happy on a high-leg 240 V supply; it has been on 208 V. |

**Sheet: Loads**

| Connected load, every item on equipment list rev. 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Phase: 1 = opening, 2 = steamer (June), 3 = cutter and printer (July), 4 = EMB-2 (wish list). kVA is at the voltage the item will actually see. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Item | Room | List volts / ph | Fed from | Supply V | Supply ph | Amps | Watts | kVA | Phase | Continuous (1 = yes) | Cont. kVA | Motor (1 = yes) | Basis |
| DK-1 | Dye kettle 20 gal | 112 | 208 / 3 | CP-1 | 208 | 3 | 33.3087 | 12000 | 12 | 1 | 0 | 0 | 0 | Cut sheet 12.0 kW. 40 min heat-up, then cycles at 30% |
| DK-2 | Dye kettle 60 gal | 112 | 208 / 3 | CP-1 | 208 | 3 | 66.6173 | 24000 | 24 | 1 | 0 | 0 | 0 | Cut sheet 24.0 kW. 62 min heat-up, then cycles at 30% |
| ST-1 | Textile steamer | 112 | 208 / 3 | CP-1 | 208 | 3 | 66.6173 | 24000 | 24 | 2 | 0 | 0 | 0 | Cut sheet 24.0 kW. 25 min warm-up, then cycles. Locked out against DK-2 |
| EF-1 | Dye exhaust fan 3 HP | 112 roof | 230 / 3 | HP-1 | 240 | 3 | 9.6 | 3990.65 | 3.9906 | 1 | 0 | 0 | 1 | CEC Table 430.250 |
| MAU-1 | Make-up air unit 2 HP | 112 roof | 230 / 3 | HP-1 | 240 | 3 | 6.8 | 2826.71 | 2.8267 | 1 | 0 | 0 | 1 | CEC Table 430.250 |
| WE-1 | Washer-extractor | 111 | 240 / 3 | HP-1 | 240 | 3 | 10 | 4156.92 | 4.1569 | 1 | 0 | 0 | 0 | Cut sheet full load amps |
| DR-1 | Tumble dryer, gas | 111 | 120 / 1 | CP-1 | 120 | 1 | 9.8 | 1176 | 1.176 | 1 | 0 | 0 | 0 | List |
| BL-1 | Steam generator | 109 | 240 / 3 | HP-1 | 240 | 3 | 28.8675 | 12000 | 12 | 1 | 0 | 0 | 0 | Cut sheet 12.0 kW at 240 V. Cycles, 65% duty with six irons |
| AC-1 | Air compressor 5 HP | 109 | 230 / 3 | HP-1 | 240 | 3 | 15.2 | 6318.52 | 6.3185 | 1 | 0 | 0 | 1 | CEC Table 430.250 |
| VP-1 | Vacuum unit 2 HP | 109 | 230 / 3 | HP-1 | 240 | 3 | 6.8 | 2826.71 | 2.8267 | 1 | 0 | 0 | 1 | CEC Table 430.250 |
| IR-1 | Pressing station | 110 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 1 | 1 | 0 | List. All six going all day |
| IR-2 | Pressing station | 110 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 1 | 1 | 0 | List. All six going all day |
| IR-3 | Pressing station | 110 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 1 | 1 | 0 | List. All six going all day |
| IR-4 | Pressing station | 110 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 1 | 1 | 0 | List. All six going all day |
| IR-5 | Pressing station | 110 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 1 | 1 | 0 | List. All six going all day |
| IR-6 | Pressing station | 110 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 1 | 1 | 0 | List. All six going all day |
| TB-1 | Sewing table, 4 x 500 W | 107 | 120 / 1 | CP-1 | 120 | 1 | 16.6667 | 2000 | 2 | 1 | 1 | 2 | 0 | List. All 24 machines 8:30 to 6 |
| TB-2 | Sewing table, 4 x 500 W | 107 | 120 / 1 | CP-1 | 120 | 1 | 16.6667 | 2000 | 2 | 1 | 1 | 2 | 0 | List. All 24 machines 8:30 to 6 |
| TB-3 | Sewing table, 4 x 500 W | 107 | 120 / 1 | CP-1 | 120 | 1 | 16.6667 | 2000 | 2 | 1 | 1 | 2 | 0 | List. All 24 machines 8:30 to 6 |
| TB-4 | Sewing table, 4 x 500 W | 107 | 120 / 1 | CP-1 | 120 | 1 | 16.6667 | 2000 | 2 | 1 | 1 | 2 | 0 | List. All 24 machines 8:30 to 6 |
| TB-5 | Sewing table, 4 x 500 W | 107 | 120 / 1 | CP-1 | 120 | 1 | 16.6667 | 2000 | 2 | 1 | 1 | 2 | 0 | List. All 24 machines 8:30 to 6 |
| TB-6 | Sewing table, 4 x 500 W | 107 | 120 / 1 | CP-1 | 120 | 1 | 16.6667 | 2000 | 2 | 1 | 1 | 2 | 0 | List. All 24 machines 8:30 to 6 |
| EMB-1 | Embroidery machine | 107 | 120 / 1 | CP-1 | 120 | 1 | 7.5 | 900 | 0.9 | 1 | 1 | 0.9 | 0 | List |
| EMB-2 | Embroidery machine, second | 107 | 120 / 1 | CP-1 | 120 | 1 | 7.5 | 900 | 0.9 | 4 | 1 | 0.9 | 0 | List. Wish list |
| CUT-1 | Automated cutter | 103 | 208 / 3 | CP-1 | 208 | 3 | 16 | 5764.27 | 5.7643 | 3 | 0 | 0 | 0 | Cut sheet 16 A per line. Needs a 208Y/120 V wye supply |
| PRN-1 | Textile printer | 103 | 208 / 1 | HP-1 | 240 | 1 | 11.2667 | 2704 | 2.704 | 3 | 0 | 0 | 0 | Cut sheet 13 A at 208 V = 2,704 VA. Rated 200 to 240 V |
| WO-1 | Wig oven | 106 | 120 / 1 | CP-1 | 120 | 1 | 12.5 | 1500 | 1.5 | 1 | 0 | 0 | 0 | List. Both on before a wig call |
| WO-2 | Wig oven | 106 | 120 / 1 | CP-1 | 120 | 1 | 12.5 | 1500 | 1.5 | 1 | 0 | 0 | 0 | List. Both on before a wig call |
| WD-1 | Hood dryer | 106 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 0 | 0 | 0 | List. All four on before a wig call |
| WD-2 | Hood dryer | 106 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 0 | 0 | 0 | List. All four on before a wig call |
| WD-3 | Hood dryer | 106 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 0 | 0 | 0 | List. All four on before a wig call |
| WD-4 | Hood dryer | 106 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 0 | 0 | 0 | List. All four on before a wig call |
| HPL-1 | Hot plate | 108 | 120 / 1 | CP-1 | 120 | 1 | 12.5 | 1500 | 1.5 | 1 | 0 | 0 | 0 | List. On and off all day |
| HPL-2 | Hot plate | 108 | 120 / 1 | CP-1 | 120 | 1 | 12.5 | 1500 | 1.5 | 1 | 0 | 0 | 0 | List. On and off all day |
| PR-1 | Heat press | 108 | 240 / 1 | HP-1 | 240 | 1 | 15 | 3600 | 3.6 | 1 | 0 | 0 | 0 | Cut sheet 3,600 W at 240 V |
| KT-1 | Microwave | 105 | 120 / 1 | CP-1 | 120 | 1 | 11.6667 | 1400 | 1.4 | 1 | 0 | 0 | 0 | List |
| KT-2 | Refrigerator and coffee | 105 | 120 / 1 | CP-1 | 120 | 1 | 8.3333 | 1000 | 1 | 1 | 0 | 0 | 0 | List |
| REC | Receptacles, 25 + 1 on roof | all | 120 / 1 | CP-1 | 120 | 1 | 39 | 4680 | 4.68 | 1 | 0 | 0 | 0 | 180 VA per duplex, CEC 220.14(I) |
| Totals, kVA connected by panel and phase |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel |   |   | Phase 1 | Phase 2 | Phase 3 | EMB-2 | All |   |   |   |   |   |   |   |
| CP-1 |   |   | 73.156 | 24 | 5.7643 | 0.9 | 103.82 |   |   |   |   |   |   |   |
| HP-1 |   |   | 35.7195 | 0 | 2.704 | 0 | 38.4235 |   |   |   |   |   |   |   |
| No demand factor is taken on receptacles or machines, because Opal's email says they all run together in a build. The only load not added is the smaller side of the DK-2 / ST-1 lockout. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Service**

| Can the existing 400 A service carry it? |   |   |   |   |   |
|---|---|---|---|---|---|
| Amps at 240 V, per phase. Method: CEC 220.87 (35 days of logger data x 125%) plus new load, checked against the 80% rated main. |   |   |   |   |   |
| A. Existing load |   |   |   |   |   |
| Item | A | B (high leg) | C |   | Basis |
| Highest 15-min average, 10/5 to 11/8 | 45.6 | 18.1 | 48.2 |   | L1/L2/L3 average columns. The max\_A columns are motor starting inrush (up to 131.6 A) and are not used. |
| Times 125% | 57 | 22.625 | 60.25 |   | CEC 220.87 |
| Dock heaters UH-1 and UH-2, kW | 10 |   |   |   | 2 x 5 kW, 3 ph. Off during logging, on from Thanksgiving to April, so added here |
| Dock heaters x 125% | 30.0703 | 30.0703 | 30.0703 |   | Treated as continuous |
| Existing load for this test | 87.0703 | 52.6953 | 90.3203 |   |   |
| Logger days | 35 |   |   |   | 30 days minimum |
| Main breaker, A | 400 |   |   |   | 80% rated: 125% of continuous + 100% of the rest must not exceed 400 A |
| T-1 losses, % of load | 0.02 |   |   |   | Allowance for a 2016-efficiency 112.5 kVA unit |
| B. New load by scenario |   |   |   |   |   |
| Line | 1  Opening, March 1 | 2  Steamer added, lockout in place | 3  Everything on the list, lockout in place | 4  Everything on the list, NO lockout | Basis |
| CP-1 connected, kVA | 73.156 | 97.156 | 103.82 | 103.82 | Loads sheet |
| Less lockout: smaller of DK-2 and ST-1, kVA | 0 | -24 | -24 | 0 | They cannot run together with DT-1 |
| CP-1 demand, kVA | 73.156 | 73.156 | 79.8203 | 103.82 |   |
| 25% adder on continuous load, kVA | 4.725 | 4.725 | 4.95 | 4.95 | Sewing, pressing, embroidery run over 3 hours. Kettles and steamer reach full draw for about an hour or less, then cycle |
| T-1 losses, kVA | 1.4631 | 1.4631 | 1.5964 | 2.0764 |   |
| T-1 at 240 V, A per phase | 190.872 | 190.872 | 207.766 | 266.656 | Balanced across phases, see Panels |
| HP-1 three-phase load, A | 77.2675 | 77.2675 | 77.2675 | 77.2675 | BL-1, AC-1, VP-1, EF-1, MAU-1, WE-1 |
| HP-1 25% of largest motor (AC-1), A | 3.8 | 3.8 | 3.8 | 3.8 | CEC 430.24 |
| PR-1 on phases A-B, A | 15 | 15 | 15 | 15 | Two lines of a single-phase load, added straight (conservative) |
| PRN-1 on phases B-C, A | 0 | 0 | 11.2667 | 11.2667 | Same |
| Phase A total with existing | 374.01 | 374.01 | 390.904 | 449.793 |   |
| Phase B total with existing | 339.635 | 339.635 | 367.795 | 426.685 |   |
| Phase C total with existing | 362.26 | 362.26 | 390.42 | 449.31 |   |
| Highest phase, A | 374.01 | 374.01 | 390.904 | 449.793 |   |
| Left on the 400 A main, A | 25.9899 | 25.9899 | 9.0962 | -49.7935 |   |
| Percent of main | 0.935 | 0.935 | 0.9773 | 1.1245 |   |
| Result | Fits | Fits | Fits | Does not fit |   |
| Same test without the 25% continuous adder, A | 362.644 | 362.644 | 378.996 | 437.886 | CEC Article 220 demand only |
| T-1 loading, % of 112.5 kVA | 0.6503 | 0.6503 | 0.7095 | 0.9228 | Demand kVA / 112.5 |
| What this rests on |   |   |   |   |   |
| The lockout is a physical double-throw switch (DT-1). It can feed DK-2 or ST-1, never both. CEC 220.60 lets the smaller load drop out only because they cannot run together. |   |   |   |   |   |
| Kettles, steamer and BL-1 are counted at 100%, not 125%, at the main. Full draw does not last 3 hours per the cut sheets. Their own branch circuits are sized at 125%. |   |   |   |   |   |
| If the inspector wants heat-type loads at 125% at the main too, scenario 3 goes over 400 A by the amount in B43. The fix is to interlock the dock heaters (30 A) with the kettles. |   |   |   |   |   |
| After scenario 3 the service is full. Any other large load needs something else taken off, or a new service. |   |   |   |   |   |
| Stress test: scenario 3 with DK-1, DK-2 and BL-1 also at 125%, A over 400 | 19.7713 |   |   |   |   |
| Same, with dock heaters locked out, A over (negative = fits) | -10.2991 |   |   |   |   |

**Sheet: Gear**

| Gear sizing: transformer, feeders and fault current |   |   |   |   |   |
|---|---|---|---|---|---|
| Conductor ampacity from CEC Table 310.16, copper, 75 C. |   |   |   |   |   |
| Check | Value | Unit | Limit / choice | Result | Basis |
| T-1 design load, scenario 3 | 79.8203 | kVA | 112.5 | OK | CP-1 demand with the lockout |
| 75 kVA unit, percent loaded at full build-out | 1.0643 |   | 100% | Too small | Rejected |
| 75 kVA unit, percent loaded at opening | 0.9754 |   | 100% | Nearly full | It would carry opening day with almost nothing left for July |
| T-1 primary full-load current | 270.633 | A |   |   |   |
| T-1 primary breaker, % of full-load current | 1.2933 |   | 250% max with secondary protection | OK | 350 A trip, MDP position 4. CEC Table 450.3(B) |
| T-1 primary conductors, 500 kcmil | 380 | A | 350 A breaker | OK | 3-500 kcmil + #3 ground, 3 in EMT |
| T-1 secondary full-load current | 312.269 | A |   |   |   |
| CP-1 main breaker, % of secondary full-load current | 1.1208 |   | 125% max | OK | 350 A trip |
| CP-1 demand with 25% continuous adder | 235.299 | A | 350 A main | OK | Scenario 3 |
| T-1 secondary conductors, 500 kcmil | 380 | A | 350 A main | OK | 4-500 kcmil, 8 ft. CEC 240.21(C)(6), under 25 ft. Bonding jumper and electrode conductor 1/0 Cu |
| HP-1 demand, highest phase | 107.334 | A | 150 A breaker | OK | 150 A trip, MDP position 5 |
| HP-1 feeder, 1/0 | 150 | A | 150 A breaker | OK | 3-1/0 + #6 ground, 1-1/2 in EMT |
| Fault current at CP-1, worst case | 8.2339 | kA | 10 kAIC breakers | OK | T-1 at 4.1% Z less 7.5% tolerance, unlimited source |
| Fault current at HP-1, if MDP sees its full 22 kA rating | 8.8728 | kA | 10 kAIC breakers | OK | Point-to-point, 1/0 Cu in steel, C = 8,925. This is why HP-1 is in 109 and not next to the MDP |
| Utility fault current at the MDP has not been confirmed. Ask for it with the load sheet and recheck lines 17 and 18 and the 22 kAIC gear. |   |   |   |   |   |

**Sheet: Circuits**

| Branch circuit schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copper THHN/THWN-2 at 75 C ampacity. Heating equipment and continuous loads at 125%. Voltage drop uses the measured route and is from the panel only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Panel | Volts | Ph | Load, A | Factor | Minimum ampacity | Breaker | Poles | Wire | Wire ampacity | Raceway | At the load | One way, ft | Ohm per 1,000 ft | Voltage drop |
| DK-1 | CP-1 | 208 | 3 | 33.3087 | 1.25 | 41.6358 | 45 | 3 | #8 | 50 | 3/4 in EMT, PVC Sch 80 in 112 | 60 A NEMA 4X switch, nonmetallic whip | 127.75 | 0.778 | 0.0276 |
| DT-1 to DK-2 | CP-1 | 208 | 3 | 66.6173 | 1.25 | 83.2717 | 90 | 3 | #3 | 100 | 1-1/4 in EMT, PVC Sch 80 in 112 | DT-1, then 100 A NEMA 4X switch | 157.75 | 0.245 | 0.0214 |
| DT-1 to ST-1 | CP-1 | 208 | 3 | 66.6173 | 1.25 | 83.2717 | 90 | 3 | #3 | 100 | 1-1/4 in EMT, PVC Sch 80 in 112 | DT-1, then 100 A NEMA 4X switch | 188.75 | 0.245 | 0.0257 |
| CUT-1 | CP-1 | 208 | 3 | 16 | 1.25 | 20 | 20 | 3 | #10 | 30 | 3/4 in EMT, with neutral | 30 A 3P5W locking | 35.25 | 1.24 | 0.0058 |
| TB, each of 12 | CP-1 | 120 | 1 | 8.3333 | 1.25 | 10.4167 | 20 | 1 | #12 | 20 | 3/4 in EMT, then MC | Pendant, 2 duplex | 94.9167 | 1.98 | 0.0261 |
| IR, each of 6 | CP-1 | 120 | 1 | 8.3333 | 1.25 | 10.4167 | 20 | 1 | #12 | 20 | 3/4 in EMT, then MC | Pendant, 2 duplex | 105.417 | 1.98 | 0.029 |
| EMB-1 and EMB-2 | CP-1 | 120 | 1 | 15 | 1.25 | 18.75 | 20 | 1 | #10 | 30 | 3/4 in EMT, then MC | Duplex each | 102.167 | 1.24 | 0.0317 |
| WO, each of 2 | CP-1 | 120 | 1 | 12.5 | 1 | 12.5 | 20 | 1 | #10 | 30 | 3/4 in EMT, then MC | Duplex, 44 in | 129.383 | 1.24 | 0.0334 |
| WD, pair, each of 2 | CP-1 | 120 | 1 | 16.6667 | 1 | 16.6667 | 20 | 1 | #10 | 30 | 3/4 in EMT, then MC | Pendant, 2 duplex | 124.667 | 1.24 | 0.0429 |
| HPL, each of 2 | CP-1 | 120 | 1 | 12.5 | 1 | 12.5 | 20 | 1 | #10 | 30 | 3/4 in EMT, then MC | Duplex, 44 in | 137.8 | 1.24 | 0.0356 |
| KT-1 | CP-1 | 120 | 1 | 11.6667 | 1 | 11.6667 | 20 | 1 | #10 | 30 | 3/4 in EMT, then MC | GFCI duplex | 109.633 | 1.24 | 0.0264 |
| KT-2 | CP-1 | 120 | 1 | 8.3333 | 1 | 8.3333 | 20 | 1 | #10 | 30 | 3/4 in EMT, then MC | GFCI duplex | 109.633 | 1.24 | 0.0189 |
| DR-1 | CP-1 | 120 | 1 | 9.8 | 1 | 9.8 | 20 | 1 | #10 | 30 | 3/4 in EMT, then MC | GFCI duplex | 141.05 | 1.24 | 0.0286 |
| BL-1 | HP-1 | 240 | 3 | 28.8675 | 1.25 | 36.0844 | 40 | 3 | #8 | 50 | 3/4 in EMT | 60 A switch | 45.5 | 0.778 | 0.0074 |
| AC-1 | HP-1 | 240 | 3 | 15.2 | 1.25 | 19 | 35 | 3 | #10 | 30 | 3/4 in EMT | Size 1 starter | 40.6667 | 1.24 | 0.0055 |
| VP-1 | HP-1 | 240 | 3 | 6.8 | 1.25 | 8.5 | 15 | 3 | #12 | 20 | 3/4 in EMT | Size 0 starter | 34.6667 | 1.98 | 0.0034 |
| WE-1 | HP-1 | 240 | 3 | 10 | 1.25 | 12.5 | 20 | 3 | #12 | 20 | 3/4 in EMT | 30 A toggle | 87.75 | 1.98 | 0.0125 |
| EF-1 | HP-1 | 240 | 3 | 9.6 | 1.25 | 12 | 20 | 3 | #12 | 20 | 3/4 in EMT, PVC in 112 | Size 0 starter, NEMA 3R switch on roof | 114.75 | 1.98 | 0.0157 |
| MAU-1 | HP-1 | 240 | 3 | 6.8 | 1.25 | 8.5 | 15 | 3 | #12 | 20 | 3/4 in EMT, PVC in 112 | Size 0 starter, NEMA 3R switch on roof | 110.75 | 1.98 | 0.0108 |
| PR-1 | HP-1 | 240 | 1 | 15 | 1.25 | 18.75 | 20 | 2 | #10 | 30 | 3/4 in EMT | 6-20R | 117.467 | 1.24 | 0.0182 |
| PRN-1 | HP-1 | 240 | 1 | 11.2667 | 1.25 | 14.0833 | 20 | 2 | #12 | 20 | MC | 6-20R | 83.5 | 1.98 | 0.0155 |
| R-1 to R-4 | CP-1 | 120 | 1 |   |   |   | 20 | 1 | #12 / #10 |   |   |   |   |   |   |
| Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every wire carries its minimum ampacity |   |   |   | OK |   |   |   |   |   |   |   |   |   |   |   |
| Every breaker is at or above minimum |   |   |   | OK |   |   |   |   |   |   |   |   |   |   |   |
| Largest voltage drop |   |   |   | 0.0429 |   |   |   |   |   |   |   |   |   |   |   |
| Up to 4 circuits per pipe with separate neutrals: 8 current-carrying conductors at 70% of 30 A (90 C) = 21 A for #12. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Panels**

| Panel schedules, new |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| kVA per phase. Multi-pole loads are split evenly over their poles. |   |   |   |   |   |   |   |   |   |
| CP-1   208Y/120 V, 3 ph, 4 W, 400 A bus, 350 A main, 101 east wall |   |   |   |   |   |   |   |   |   |
| Fed from T-1. All loads at full build-out. One space left |   |   |   |   |   |   |   |   |   |
| Ckt | Ph | Breaker | Load | kVA | kVA | Load | Breaker | Ph | Ckt |
| 1 | A | 3P 45 | DK-1 | 4 | 1.9214 | CUT-1 (Phase 3) | 3P 20 | A | 2 |
| 3 | B |   | " | 4 | 1.9214 | " |   | B | 4 |
| 5 | C |   | " | 4 | 1.9214 | " |   | C | 6 |
| 7 | A | 3P 90 | DT-1: DK-2 or ST-1 | 8 | 2 | WD-1, WD-2 | 1P 20 | A | 8 |
| 9 | B |   | " | 8 | 2 | WD-3, WD-4 | 1P 20 | B | 10 |
| 11 | C |   | " | 8 | 1.8 | EMB-1 (EMB-2 later) | 1P 20 | C | 12 |
| 13 | A | 1P 20 | WO-1 | 1.5 | 1.5 | HPL-1 | 1P 20 | A | 14 |
| 15 | B | 1P 20 | WO-2 | 1.5 | 1.5 | HPL-2 | 1P 20 | B | 16 |
| 17 | C | 1P 20 | R-3: 107, 110, 111 (8) | 1.44 | 1 | KT-2 | 1P 20 | C | 18 |
| 19 | A | 1P 20 | KT-1 | 1.4 | 1.44 | R-1: 103, 104, 105 (8) | 1P 20 | A | 20 |
| 21 | B | 1P 20 | DR-1 | 1.176 | 0.72 | R-4: 112, roof (4) | 1P 20 | B | 22 |
| 23 | C | 1P 20 | R-2: 106, 108 (6) | 1.08 | 1 | TB-2a | 1P 20 | C | 24 |
| 25 | A | 1P 20 | TB-1a | 1 | 1 | TB-2b | 1P 20 | A | 26 |
| 27 | B | 1P 20 | TB-1b | 1 | 1 | TB-3a | 1P 20 | B | 28 |
| 29 | C | 1P 20 | TB-3b | 1 | 1 | TB-5a | 1P 20 | C | 30 |
| 31 | A | 1P 20 | TB-4a | 1 | 1 | TB-5b | 1P 20 | A | 32 |
| 33 | B | 1P 20 | TB-4b | 1 | 1 | TB-6a | 1P 20 | B | 34 |
| 35 | C | 1P 20 | TB-6b | 1 | 1 | IR-4 | 1P 20 | C | 36 |
| 37 | A | 1P 20 | IR-1 | 1 |   | Space |   | A | 38 |
| 39 | B | 1P 20 | IR-2 | 1 | 1 | IR-3 | 1P 20 | B | 40 |
| 41 | C | 1P 20 | IR-5 | 1 | 1 | IR-6 | 1P 20 | C | 42 |
|   |   |   | Phase A | 26.7614 | 0.0079 | highest phase over average |   |   |   |
|   |   |   | Phase B | 26.8174 |   |   |   |   |   |
|   |   |   | Phase C | 26.2414 |   |   |   |   |   |
|   |   |   | Total | 79.8203 | Ties to Service scenario 3 |   |   |   |   |
| HP-1   240 V delta, 3 ph, 3 W, 225 A lugs, 109 north wall |   |   |   |   |   |   |   |   |   |
| Fed from MDP position 5 at 150 A. \* B phase is the high leg, 208 V to ground. Mark it orange and label the panel. No 120 V loads here |   |   |   |   |   |   |   |   |   |
| Ckt | Ph | Breaker | Load | kVA | kVA | Load | Breaker | Ph | Ckt |
| 1 | A | 3P 40 | BL-1 | 4 | 2.1062 | AC-1 | 3P 35 | A | 2 |
| 3 | B \* |   | " | 4 | 2.1062 | " |   | B \* | 4 |
| 5 | C |   | " | 4 | 2.1062 | " |   | C | 6 |
| 7 | A | 3P 15 | VP-1 | 0.9422 | 1.3856 | WE-1 | 3P 20 | A | 8 |
| 9 | B \* |   | " | 0.9422 | 1.3856 | " |   | B \* | 10 |
| 11 | C |   | " | 0.9422 | 1.3856 | " |   | C | 12 |
| 13 | A | 3P 20 | EF-1 | 1.3302 | 0.9422 | MAU-1 | 3P 15 | A | 14 |
| 15 | B \* |   | " | 1.3302 | 0.9422 | " |   | B \* | 16 |
| 17 | C |   | " | 1.3302 | 0.9422 | " |   | C | 18 |
| 19 | A | 2P 20 straight 240 V | PR-1 (A-B) | 1.8 |   | Space |   | A | 20 |
| 21 | B \* |   | " | 1.8 | 1.352 | PRN-1 (B-C, Phase 3) | 2P 20 straight 240 V | B \* | 22 |
| 23 | C |   | Space |   | 1.352 | " |   | C | 24 |
| 25 | A |   | Space |   |   | Space |   | A | 26 |
| 27 | B \* |   | Space |   |   | Space |   | B \* | 28 |
| 29 | C |   | Space |   |   | Space |   | C | 30 |
|   |   |   | Phase A | 12.5065 |   |   |   |   |   |
|   |   |   | Phase B | 13.8585 |   |   |   |   |   |
|   |   |   | Phase C | 12.0585 |   |   |   |   |   |
|   |   |   | Total | 38.4235 |   |   |   |   |   |

**Sheet: Routes**

| Route measurements, from the DXF |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X and Y in inches from the southwest inside reference corner (DXF 0,0). Runs are square to the building. Edit a coordinate and the takeoff follows. "Each" is one run; "Runs" is how many alike. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Phase | From | To | Raceway | X1 | Y1 | X2 | Y2 | X3 | Y3 | X4 | Y4 | X5 | Y5 | X6 |
| F1 | 1 | MDP pos. 4 | T-1 primary | 3 in EMT | 70 | 944 | 70 | 905 | 170 | 905 | 170 | 866 |   |   |   |
| F3 | 1 | MDP pos. 5 | HP-1 in 109 | 1-1/2 in EMT | 58 | 944 | 58 | 824 | 122 | 824 | 122 | 300 | 210 | 300 | 210 |
| C1a | 1 | CP-1 | Dye room west wall (DK-1) | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 895 | 660 | 895 | 366 | 912 |
| C1b | 1 | Dye room west wall | DK-1 disconnect | 3/4 in PVC Sch 80 | 912 | 366 | 1056 | 370 |   |   |   |   |   |   |   |
| C2 | 1 | CP-1 | DT-1 (107, at dye room door) | 1-1/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 895 | 660 | 895 | 360 |   |
| C3a | 1 | DT-1 | Dye room west wall (DK-2) | 1-1/4 in EMT | 895 | 360 | 912 | 360 |   |   |   |   |   |   |   |
| C3b | 1 | Dye room west wall | DK-2 disconnect | 1-1/4 in PVC Sch 80 | 912 | 360 | 1176 | 370 |   |   |   |   |   |   |   |
| H1 | 1 | CP-1 | JB-1 in 107 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 504 | 312 | 504 |   |   |   |
| H2 | 1 | CP-1 | JB-2 in 107 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 408 | 660 | 408 | 504 | 504 |
| H3 | 1 | CP-1 | JB-3 in 107 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 584 | 660 | 584 | 504 | 696 |
| H4 | 1 | CP-1 | JB-4 in 110 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 408 | 660 | 408 | 162 |   |
| H5 | 1 | CP-1 | JB-5 in 110 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 408 | 660 | 408 | 162 |   |
| H6 | 1 | CP-1 | JB-6 in 106 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 945 | 660 | 945 | 700 |   |
| H7 | 1 | CP-1 | JB-7 in 108 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 930 | 660 | 930 | 600 |   |
| H8 | 1 | CP-1 | JB-8 in 105 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 880 | 660 | 880 | 740 |   |
| H9 | 1 | CP-1 | JB-9 in 111 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 660 | 790 | 660 | 790 | 300 |   |
| M1 | 1 | JB-1/2/3 | Sewing table pendants | MC 12/2 | 312 | 504 | 342 | 504 | 342 | 576 |   |   |   |   |   |
| M2 | 1 | JB-4/5 | Pressing pendants, IR-1, 3, 4, 6 | MC 12/2 | 408 | 162 | 312 | 162 | 312 | 240 |   |   |   |   |   |
| M3 | 1 | JB-4/5 | Pressing pendants, IR-2, IR-5 | MC 12/2 | 408 | 162 | 432 | 162 | 432 | 240 |   |   |   |   |   |
| M4 | 1 | JB-6 | WO-1, WO-2 receptacles | MC 10/3 | 945 | 700 | 918 | 700 | 918 | 880 | 918 | 950 | 1014 | 950 |   |
| M5 | 1 | JB-6 | Hood dryer pendants | MC 10/3 | 945 | 700 | 945 | 780 | 1191 | 780 |   |   |   |   |   |
| M6 | 1 | JB-7 | HPL-1, HPL-2 receptacles | MC 10/3 | 930 | 600 | 930 | 552 | 1303 | 552 | 1303 | 600 |   |   |   |
| M7 | 1 | JB-7 | EMB-1 receptacle | MC 12/2 | 930 | 600 | 915 | 600 |   |   |   |   |   |   |   |
| M8 | 1 | JB-8 | KT-1, KT-2 receptacles | MC 12/2 | 880 | 740 | 905 | 740 | 905 | 876 |   |   |   |   |   |
| M9 | 1 | JB-9 | DR-1 receptacle | MC 12/2 | 790 | 300 | 848 | 300 | 848 | 10 |   |   |   |   |   |
| R4a | 1 | JB-9 | Dye room west wall (R-4) | 3/4 in EMT | 790 | 300 | 790 | 262 | 912 | 262 |   |   |   |   |   |
| R4b | 1 | Dye room box | Receptacle, west wall | 3/4 in PVC Sch 80 | 925 | 262 | 925 | 200 |   |   |   |   |   |   |   |
| R4c | 1 | Dye room box | Receptacle, north wall | 3/4 in PVC Sch 80 | 925 | 262 | 925 | 370 | 1116 | 370 |   |   |   |   |   |
| R4d | 1 | Dye room box | Receptacle, south wall | 3/4 in PVC Sch 80 | 925 | 262 | 925 | 12 | 1120 | 12 |   |   |   |   |   |
| R4e | 1 | Dye room box | Receptacle on roof at MAU-1 | 3/4 in PVC Sch 80 | 925 | 262 | 1008 | 262 | 1008 | 170 |   |   |   |   |   |
| P1 | 1 | HP-1 | BL-1 disconnect | 3/4 in EMT | 210 | 284 | 98 | 284 | 98 | 60 |   |   |   |   |   |
| P2 | 1 | HP-1 | AC-1 starter | 3/4 in EMT | 210 | 284 | 156 | 284 | 156 | 60 |   |   |   |   |   |
| P3 | 1 | HP-1 | VP-1 starter | 3/4 in EMT | 210 | 284 | 72 | 284 | 72 | 216 |   |   |   |   |   |
| P4 | 1 | HP-1 | JB-10 in 111 | 3/4 in EMT | 210 | 284 | 210 | 300 | 720 | 300 |   |   |   |   |   |
| P5 | 1 | JB-10 | WE-1 disconnect | 3/4 in EMT | 720 | 300 | 752 | 300 | 752 | 15 |   |   |   |   |   |
| P6 | 1 | JB-10 | EF-1 and MAU-1 starters in 111 | 3/4 in EMT | 720 | 300 | 895 | 300 | 895 | 240 |   |   |   |   |   |
| P7a | 1 | Fan starters | Dye room box | 3/4 in EMT | 895 | 240 | 912 | 232 |   |   |   |   |   |   |   |
| P7b | 1 | Dye room box | EF-1 roof disconnect | 3/4 in PVC Sch 80 | 925 | 232 | 1128 | 232 | 1128 | 216 |   |   |   |   |   |
| P7c | 1 | Dye room box | MAU-1 roof disconnect | 3/4 in PVC Sch 80 | 925 | 232 | 1008 | 232 | 1008 | 144 |   |   |   |   |   |
| P8 | 1 | HP-1 | PR-1 receptacle in 108 | 3/4 in EMT | 210 | 284 | 210 | 324 | 804 | 324 | 804 | 648 | 1010 | 648 | 1010 |
| C4a | 2 | DT-1 | Dye room west wall (ST-1) | 1-1/4 in EMT | 895 | 354 | 912 | 354 |   |   |   |   |   |   |   |
| C4b | 2 | Dye room west wall | ST-1 disconnect | 1-1/4 in PVC Sch 80 | 912 | 354 | 1300 | 354 | 1300 | 96 |   |   |   |   |   |
| C5 | 3 | CP-1 | CUT-1 receptacle in 103 | 3/4 in EMT | 186 | 815 | 204 | 815 | 204 | 830 | 408 | 830 |   |   |   |
| P9 | 3 | HP-1 | PRN-1 receptacle in 103 | MC 12/2 | 210 | 284 | 210 | 324 | 210 | 655 | 564 | 655 | 564 | 680 |   |
| M10 | 4 | EMB-1 receptacle | EMB-2 receptacle | MC 12/2 | 915 | 600 | 915 | 504 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Takeoff**

| Takeoff, priced from the Potrero Point unit book, Q4 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field hours = quantity x unit hours, x 1.15 above 12 ft. The 10% for layout and testing is on the Summary. S = labor is in the Sunday shutdown, not in step 4. Quoted gear is on the Quote sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Phase | Area / run | Code | Description | Qty below 12 ft | Qty above 12 ft | Qty total | Unit | Material \$ / unit | Labor hr / unit | Material \$ | Labor bucket | Field hours | Shutdown hours | Where the quantity comes from |
|   |   | Gear |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 1 | Gear | HL-MDP | Install distribution breaker in MDP, 125 A to 400 A, incl. bus hardware | 2 | 0 | 2 | E | 60 | 4 | 120 | S | 0 | 8 | Positions 4 and 5. Labor is in the Sunday shutdown |
| 2 | 1 | Gear | HL-T11 | Set and anchor dry-type transformer, 112.5 kVA, incl. pads and seismic anchors | 1 | 0 | 1 | E | 290 | 13 | 290 | F | 13 | 0 | T-1, 101 east wall |
| 3 | 1 | Gear | HL-P40 | Mount and dress panelboard, 400 A, up to 42 circuits | 1 | 0 | 1 | E | 110 | 13 | 110 | F | 13 | 0 | CP-1 |
| 4 | 1 | Gear | HL-P22 | Mount and dress panelboard, 225 A, up to 42 circuits | 1 | 0 | 1 | E | 85 | 9 | 85 | F | 9 | 0 | HP-1 |
| 5 | 1 | Gear | TS-PNL | Panel energization, rotation and voltage check, per panel | 2 | 0 | 2 | E | 0 | 3 | 0 | F | 6 | 0 | CP-1, HP-1 |
| 6 | 1 | Gear | ID-CKT | Circuit labels, directory, per circuit | 41 | 0 | 41 | E | 2.2 | 0.1 | 90.2 | F | 4.1 | 0 | 34 circuits in CP-1 and 7 in HP-1 at opening |
| 7 | 1 | Gear | SP-STR | Strut trapeze hanger with rod and beam clamps, per hanger | 0 | 15 | 15 | E | 27 | 0.65 | 405 | F | 11.2125 | 0 | Main rack: 96 ft at 10 ft centres = 11; T-1 and feeder drops = 4 |
| 8 | 1 | Gear | DM-HR | Disconnect or demolition, allowance hour | 12 | 0 | 12 | E | 0 | 1 | 0 | F | 12 | 0 | Remove rusted conduit in 112 (8 h); trace and safe off old circuits (4 h). Allowance |
|   |   | F1 MDP to T-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 | 1 | F1 MDP to T-1 | EM-300 | EMT 3 in, incl. couplings and straps at 10 ft | 13 | 19.8333 | 32.8333 | C | 1340 | 15 | 439.967 | F | 5.3712 | 0 | Run F1, Routes sheet |
| 10 | 1 | F1 MDP to T-1 | TH-500 | THHN/THWN-2 copper, 500 kcmil | 69 | 59.5 | 128.5 | M | 18200 | 47 | 2338.7 | F | 6.459 | 0 | Run F1: 3 x (route + 10 ft make-up) |
| 11 | 1 | F1 MDP to T-1 | TH-3 | THHN/THWN-2 copper, #3 | 23 | 19.8333 | 42.8333 | M | 1980 | 15.5 | 84.81 | F | 0.71 | 0 | Run F1: 1 x (route + 10 ft make-up) |
| 12 | 1 | F1 MDP to T-1 | EC-300 | EMT connector, set screw, insulated throat, 3 in | 2 | 0 | 2 | E | 29.5 | 0.45 | 59 | F | 0.9 | 0 | One each end |
| 13 | 1 | F1 MDP to T-1 | EL-300 | EMT elbow 90, 3 in | 1 | 2 | 3 | E | 71 | 0.5 | 213 | F | 1.65 | 0 | Up, across, down |
| 14 | 1 | F1 MDP to T-1 | TM-LRG | Terminate conductor, 1/0 to 600 kcmil, incl. compression lug | 3 | 0 | 3 | E | 24 | 0.7 | 72 | S | 0 | 2.1 | Phase lugs at MDP, landed in the Sunday shutdown |
| 15 | 1 | F1 MDP to T-1 | TM-LRG | Terminate conductor, 1/0 to 600 kcmil, incl. compression lug | 3 | 0 | 3 | E | 24 | 0.7 | 72 | F | 2.1 | 0 | Phase lugs at T-1 |
| 16 | 1 | F1 MDP to T-1 | TM-PWR | Terminate conductor, #8 to #1, incl. lug or kit | 1 | 0 | 1 | E | 4.8 | 0.25 | 4.8 | S | 0 | 0.25 | Equipment ground at MDP |
| 17 | 1 | F1 MDP to T-1 | TM-PWR | Terminate conductor, #8 to #1, incl. lug or kit | 1 | 0 | 1 | E | 4.8 | 0.25 | 4.8 | F | 0.25 | 0 | Equipment ground at T-1 |
|   |   | F2 T-1 to CP-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | 1 | F2 T-1 to CP-1 | EM-300 | EMT 3 in, incl. couplings and straps at 10 ft | 8 | 0 | 8 | C | 1340 | 15 | 107.2 | F | 1.2 | 0 | T-1 side to bottom of CP-1, alongside; 4-500 kcmil + 1/0 = 34% fill |
| 19 | 1 | F2 T-1 to CP-1 | TH-500 | THHN/THWN-2 copper, 500 kcmil | 56 | 0 | 56 | M | 18200 | 47 | 1019.2 | F | 2.632 | 0 | 4 conductors x (8 ft + 6 ft make-up) |
| 20 | 1 | F2 T-1 to CP-1 | TH-1-0 | THHN/THWN-2 copper, 1/0 | 14 | 0 | 14 | M | 3960 | 22 | 55.44 | F | 0.308 | 0 | Supply-side bonding jumper, 1 x 14 ft |
| 21 | 1 | F2 T-1 to CP-1 | EC-300 | EMT connector, set screw, insulated throat, 3 in | 2 | 0 | 2 | E | 29.5 | 0.45 | 59 | F | 0.9 | 0 | One each end |
| 22 | 1 | F2 T-1 to CP-1 | EL-300 | EMT elbow 90, 3 in | 1 | 0 | 1 | E | 71 | 0.5 | 71 | F | 0.5 | 0 |   |
| 23 | 1 | F2 T-1 to CP-1 | TM-LRG | Terminate conductor, 1/0 to 600 kcmil, incl. compression lug | 10 | 0 | 10 | E | 24 | 0.7 | 240 | F | 7 | 0 | 4 conductors and bonding jumper, both ends |
|   |   | Grounding |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 | 1 | Grounding | TH-1-0 | THHN/THWN-2 copper, 1/0 | 30 | 0 | 30 | M | 3960 | 22 | 118.8 | F | 0.66 | 0 | Grounding electrode conductor, T-1 to water main: 25 ft per site notes + 5 ft make-up |
| 25 | 1 | Grounding | GR-BLD | Ground connection to water main or building steel, exothermic or listed clamp | 1 | 0 | 1 | E | 58 | 1.5 | 58 | F | 1.5 | 0 | Clamp at 1-1/2 in water main |
| 26 | 1 | Grounding | TM-LRG | Terminate conductor, 1/0 to 600 kcmil, incl. compression lug | 1 | 0 | 1 | E | 24 | 0.7 | 24 | F | 0.7 | 0 | At T-1 XO |
| 27 | 1 | Grounding | GR-BAR | Ground bar kit, panelboard | 2 | 0 | 2 | E | 32 | 0.4 | 64 | F | 0.8 | 0 | CP-1, HP-1 |
|   |   | F3 MDP to HP-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 28 | 1 | F3 MDP to HP-1 | EM-150 | EMT 1-1/2 in, incl. couplings and straps at 10 ft | 10.5 | 72.6667 | 83.1667 | C | 512 | 8.2 | 425.813 | F | 7.7135 | 0 | Run F3, Routes sheet |
| 29 | 1 | F3 MDP to HP-1 | TH-1-0 | THHN/THWN-2 copper, 1/0 | 61.5 | 218 | 279.5 | M | 3960 | 22 | 1106.82 | F | 6.8684 | 0 | Run F3: 3 x (route + 10 ft make-up) |
| 30 | 1 | F3 MDP to HP-1 | TH-6 | THHN/THWN-2 copper, #6 | 20.5 | 72.6667 | 93.1667 | M | 1010 | 11 | 94.0983 | F | 1.1447 | 0 | Run F3: 1 x (route + 10 ft make-up) |
| 31 | 1 | F3 MDP to HP-1 | EC-150 | EMT connector, set screw, insulated throat, 1-1/2 in | 2 | 0 | 2 | C | 510 | 13 | 10.2 | F | 0.26 | 0 | One each end |
| 32 | 1 | F3 MDP to HP-1 | EL-150 | EMT elbow 90, 1-1/2 in | 0 | 5 | 5 | E | 15.2 | 0.2 | 76 | F | 1.15 | 0 | Two risers, three turns |
| 33 | 1 | F3 MDP to HP-1 | BX-12P | Pull box 12x12x6, NEMA 1 | 0 | 1 | 1 | E | 68 | 1.1 | 68 | F | 1.265 | 0 | Pull point, over 360 degrees of bend |
| 34 | 1 | F3 MDP to HP-1 | TM-LRG | Terminate conductor, 1/0 to 600 kcmil, incl. compression lug | 3 | 0 | 3 | E | 24 | 0.7 | 72 | S | 0 | 2.1 | Phase lugs at MDP, landed in the Sunday shutdown |
| 35 | 1 | F3 MDP to HP-1 | TM-LRG | Terminate conductor, 1/0 to 600 kcmil, incl. compression lug | 3 | 0 | 3 | E | 24 | 0.7 | 72 | F | 2.1 | 0 | Phase lugs at HP-1 |
| 36 | 1 | F3 MDP to HP-1 | TM-PWR | Terminate conductor, #8 to #1, incl. lug or kit | 1 | 0 | 1 | E | 4.8 | 0.25 | 4.8 | S | 0 | 0.25 | Equipment ground at MDP |
| 37 | 1 | F3 MDP to HP-1 | TM-PWR | Terminate conductor, #8 to #1, incl. lug or kit | 1 | 0 | 1 | E | 4.8 | 0.25 | 4.8 | F | 0.25 | 0 | Equipment ground at HP-1 |
|   |   | CP-1 breakers |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 | 1 | CP-1 breakers | CB-330 | Bolt-on breaker 3P 15-60 A, 240 V, 10 kAIC | 1 | 0 | 1 | E | 242 | 0.6 | 242 | F | 0.6 | 0 | DK-1, 45 A |
| 39 | 1 | CP-1 breakers | CB-390 | Bolt-on breaker 3P 70-100 A, 240 V, 10 kAIC | 1 | 0 | 1 | E | 338 | 0.8 | 338 | F | 0.8 | 0 | DT-1 (DK-2 or ST-1), 90 A |
| 40 | 1 | CP-1 breakers | CB-120 | Bolt-on breaker 1P 15-30 A, 120/240 V, 10 kAIC | 32 | 0 | 32 | E | 39 | 0.3 | 1248 | F | 9.6 | 0 | 12 TB, 6 IR, 1 EMB, 2 WO, 2 WD, 2 HPL, 2 KT, 1 DR, 4 R |
|   |   | HP-1 breakers |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 41 | 1 | HP-1 breakers | CB-330 | Bolt-on breaker 3P 15-60 A, 240 V, 10 kAIC | 6 | 0 | 6 | E | 242 | 0.6 | 1452 | F | 3.6 | 0 | BL-1 40 A, AC-1 35 A, VP-1 15 A, WE-1 20 A, EF-1 20 A, MAU-1 15 A |
| 42 | 1 | HP-1 breakers | CB-22D | Bolt-on breaker 2P 15-60 A, 240 V straight rated, 10 kAIC | 1 | 0 | 1 | E | 196 | 0.45 | 196 | F | 0.45 | 0 | PR-1. Straight 240 V rated because one pole lands on the high leg |
|   |   | DK-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 43 | 1 | DK-1 | EM-075 | EMT 3/4 in, incl. couplings and straps at 10 ft | 5.5 | 100.417 | 105.917 | C | 168 | 5 | 177.94 | F | 6.049 | 0 | Run C1a, Routes sheet |
| 44 | 1 | DK-1 | TH-8 | THHN/THWN-2 copper, #8 | 28.5 | 301.25 | 329.75 | M | 655 | 9 | 215.986 | F | 3.3744 | 0 | Run C1a: 3 x (route + 4 ft make-up) |
| 45 | 1 | DK-1 | TH-10 | THHN/THWN-2 copper, #10 | 9.5 | 100.417 | 109.917 | M | 385 | 7 | 42.3179 | F | 0.8749 | 0 | Run C1a: 1 x (route + 4 ft make-up) |
| 46 | 1 | DK-1 | PV-075 | PVC Sch 80 3/4 in, incl. couplings, expansion ftgs and straps | 7 | 14.8333 | 21.8333 | C | 205 | 5.2 | 44.7583 | F | 1.251 | 0 | Run C1b, Routes sheet |
| 47 | 1 | DK-1 | TH-8 | THHN/THWN-2 copper, #8 | 33 | 44.5 | 77.5 | M | 655 | 9 | 50.7625 | F | 0.7576 | 0 | Run C1b: 3 x (route + 4 ft make-up) |
| 48 | 1 | DK-1 | TH-10 | THHN/THWN-2 copper, #10 | 11 | 14.8333 | 25.8333 | M | 385 | 7 | 9.9458 | F | 0.1964 | 0 | Run C1b: 1 x (route + 4 ft make-up) |
| 49 | 1 | DK-1 | EC-075 | EMT connector, set screw, insulated throat, 3/4 in | 1 | 1 | 2 | C | 118 | 6 | 2.36 | F | 0.129 | 0 |   |

… (185 more rows in the original file)

**Sheet: Other costs**

| Shutdown, rentals and subcontractors (FE-07 steps 5 and 6) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Agreement ELO-OC-2291 Exhibit B. |   |   |   |   |   |   |
| A. MDP shutdown, one Sunday, 6 am to 6 pm |   |   |   |   |   |   |
| Item | People | Hours each | Rate | Cost | Basis |   |
| Journeymen inside the MDP | 2 | 8 | 298 | 4768 | Two people for open switchgear. 8-hour Sunday minimum, double time. No foreman required for a crew of two. |   |
| Hours of work to fit in |   | 14.7 |   |   | Both breakers, all MDP terminations, plus 2 h to isolate, test dead and restore. Must be under the line below. |   |
| Hours available |   | 16 | One Sunday is enough |   |   |   |
| B. Rentals and subcontractors, before 5% markup |   |   |   |   |   |   |
| Item | Unit price | Qty Phase 1 | Qty Phase 2 | Qty Phase 3 | Qty EMB-2 | Basis |
| Scissor lift, 19 ft, month | 1180 | 1 | 0 | 0 | 0 | Overhead rough-in, January to February |
| Scissor lift, 19 ft, week | 495 | 0 | 1 | 1 | 0 | One week each later visit |
| Lift delivery and pick-up, round trip | 190 | 1 | 1 | 1 | 0 |   |
| Gear dolly and pallet jack, day | 140 | 1 | 0 | 0 | 0 | Day T-1 is set |
| Core drill, brick to 14 in, each | 285 | 5 | 0 | 0 | 0 | Dye room west wall: DK-1, DK-2, ST-1 (capped for June), fans, R-4. Five holes exceed the \$1,140 minimum visit |
| Before markup |   | 2935 | 685 | 685 | 0 |   |
| With 5% markup |   | 3081.75 | 719.25 | 719.25 | 0 |   |
| The lift does not fit in 104 or 105. Work there is from ladders, at the same unit hours. |   |   |   |   |   |   |

**Sheet: Schedule**

| Dates: what has to be ordered, and when |   |   |   |   |   |
|---|---|---|---|---|---|
| Plants close December 19 through January 3. Those 16 days are added to any lead time that crosses them. |   |   |   |   |   |
| Closure starts | 2026-12-19 |   |   |   |   |
| Closure ends | 2027-01-03 |   |   |   |   |
| Days lost | 16 |   |   |   |   |
| Last day T-1 can arrive and still open March 1 | 2027-02-19 | Leaves a week to set, connect, inspect and energize |   |   |   |
| Item | Lead, weeks | Ordered Nov 18 (day after the Nov 17 meeting) | Ordered Dec 16 (day after the Dec 15 meeting) | In time if ordered Nov 18? | In time if ordered Dec 16? |
| Order date |   | 2026-11-18 | 2026-12-16 |   |   |
| T-1 transformer, 112.5 kVA | 10 | 2027-02-12 | 2027-03-12 | Yes | No |
| CP-1 panelboard | 5 | 2027-01-08 | 2027-02-05 | Yes | Yes |
| HP-1 panelboard | 3 | 2026-12-09 | 2027-01-22 | Yes | Yes |
| MDP breaker, 400 A frame | 5 | 2027-01-08 | 2027-02-05 | Yes | Yes |
| MDP breaker, 225 A frame | 2 | 2026-12-02 | 2027-01-15 | Yes | Yes |
| For comparison: 150 kVA transformer | 16 | 2027-03-26 | 2027-04-23 | No | No |
| Latest order date for T-1 |   | 2026-11-25 | Quote IE-70418 expires December 10, before the December 15 meeting. |   |   |
| Working dates, Phase 1 |   |   |   |   |   |
| Step | Date | Note |   |   |   |
| Committee approves; order released with trip settings | 2026-11-18 | 350 A (MDP pos. 4), 150 A (MDP pos. 5), 350 A (CP-1 main) |   |   |   |
| Pipe lagging sampled; permit and utility load sheet filed | 2026-12-04 | Before any work east of 101 near the north wall |   |   |   |
| Overhead rough-in starts | 2027-01-04 | Weekdays, dock open 7 to 4 |   |   |   |
| Two weeks' notice to props; alarm company told | 2027-01-08 |   |   |   |   |
| MDP shutdown, Sunday 6 am to 6 pm | 2027-01-24 | Both breakers in hand by mid-January. Backup Sunday: January 31 |   |   |   |
| HP-1 (240 V side) energized | 2027-01-29 | BL-1, AC-1, VP-1, fans and heat press can be tested early |   |   |   |
| T-1 arrives, set and connect | 2027-02-12 | From C11 above |   |   |   |
| Equipment moves from Harrison Street | 2027-02-15 | List rev. 4. Presidents Day |   |   |   |
| CP-1 energized, final inspection | 2027-02-24 |   |   |   |   |
| Harrison Street lease ends | 2027-02-28 | No extension |   |   |   |
| First fittings | 2027-03-01 |   |   |   |   |

**Sheet: Rates**

| Rates, markups and factors |   |   |
|---|---|---|
| Source: PPE agreement ELO-OC-2291 Exhibit B (FY27) and Facilities Standard FE-07 rev. 5. Blue = input. |   |   |
| Item | Value | Basis |
| Foreman, straight time | 189 | Exhibit B s.1 |
| Journeyman, straight time | 172 | Exhibit B s.1 |
| Apprentice, straight time | 118 | Exhibit B s.1 |
| Composite crew rate per hour | 162.75 | FE-07 step 4: one foreman, two journeymen, one apprentice |
| Foreman, double time | 327 | Exhibit B s.1 |
| Journeyman, double time | 298 | Exhibit B s.1 |
| Unit book material add-on | 0.05 | FE-07 step 1 |
| Sales tax | 0.0862 | FE-07 step 2 |
| Markup on taxed material and gear | 0.12 | Exhibit B s.2 |
| Markup on rentals and subcontractors | 0.05 | Exhibit B s.2 |
| Height factor, above 12 ft | 1.15 | FE-07 step 4 |
| Layout, handling, testing hours | 0.1 | FE-07 step 4 |
| Permit allowance | 4200 | FE-07 step 7, at cost |
| Contingency | 0.15 | FE-07 step 8 |
| Facilities administration | 0.04 | FE-07 step 9 |
| Round to nearest | 500 | FE-07 step 10 |
| Capital plan, electrical | 160000 | Nicole Burke, 11/12/2026 |
| Run height, ft AFF | 14.5 | Site notes: 14 ft or higher, joists at 16 ft |
| Height factor starts at, ft AFF | 12 | FE-07 step 4 |

… (3 more sheets in the original file: Quote, Unit book, Logger)

## Annex\_costume\_shop\_sketches.pdf

[Open the file](output/Annex_costume_shop_sketches.pdf) · PDF, 25 KB

```
--- page 1 of 2 ---
EMBARCADERO LYRIC OPERA ASSOCIATION
Tubbs Street Annex, San Francisco, CA 94107   Project ELO-26-118
ONE-LINE DIAGRAM
No scale. 11 x 17
PRELIMINARY, NOT FOR CONSTRUCTION
For budget pricing. November 2026. Based on A-101, layout rev. 4
E-1
(E) utility bank on pole, 3 cans, closed delta
240/120 V, 3 ph, 4 W. High leg on B: 208 V to ground, taped orange
(E) overhead drop, stays as is. No utility work.
(E) main, 400 A, 3P
80% rated, 22 kAIC
(E) MDP, room 101. 400 A bus, 240 V delta, 3 ph, 4 W, 22 kAIC
Power-off work: one Sunday, 6 am to 6 pm, two weeks' notice
Pos. 2
225 A
(E) LP-1, 101
240/120 V
Lights, dock,
rack, alarms
No change
Pos. 3
60 A
(E) freight
elevator
10 HP
No change
Dock heaters UH-1, UH-2 (10 kW)
on LP-1 are counted in the load.
Pos. 6, (E) prepared
space, 225 AF, left open
Pos. 4, NEW 350 A, 3P
400 AF, 22 kAIC
F1: 3-500 kcmil + #3 G, 3 in EMT
T-1, NEW 112.5 kVA dry type, 101 east wall
240 V delta to 208Y/120 V, 4.1% Z
10-week lead. Must be ordered by November 25
1/0 Cu, 25 ft, to
1-1/2 in water main
in 101
F2: 4-500 kcmil + 1/0 bonding jumper, 3 in EMT, 8 ft
NEW 350 A main
CP-1, NEW 208Y/120 V, 3 ph, 4 W, 400 A bus, 42 ckt, 10 kAIC branches. Room 101
Fault current 8.2 kA at worst
45 A, 3P
C1: 3-#8 + #10 G
3/4 in EMT, then
PVC in dye room
60 A NEMA 4X
DK-1
20 gal kettle
12 kW, 208 V
90 A, 3P
C2: 3-#3 + #8 G
1-1/4 in EMT
DT-1 lockout switch
100 A double throw, in 107
DK-2
60 gal kettle
24 kW
208 V
ST-1
steamer
24 kW, June
208 V
C3, C4: 3-#3 + #8 G, 1-1/4 in, PVC in 112. 100 A NEMA 4X switch at each.
DK-2 or ST-1, never both.
20 A, 3P
C5: 5-#10
3/4 in EMT
CUT-1
cutter
16 A, July
208Y/120 V
12 x 20 A
1P
Sewing
TB-1 to TB-6
2 ckts each
pendants
6 x 20 A
1P
Pressing
IR-1 to IR-6
1 ckt each
pendants
4 x 20 A
1P
Wigs
WO-1, WO-2
WD-1 to 4
5 x 20 A
1P
Crafts, EMB
HPL-1, 2
EMB-1 (+2)
KT-1, KT-2
1 x 20 A
1P
Laundry
DR-1
gas dryer
GFCI
4 x 20 A
1P
Receptacles
25 + 1 roof
GFCI where
required
120 V homeruns H1 to H9: up to 4 circuits in 3/4 in EMT, #12 or #10, separate neutrals. MC cable from ceiling boxes to drops.
Pos. 5, NEW 150 A, 3P
225 AF, 22 kAIC
F3: 3-1/0 + #6 G, 1-1/2 in EMT, 83 ft
HP-1, NEW 240 V delta, 3 ph, 3 W, 225 A lugs, 30 ckt
Room 109 north wall. 10 kAIC branches.
B phase is the high leg, 208 V to ground. No 120 V loads here.
40 A
60 A sw.
BL-1
steam gen.
12 kW
35 A
Size 1
AC-1
air comp.
5 HP
15 A
Size 0
VP-1
vacuum
2 HP
20 A
30 A sw.
WE-1
washer
10 A
20 A
Size 0*
EF-1
dye fan
3 HP
15 A
Size 0*
MAU-1
make-up air
2 HP
20 A 2P
6-20R
PR-1
heat press
3.6 kW
20 A 2P
6-20R
PRN-1
printer
13 A, July
* Plus a NEMA 3R switch at the unit on the roof. MAU-1 is interlocked with EF-1.
PR-1 and PRN-1 use breakers rated straight 240 V, since one pole is on the high leg.
Fault current 8.9 kA if the MDP sees its full 22 kA. Utility figure to be confirmed.
CAN THE 400 A SERVICE CARRY IT?
Highest phase at 240 V. Logger peak 48.2 A x 125% + dock heaters + new load, continuous at 125%.
Opening day, March 1
374 A of 400 A
Fits
Everything on the list, with DT-1 lockout
391 A of 400 A
Fits. Service is then full
Everything on the list, no lockout
450 A of 400 A
Does not fit
T-1 carries about 80 kVA of its 112.5 kVA at full build-out (71%).
Panel trip settings to give with the order: MDP pos. 4 at 350 A, pos. 5 at 150 A, CP-1 main at 350 A.
Existing, stays
New, 208Y/120 V side
New, 240 V side
Later phase: June (ST-1), July (CUT-1, PRN-1)
Breaker
Disconnect switch
"Size 0" or "Size 1" = combination starter
NOTES
New 120 V circuits come only from CP-1. The B phase of the existing service is 208 V to ground and must not feed 120 V loads.
1.
DK-1, DK-2 and ST-1 are fixed 208 V. CUT-1 needs a grounded wye. BL-1 and PR-1 only reach full heat on 240 V.
2.
Dye room (112): PVC Schedule 80, nonmetallic NEMA 4X boxes and switches, nonmetallic whips. No steel pipe.
3.
T-1 at opening: CP-1 demand about 73 kVA. Code basis: 2025 California Electrical Code. Breaker, wire and voltage drop checks are in the workbook.
4.

--- page 2 of 2 ---
EMBARCADERO LYRIC OPERA ASSOCIATION
Tubbs Street Annex, San Francisco, CA 94107   Project ELO-26-118
FLOOR PLAN: GEAR, DROPS AND MAIN CONDUIT RUNS
Scale: 3/32 in = 1 ft-0 in at 11 x 17. Use the bar if printed smaller
PRELIMINARY, NOT FOR CONSTRUCTION
For budget pricing. November 2026. Based on A-101, layout rev. 4
E-2
Old heating pipe, 13 ft up. Lagging may be asbestos. Keep off until sampled.
G
G
G
G
G
G
G
G
G
G
G
1
2
3
4 5
6
7
8
9
10
D
D
D
D
S
S
D
S
S
D
D
101
ELEC. ALCOVE
102
DOCK / PROPS
103
CUTTING
104
FITTING
105
KITCHENETTE
106
WIG & MAKEUP
107
WORKROOM
108
CRAFTS
109
MECH.
110
PRESSING
111
LAUNDRY
112
DYE ROOM
DK-1
DK-2
ST-1
EF-1
MAU-1
WE-1
DR-1
BL-1
AC-1
VP-1
IR-1
IR-2
IR-3
IR-4
IR-5
IR-6
TB-1
TB-2
TB-3
TB-4
TB-5
TB-6
EMB-1
EMB-2
CUT-1
PRN-1
WO-1
WO-2
WD-1
WD-2
WD-3
WD-4
HPL-1
HPL-2
PR-1
KT-1
KT-2
fans on roof
SINK
SINK
SINK
FREIGHT
ELEVATOR
(E) UH-1
(E) UH-2
(E) MDP
LP-1
T-1
CP-1
HP-1
DT-1 LOCKOUT
DK-2 or ST-1
MAIN RACK: C1, C2, H2 to H9
F1
F3
H1
H2
H3
H4, H5
H9
H6
H7
H8
C5 (July)
P9 (July)
P8
P4
P5
P1
P2
P3
C1, C3
C4 (June)
P6, P7
110 ft-0 in
80 ft-0 in
0'
10'
20'
30'
40'
Runs at 14 ft-6 in or higher, square to the building. Nothing in or under the slab.
N
Pendant drop, 2 duplex
Receptacle, G = GFCI
D
Disconnect switch
S
Starter
n
Ceiling box JB-n
Cored hole in brick
208Y/120 V side
240 V side
Later phase
RUN SCHEDULE
All copper. Lengths are in the workbook, Routes sheet.
Run
Serves
Raceway
Conductors
F1
MDP to T-1
3 in EMT
3-500 kcmil, #3 G
F2
T-1 to CP-1 (8 ft, not drawn)
3 in EMT
4-500 kcmil, 1/0 bond
F3
MDP to HP-1
1-1/2 in EMT
3-1/0, #6 G
C1
CP-1 to DK-1
3/4 in EMT / PVC
3-#8, #10 G
C2
CP-1 to DT-1
1-1/4 in EMT
3-#3, #8 G
C3
DT-1 to DK-2
1-1/4 in PVC
3-#3, #8 G
C4
DT-1 to ST-1 (June)
1-1/4 in PVC
3-#3, #8 G
C5
CP-1 to CUT-1 (July)
3/4 in EMT
5-#10
H1-H3
Sewing, 12 circuits
3 x 3/4 in EMT
9-#12 each
H4-H5
Pressing, 6 circuits, and R-3
2 x 3/4 in EMT
9-#12, 7-#12
H6
Wig ovens and dryers
3/4 in EMT
9-#10
H7
Hot plates, EMB, R-2
3/4 in EMT
9-#10
H8
Kitchenette, R-1
3/4 in EMT
7-#10
H9
Dryer DR-1, R-4 (dye, roof)
3/4 in EMT
5-#10
P1
HP-1 to BL-1
3/4 in EMT
3-#8, #10 G
P2, P3
HP-1 to AC-1, VP-1
3/4 in EMT
4-#10, 4-#12
P4
HP-1 to JB-10
3/4 in EMT
10-#12
P5
JB-10 to WE-1
3/4 in EMT
4-#12
P6, P7
JB-10 to EF-1, MAU-1
3/4 in EMT / PVC
7-#12, then 4-#12
P8
HP-1 to PR-1
3/4 in EMT
3-#10
P9
HP-1 to PRN-1 (July)
MC 12/2
CONSTRUCTION NOTES
1.
No slab cutting. The environmental cap stays untouched. Everything comes from overhead.
2.
Old heating pipe (shaded): have the lagging sampled before any work in 103 to 106. The main rack
stays about 24 ft south of it. Wig oven and kitchenette drops come down the side walls and pass
below it.
3.
Dye room: PVC Schedule 80 and nonmetallic NEMA 4X only. DT-1 and the fan starters stay on the
dry side of the wall. Five cores in the west wall, one capped for ST-1.
4.
Sewing tables: two pendants each, two machines per circuit. No cords on the floor. Pendant ends
about 4 ft above the floor, over the table.
5.
101: T-1 and CP-1 on the east wall. Keep 3 ft clear in front of CP-1 and keep the door swing clear.
Grounding wire runs 25 ft to the water main in the northwest corner.
6.
HP-1 is in 109, close to the steam generator, compressor and vacuum, and far enough from the MDP
to hold fault current under 10 kA.
7.
MDP power-off: Sunday only, 6 am to 6 pm, two weeks' notice to props, alarm company told. Lift fits
everywhere except 104 and 105.
8.
Convenience receptacle locations are placeholders. Quantities are from the equipment list. Opal
Long to mark locations. EF-1 and MAU-1 sit on the roof.
EQUIPMENT TAGS
AC-1
Air compressor
BL-1
Steam generator
CP-1
New panel, 208Y/120 V
CUT-1
Automated cutter
DK-1, DK-2
Dye kettles, 20 and 60 gal
DR-1
Tumble dryer, gas
DT-1
Lockout switch
EF-1, MAU-1
Dye exhaust, make-up air
EMB-1, 2
Embroidery machines
HP-1
New panel, 240 V
HPL-1, 2
Hot plates
IR-1 to 6
Pressing stations
KT-1, 2
Microwave, fridge, coffee
LP-1
Existing lighting panel
PR-1
Heat press
PRN-1
Textile printer
ST-1
Textile steamer
T-1
New transformer
TB-1 to 6
Sewing tables
VP-1
Vacuum unit
WD, WO
Hood dryers, wig ovens
WE-1
Washer-extractor
```

## Finance\_Committee\_memo\_Annex\_electrical.docx

[Open the file](output/Finance_Committee_memo_Annex_electrical.docx) · Word document, 38 KB

**Embarcadero Lyric Opera Association**

**MEMORANDUM**

**To:** Finance Committee; Susan Hayes, Chair

**From:** Nicole Burke, Director of Facilities

**Meeting:** Tuesday, November 17, 2026

**Subject:** Electrical work for the costume shop, Tubbs Street Annex

Opening the costume shop on March 1 will take **\$199,000** of electrical work. The capital plan has \$160,000, so I am asking for **\$39,000 more**. We do not need a new electrical service. The one in the building can carry the shop, on one condition: the large dye kettle and the new steamer can never run at the same time. We need a vote on Tuesday, because waiting for the December meeting means missing March 1.

##### What I am asking the Committee to approve on Tuesday

- **Recommended: \$199,000 for the opening work (Phase 1).** This includes \$27,000 of equipment that has to be ordered the next day.

- **The minimum that keeps March 1: \$27,000 for that equipment.** The Committee would then take up the remaining \$172,000 on December 15. The transformer is built to order and cannot be returned, so this step commits us to the project.

##### What it costs

| **Phase**              | **What it covers**                             | **Needed by**     | **Cost**      | **Decision**                   |
|------------------------|------------------------------------------------|-------------------|---------------|--------------------------------|
| **1. Opening**         | **Everything the shop needs on the first day** | **March 1, 2027** | **\$199,000** | **November 17**                |
| 2\. Steamer            | Hookup for the donated textile steamer         | June 14, 2027     | \$9,000       | March 9                        |
| 3\. Cutter and printer | Hookup for the two grant-funded machines       | July 2027         | \$4,500       | After the grant arrives July 1 |
| Optional               | Second embroidery machine, not yet planned     | Fall 2027         | \$500         | Later                          |
| **Total**              | **Everything on the costume shop's list**      |                   | **\$213,000** |                                |

Each figure includes 15% contingency and our 4% administration charge.

The spring figure was set before anyone had measured the job. This one comes from a supplier's quote, our contractor's agreed rates and a measured count of the wire, pipe and outlets. The main reason it is higher is that the Annex has 240-volt power, while the dye kettles need 208 volts and most of the shop needs 120. That takes a transformer, two new electrical panels and new wiring to nearly every room.

I do not recommend cutting the opening work to fit \$160,000. Even with no contingency it would be about \$173,000, and the costume shop needs all of it working on March 1. I recommend approving it in full and deciding the later phases separately. We have not identified where the extra \$39,000 would come from.

##### Can the building carry this?

Yes, with one rule. The service is rated for 400 amps. With everything on the list in place, the electrical code calculation comes to 391 amps. If the large kettle and the steamer could run together, it would be 450.

- **One at a time.** A switch by the dye room door will send power to the large kettle or the steamer, never both. Opal Long, our Costume Director, has said the shop can work this way. The small kettle can run with either one.

- **No room to grow.** Once everything is in, the service is full. Adding another large machine would mean removing one or buying a new service. The utility says that takes 14 to 18 months. The last one we did, in 2023, cost about \$310,000.

##### Why it cannot wait until December

The transformer takes ten weeks to build, and the factory closes for two weeks over the holidays. Ordered November 18, it arrives about February 12. Ordered after the December 15 meeting, it arrives about March 12. The last workable order date is November 25. The supplier's prices expire December 10. The Harrison Street lease ends February 28 and will not be extended.

##### What is not in the number

- **Possible asbestos.** An old heating pipe at the Annex has torn insulation that has not been tested. Nobody has quoted testing or removal. I will have it tested before work starts in January. If it is asbestos, expect an added cost and possibly a delay.

- **Related work.** Moving the equipment from Harrison Street, roofing, plumbing, gas, painting, and engineer-stamped drawings if the City asks for them.

- **Dye room lights.** They have not been checked for steam and daily hosing.

The power to the Annex will be off for one Sunday in late January. Attached: the estimate workbook and two sketches.
