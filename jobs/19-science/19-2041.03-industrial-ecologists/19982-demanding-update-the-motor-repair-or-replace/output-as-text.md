# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Evidence\_Table\_2026.xlsx

[Open the file](output/Evidence_Table_2026.xlsx) · Excel workbook, 193 KB

**Sheet: Read me**

| PS-REG-04 evidence table, 2026 edition |   |
|---|---|
| Sheet | What it holds |
| Studies | The 2025 table, with L-011 to L-014 added and the notes on L-001 to L-006 revised. |
| House basis | The fixed comparison case. Change a blue figure and everything follows. |
| Restated | Every source on the house basis, side by side. Start here. |
| Statements | Ten standing statements: old wording, verdict, new wording, grade. |
| Same motors | L-001 and L-002 matched motor by motor. |
| Failed motors | L-011 against its own check motors, split by core test. |
| Metered savings | L-012 sorted by driven machine, with the speed effect. |
| Rewind loss | The L-013 average reproduced, then re-run. |
| Walk to house basis | 234 t and −0.39 t, each taken to the same answer step by step. |
| Break-even | The arithmetic behind the one-page guide. |
| Water district | Leticia’s quote. |
| Jobs FY2026 | The shop’s 612 jobs with size, duty and core-test columns added (R to V). |
| Displacement | Beatriz’s number. |
| Coverage | How much of our floor the research covers. |
| Conventions |   |
| Blue = typed from a source or chosen by us. Black = calculated. Yellow = the figure to read. |   |
| Positive tons favor replacing; negative tons favor rewinding. Tons are metric, CO2e. |   |
| “Points” are percentage points of full-load efficiency; minus means lost. |   |
| The duty classes on Metered savings and Jobs FY2026, and the comparison with check motors on Failed motors, are our reading and not the authors’. |   |
| Brackenholt 1990 and Ishigaki &amp; Corrane 1995 are not held. Their figures come from L-013 Table 1. |   |

**Sheet: Studies**

| Source | Short reference | Kind | Motors or scope | Result as reported | Unit as reported | Conditions | Independent before-and-after program | Supports | Entered | Reader’s note | Independent supporting program | Result on the house scale | Who paid | How far we can lean on it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L-001 | Harnvik 2018 | Dynamometer, before and after | 24 | −0.10 controlled; −0.60 usual practice; −0.20 repeated; −0.24 all | efficiency points | 50–200 hp; IEEE 112B; tested 2015–16 | 1 | E2, E3, E8 | 2021-09-14 | Best described process control; our SP-11 follows their Group B. Use Group B (−0.10), not the all-motor mean, which mixes in six uncontrolled rewinds. Working motors only. Group C is four motors. | 0 | -0.10 points (Group B) | Efficiency research fund; five repair firms in kind | Heavily, 50–200 hp |
| L-002 | Adeyinka-Brandt 2020 | Loss segregation, before and after | 16 | 5.9 | % rise in total loss | 37–149 kW; rewound 2015–16 | 0 | (with L-001) E2, E3, E8 | 2021-09-14 | Changed 2026: not an independent program. All 16 motors are L-001 motors (see “Same motors”). Converted to points here. Adds the cause (core loss) and nothing to the count. | 0 | -0.34 points | Same fund and award as L-001 | For the cause, not the count |
| L-003 | Mottershead 2009 | Dynamometer, before and after | 12 | −0.20 (SE 0.11) | efficiency points | 50–150 hp; core to 370 °C | 1 | E2, E3 | 2021-09-20 | Abstract and results page only. | 0 | −0.20 points | Not stated in what we hold | With care: abstract and results page only |
| L-005 | Sjöqvarn 2022 | Life-cycle assessment | 75 kW, 50 Hz, IE2 rewound against IE3 new | 2.03 rewind; 2.14 new | kg CO2e per MWh shaft work | 6,000 h; 10 y; 0.030 kg/kWh |   | E1, E5 | 2023-08-30 | Good inventory table. Conclusion holds only on a very clean grid. Counts recycled content and full recycling credit, so we use its figures before credit. Its rewind loss comes from L-001. |   | 8.8 t in favor of replacing | Authors’ institutions | For the inventory |
| L-006 | Kettleworth 2021 | Energy and carbon calculation | 100 hp (also 50, 200), standard against Premium | 234 | t CO2e per motor, net, 15 y | 8,000 h; 0.68 kg/kWh; 1.5 points lost in rewind |   | E5; new-motor figure in E1 | 2022-03-02 | Arithmetic checks. Every input is at the end that favors replacing. Its 1.5-point loss comes from two uncontrolled-burnout series of 1990 and 1995. Counts nothing for the rewind. |   | 46.1 t in favor of replacing | Premium Drives Alliance (motor makers) | For the method, not the inputs |
| L-011 | Wexcombe 2025 | Dynamometer, after rewind only; 12 check motors | 31 rewound after failing in service | −0.96 (SE 0.11); range −0.1 to −2.3 | points below nameplate nominal | 50–200 hp, 4-pole; core at 360 °C; three shops; 2022–24 | 0 | E2, E3, E8 | Oct 2026 | First test of motors that really failed. Compares with nameplate, but its own never-rewound motors tested 0.55 below nameplate on the same rig. Net 0.41; 0.10 if the core test passed, 1.30 if it failed. That reading is ours. | 1 | -0.10 points, core test passed; -1.30, failed | Own university; shops paid a handling fee | For failed motors and the core test |
| L-012 | Marchbanks-Oyelaran 2025 | Paired metering, before and after replacement | 36 motors, 3 sites, 50–150 hp | 63 % of predicted saving; public 50 %, private 78 % | % of nameplate prediction | 4-pole; same pulleys and impellers; old motors working, none rewound |   | E6; duty terms in E5 | Oct 2026 | Measurements good, explanation not. Gap follows the driven machine, not the owner: new motors turn faster. Speeds are in its Table A1 “for completeness”. See “Metered savings”. |   | 34% centrifugal, 86% constant torque, 94% on drives | Own university | For the readings |
| L-013 | Vanterpoole 2026 | Systematic review and meta-analysis | 6 studies, 101 motors (85 different ones) | −0.69 (95 % CI −1.00 to −0.39) | efficiency points | 1990–2025; burnout from uncontrolled to 360 °C; I² 93 % | 0 | None; its data support E2 once separated | Oct 2026 | Counts L-001 and L-002 as two, mixes controlled and uncontrolled burnout, takes L-011 at nameplate. No new tests. Re-run in “Rewind loss”. | 0 | -0.11 points, controlled burnout only | No external funding | For its table of older studies |
| L-014 | Castellbrook 2026 | Records survey | 1,146 repairs, 318 plants | 0.41 under 50 hp; 0.62 for 50–200; 0.81 over 200; 0.55 sample | share displacing a purchase | Central and southern U.S.; 2019–22; new stator winding; followed 24 months |   | E7, E10 | Oct 2026 | Right region and right kind of repair. Use rates by size. Also our source for the June 2027 standard. |   | 330 new motors from 612 rewinds | No outside funding | One study; the only one we have |
|   |   |   |   |   |   | Independent before-and-after programs | 2 |   |   | Supporting program (motors failed in service) | 1 |   |   |   |

**Sheet: House basis**

| Item | Value | Unit | Source or note |
|---|---|---|---|
| Rated shaft power | 74.6 | kW | Register section 3. Unchanged from 2025, rows 2 to 9. |
| Load | 0.75 | fraction |   |
| Hours | 4000 | h/yr |   |
| Period | 10 | yr |   |
| Electricity | 0.42 | kg CO2e/kWh |   |
| Efficiency, Standard | 0.924 |   |   |
| Efficiency, Energy Efficient | 0.945 |   |   |
| Efficiency, Premium | 0.954 |   |   |
| Shaft power at load | 55.95 | kW | Calculated |
| Making a new 100 hp motor | 3.05 | t CO2e | L-005 Table 1 subtotal for a 75 kW motor, before the recycling credit. L-006 gives 2.9 t from maker’s data. |
| Carrying out a rewind | 0.34 | t CO2e | L-005 Table 1 subtotal, before the recycling credit. |
| Extra carbon to make new rather than rewind | 2.71 | t CO2e | The recycling credit is left out: L-005 counts recycled content on the way in and full credit on the way out, which counts the same metal twice. With the credit the figure would be 1.75 t. |
| Rewind loss, best estimate | 0.1 | points | Controlled burnout, core-loss rise within 20 %: L-001 Group B. See “Rewind loss” for the pooled value (0.11). |
| Rewind loss, cautious | 0.2 | points | L-003 mean. |
| Rated speed, Standard | 1775 | rpm | L-006 Table 1, 100 hp |
| Rated speed, Energy Efficient | 1780 | rpm | L-006 Table 1, 100 hp |
| Rated speed, Premium | 1785 | rpm | L-006 Table 1, 100 hp |
| Efficiency, Super Premium | 0.962 |   | L-014 section 4.2; 100 to 250 hp, made from June 1, 2027 |
| Core-loss limit | 0.2 | fraction | SP-11; statement E8 |
| Blue figures are inputs. Change one and every sheet follows. Rows 10 to 20 are new in 2026. |   |   |   |

**Sheet: Restated**

| Every source on the house basis |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 100 hp, four-pole, 75 % load, 4,000 h/yr, 10 years, 0.42 kg CO2e/kWh. Live: follows the House basis sheet. |   |   |   |   |   |   |   |   |   |   |
| A. Whole-life comparisons. Net saving from replacing = (1/rewound eff − speed ratio^exponent/new eff) × shaft kW × hours × years × grid − extra carbon to make new |   |   |   |   |   |   |   |   |   |   |
| Source | As reported | Restated to house basis, t CO2e per motor (positive = replacing is better) | Break-even, h/yr | Note | Old nameplate | Rewind loss, points | New eff. | Speed ratio | Exponent | kW saved |
| L-005 | 2.03 rewind against 2.14 new, kg CO2e/MWh: rewind better by 0.39 t | 8.7832 | 940 | Authors’ own rewind loss. Sign reverses: their grid is 0.030, ours 0.42. | 0.945 | 0.2 | 0.954 | 1 | 0 | 0.6841 |
| L-006 | 234 t in favor of replacing | 46.0664 | 220 | Authors’ own rewind loss and Standard old motor. | 0.924 | 1.5 | 0.954 | 1 | 0 | 2.9034 |
| L-006 | (same) | 30.3818 | 330 | With the rewind loss measured under control. | 0.924 | 0.1 | 0.954 | 1 | 0 | 1.9698 |
| L-005 and L-006 | (both) | 7.7273 | 1040 | Energy Efficient old motor. On one basis the two studies give one answer. | 0.945 | 0.1 | 0.954 | 1 | 0 | 0.6213 |
| L-012 applied | Constant torque: about 85 % of prediction realised | 4.9597 | 1410 | House motor driving a conveyor or compressor. | 0.945 | 0.1 | 0.954 | 1.0028 | 1 | 0.4565 |
| L-012 applied | Centrifugal: about one-third of prediction realised | -0.599 | 5130 | House motor driving a fixed-speed centrifugal pump or fan. Outside the fixed-load house basis; shown because it changes the answer. | 0.945 | 0.1 | 0.954 | 1.0028 | 3 | 0.1257 |
| B. Rewind tests. Cost of the measured loss = shaft kW × (1/(Energy Efficient nominal − loss) − 1/nominal) × hours × years × grid |   |   |   |   |   |   |   |   |   |   |
| Source | As reported | Change in full-load efficiency, points | Carbon cost of the loss, t CO2e over the period | Note |   |   |   |   |   |   |
| L-001 Group A | −0.60 points, usual practice | -0.6 | 6.3557 | 400 to 480 °C |   |   |   |   |   |   |
| L-001 Group B | −0.10 points, controlled | -0.1 | 1.0537 | ≤ 370 °C. Closest to SP-11. |   |   |   |   |   |   |
| L-001 Group C | −0.20 points, rewound 2–3 times | -0.2 | 2.1096 | Four motors |   |   |   |   |   |   |
| L-002 | +5.9 % total loss | -0.3437 | 3.6307 | Converted motor by motor. Same motors as L-001; not a second result. |   |   |   |   |   |   |
| L-003 | −0.20 points | -0.2 | 2.1096 | ≤ 370 °C. Abstract and results page only. |   |   |   |   |   |   |
| L-011 as printed | −0.96 against nameplate | -0.9613 | 10.2221 | Nameplate is the wrong yardstick: untouched motors were also low. |   |   |   |   |   |   |
| L-011 net, all 31 | (ours) | -0.4113 | 4.348 | Net of twelve check motors |   |   |   |   |   |   |
| L-011 net, core test passed | (ours) | -0.1022 | 1.0766 | 23 motors |   |   |   |   |   |   |
| L-011 net, core test failed | (ours) | -1.3 | 13.8741 | 8 motors |   |   |   |   |   |   |
| L-013 as printed | −0.69, six studies | -0.6925 | 7.3423 | Same motors counted twice; old uncontrolled shops included; nameplate yardstick |   |   |   |   |   |   |
| L-013 re-run for controlled burnout | (ours) | -0.1055 | 1.1116 | Three programs, I² 0 % |   |   |   |   |   |   |
| C. L-014 (displacement) |   |   |   |   |   |   |   |   |   |   |
| L-014 | 0.41 / 0.62 / 0.81 by size | Does not enter a repair-or-replace decision: for a buyer with one motor to rewind or replace, the rate is one by definition. It applies to company totals. See “Displacement”. |   |   |   |   |   |   |   |   |

**Sheet: Statements**

| No. | Statement, 2025 | Grade 2025 | Verdict | Statement, 2026 (exact wording) | Grade 2026 | Sources | Why | Where it is used |
|---|---|---|---|---|---|---|---|---|
| E1 | Rewinding a motor uses about 90 % less energy and carbon than buying a new one. | Moderate | Changes | Carrying out a rewind releases about 90 % less carbon than making a new motor: about 0.3 against 3.1 metric tons of CO2e for a 100 hp motor. This counts the repair shop and the factory only, not the electricity the motor uses afterwards. | Low | L-005; L-006 for the new-motor figure | L-005 compares making with mending (340 against 3,050 kg) and gives no energy total. Read as a claim about the motor’s life, the old wording is wrong. Only one study covers the rewind, so by our own scale the grade is Low. L-006 supports the new-motor half (2.9 t). | Repair quotes; website; plant tour script |
| E2 | A rewind done to our procedure does not measurably reduce motor efficiency. | High | Changes | On motors of 50 to 200 hp, a rewind with the core kept at or below 370 °C and a core-loss rise of no more than 20 % costs on average 0.1 to 0.2 points of full-load efficiency, too little to measure reliably on one motor. | Moderate | L-001 (with L-002), L-003, L-011 | The loss is small but not zero. It does not hold for motors that fail the core test: in L-011 those lost about 1.3 points. Nothing has been tested below 50 or above 200 hp. Two before-and-after programs agree. The third supports them only through a comparison we drew ourselves, so Moderate, not … | Repair quotes; website; the new tag |
| E3 | The finding in E2 rests on three independent test programs. | High | Changes | The finding in E2 rests on two independent before-and-after test programs, both on motors in working order. A third program, on motors that had failed in service, supports it by comparison with motors that were never rewound. | Moderate | L-001 (with L-002), L-003, L-011 | L-002 is not a separate program. All sixteen of its motors are L-001 motors, re-analysed. The count of three was wrong when we printed it. | Website footnote; bid documents |
| E4 | Over its whole life a rewound motor has a lower carbon footprint than a premium-efficiency replacement. | Moderate | Goes | Retired October 2026. True of the Nordic grid in L-005, which is 14 times cleaner than ours. Use E5. | Not established | L-005 | On our grid the same study’s motor comes out 9 t in favor of replacing. The part that survives (an old motor that is already Premium) is now in E5. | Website; hospital and campus bids |
| E5 | Replacing a failed 100 hp motor with a Premium motor saves more than 200 metric tons of CO2e over its life. | Moderate | Changes | For a failed 100 hp motor on our regional grid, the lower-carbon choice over ten years depends on the old motor and its duty. At 4,000 hours a year on a conveyor, a compressor or an existing variable-speed drive, a Premium replacement saves about 5 to 8 metric tons of CO2e if the old motor is … | Moderate | L-005, L-006, restated; L-012 | The 234 t needs a Standard motor, 8,000 hours, 15 years, a coal-heavy grid and a 1.5-point rewind loss, all at once. On the house basis L-005 and L-006 both favor replacing, even when each keeps its own rewind loss. Sales and the repair counter now quote the same sentence. Revisit in June 2027, … | New-motor brochure; rebate presentations; website; hospital and campus bids |
| E6 | A Premium replacement delivers the energy saving that the two nameplates predict. | Moderate | Changes | A Premium motor delivers the nameplate saving only where the load does not rise with speed. New motors turn slightly faster. In metered replacements, fixed-speed centrifugal pumps and fans delivered about one-third of the nameplate saving, conveyors, compressors and similar machines about 85 %, and … | Low | L-012; speeds from L-006 | L-012 tested this directly, on 36 motors. Its readings contradict E6 as written, though not for the reason its authors give. One study, so Low, but the physics behind it is standard. | New-motor quotes; savings calculator (needs a speed correction) |
| E7 | Every motor we rewind is one new motor that does not have to be made. | Low | Changes | Not every rewind saves a new motor from being made. In a U.S. survey of 1,146 repairs, the share that took the place of a purchase was 41 % under 50 hp, 62 % from 50 to 200 hp and 81 % above 200 hp. Applied to our 612 rewinds in fiscal 2026, that is an estimated 330 new motors. | Low | L-014 | Our first source for this claim, and it contradicts it. One study, so the grade stays Low. | Annual sustainability page |
| E8 | Core-loss testing before and after burnout is the best single check that a rewind will hold its efficiency. Our limit is a 20 % rise. | Moderate | Stays | Core-loss testing before and after burnout is the best single check that a rewind will hold its efficiency. Our limit is a 20 % rise. | Moderate | L-001 (with L-002), L-011 | Stronger than last year. In L-011 the 20 % line separated the motors that held their efficiency from those that did not, with no overlap. No motor fell between 15 % and 33 %, so the data support a limit in that range and cannot say that 20 is better than 30. | Shop procedure SP-11; repair quotes |
| E9 | A second or later rewind does no more harm than the first. | Moderate | Goes | Retired October 2026. If asked: “The research cannot tell us whether repeat rewinds add up. The core test on your own motor is the better guide.” | Not established | L-001 (with L-002) | Both sources describe the same four motors, and so does L-013. Those four lost 0.20 points against 0.10 for a single rewind, too few to show a difference or rule one out. | Repair counter; motor history tags |
| E10 | Federal efficiency standards apply to new motors and not to repaired ones. The new motor to compare against is NEMA Premium. | High | Changes | Federal efficiency standards apply to new motors and not to repaired ones. The new motor to compare against is NEMA Premium. For motors of 100 to 250 hp manufactured from June 1, 2027, it is the level called Super Premium (96.2 % for a 100 hp four-pole TEFC motor). | High | L-006, L-014; 10 CFR Part 431 | The first half stands. The benchmark moves in the middle of this edition’s life. Our grading scale was written for measurements; this is High because it is the text of a rule. Confirm the rule’s current status before printing. | All teams |

**Sheet: Rewind loss**

| Efficiency lost in rewinding: every test result on one scale, and the L-013 average re-run |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Change in full-load efficiency, points. Method as in L-013 (DerSimonian and Laird random effects). |   |   |   |   |   |   |   |   |
| 1. As published in L-013 |   |   |   |   |   |   |   |   |
| Study | Change, points | Standard error | Weight, fixed | Weight, random | Share |   |   |   |
| Brackenholt 1990, uncontrolled | -1.9 | 0.3 | 11.1111 | 4.8141 | 0.115 | Fixed mean | -0.3723 | Reproduces the published −0.69 (−1.00 to −0.39), Q 73.0, I² 93 %. Brackenholt and Ishigaki are known to us only through L-013 Table 1. |
| Ishigaki &amp; Corrane 1995, 450–500 °C | -1.2 | 0.28 | 12.7551 | 5.0988 | 0.1218 | Q | 72.9596 |   |
| L-003 Mottershead 2009, ≤ 370 °C | -0.2 | 0.11 | 82.6446 | 7.7028 | 0.1839 | I² | 0.9315 |   |
| L-001 all 24 | -0.24 | 0.05 | 400 | 8.3179 | 0.1986 | Tau² | 0.1177 |   |
| L-002 (same motors as L-001) | -0.34 | 0.06 | 277.778 | 8.2425 | 0.1968 |   |   |   |
| L-011 against nameplate | -0.96 | 0.11 | 82.6446 | 7.7028 | 0.1839 |   |   |   |
| Pooled | -0.6925 | 0.1545 | 95 % interval | -0.9953 | -0.3896 |   |   |   |
| 2. Counting the shared motors once and correcting L-011 for its check motors |   |   |   |   |   |   |   |   |
| Study | Change, points | Standard error | Weight, fixed | Weight, random | Share |   |   |   |
| Brackenholt 1990, uncontrolled | -1.9 | 0.3 | 11.1111 | 4.2789 | 0.1515 | Fixed mean | -0.3082 | Still mixes controlled and uncontrolled burnout, so the studies still disagree (high I²). An average of two different practices describes neither. |
| Ishigaki &amp; Corrane 1995, 450–500 °C | -1.2 | 0.28 | 12.7551 | 4.5024 | 0.1594 | Q | 41.6205 |   |
| L-003 Mottershead 2009, ≤ 370 °C | -0.2 | 0.11 | 82.6446 | 6.4184 | 0.2272 | I² | 0.9039 |   |
| L-001 all 24 | -0.2417 | 0.0505 | 392.454 | 6.8376 | 0.242 | Tau² | 0.1437 |   |
| L-011 net of check motors | -0.4113 | 0.1312 | 58.1369 | 6.2149 | 0.22 |   |   |   |
| Pooled | -0.6734 | 0.1881 | 95 % interval | -1.0422 | -0.3047 |   |   |   |
| 3. Controlled burnout, core-loss rise within the limit: the practice SP-11 describes |   |   |   |   |   |   |   |   |
| Study | Change, points | Standard error | Weight, fixed | Weight, random | Share |   |   |   |
| L-001 Group B, 14 motors | -0.1 | 0.0272 | 1352.15 | 1352.15 | 0.8724 | Fixed mean | -0.1055 | The studies now agree (I² 0 %). This is the number to use for our work between 50 and 200 hp. L-001 Group C (repeat rewinds) is left out. L-003 reports no core test. |
| L-003 Mottershead 2009, ≤ 370 °C | -0.2 | 0.11 | 82.6446 | 82.6446 | 0.0533 | Q | 0.7802 |   |
| L-011 within limit, net | -0.1022 | 0.0932 | 115.112 | 115.112 | 0.0743 | I² | 0 |   |
| Pooled | -0.1055 | 0.0254 | 95 % interval | -0.1553 | -0.0557 | Tau² | 0 |   |
| 4. Burnout without a temperature limit |   |   |   |   |   |   |   |   |
| Study | Change, points | Standard error | Weight, fixed | Weight, random | Share |   |   |   |
| Brackenholt 1990, uncontrolled | -1.9 | 0.3 | 11.1111 | 1.904 | 0.3112 | Fixed mean | -0.7136 | What an uncontrolled shop costs. Says nothing about ours. |
| Ishigaki &amp; Corrane 1995, 450–500 °C | -1.2 | 0.28 | 12.7551 | 1.947 | 0.3182 | Q | 20.8593 |   |
| L-001 Group A, 6 motors | -0.6 | 0.0766 | 170.649 | 2.2672 | 0.3706 | I² | 0.9041 |   |
| Pooled | -1.1955 | 0.4043 | 95 % interval | -1.9879 | -0.4031 | Tau² | 0.4352 |   |

**Sheet: Same motors**

| L-001 and L-002 tested the same motors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: L-001 Table 2 as printed. Right: L-002 Table 1 converted from watts to efficiency, then looked up in L-001 by poles and by efficiency before and after (within 0.011 points). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L-001 motor | Group | hp | Poles | Enclosure | Shop | Before, % | After, % | Change, points | Group A | Group B | Group C | L-002 machine | kW | Poles | Loss before, W |
| TL-01 | A | 50 | 4 | TEFC | Y | 93.06 | 92.42 | -0.64 | -0.64 |   |   | M1 | 149.1 | 4 | 7701 |
| TL-02 | B | 125 | 2 | ODP | Y | 94.68 | 94.62 | -0.06 |   | -0.06 |   | M2 | 55.9 | 4 | 5002 |
| TL-03 | C | 125 | 4 | TEFC | V | 95.14 | 95.09 | -0.05 |   |   | -0.05 | M3\* | 74.6 | 6 | 4440 |
| TL-04 | B | 100 | 4 | ODP | W | 94.88 | 94.71 | -0.17 |   | -0.17 |   | M4 | 74.6 | 4 | 4232 |
| TL-05 | A | 100 | 4 | ODP | V | 94.63 | 94.25 | -0.38 | -0.38 |   |   | M5 | 44.7 | 4 | 3080 |
| TL-06 | B | 50 | 4 | TEFC | Y | 91.19 | 91.14 | -0.05 |   | -0.05 |   | M6 | 149.1 | 4 | 10402 |
| TL-07 | A | 100 | 4 | TEFC | V | 92.56 | 91.8 | -0.76 | -0.76 |   |   | M7 | 74.6 | 4 | 4024 |
| TL-08 | A | 150 | 4 | TEFC | Z | 92.77 | 92.06 | -0.71 | -0.71 |   |   | M8 | 111.9 | 4 | 8717 |
| TL-09 | B | 200 | 4 | TEFC | V | 93.48 | 93.34 | -0.14 |   | -0.14 |   | M9\* | 93.2 | 4 | 4762 |
| TL-10 | B | 100 | 6 | TEFC | Y | 92.08 | 92.04 | -0.04 |   | -0.04 |   | M10\* | 149.1 | 4 | 8197 |
| TL-11 | C | 60 | 2 | TEFC | Y | 93.93 | 93.7 | -0.23 |   |   | -0.23 | M11 | 37.3 | 4 | 2781 |
| TL-12 | B | 75 | 4 | ODP | Z | 92.45 | 92.53 | 0.08 |   | 0.08 |   | M12 | 111.9 | 2 | 6111 |
| TL-13 | C | 200 | 4 | TEFC | Y | 94.79 | 94.59 | -0.2 |   |   | -0.2 | M13\* | 44.7 | 2 | 2891 |
| TL-14 | B | 100 | 4 | TEFC | V | 92.32 | 92.18 | -0.14 |   | -0.14 |   | M14 | 55.9 | 4 | 3519 |
| TL-15 | B | 75 | 4 | TEFC | Z | 94.08 | 93.94 | -0.14 |   | -0.14 |   | M15 | 74.6 | 4 | 6203 |
| TL-16 | B | 50 | 2 | TEFC | X | 92.78 | 92.65 | -0.13 |   | -0.13 |   | M16 | 74.6 | 4 | 5994 |
| TL-17 | B | 150 | 4 | TEFC | X | 92.91 | 92.89 | -0.02 |   | -0.02 |   |   |   |   |   |
| TL-18 | B | 150 | 2 | TEFC | Y | 94.82 | 94.67 | -0.15 |   | -0.15 |   | Mean |   |   |   |
| TL-19 | C | 100 | 6 | TEFC | X | 94.38 | 94.06 | -0.32 |   |   | -0.32 | Standard error |   |   |   |
| TL-20 | B | 200 | 4 | TEFC | V | 95.3 | 95.25 | -0.05 |   | -0.05 |   | Motors matched, of 16 |   |   |   |
| TL-21 | B | 60 | 4 | ODP | X | 91.72 | 91.69 | -0.03 |   | -0.03 |   |   |   |   |   |
| TL-22 | A | 75 | 4 | ODP | W | 91.79 | 91.44 | -0.35 | -0.35 |   |   | Repeat rewinds. L-002 says repeat motors “behaved no worse” (3.8 % against 5.9 %), but the 5.9 % includes six motors burned out with no temperature limit. Against motors rewound once under control (column Z) the repeats are slightly worse. They are also the same four motors as L-001 Group C. |   |   |   |
| TL-23 | A | 200 | 4 | TEFC | V | 95.09 | 94.33 | -0.76 | -0.76 |   |   |   |   |   |   |
| TL-24 | B | 60 | 4 | TEFC | W | 93.56 | 93.2 | -0.36 |   | -0.36 |   |   |   |   |   |
| Motors |   |   |   |   |   |   |   | 24 | 6 | 14 | 4 |   |   |   |   |
| Mean |   |   |   |   |   |   |   | -0.2417 | -0.6 | -0.1 | -0.2 |   |   |   |   |
| Standard deviation |   |   |   |   |   |   |   | 0.2473 | 0.1875 | 0.1018 | 0.1122 |   |   |   |   |
| Standard error |   |   |   |   |   |   |   | 0.0505 | 0.0766 | 0.0272 | 0.0561 |   |   |   |   |
| Group C minus Group B, points |   |   |   |   |   |   |   | -0.1 |   |   |   |   |   |   |   |
| Standard error of that difference |   |   |   |   |   |   |   | 0.0624 |   |   |   |   |   |   |   |
| Not distinguishable from zero with four motors, and not distinguishable from twice the harm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Failed motors**

| L-011: what the twelve check motors show |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Table A1 and A2 as printed. The check motors were never rewound, yet on the same rig they also test below nameplate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motor | hp | Class | Failure | Core before, W/lb | Core after, W/lb | Nameplate, % | Measured, % | Below nameplate, points | Core-loss rise | Within limit | Over limit | Check motor | hp | Class | Age, yr |
| F01 | 60 | Standard | ground fault in slot | 2.93 | 4.19 | 91.6 | 90.1 | -1.5 | 0.43 |   | -1.5 | K01 | 60 | Premium | 22 |
| F02 | 100 | Energy eff. | contamination | 3.71 | 4.2 | 94.5 | 94.4 | -0.1 | 0.1321 | -0.1 |   | K02 | 150 | Premium | 10 |
| F03 | 200 | Standard | single phase | 3.01 | 3.13 | 93.5 | 92.9 | -0.6 | 0.0399 | -0.6 |   | K03 | 150 | Premium | 19 |
| F04 | 75 | Standard | overload | 4.14 | 4.33 | 92 | 91.4 | -0.6 | 0.0459 | -0.6 |   | K04 | 50 | Standard | 23 |
| F05 | 60 | Energy eff. | phase-to-phase | 4.47 | 4.62 | 93.6 | 92.7 | -0.9 | 0.0336 | -0.9 |   | K05 | 60 | Energy eff. | 21 |
| F06 | 200 | Energy eff. | turn-to-turn | 2.91 | 3.06 | 95 | 94 | -1 | 0.0515 | -1 |   | K06 | 125 | Energy eff. | 18 |
| F07 | 200 | Energy eff. | ground fault in slot | 4.31 | 6.28 | 95 | 92.9 | -2.1 | 0.4571 |   | -2.1 | K07 | 100 | Premium | 18 |
| F08 | 100 | Energy eff. | turn-to-turn | 3.97 | 4.23 | 94.5 | 94 | -0.5 | 0.0655 | -0.5 |   | K08 | 50 | Energy eff. | 8 |
| F09 | 75 | Energy eff. | ground fault in slot | 4.31 | 5.75 | 94.1 | 92.1 | -2 | 0.3341 |   | -2 | K09 | 50 | Standard | 12 |
| F10 | 150 | Premium | overload | 2.44 | 2.55 | 95.8 | 95.2 | -0.6 | 0.0451 | -0.6 |   | K10 | 150 | Energy eff. | 16 |
| F11 | 50 | Energy eff. | ground fault in slot | 4.22 | 6.74 | 93 | 90.9 | -2.1 | 0.5972 |   | -2.1 | K11 | 75 | Energy eff. | 12 |
| F12 | 200 | Energy eff. | contamination | 4.54 | 4.72 | 95 | 93.8 | -1.2 | 0.0396 | -1.2 |   | K12 | 150 | Energy eff. | 19 |
| F13 | 50 | Energy eff. | contamination | 4.84 | 4.85 | 93 | 92.8 | -0.2 | 0.0021 | -0.2 |   |   |   |   |   |
| F14 | 150 | Premium | turn-to-turn | 2.59 | 2.85 | 95.8 | 95.1 | -0.7 | 0.1004 | -0.7 |   |   |   |   |   |
| F15 | 150 | Standard | phase-to-phase | 2.68 | 2.83 | 93.1 | 92.3 | -0.8 | 0.056 | -0.8 |   | Summary | All 31 | Within limit | Over limit |
| F16 | 100 | Premium | ground fault in slot | 2.37 | 3.18 | 95.4 | 93.1 | -2.3 | 0.3418 |   | -2.3 | Motors | 31 | 23 | 8 |
| F17 | 100 | Energy eff. | overload | 3.64 | 3.56 | 94.5 | 93.6 | -0.9 | -0.022 | -0.9 |   | Mean below nameplate, points | -0.9613 | -0.6522 | -1.85 |
| F18 | 50 | Energy eff. | phase-to-phase | 2.82 | 3.1 | 93 | 92.2 | -0.8 | 0.0993 | -0.8 |   | Standard error | 0.108 | 0.0562 | 0.115 |
| F19 | 100 | Premium | overload | 2.91 | 3.03 | 95.4 | 94.7 | -0.7 | 0.0412 | -0.7 |   | Net of check motors, points | -0.4113 | -0.1022 | -1.3 |
| F20 | 50 | Energy eff. | ground fault in slot | 3.98 | 6.56 | 93 | 91.4 | -1.6 | 0.6482 |   | -1.6 | Standard error of net | 0.1312 | 0.0932 | 0.1369 |
| F21 | 100 | Standard | overload, prolonged | 3.6 | 5.05 | 92.4 | 91 | -1.4 | 0.4028 |   | -1.4 | Worst motor | -2.3 | -1.2 | -2.3 |
| F22 | 200 | Energy eff. | contamination | 2.91 | 3.32 | 95 | 94 | -1 | 0.1409 | -1 |   | Best motor | -0.1 | -0.1 | -1.4 |
| F23 | 125 | Energy eff. | contamination | 3.77 | 4.35 | 94.5 | 93.9 | -0.6 | 0.1538 | -0.6 |   | Correlation, rise against shortfall | -0.819 |   |   |
| F24 | 150 | Standard | rotor pull-over | 2.67 | 4.08 | 93.1 | 91.3 | -1.8 | 0.5281 |   | -1.8 | Same, within limit only |   | -0.0818 |   |
| F25 | 50 | Energy eff. | turn-to-turn | 4.12 | 4.4 | 93 | 92.4 | -0.6 | 0.068 | -0.6 |   | Largest rise within limit |   | 0.1538 |   |
| F26 | 100 | Standard | contamination | 2.74 | 2.77 | 92.4 | 91.8 | -0.6 | 0.0109 | -0.6 |   | Smallest rise over limit |   |   | 0.3341 |
| F27 | 125 | Energy eff. | phase-to-phase | 3.35 | 3.41 | 94.5 | 93.9 | -0.6 | 0.0179 | -0.6 |   |   |   |   |   |
| F28 | 125 | Energy eff. | phase-to-phase | 2.68 | 2.62 | 94.5 | 93.8 | -0.7 | -0.0224 | -0.7 |   | The comparison with the check motors is ours, not the authors’. They printed the check data and did not use them. The split by core test was also made after the fact. Two-group comparison, twelve check motors, not randomized. |   |   |   |
| F29 | 100 | Standard | turn-to-turn | 5.04 | 5.35 | 92.4 | 91.9 | -0.5 | 0.0615 | -0.5 |   |   |   |   |   |
| F30 | 200 | Premium | contamination | 2.94 | 3.29 | 96.2 | 95.5 | -0.7 | 0.119 | -0.7 |   |   |   |   |   |
| F31 | 50 | Energy eff. | turn-to-turn | 5.13 | 5.02 | 93 | 92.9 | -0.1 | -0.0214 | -0.1 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Metered savings**

| L-012: sorted by driven machine instead of by owner |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Table A1 as printed. The duty column is our classification. Corrected prediction = old kW × (1 − old eff ÷ new eff × speed ratio ^ exponent) × hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exponent: | centrifugal | 3 | constant torque |   | 1 | on drive | 0 |   |   |   |   |   |   |   |   |
| No. | Driven equipment | hp | Drive | Old, % | New, % | Hours/yr | rpm old | rpm new | kW old | kW new | Predicted, kWh/yr (printed) | Realised, kWh/yr (printed) | Duty | Site | Owner |
| U01 | AHU return fan | 150 |   | 95 | 95.8 | 7350 | 1785 | 1789 | 87.7 | 87.52 | 5383 | 1323 | Centrifugal | Campus | Public |
| U02 | AHU supply fan | 75 |   | 92 | 95.4 | 2670 | 1785 | 1792 | 38.38 | 37.46 | 3652 | 2456 | Centrifugal | Campus | Public |
| U03 | Chilled water pump | 75 |   | 94.1 | 95.4 | 6810 | 1786 | 1790 | 38.67 | 38.36 | 3589 | 2111 | Centrifugal | Campus | Public |
| U04 | Condenser water pump | 50 |   | 93 | 94.5 | 6670 | 1787 | 1791 | 27.9 | 27.64 | 2954 | 1734 | Centrifugal | Campus | Public |
| U05 | Plant air compressor, rotary screw | 100 |   | 94.5 | 95.4 | 3890 | 1786 | 1790 | 56.32 | 55.97 | 2067 | 1362 | Constant torque | Campus | Public |
| U06 | Cooling tower fan | 75 |   | 94.1 | 95.4 | 4360 | 1781 | 1787 | 51.96 | 51.82 | 3087 | 610 | Centrifugal | Campus | Public |
| U07 | Hot water pump | 75 |   | 94.1 | 95.4 | 4750 | 1787 | 1790 | 41.64 | 41.32 | 2695 | 1520 | Centrifugal | Campus | Public |
| U08 | Chilled water pump | 100 |   | 94.5 | 95.4 | 5030 | 1785 | 1789 | 58.87 | 58.81 | 2794 | 302 | Centrifugal | Campus | Public |
| U09 | AHU supply fan | 75 |   | 94.1 | 95.4 | 5280 | 1784 | 1789 | 45.05 | 44.8 | 3241 | 1320 | Centrifugal | Campus | Public |
| U10 | AHU supply fan | 100 | yes | 94.5 | 95.4 | 7030 | 1524 | 1524 | 60.7 | 60.16 | 4026 | 3796 | On drive | Campus | Public |
| U11 | Lab exhaust fan | 60 |   | 93.6 | 95 | 7370 | 1784 | 1789 | 40.46 | 40.16 | 4394 | 2211 | Centrifugal | Campus | Public |
| U12 | Chilled water pump | 75 | yes | 94.1 | 95.4 | 5830 | 1664 | 1664 | 51.39 | 50.74 | 4083 | 3789 | On drive | Campus | Public |
| W01 | Backwash pump | 150 |   | 95 | 95.8 | 4610 | 1782 | 1787 | 102.13 | 102.17 | 3932 | -184 | Centrifugal | Water | Public |
| W02 | Booster pump, end suction | 100 |   | 94.5 | 95.4 | 7520 | 1786 | 1791 | 54.87 | 54.76 | 3893 | 827 | Centrifugal | Water | Public |
| W03 | High-service pump, split case | 50 |   | 91.3 | 94.5 | 2600 | 1778 | 1788 | 34.5 | 33.89 | 3037 | 1586 | Centrifugal | Water | Public |
| W04 | Raw water pump, vertical turbine | 75 |   | 94.1 | 95.4 | 6150 | 1784 | 1790 | 43.99 | 43.76 | 3687 | 1415 | Centrifugal | Water | Public |
| W05 | Grit screw conveyor | 50 |   | 93 | 94.5 | 3480 | 1784 | 1791 | 27.88 | 27.55 | 1540 | 1148 | Constant torque | Water | Public |
| W06 | Booster pump, end suction | 150 |   | 95 | 95.8 | 2780 | 1786 | 1792 | 79.17 | 79.36 | 1838 | -528 | Centrifugal | Water | Public |
| W07 | High-service pump, split case | 100 | yes | 94.5 | 95.4 | 4500 | 1464 | 1464 | 67.45 | 66.84 | 2863 | 2745 | On drive | Water | Public |
| W08 | High-service pump, split case | 50 |   | 93 | 94.5 | 3510 | 1785 | 1791 | 26.54 | 26.37 | 1479 | 597 | Centrifugal | Water | Public |
| W09 | Raw water pump, vertical turbine | 75 |   | 94.1 | 95.4 | 3840 | 1786 | 1790 | 43.13 | 42.8 | 2257 | 1267 | Centrifugal | Water | Public |
| W10 | Aeration blower, rotary lobe | 75 |   | 94.1 | 95.4 | 2780 | 1788 | 1791 | 38.72 | 38.27 | 1467 | 1251 | Constant torque | Water | Public |
| W11 | Aeration blower, rotary lobe | 75 |   | 94.1 | 95.4 | 3580 | 1785 | 1790 | 43.44 | 42.97 | 2119 | 1683 | Constant torque | Water | Public |
| W12 | Sludge pump, progressive cavity | 60 |   | 93.6 | 95 | 4110 | 1788 | 1791 | 30.74 | 30.32 | 1862 | 1726 | Constant torque | Water | Public |
| M01 | Hydraulic power unit | 75 |   | 92 | 95.4 | 6270 | 1780 | 1789 | 52.07 | 50.38 | 11636 | 10596 | Constant torque | Mill | Private |
| M02 | Chip conveyor | 50 |   | 93 | 94.5 | 6220 | 1786 | 1792 | 24.87 | 24.53 | 2455 | 2115 | Constant torque | Mill | Private |
| M03 | Boiler ID fan | 50 |   | 93 | 94.5 | 6520 | 1784 | 1790 | 28.33 | 28.17 | 2932 | 1043 | Centrifugal | Mill | Private |
| M04 | Kiln circulation fan | 100 |   | 94.5 | 95.4 | 4060 | 1783 | 1789 | 63.63 | 63.68 | 2437 | -203 | Centrifugal | Mill | Private |
| M05 | Lumber conveyor | 60 |   | 93.6 | 95 | 7530 | 1783 | 1787 | 41.2 | 40.67 | 4572 | 3991 | Constant torque | Mill | Private |
| M06 | Hydraulic power unit | 75 |   | 94.1 | 95.4 | 4490 | 1786 | 1789 | 41.56 | 41.09 | 2543 | 2110 | Constant torque | Mill | Private |
| M07 | Debarker drive | 50 |   | 93 | 94.5 | 3140 | 1785 | 1791 | 28.25 | 27.89 | 1408 | 1130 | Constant torque | Mill | Private |
| M08 | Dust collection fan | 125 |   | 94.5 | 95.4 | 5020 | 1784 | 1787 | 83.05 | 82.74 | 3933 | 1556 | Centrifugal | Mill | Private |
| M09 | Infeed conveyor | 50 |   | 91.3 | 94.5 | 7590 | 1782 | 1791 | 27.65 | 26.87 | 7106 | 5920 | Constant torque | Mill | Private |
| M10 | Plant air compressor, rotary screw | 75 |   | 94.1 | 95.4 | 7250 | 1787 | 1790 | 42.62 | 42.05 | 4211 | 4133 | Constant torque | Mill | Private |
| M11 | Plant air compressor, rotary screw | 50 |   | 93 | 94.5 | 3690 | 1781 | 1788 | 33.79 | 33.37 | 1979 | 1550 | Constant torque | Mill | Private |
| M12 | Trim saw drive | 100 |   | 92.4 | 95.4 | 6870 | 1779 | 1788 | 65.47 | 63.71 | 14144 | 12091 | Constant torque | Mill | Private |
|   | Group | Motors | Predicted | Realised | Realised, % | With speed effect | Realised ÷ that, % | Mean exponent |   |   |   |   |   |   |   |
|   | All 36 | 36 | 131293 | 82100.1 | 0.6253 | 81555.2 | 1.0067 |   |   |   |   |   |   |   |   |
|   | Centrifugal, fixed speed | 19 | 61213 | 20963.3 | 0.3425 | 20765.7 | 1.0095 | 3.0111 |   |   |   |   |   |   |   |
|   | Constant torque and positive displacement | 14 | 59108.7 | 50806.1 | 0.8595 | 49817.7 | 1.0198 | 0.9298 |   |   |   |   |   |   |   |
|   | On variable-speed drive | 3 | 10971.8 | 10330.7 | 0.9416 | 10971.8 | 0.9416 |   |   |   |   |   |   |   |   |
|   | Public bodies, all | 24 | 71937.3 | 36067.3 | 0.5014 | 36331.9 | 0.9927 |   |   |   |   |   |   |   |   |
|   | Public, centrifugal | 16 | 51910.8 | 18566.9 | 0.3577 | 17982.8 | 1.0325 | 2.9789 |   |   |   |   |   |   |   |
|   | Public, constant torque | 5 | 9054.74 | 7169.7 | 0.7918 | 7377.37 | 0.9719 | 1.0746 |   |   |   |   |   |   |   |
|   | Mill, all | 12 | 59356.1 | 46032.8 | 0.7755 | 45223.3 | 1.0179 |   |   |   |   |   |   |   |   |
|   | Mill, centrifugal | 3 | 9302.2 | 2396.4 | 0.2576 | 2782.9 | 0.8611 | 3.1832 |   |   |   |   |   |   |   |
|   | Mill, constant torque | 9 | 50053.9 | 43636.4 | 0.8718 | 42440.4 | 1.0282 | 0.8494 |   |   |   |   |   |   |   |
|   | Like for like, the private mill’s fans did no better than the public bodies’ pumps and fans. The owner makes no difference once the machine is known. The mill looks better because nine of its twelve motors drive conveyors, saws, compressors and hydraulic units. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Water authority, fixed-speed centrifugal | 7 | 20121.8 | 4979 | 0.2474 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Walk to house basis**

| From each study’s headline to the house basis, one change at a time |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each row keeps the changes above it. Order affects the size of each step but not the start or the end. |   |   |   |   |   |   |   |   |   |   |
| L-006 (234 t for replacing) |   |   |   |   |   |   |   |   |   |   |
| Change made | Shaft kW | Old nameplate | Rewind loss, points | New eff. | Hours/yr | Years | Grid, kg/kWh | New less rewind, t | Net saving from replacing, t | Step, t |
| As published | 55.95 | 0.924 | 1.5 | 0.954 | 8000 | 15 | 0.68 | 2.9 | 234.014 |   |
| 10 years, not 15 | 55.95 | 0.924 | 1.5 | 0.954 | 8000 | 10 | 0.68 | 2.9 | 155.043 | -78.9713 |
| 4,000 hours, not 8,000 | 55.95 | 0.924 | 1.5 | 0.954 | 4000 | 10 | 0.68 | 2.9 | 76.0713 | -78.9713 |
| Our grid, 0.42 not 0.68 | 55.95 | 0.924 | 1.5 | 0.954 | 4000 | 10 | 0.42 | 2.9 | 45.8764 | -30.1949 |
| Measured rewind loss, 0.1 not 1.5 points | 55.95 | 0.924 | 0.1 | 0.954 | 4000 | 10 | 0.42 | 2.9 | 30.1918 | -15.6845 |
| Count the rewind and L-005’s factory figure | 55.95 | 0.924 | 0.1 | 0.954 | 4000 | 10 | 0.42 | 2.71 | 30.3818 | 0.19 |
| Energy Efficient old motor, not Standard | 55.95 | 0.945 | 0.1 | 0.954 | 4000 | 10 | 0.42 | 2.71 | 7.7273 | -22.6545 |
| L-005 (0.39 t for rewinding) |   |   |   |   |   |   |   |   |   |   |
| Change made | Shaft kW | Old nameplate | Rewind loss, points | New eff. | Hours/yr | Years | Grid, kg/kWh | New less rewind, t | Net saving from replacing, t | Step, t |
| As published | 56.25 | 0.94 | 0.2 | 0.95 | 6000 | 10 | 0.03 | 1.75 | -0.3865 |   |
| Remove the double-counted recycling credit | 56.25 | 0.94 | 0.2 | 0.95 | 6000 | 10 | 0.03 | 2.71 | -1.3465 | -0.96 |
| Our grid, 0.42 not 0.030 | 56.25 | 0.94 | 0.2 | 0.95 | 6000 | 10 | 0.42 | 2.71 | 16.3788 | 17.7253 |
| 4,000 hours, not 6,000 | 56.25 | 0.94 | 0.2 | 0.95 | 4000 | 10 | 0.42 | 2.71 | 10.0158 | -6.3629 |
| U.S. nameplates and motor | 55.95 | 0.945 | 0.2 | 0.954 | 4000 | 10 | 0.42 | 2.71 | 8.7832 | -1.2326 |
| Measured rewind loss, 0.1 not 0.2 points | 55.95 | 0.945 | 0.1 | 0.954 | 4000 | 10 | 0.42 | 2.71 | 7.7273 | -1.0559 |
| Grid at which the house case (Energy Efficient, load fixed) breaks even, kg CO2e/kWh |   |   |   |   |   |   |   |   | 0.1091 |   |
| Same house case using L-005’s figures after the recycling credit, t |   |   |   |   |   |   |   |   | 8.6873 |   |

**Sheet: Break-even**

| Which way the evidence points: old motor × duty × core test |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 hp house motor unless stated. Positive = replacing is better. This sheet is the arithmetic behind the one-page guide. |   |   |   |   |   |   |   |   |   |   |   |   |
| Old motor | Duty | Case | hp | Old nameplate | Rewind loss, points | New eff. | Speed ratio | Exponent | kW saved | Net at house hours, t | Break-even, h/yr | Extra carbon to make new, t |
| Standard | On variable-speed drive | Core test passed, best estimate | 100 | 0.924 | 0.1 | 0.954 | 1.0056 | 0 | 1.9698 | 30.3818 | 330 | 2.71 |
| Standard | On variable-speed drive | Core test passed, cautious | 100 | 0.924 | 0.2 | 0.954 | 1.0056 | 0 | 2.0355 | 31.4864 | 320 | 2.71 |
| Standard | On variable-speed drive | Core test failed, no core repair | 100 | 0.924 | 1.3 | 0.954 | 1.0056 | 0 | 2.7682 | 43.7962 | 230 | 2.71 |
| Standard | Constant torque | Core test passed, best estimate | 100 | 0.924 | 0.1 | 0.954 | 1.0056 | 1 | 1.6393 | 24.831 | 390 | 2.71 |
| Standard | Constant torque | Core test passed, cautious | 100 | 0.924 | 0.2 | 0.954 | 1.0056 | 1 | 1.7051 | 25.9355 | 380 | 2.71 |
| Standard | Constant torque | Core test failed, no core repair | 100 | 0.924 | 1.3 | 0.954 | 1.0056 | 1 | 2.4378 | 38.2453 | 260 | 2.71 |
| Standard | Centrifugal, fixed speed | Core test passed, best estimate | 100 | 0.924 | 0.1 | 0.954 | 1.0056 | 3 | 0.9729 | 13.6352 | 660 | 2.71 |
| Standard | Centrifugal, fixed speed | Core test passed, cautious | 100 | 0.924 | 0.2 | 0.954 | 1.0056 | 3 | 1.0387 | 14.7397 | 620 | 2.71 |
| Standard | Centrifugal, fixed speed | Core test failed, no core repair | 100 | 0.924 | 1.3 | 0.954 | 1.0056 | 3 | 1.7714 | 27.0496 | 360 | 2.71 |
| Energy Efficient | On variable-speed drive | Core test passed, best estimate | 100 | 0.945 | 0.1 | 0.954 | 1.0028 | 0 | 0.6213 | 7.7273 | 1040 | 2.71 |
| Energy Efficient | On variable-speed drive | Core test passed, cautious | 100 | 0.945 | 0.2 | 0.954 | 1.0028 | 0 | 0.6841 | 8.7832 | 940 | 2.71 |
| Energy Efficient | On variable-speed drive | Core test failed, no core repair | 100 | 0.945 | 1.3 | 0.954 | 1.0028 | 0 | 1.3844 | 20.5478 | 470 | 2.71 |
| Energy Efficient | Constant torque | Core test passed, best estimate | 100 | 0.945 | 0.1 | 0.954 | 1.0028 | 1 | 0.4565 | 4.9597 | 1410 | 2.71 |
| Energy Efficient | Constant torque | Core test passed, cautious | 100 | 0.945 | 0.2 | 0.954 | 1.0028 | 1 | 0.5194 | 6.0156 | 1240 | 2.71 |
| Energy Efficient | Constant torque | Core test failed, no core repair | 100 | 0.945 | 1.3 | 0.954 | 1.0028 | 1 | 1.2196 | 17.7801 | 530 | 2.71 |
| Energy Efficient | Centrifugal, fixed speed | Core test passed, best estimate | 100 | 0.945 | 0.1 | 0.954 | 1.0028 | 3 | 0.1257 | -0.599 | 5130 | 2.71 |
| Energy Efficient | Centrifugal, fixed speed | Core test passed, cautious | 100 | 0.945 | 0.2 | 0.954 | 1.0028 | 3 | 0.1885 | 0.4569 | 3420 | 2.71 |
| Energy Efficient | Centrifugal, fixed speed | Core test failed, no core repair | 100 | 0.945 | 1.3 | 0.954 | 1.0028 | 3 | 0.8888 | 12.2215 | 730 | 2.71 |
| Premium | On variable-speed drive | Core test passed, best estimate | 100 | 0.954 | 0.1 | 0.954 | 1 | 0 | 0.0615 | -1.6761 | over 8,760 | 2.71 |
| Premium | On variable-speed drive | Core test passed, cautious | 100 | 0.954 | 0.2 | 0.954 | 1 | 0 | 0.1232 | -0.6401 | 5240 | 2.71 |
| Premium | On variable-speed drive | Core test failed, no core repair | 100 | 0.954 | 1.3 | 0.954 | 1 | 0 | 0.8102 | 10.9018 | 800 | 2.71 |
| Premium | Constant torque | Core test passed, best estimate | 100 | 0.954 | 0.1 | 0.954 | 1 | 1 | 0.0615 | -1.6761 | over 8,760 | 2.71 |
| Premium | Constant torque | Core test passed, cautious | 100 | 0.954 | 0.2 | 0.954 | 1 | 1 | 0.1232 | -0.6401 | 5240 | 2.71 |
| Premium | Constant torque | Core test failed, no core repair | 100 | 0.954 | 1.3 | 0.954 | 1 | 1 | 0.8102 | 10.9018 | 800 | 2.71 |
| Premium | Centrifugal, fixed speed | Core test passed, best estimate | 100 | 0.954 | 0.1 | 0.954 | 1 | 3 | 0.0615 | -1.6761 | over 8,760 | 2.71 |
| Premium | Centrifugal, fixed speed | Core test passed, cautious | 100 | 0.954 | 0.2 | 0.954 | 1 | 3 | 0.1232 | -0.6401 | 5240 | 2.71 |
| Premium | Centrifugal, fixed speed | Core test failed, no core repair | 100 | 0.954 | 1.3 | 0.954 | 1 | 3 | 0.8102 | 10.9018 | 800 | 2.71 |
| Same comparison against a Super Premium motor (100 to 250 hp, made from June 1, 2027). Speed unknown, so load held fixed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Standard | Load fixed | Core test passed, best estimate | 100 | 0.924 | 0.1 | 0.962 | 1 | 0 | 2.4575 | 38.5755 | 260 | 2.71 |
| Energy Efficient | Load fixed | Core test passed, best estimate | 100 | 0.945 | 0.1 | 0.962 | 1 | 0 | 1.109 | 15.9209 | 580 | 2.71 |
| Premium | Load fixed | Core test passed, best estimate | 100 | 0.954 | 0.1 | 0.962 | 1 | 0 | 0.5493 | 6.5175 | 1170 | 2.71 |
| Other sizes, Energy Efficient old motor on a fixed-speed centrifugal load. Making and rewinding carbon scaled with hp (our assumption). |   |   |   |   |   |   |   |   |   |   |   |   |
| Energy Efficient | Centrifugal, fixed speed | L-006 catalog speeds | 50 | 0.93 | 0.1 | 0.945 | 1.0028 | 3 | 0.259 | 2.9958 | 1250 | 1.355 |
| Energy Efficient | Centrifugal, fixed speed | L-012 tachometer mean | 75 | 0.941 | 0.1 | 0.954 | 1.0024 | 3 | 0.3439 | 3.7446 | 1410 | 2.0325 |
| Energy Efficient | Centrifugal, fixed speed | L-012 tachometer mean | 150 | 0.95 | 0.1 | 0.958 | 1.0028 | 3 | 0.0923 | -2.5139 | over 8,760 | 4.065 |
| Energy Efficient | Centrifugal, fixed speed | L-006 catalog speeds | 200 | 0.95 | 0.1 | 0.962 | 1.0017 | 3 | 1.006 | 11.48 | 1280 | 5.42 |

**Sheet: Water district**

| Leticia’s quote: twelve 100 hp Energy Efficient motors on fixed-speed split-case pumps |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Same method as the house basis, with the customer’s 6,000 hours. Assumes the district is on our regional grid. |   |   |   |   |   |   |   |   |   |
| Motors | 12 |   |   |   |   |   |   |   |   |
| Hours a year | 6000 |   |   |   |   |   |   |   |   |
| Brochure figure, t per motor | 234 |   |   |   |   |   |   |   |   |
| Brochure figure × twelve, t | 2808 |   |   |   |   |   |   |   |   |
| Case | Old motor loss, points | Speed ratio | Exponent | kW saved | kWh a year per motor | Net t per motor, 10 yr | Net t, all motors | Extra to make new, t | What it means |
| Best estimate: failed motor, pump runs the same hours | 0.1 | 1.0028 | 3 | 0.1257 | 753.939 | 0.4565 | 5.4785 | 2.71 | Catalog speeds, 1,780 to 1,785 rpm. Zero, within the uncertainty. |
| Low end: larger speed step | 0.1 | 1.0034 | 3 | 0.021 | 126.152 | -2.1802 | -26.162 | 2.71 | Largest step metered in L-012 on a 100 hp motor |
| High end: smaller speed step, cautious rewind loss | 0.2 | 1.0021 | 3 | 0.3139 | 1883.18 | 5.1993 | 62.3922 | 2.71 | Catalog slip scaled to 75 % load |
| Same volume pumped, so slightly fewer hours | 0.1 | 1.0028 | 2 | 0.2913 | 1747.95 | 4.6314 | 55.5765 | 2.71 | If the faster pump fills the tank sooner and shuts off. Energy per gallon then follows the square of speed. |
| Ceiling: pump brought back to its old shaft load | 0.1 | 1 | 0 | 0.6213 | 3727.61 | 12.946 | 155.352 | 2.71 | The most the motor change alone could deliver. Needs the impeller trimmed or the speed held. |
| Motor still running, replaced early | 0 | 1.0028 | 3 | 0.0629 | 377.627 | -1.464 | -17.5676 | 3.05 | No rewind is avoided, so the whole new motor counts. Better to wait for the failure. |
| Nameplate saving per motor, kWh a year (no speed effect) |   |   |   |   | 3727.61 |   |   |   |   |
| Share of it left after the speed effect |   |   |   |   | 0.2023 |   |   |   |   |

… (3 more sheets in the original file: Displacement, Coverage, Jobs FY2026)

## PS-REG-04\_Evidence\_Register\_2026.docx

[Open the file](output/PS-REG-04_Evidence_Register_2026.docx) · Word document, 302 KB

Evidence register, 2026 edition. October 2026. Owner: Rebecca Walker. Prepared by Product Stewardship. Next edition due October 2027.

#### 1. What to do now

**A good rewind costs about a tenth of a point of efficiency, provided the motor passes the core test. A Premium replacement usually has the smaller carbon footprint, but by far less than our brochure says. On fixed-speed pumps and fans the advantage can disappear, and a motor that is already Premium is better rewound.** Of our ten statements, one stays, seven change and two go.

[TABLE]

**All teams:** take down the 234-ton and 200-ton figures, the “no loss” and “three independent programs” wording, and “lower carbon over its whole life.” Section 4 has the replacements. Sales and the repair counter now quote the same sentence (E5).

#### 2. What the literature says, taken together

The eight papers look as if they contradict one another. Most of the conflict comes from what each compared with what. Once they are put on one basis, they largely agree.

##### How much efficiency does a rewind cost?

**They agree** that burnout temperature and core damage decide the result. Motors burned out at 400 to 480 °C lost 0.60 points; those held to 370 °C lost 0.10 (L-001). L-003 found 0.20 under the same limit. L-002 traced more than half the added loss to the core.

**They seem to disagree** by a factor of ten: 0.10 in L-001, 0.69 in L-013, 0.96 in L-011. There are three reasons.

- **The yardstick.** L-011 is the paper we have been waiting for, the first on motors that really failed. Nobody knew their efficiency before they failed, so it compared them with their nameplates. It also tested twelve motors that had never been rewound, only to check the rig. Those averaged 0.55 points below nameplate too. The authors print this in an appendix and do not use it. Take it off, and the rewound motors were 0.41 points worse than untouched ones, not 0.96.

- **The core.** That 0.41 is itself a mixture (Figure 1). The 23 motors that stayed within our 20 % core-loss limit were 0.10 below the check motors, the same as L-001 found on healthy motors. The eight that went over were 1.30 below. All six slot ground faults were among the eight.

- **Double counting.** L-013 averages six studies, but two are the same motors. All sixteen in L-002 match an L-001 motor on poles and on efficiency before and after, to the second decimal. L-002 itself says they came from the Calder store. L-013 also mixes shops that controlled temperature with shops that did not. Keep only the controlled results and the average is **0.11 points (0.06 to 0.16)**, with no disagreement left between the studies.

**Figure 1. The core test separates the good rewinds from the bad ones.** Our reading of L-011 Tables A1 and A2.

(picture)

The comparison with the check motors is ours, made after the event with only twelve motors. It is why E2 is graded Moderate and not High. Two other cautions: the low readings on untouched motors could be age or ordinary spread around a nominal figure, and L-011 cannot say which; and no motor’s core loss rose between 15 and 33 %, so the data support a limit somewhere in that range, not 20 % in particular.

##### Which choice has the smaller carbon footprint?

L-005 says rewind, by 0.4 tons. L-006 says replace, by 234. We have been quoting one at the repair counter and the other in the brochure. **Both do their sums correctly. They differ in what went into them.** Put both on our house basis and they give the same answer, about 8 tons in favor of replacing (Figure 2).

**Figure 2. One answer from two opposite papers.** Each bar keeps the changes above it. House case: failed 100 hp Energy Efficient motor, load held fixed.

(picture)

L-005 is a Nordic study with electricity at 0.030 kg CO2e per kWh. Ours is 0.42. That alone reverses its conclusion. It also counts recycled metal twice, as a cheaper input and again as a credit at the end. We use its figures before the credit: 3.05 tons to make the motor, 0.34 to rewind it. L-006 was paid for by a trade group of motor makers and takes the favorable end of every input, including a 1.5-point rewind loss from two series of 1990 and 1995 with no temperature limit.

The house case would tip back toward rewinding only if our grid averaged below about 0.11 kg per kWh over the ten years. Grids have generally been getting cleaner (general knowledge, not from the folder), so a flat 0.42 leans a little toward replacing.

##### Does the new motor deliver what its nameplate promises?

L-012 metered 36 replacements and found 63 % of the predicted saving: 50 % at two public bodies and 78 % at a private mill. The authors blame staff behavior. **Their readings are good, but their explanation does not fit them.** Sorted by what the motor drives, the gap between owners disappears (Figure 3).

**Figure 3. The machine decides the saving, not the owner.** L-012 Table A1, re-sorted.

(picture)

The cause is in a column the authors printed “for completeness.” A more efficient motor usually slips less, so it turns a little faster, here by 0.2 to 0.6 %. On a centrifugal pump or fan, power rises with roughly the cube of speed (standard engineering, not from the folder). Put the measured speeds into that rule and the predicted total for the 36 is within 1 % of what the meters found. The 0.2 to 0.4 % rise in flow that the authors took as a sign of rebound matches the speed increase. At 100 hp, going from Energy Efficient to Premium gains 0.9 % in efficiency and the speed step costs 0.8 %. The limits are real: three sites, two weeks of metering before and after, no control motors, and only three motors on drives.

This matters for our own method. The house basis assumes the load is the same before and after, so it cannot see this effect. **We suggest adding a duty line to the house basis next year.** Here the pump and fan case is shown separately.

##### Does a rewind save a new motor from being made?

L-014 is the only study, and a good fit: 1,146 repairs at plants in the central and southern United States. Between 41 and 81 % took the place of a purchase, depending on size. In most other cases a new motor had already been bought to get the line running. This does not weaken the case for a rewind at the counter. A customer choosing today between rewinding and buying is, by that choice, displacing one for one. The rates apply to company totals, as on Beatriz’s page.

##### Where they agree, where they don’t, and why

| **Question**          | **Agree**                                                                        | **Disagree**                        | **Why**                                                                                        |
|-----------------------|----------------------------------------------------------------------------------|-------------------------------------|------------------------------------------------------------------------------------------------|
| Rewind loss           | Controlled burnout and a sound core keep it near 0.1 point (L-001, L-003, L-011) | 0.1, 0.7 or 1.0                     | Nameplate used as the yardstick; old uncontrolled shops averaged in; same motors counted twice |
| Carbon over ten years | Both life-cycle papers favor replacing once on our grid                          | Rewind by 0.4 t or replace by 234 t | Grid, hours, years, old motor and rewind loss                                                  |
| Savings delivered     | Metered savings fall short of nameplate at all three sites                       | “Public bodies are careless”        | Pumps and fans speed up; the public sites have more of them                                    |
| Repeat rewinds        | Nothing: it is one set of four motors, reported three times                      | —                                   | 0.20 against 0.10 points; too few to tell                                                      |

#### 3. One-page guide: rewind, replace, or can’t tell

Carbon only, for a **failed** motor with a Premium motor as the alternative. Figures are metric tons of CO2e over ten years for a 100 hp four-pole motor at 4,000 hours a year on our grid. Plus favors replacing, minus favors rewinding. “Above” gives the break-even hours a year.

[TABLE]

**How to use it**

1.  **Test the core first.** It overrides everything else on this page.

2.  **Read the nameplate, then ask what the motor drives** and whether it is already on a drive.

3.  **Ask for hours.** Below the break-even, rewind. Within about a third either side, call it even.

4.  **If it lands on “can’t tell,” say so,** and let price, delivery and fit decide.

**What it leaves out.** Purchase price, downtime, delivery and the electricity bill. Also motors still running: replacing one early avoids no rewind, so the new motor carries its full 3 tons. On the “leans replace” sizes the carbon of making and rewinding is scaled with horsepower, which is our assumption. The “failed” rows use the 1.3-point average from eight motors. No study we hold measures what restacking a core restores.

**Confidence.** Drive and conveyor columns: Moderate. Pump and fan column: Low, one metering study, although the physics is well established. June 2027 row: Low.

#### 4. Standing statements, 2026

Quote the bold wording exactly as written. The 2025 wording is in gray beneath it, and the workbook sets the two side by side.

[TABLE]

**A correction to our own grading.** The scale says one study is Low. In 2025 we graded E1, E4, E5 and E6 Moderate on a single study each. This edition applies the scale as written, which is why some grades fall even where the evidence has not weakened.

#### 5. How much of our floor the research speaks to

Less than half. Every rewind-efficiency test we hold was on motors of 50 to 200 hp. Counts are from the fiscal 2026 job list (612 jobs).

| **What we want to know**                         | **What has been studied**                   | **Our jobs inside it** |
|--------------------------------------------------|---------------------------------------------|------------------------|
| Whether a controlled rewind holds its efficiency | 50 to 200 hp; 2, 4 and 6 poles              | 268 (44 %)             |
| The same, on motors that failed in service       | 50 to 200 hp; 4 poles                       | 186 (30 %)             |
| Whether the Premium motor delivers its saving    | 50 to 150 hp; 4 poles                       | 169 (28 %)             |
| Whether the rewind displaced a new motor         | All sizes                                   | 612 (100 %)            |
| No efficiency evidence at all                    | Under 50 hp: 280 jobs. Over 200 hp: 50 jobs | 330 (54 %)             |

The job list also shows things the shop can act on:

- **211 motors had no core test,** 58 of them between 50 and 200 hp. Sixty-four of the 211 came in with a ground fault or a rotor rub, the kinds of failure that went with core damage in L-011.

- **37 motors went over the 20 % limit.** Eighteen had the core restacked, but the list shows no reading after the repair. Nineteen were rewound as they were, with the customer’s approval. None of the 37 should carry an efficiency claim unless a later test clears it.

- **186 had been rewound before and 71 had no known history,** so the withdrawn E9 touched up to four jobs in ten.

- **50 were Premium motors of 100 to 250 hp.** Jobs like these are where the answer starts to move in June 2027.

- **191 motors qualify for the tag.** Of the 203 in the size range that passed the core test, twelve are eight-pole, which no test covers. The list does not record burnout temperature, so this count assumes SP-11 was followed. Check the oven chart before a tag goes on.

#### 6. Basis, grades and sources

**House basis, unchanged from 2025:** 100 hp (74.6 kW) four-pole TEFC motor across the line; 75 % load, the same before and after; 4,000 hours a year; 10 years; 0.42 kg CO2e per kWh, held flat; GWP100, net of making the motor and doing the rewind; nominal efficiency 92.4 % Standard, 94.5 % Energy Efficient, 95.4 % Premium.

**Set for this edition:** rewind loss 0.1 point, with 0.2 as the cautious case (L-001, L-003, L-011); 3.05 tons to make a 100 hp motor and 0.34 to rewind one (L-005, before recycling credit); speeds 1,775, 1,780 and 1,785 rpm (L-006). For Leticia’s quote we used her 6,000 hours, assumed the district is on our grid, and treated all twelve motors as failed.

**Where we lean on our own knowledge and not the folder:** the rule that pump and fan power rises with the cube of speed; the sorting of driven machines into duties; the remark that grids are getting cleaner; and the advice to look at throttling. The comparison of L-011’s motors with its check motors, the matching of L-001 with L-002 and the re-run of the L-013 average are our calculations from the papers’ own tables.

**Grades, unchanged:** High, at least three independent measured studies agree under conditions close to ours. Moderate, two independent studies agree, or several agree under conditions that differ in ways we can account for. Low, one study or indirect evidence. Not established, evidence absent, too thin or in conflict; may not be quoted.

| **No.** | **Reference**                                                                                                                        | **Added** | **Held as**                    | **Use it for**                                  |
|---------|--------------------------------------------------------------------------------------------------------------------------------------|-----------|--------------------------------|-------------------------------------------------|
| L-001   | Harnvik, E., et al. 2018. Full-load efficiency of 24 induction motors before and after rewinding. Rotating Machinery Practice 31(2). | 2021      | Full text                      | Controlled rewind loss (Group B)                |
| L-002   | Adeyinka-Brandt, S., et al. 2020. Where do the extra watts go? Transactions on Machine Losses 12.                                    | 2021      | Full text                      | Why losses rise. Count with L-001               |
| L-003   | Mottershead, G. 2009. Rewind performance of twelve utility-owned motors. Regional Power Research Note 09-16.                         | 2021      | Abstract and results page only | Second controlled program                       |
| L-005   | Sjöqvarn, I., and T. Haldbakk. 2022. Rewind or replace? Nordic Journal of Life Cycle Studies 14(3).                                  | 2023      | Full text                      | Carbon of making and rewinding                  |
| L-006   | Kettleworth, B., and A. Dunmarrow. 2021. Replace on failure. Energy Efficient Drives Quarterly 9(4).                                 | 2022      | Full text                      | Nameplates and speeds, not its totals           |
| L-011   | Wexcombe, O., et al. 2025. Efficiency of rewound motors returned from the field. Journal of Maintenance and Asset Research 19(4).    | 2026      | Full text                      | Failed motors; the core test                    |
| L-012   | Marchbanks-Oyelaran, F., et al. 2025. Rebound in the basement. Energy and Behaviour in Organisations 6.                              | 2026      | Full text                      | Metered savings and speeds, not its explanation |
| L-013   | Vanterpoole, C., and N. Rushbrooke. 2026. The efficiency cost of rewinding electric motors. Circular Production Review 8, 112.       | 2026      | Full text                      | Its table of older studies, not its average     |
| L-014   | Castellbrook, V., and Y. Nakasato-Reeve. 2026. Does a repaired motor replace a new one? Journal of Product Life Extension 5(2).      | 2026      | Full text                      | Displacement by size; June 2027 rule            |

L-004 and L-007 to L-010 are in the shop-environment register, PS-REG-06. Brackenholt (1990) and Ishigaki and Corrane (1995) are known to us only through L-013.

#### 7. Open points carried forward

- Closed: a test of motors that failed in service (L-011); a source for E7 (L-014); E4 and E5 contradicting each other.

- Still nothing on rewind efficiency below 50 hp, which is 46 % of our jobs, or above 200 hp.

- L-001 says its motors are kept at the Calder laboratory and are open to other investigators. L-011’s authors might be asked for speeds or for more check motors.

- Confirm the June 1, 2027 rule before E10 is printed. L-014 describes it as it stood in spring 2026.

- Look for rated speeds of Super Premium motors. Until we have them we cannot advise on pumps and fans from June 2027.

- Record burnout temperature, and a core reading after restacking, on every job.

#### 8. Revision history

| **Edition**  | **Change**                                                                                                                                                        |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| October 2021 | First edition. Statements E1 to E3, E8 and E9.                                                                                                                    |
| October 2022 | E5 and E6 added after L-006 was received.                                                                                                                         |
| October 2023 | E4 added after L-005 was received. House basis written down for the first time.                                                                                   |
| October 2024 | No new literature. E10 added. Grid factor updated from 0.45 to 0.42.                                                                                              |
| October 2025 | No new literature received before the cut-off. E7 moved from Moderate to Low.                                                                                     |
| October 2026 | L-011 to L-014 added. E8 stays. E1, E2, E3, E5, E6, E7 and E10 reworded. E4 and E9 retired. L-002 no longer counted as separate from L-001. One-page guide added. |
