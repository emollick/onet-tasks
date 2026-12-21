# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-27-014\_Savings\_Calculation.xlsx

[Open the file](output/CR-27-014_Savings_Calculation.xlsx) · Excel workbook, 1.1 MB

**Sheet: Summary**

| CR-27-014  Plant 2 compressed air package: savings summary |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Savings against how the plant runs today. 2027 calendar, current rates, no escalation. Every figure links to the Scenarios sheet. |   |   |   |   |   |   |   |   |   |
| 1. Full package |   |   |   |   |   |   |   |   |   |
|   | kWh per year | Peak kW | Therms per year | Energy \$ | Demand \$ | Gas \$ | Total \$ |   |   |
| Normal year | 1,331,612.92 | 188.709 | 8626.7 | 72572.9 | 31193.5 | 7936.56 | 111703 |   |   |
| 2027 budget (calendar year) | 1,331,612.92 | 188.709 | 8626.7 | 72572.9 | 15380.6 | 7936.56 | 95890 | Budget at: | 95000 |
| Low, normal year | 1,214,973.71 | 101.099 | 6492.99 |   |   |   | 95399.9 |   |   |
| High, normal year | 1,366,413.79 | 192.291 | 9558.62 |   |   |   | 114022 |   |   |
| Share of today's compressor kWh saved | 0.6343 |   |   |   |   |   |   |   |   |
| 2. Each measure on its own, and what the package loses without it (normal year) |   |   |   |   |   |   |   |   |   |
|   | If it were the only one approved |   |   |   | What the package loses if it is struck |   |   |   | 2027 |
| Measure | kWh | Peak kW | Therms | \$ per year | kWh | Peak kW | Therms | \$ per year | 2027 budget falls by \$ |
| ECM-1  Leak repair | 136133 | 14.8662 | 0 | 9876.62 | 302853 | 33.696 | -2852.54 | 19451.1 | 16210 |
| ECM-2  Dryer purge control | 76422.3 | 4.9597 | 0 | 4984.85 | 161279 | 7.5477 | -1716.18 | 8458.43 | 7732.44 |
| ECM-3  Gluer nozzles | 54338.8 | 9.4292 | 0 | 4520.12 | 134715 | 18.4188 | -1123.45 | 9353.04 | 7581.38 |
| ECM-4  Header pressure | 39136.4 | 5.5354 | 0 | 3047.94 | 56728.8 | 7.5374 | -512.857 | 3865.82 | 3140.82 |
| ECM-5  VSD and sequencer | 413981 | 65.2805 | 0 | 33352.8 | 903983 | 144.009 | -3184.21 | 70142.2 | 57354.9 |
| ECM-6  Heat recovery | -8569.96 | 0 | 14521.5 | 12892.7 | -6806.27 | 0 | 8626.7 | 7565.62 | 7565.62 |
| Simple sum of the six (not the package) | 711441 | 100.071 | 14521.5 | 68675.1 | 1,552,752.19 | 211.208 | -762.533 | 118836 | 99585.1 |
| The six do not add up to the package, on either basis. Measures 1 to 4 reduce the air needed, but only the sequencer (ECM-5) turns machines off when less is needed. |   |   |   |   |   |   |   |   |   |
| Negative therms: striking an electric measure leaves the compressors giving off more heat, so heat recovery saves a little more gas. |   |   |   |   |   |   |   |   |   |
| Peak kW is the cut at the hour the whole plant peaks. Demand dollars use the Billing Demand rule month by month (Demand sheet). |   |   |   |   |   |   |   |   |   |
| 3. Header set point used with ECM-4, psig: the lowest that keeps BC-4 at 80 psig (the scope says 85) |   |   |   |   |   |   |   |   |   |
| Full package | ECM-4 alone | ECM-1 struck | ECM-2 struck | ECM-3 struck | ECM-5 struck | ECM-6 struck |   |   |   |
| 89 | 97 | 93 | 89 | 92 | 89 | 89 |   |   |   |
| 4. Haverly's total and ours |   |   |   |   |   |   |   |   |   |
| Step | \$ per year |   |   |   |   |   |   |   |   |
| Haverly total | 206746 |   |   |   |   |   |   |   |   |
| Gas: they claim more than the warehouse burns | -25919.4 |   |   |   |   |   |   |   |   |
| Electricity: six separate estimates added up, to over 90% of all the compressors use | -53044.8 |   |   |   |   |   |   |   |   |
| Price: average bill cost used instead of what a saved kWh is worth | -16078.7 |   |   |   |   |   |   |   |   |
| Our total, normal year | 111703 |   |   |   |   |   |   |   |   |
| 5. Try your own combination: type 1 (approved) or 0 (struck) in the yellow cells |   |   |   |   |   |   |   |   |   |
|   | ECM-1 | ECM-2 | ECM-3 | ECM-4 | ECM-5 | ECM-6 |   |   |   |
| Approved? | 1 | 1 | 1 | 1 | 1 | 1 |   |   |   |
| Result | kWh per year | Peak kW | Therms per year | \$ normal year | \$ 2027 | Header psig |   |   |   |
| This combination saves | 1,331,612.92 | 188.709 | 8626.7 | 111703 | 95890 | 89 |   |   |   |
| Self-checks | All 13 OK |   |   |   |   |   |   |   |   |
| Where to look |   |   |   |   |   |   |   |   |   |
| Inputs | every number typed in, its source, and the assumptions (yellow) |   |   |   |   |   |   |   |   |
| Scenarios | all cases and their results |   |   |   |   |   |   |   |   |
| Calc | the year, flow band by flow band, for every case |   |   |   |   |   |   |   |   |
| Profile, Log | the yearly load profile, and the logger data it is built from |   |   |   |   |   |   |   |   |
| Calendar, Leaks, Users | 2027 days, leak tags, machine air use by shift |   |   |   |   |   |   |   |   |
| Compressors, Pressure | power curves fitted to the log; header set point test for BC-4 |   |   |   |   |   |   |   |   |
| Heat, Demand | gas displaced; monthly billing demand for a normal year and for 2027 |   |   |   |   |   |   |   |   |
| Range, Haverly, Checks | low and high; the bridge to Haverly; self-checks |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Blue = typed in from a source document. Yellow = my assumption; change it here and everything recalculates. Black = formula. |   |   |   |
| Compressors |   |   |   |
| Item | Value | Unit | Source or reason |
| C-1 rated capacity | 680 | cfm | Data sheet NR-150A row 4 (at 100 psig) |
| C-1 power, fully loaded | 127.4 | kW | Data sheet row 7. Log reads 127.4 kW in every production shift. |
| C-1 power, unloaded (zero flow) | 35.8 | kW | Data sheet row 8 |
| C-2 rated capacity | 680 | cfm | Data sheet NR-150W |
| C-2 power at rated capacity | 130.6 | kW | Data sheet NR-150W |
| C-3 rated capacity | 440 | cfm | Data sheet NR-100A |
| C-3 power at rated capacity | 87.1 | kW | Data sheet NR-100A |
| C-2 / C-3 power at zero flow, share of full | 0.7 | fraction | Not published. Fitted to the May log: see fit on the Compressors sheet (0.70 intercept, 0.30 slope). |
| NV-75A maximum capacity | 352 | cfm | Data sheet NV-75A; full curve is on the Compressors sheet |
| NV-75A minimum capacity | 72 | cfm | Data sheet NV-75A |
| Power change per psi of header pressure | 0.005 | per psi | Common rule, 1% per 2 psi. Haverly uses the same. |
| Dryer DR-1 |   |   |   |
| Item | Value | Unit | Source or reason |
| Purge today, fixed timer | 240 | cfm | Data sheet: 15% of 1,600 cfm rated flow, all hours, whatever the load. The header drop in the log fits best with 240 cfm leaving at the dryer. |
| Purge with dew point switching, share of flow entering dryer | 0.15 | fraction | Purge per regeneration is unchanged, so purge falls in line with air dried. It does not go to zero. |
| Air uses and leaks |   |   |   |
| Item | Value | Unit | Source or reason |
| Steady uses: ink kitchen, adhesive, riser | 50 | cfm | Air users list, 24/7, regulated at 40 psig |
| N-48 nozzle flow at 80 psig | 4.8 | cfm | Data sheet N-48 |
| Gluer regulator setting | 60 | psig | Gluer blow-offs sheet and Attachment A |
| N-48 nozzle flow at 60 psig | 3.7863 | cfm | Scaled by absolute pressure |
| Leak repair threshold | 4 | cfm | Attachment A Rev C, ECM-1 (4 cfm or more) |
| Atmospheric pressure | 14.7 | psi | Same basis as data sheets |
| Header and BC-4 |   |   |   |
| Item | Value | Unit | Source or reason |
| Header set point today | 100 | psig | Log PT-1 average; M. Choi email |
| Header set point in scope of ECM-4 | 85 | psig | Attachment A |
| BC-4 minimum at machine inlet | 80 | psig | M. Choi email, item 3 |
| Exponent, pressure drop against flow | 1.85 | - | Standard for compressed air in pipe. Fits the log at every load level. |
| Heat recovery |   |   |   |
| Item | Value | Unit | Source or reason |
| Share of compressor input power delivered to the warehouse as heat | 0.8 | fraction | No figure in the folder. Published guides give 50 to 90% for air-cooled screws. Range tested. |
| Unit heater efficiency | 0.8 | fraction | Utility history, gas sheet (nameplate) |
| Booster fan | 2.2 | kW each | Attachment A, ECM-6 |
| Therms per kWh | 0.0341 | therm/kWh | Unit conversion |
| Warehouse temperature held | 60 | degF | Utility history, gas sheet |
| Spread (standard deviation) of hourly outdoor temperature within a month | 10 | degF | Used to find the hours when the warehouse needs less heat than the compressors give off. With 10 degF the metered gas per degree comes out nearly the same in Nov to Mar. |
| Prices (current rates, no escalation) |   |   |   |
| Item | Value | Unit | Source or reason |
| Energy charge | 0.0418 | \$/kWh | Schedule LP-12 |
| Wholesale power cost adjustment | 0.0109 | \$/kWh | Schedule LP-12, fixed for 2026 and 2027 |
| Environmental rider | 0.0018 | \$/kWh | Schedule LP-12 |
| Price of one kWh saved | 0.0545 | \$/kWh | Sum of the three |
| Demand charge | 14.25 | \$/kW-month | Schedule LP-12, on Billing Demand |
| Service charge | 650 | \$/month | Schedule LP-12; not affected |
| Summer carry-over (June to September peaks) | 0.95 | fraction | Schedule LP-12, Billing Demand (b) |
| Other-month carry-over | 0.6 | fraction | Schedule LP-12, Billing Demand (c) |
| Contract minimum | 1500 | kW | Schedule LP-12, Billing Demand (d) |
| Gas | 0.92 | \$/therm | Utility history, gas sheet, delivered price 2027 |
| Other assumptions and judgments |   |   |   |
| Baseline is the plant as it runs today: C-1 always on; C-2 on from first crew to last; C-3 on 06:00 to 22:00 on crewed days (M. Choi, 3 June). May is taken as typical of the year, as she says. |   |   |   |
| Every case uses the 2027 calendar: 244 three-shift weekdays, 30 two-shift Saturdays, 91 down days. |   |   |   |
| Leaks: the survey's open tags add up to 314.5 cfm on always-pressurized lines, but the night meter leaves room for only about 230. All survey flows are scaled to that. The same factor then balances all five production shifts within 2%. |   |   |   |
| Tags 'Fixed on spot' (closed 6 May, before logging began) and 'Void' duplicates are not counted as savings. Machine-side tags count only while the machine is crewed. |   |   |   |
| ECM-1 assumes the yearly spring survey keeps repaired leaks closed. The low case assumes a quarter of the benefit leaks back. |   |   |   |
| Without the sequencer (ECM-5), nobody shuts machines off by hand, so C-2 and C-3 stay on and only throttle. This is why measures 1 to 4 save little alone. |   |   |   |

… (11 more rows in the original file)

**Sheet: Scenarios**

| Cases run and their results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one full run of the year on the Calc sheet. Savings are measured against case 0, the plant as it runs today. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Description | ECM-1 | ECM-2 | ECM-3 | ECM-4 | ECM-5 | ECM-6 | Share of leak repair kept | Purge share with ECM-2 | C-1 curve (1 used, 2 slow, 3 straight) | NV-75A left idling beside C-1 (1 = yes) | Set point override, psig | Heat share delivered | Winter heating need, factor | Extra peak kW |
| 0 | Plant as it runs today | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| PKG | Full package, all six | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| A1 | ECM-1 alone: Leak repair | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| A2 | ECM-2 alone: Dryer purge control | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| A3 | ECM-3 alone: Gluer nozzles | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| A4 | ECM-4 alone: Header pressure | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| A5 | ECM-5 alone: VSD and sequencer | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| A6 | ECM-6 alone: Heat recovery | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| S1 | Package with ECM-1 struck | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| S2 | Package with ECM-2 struck | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| S3 | Package with ECM-3 struck | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| S4 | Package with ECM-4 struck | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| S5 | Package with ECM-5 struck | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| S6 | Package with ECM-6 struck | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| L1 | Low: a quarter of the leak repair leaks back between surveys | 1 | 1 | 1 | 1 | 1 | 1 | 0.75 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |
| L2 | Low: C-1 unloads more slowly than assumed | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 2 | 0 |   | 0.8 | 1 | 0 |
| L3 | Low: header can only come down to 95 psig | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 | 95 | 0.8 | 1 | 0 |
| L4 | Low: dryer needs 20% purge, not 15% | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.2 | 1 | 0 |   | 0.8 | 1 | 0 |
| L5 | Low: NV-75A is left idling whenever C-1 runs | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 1 |   | 0.8 | 1 | 0 |
| L6 | Low: 60% of compressor heat reaches the warehouse | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.6 | 1 | 0 |
| L7 | Low: mild winter, heating need down 15% | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 0.85 | 0 |
| L8 | Low: C-2 starts once at a summer plant peak | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 86.3919 |
| H2 | High: C-1 unloads better than assumed | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 3 | 0 |   | 0.8 | 1 | 0 |
| H3 | High: header holds at 85 psig as scoped | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 | 85 | 0.8 | 1 | 0 |
| H4 | High: dryer needs only 12% purge | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.12 | 1 | 0 |   | 0.8 | 1 | 0 |
| H6 | High: 90% of compressor heat reaches the warehouse | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.9 | 1 | 0 |
| H7 | High: cold winter, heating need up 15% | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1.15 | 0 |
| TRY | Your own combination: set on the Summary sheet | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.15 | 1 | 0 |   | 0.8 | 1 | 0 |

… (more columns in the original file)

**Sheet: Calc**

| Calculation: every case, every flow band |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row = one flow band in one case. Read left to right: measured flow, what each measure takes off, flow left for the compressors, which machines run, kW, kWh. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Period | Band from, cfm | Hours/yr | Flow measured today | Leaks today | Blow-offs today | Machine use (what is left) | of which unregulated | Header pressure ratio | Leaks after | Blow-offs after | Air needed past dryer | Dryer purge | Flow the compressors must make | Who runs |
| 0 | WD1 | 1000 | 14.7099 | 1038.6 | 319.681 | 265.8 | 163.119 | 110 | 1 | 319.681 | 265.8 | 798.6 | 240 | 1038.6 | By hand |
| 0 | WD1 | 1050 | 85.3173 | 1080.21 | 319.681 | 265.8 | 204.726 | 110 | 1 | 319.681 | 265.8 | 840.207 | 240 | 1080.21 | By hand |
| 0 | WD1 | 1100 | 263.307 | 1128.35 | 319.681 | 265.8 | 252.865 | 110 | 1 | 319.681 | 265.8 | 888.346 | 240 | 1128.35 | By hand |
| 0 | WD1 | 1150 | 567.801 | 1177.8 | 319.681 | 265.8 | 302.317 | 110 | 1 | 319.681 | 265.8 | 937.798 | 240 | 1177.8 | By hand |
| 0 | WD1 | 1200 | 661.944 | 1222.23 | 319.681 | 265.8 | 346.745 | 110 | 1 | 319.681 | 265.8 | 982.227 | 240 | 1222.23 | By hand |
| 0 | WD1 | 1250 | 301.552 | 1267.2 | 319.681 | 265.8 | 391.714 | 110 | 1 | 319.681 | 265.8 | 1027.2 | 240 | 1267.2 | By hand |
| 0 | WD1 | 1300 | 50.0136 | 1315.62 | 319.681 | 265.8 | 440.137 | 110 | 1 | 319.681 | 265.8 | 1075.62 | 240 | 1315.62 | By hand |
| 0 | WD1 | 1350 | 7.3549 | 1377.4 | 319.681 | 265.8 | 501.919 | 110 | 1 | 319.681 | 265.8 | 1137.4 | 240 | 1377.4 | By hand |
| 0 | WD2 | 950 | 26.1429 | 986.5 | 307.977 | 245 | 143.523 | 88 | 1 | 307.977 | 245 | 746.5 | 240 | 986.5 | By hand |
| 0 | WD2 | 1000 | 142.333 | 1029.17 | 307.977 | 245 | 186.197 | 88 | 1 | 307.977 | 245 | 789.173 | 240 | 1029.17 | By hand |
| 0 | WD2 | 1050 | 456.048 | 1079.61 | 307.977 | 245 | 236.632 | 88 | 1 | 307.977 | 245 | 839.608 | 240 | 1079.61 | By hand |
| 0 | WD2 | 1100 | 832.214 | 1124.45 | 307.977 | 245 | 281.47 | 88 | 1 | 307.977 | 245 | 884.447 | 240 | 1124.45 | By hand |
| 0 | WD2 | 1150 | 425.548 | 1169.19 | 307.977 | 245 | 326.214 | 88 | 1 | 307.977 | 245 | 929.191 | 240 | 1169.19 | By hand |
| 0 | WD2 | 1200 | 69.7143 | 1211.19 | 307.977 | 245 | 368.211 | 88 | 1 | 307.977 | 245 | 971.188 | 240 | 1211.19 | By hand |
| 0 | WD3 | 800 | 31.9524 | 839.409 | 288.591 | 161.8 | 99.0182 | 88 | 1 | 288.591 | 161.8 | 599.409 | 240 | 839.409 | By hand |
| 0 | WD3 | 850 | 225.119 | 879.916 | 288.591 | 161.8 | 139.525 | 88 | 1 | 288.591 | 161.8 | 639.916 | 240 | 879.916 | By hand |
| 0 | WD3 | 900 | 1060.24 | 929.106 | 288.591 | 161.8 | 188.715 | 88 | 1 | 288.591 | 161.8 | 689.106 | 240 | 929.106 | By hand |
| 0 | WD3 | 950 | 618.714 | 965.939 | 288.591 | 161.8 | 225.548 | 88 | 1 | 288.591 | 161.8 | 725.939 | 240 | 965.939 | By hand |
| 0 | WD3 | 1000 | 15.9762 | 1010.55 | 288.591 | 161.8 | 270.155 | 88 | 1 | 288.591 | 161.8 | 770.545 | 240 | 1010.55 | By hand |
| 0 | SA1 | 900 | 30 | 936.667 | 290.054 | 203.4 | 153.213 | 66 | 1 | 290.054 | 203.4 | 696.667 | 240 | 936.667 | By hand |
| 0 | SA1 | 950 | 111.25 | 977.584 | 290.054 | 203.4 | 194.13 | 66 | 1 | 290.054 | 203.4 | 737.584 | 240 | 977.584 | By hand |
| 0 | SA1 | 1000 | 98.75 | 1019.32 | 290.054 | 203.4 | 235.863 | 66 | 1 | 290.054 | 203.4 | 779.317 | 240 | 1019.32 | By hand |
| 0 | SA2 | 850 | 8.75 | 887.714 | 290.054 | 203.4 | 104.26 | 66 | 1 | 290.054 | 203.4 | 647.714 | 240 | 887.714 | By hand |
| 0 | SA2 | 900 | 31.25 | 931.08 | 290.054 | 203.4 | 147.626 | 66 | 1 | 290.054 | 203.4 | 691.08 | 240 | 931.08 | By hand |
| 0 | SA2 | 950 | 133.75 | 973.822 | 290.054 | 203.4 | 190.369 | 66 | 1 | 290.054 | 203.4 | 733.822 | 240 | 973.822 | By hand |
| 0 | SA2 | 1000 | 58.75 | 1018.45 | 290.054 | 203.4 | 234.993 | 66 | 1 | 290.054 | 203.4 | 778.447 | 240 | 1018.45 | By hand |
| 0 | SA2 | 1050 | 7.5 | 1063.67 | 290.054 | 203.4 | 280.213 | 66 | 1 | 290.054 | 203.4 | 823.667 | 240 | 1063.67 | By hand |
| 0 | DOWN | 500 | 2424 | 520.068 | 230.068 | 0 | 0 | 0 | 1 | 230.068 | 0 | 280.068 | 240 | 520.068 | By hand |
| PKG | WD1 | 1000 | 14.7099 | 1038.6 | 319.681 | 265.8 | 163.119 | 110 | 0.9041 | 51.2569 | 90.8705 | 344.697 | 60.8289 | 405.526 | C1 |
| PKG | WD1 | 1050 | 85.3173 | 1080.21 | 319.681 | 265.8 | 204.726 | 110 | 0.9041 | 51.2569 | 90.8705 | 386.304 | 68.1713 | 454.475 | C1 |
| PKG | WD1 | 1100 | 263.307 | 1128.35 | 319.681 | 265.8 | 252.865 | 110 | 0.9041 | 51.2569 | 90.8705 | 434.443 | 76.6665 | 511.11 | C1 |
| PKG | WD1 | 1150 | 567.801 | 1177.8 | 319.681 | 265.8 | 302.317 | 110 | 0.9041 | 51.2569 | 90.8705 | 483.895 | 85.3932 | 569.288 | C1 |
| PKG | WD1 | 1200 | 661.944 | 1222.23 | 319.681 | 265.8 | 346.745 | 110 | 0.9041 | 51.2569 | 90.8705 | 528.324 | 93.2336 | 621.557 | C1 |
| PKG | WD1 | 1250 | 301.552 | 1267.2 | 319.681 | 265.8 | 391.714 | 110 | 0.9041 | 51.2569 | 90.8705 | 573.292 | 101.169 | 674.461 | C1 |
| PKG | WD1 | 1300 | 50.0136 | 1315.62 | 319.681 | 265.8 | 440.137 | 110 | 0.9041 | 51.2569 | 90.8705 | 621.715 | 109.714 | 731.429 | C1+NV |
| PKG | WD1 | 1350 | 7.3549 | 1377.4 | 319.681 | 265.8 | 501.919 | 110 | 0.9041 | 51.2569 | 90.8705 | 683.497 | 120.617 | 804.114 | C1+NV |
| PKG | WD2 | 950 | 26.1429 | 986.5 | 307.977 | 245 | 143.523 | 88 | 0.9041 | 47.95 | 83.298 | 316.332 | 55.8233 | 372.155 | C1 |
| PKG | WD2 | 1000 | 142.333 | 1029.17 | 307.977 | 245 | 186.197 | 88 | 0.9041 | 47.95 | 83.298 | 359.005 | 63.3539 | 422.359 | C1 |
| PKG | WD2 | 1050 | 456.048 | 1079.61 | 307.977 | 245 | 236.632 | 88 | 0.9041 | 47.95 | 83.298 | 409.44 | 72.2542 | 481.695 | C1 |
| PKG | WD2 | 1100 | 832.214 | 1124.45 | 307.977 | 245 | 281.47 | 88 | 0.9041 | 47.95 | 83.298 | 454.279 | 80.1668 | 534.446 | C1 |
| PKG | WD2 | 1150 | 425.548 | 1169.19 | 307.977 | 245 | 326.214 | 88 | 0.9041 | 47.95 | 83.298 | 499.023 | 88.0629 | 587.086 | C1 |
| PKG | WD2 | 1200 | 69.7143 | 1211.19 | 307.977 | 245 | 368.211 | 88 | 0.9041 | 47.95 | 83.298 | 541.019 | 95.474 | 636.494 | C1 |
| PKG | WD3 | 800 | 31.9524 | 839.409 | 288.591 | 161.8 | 99.0182 | 88 | 0.9041 | 41.9976 | 53.0078 | 235.584 | 41.5737 | 277.158 | NV |
| PKG | WD3 | 850 | 225.119 | 879.916 | 288.591 | 161.8 | 139.525 | 88 | 0.9041 | 41.9976 | 53.0078 | 276.091 | 48.722 | 324.813 | NV |
| PKG | WD3 | 900 | 1060.24 | 929.106 | 288.591 | 161.8 | 188.715 | 88 | 0.9041 | 41.9976 | 53.0078 | 325.281 | 57.4025 | 382.683 | C1 |
| PKG | WD3 | 950 | 618.714 | 965.939 | 288.591 | 161.8 | 225.548 | 88 | 0.9041 | 41.9976 | 53.0078 | 362.114 | 63.9025 | 426.017 | C1 |
| PKG | WD3 | 1000 | 15.9762 | 1010.55 | 288.591 | 161.8 | 270.155 | 88 | 0.9041 | 41.9976 | 53.0078 | 406.721 | 71.7742 | 478.495 | C1 |
| PKG | SA1 | 900 | 30 | 936.667 | 290.054 | 203.4 | 153.213 | 66 | 0.9041 | 44.9738 | 68.1529 | 310.01 | 54.7076 | 364.717 | C1 |
| PKG | SA1 | 950 | 111.25 | 977.584 | 290.054 | 203.4 | 194.13 | 66 | 0.9041 | 44.9738 | 68.1529 | 350.928 | 61.9284 | 412.856 | C1 |
| PKG | SA1 | 1000 | 98.75 | 1019.32 | 290.054 | 203.4 | 235.863 | 66 | 0.9041 | 44.9738 | 68.1529 | 392.66 | 69.2929 | 461.953 | C1 |
| PKG | SA2 | 850 | 8.75 | 887.714 | 290.054 | 203.4 | 104.26 | 66 | 0.9041 | 44.9738 | 68.1529 | 261.058 | 46.069 | 307.127 | NV |
| PKG | SA2 | 900 | 31.25 | 931.08 | 290.054 | 203.4 | 147.626 | 66 | 0.9041 | 44.9738 | 68.1529 | 304.423 | 53.7217 | 358.145 | C1 |
| PKG | SA2 | 950 | 133.75 | 973.822 | 290.054 | 203.4 | 190.369 | 66 | 0.9041 | 44.9738 | 68.1529 | 347.166 | 61.2645 | 408.43 | C1 |
| PKG | SA2 | 1000 | 58.75 | 1018.45 | 290.054 | 203.4 | 234.993 | 66 | 0.9041 | 44.9738 | 68.1529 | 391.79 | 69.1394 | 460.929 | C1 |
| PKG | SA2 | 1050 | 7.5 | 1063.67 | 290.054 | 203.4 | 280.213 | 66 | 0.9041 | 44.9738 | 68.1529 | 437.01 | 77.1194 | 514.129 | C1 |
| PKG | DOWN | 500 | 2424 | 520.068 | 230.068 | 0 | 0 | 0 | 0.9041 | 31.7462 | 0 | 81.7462 | 14.4258 | 96.172 | NV |
| A1 | WD1 | 1000 | 14.7099 | 1038.6 | 319.681 | 265.8 | 163.119 | 110 | 1 | 56.694 | 265.8 | 535.613 | 240 | 775.613 | By hand |

… (727 more rows and more columns in the original file)

**Sheet: Profile**

| Load profile: from three weeks of logging to a 2027 year |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Day codes follow the logging notes and the 2027 calendar (3 = three shifts, 2 = Saturday two shifts, 0 = down). A production day runs 06:00 to 06:00. |   |   |   |   |   |   |   |   |   |   |   |   |
| Production day logged | Code | Period | Description | Hours in 2027 | Readings | Avg flow FM-1, cfm | C-1 kW | C-2 kW | C-3 kW | Total kW measured | C-2 on today (1 = yes) | C-3 on today (1 = yes) |
| 2026-05-11 | 3 | WD1 | Weekday 1st shift 06-14 | 1952 | 1327 | 1198.97 | 127.439 | 109.585 | 73.0889 | 310.113 | 1 | 1 |
| 2026-05-12 | 3 | WD2 | Weekday 2nd shift 14-22 | 1952 | 1344 | 1118.03 | 127.4 | 106.72 | 71.187 | 305.307 | 1 | 1 |
| 2026-05-13 | 3 | WD3 | Weekday 3rd shift 22-06 | 1952 | 1344 | 934.306 | 127.379 | 106.075 | 0 | 233.454 | 1 | 0 |
| 2026-05-14 | 3 | SA1 | Working Saturday 06-14 | 240 | 192 | 989.641 | 127.427 | 102.217 | 68.2151 | 297.859 | 1 | 1 |
| 2026-05-15 | 3 | SA2 | Working Saturday 14-22 | 240 | 192 | 978.849 | 127.41 | 101.838 | 67.8854 | 297.133 | 1 | 1 |
| 2026-05-16 | 2 | DOWN | Plant down (no crews) | 2424 | 1632 | 520.068 | 123.618 | 0 | 0 | 123.618 | 0 | 0 |
| 2026-05-17 | 0 | Year | Hours, and measured kWh scaled to 2027 | 8760 |   |   |   |   |   | 2,099,450.48 |   |   |
| 2026-05-18 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-19 | 3 | Flow bands: how many hours a year the compressors see each level of flow |   |   |   |   |   |   |   |   |   |   |
| 2026-05-20 | 3 | Period | Flow band from, cfm | Readings | Hours in 2027 | Average flow, cfm | Load on C-2/C-3 (fraction) | C-2 kW / full | C-3 kW / full | Measured kW |   |   |
| 2026-05-21 | 3 | WD1 | 1000 | 10 | 14.7099 | 1038.6 | 0.3202 | 0.794 | 0.7952 | 300.06 |   |   |
| 2026-05-22 | 3 | WD1 | 1050 | 58 | 85.3173 | 1080.21 | 0.3573 | 0.8069 | 0.8075 | 303.238 |   |   |
| 2026-05-23 | 0 | WD1 | 1100 | 179 | 263.307 | 1128.35 | 0.4003 | 0.8205 | 0.8199 | 306.023 |   |   |
| 2026-05-24 | 0 | WD1 | 1150 | 386 | 567.801 | 1177.8 | 0.4445 | 0.8337 | 0.8338 | 308.942 |   |   |
| 2026-05-25 | 0 | WD1 | 1200 | 450 | 661.944 | 1222.23 | 0.4841 | 0.845 | 0.8456 | 311.428 |   |   |
| 2026-05-26 | 3 | WD1 | 1250 | 205 | 301.552 | 1267.2 | 0.5243 | 0.8573 | 0.8569 | 314.054 |   |   |
| 2026-05-27 | 3 | WD1 | 1300 | 34 | 50.0136 | 1315.62 | 0.5675 | 0.8702 | 0.8707 | 317.006 |   |   |
| 2026-05-28 | 3 | WD1 | 1350 | 5 | 7.3549 | 1377.4 | 0.6227 | 0.8905 | 0.8806 | 319.98 |   |   |
| 2026-05-29 | 3 | WD2 | 950 | 18 | 26.1429 | 986.5 | 0.2737 | 0.7805 | 0.7844 | 297.533 |   |   |
| 2026-05-30 | 2 | WD2 | 1000 | 98 | 142.333 | 1029.17 | 0.3118 | 0.7925 | 0.7934 | 300.041 |   |   |
| 2026-05-31 | 0 | WD2 | 1050 | 314 | 456.048 | 1079.61 | 0.3568 | 0.8067 | 0.8071 | 303.041 |   |   |
|   |   | WD2 | 1100 | 573 | 832.214 | 1124.45 | 0.3968 | 0.8191 | 0.8191 | 305.699 |   |   |
|   |   | WD2 | 1150 | 293 | 425.548 | 1169.19 | 0.4368 | 0.8311 | 0.8309 | 308.331 |   |   |
|   |   | WD2 | 1200 | 48 | 69.7143 | 1211.19 | 0.4743 | 0.8417 | 0.8408 | 310.667 |   |   |
|   |   | WD3 | 800 | 22 | 31.9524 | 839.409 | 0.2344 | 0.7719 |   | 228 |   |   |
|   |   | WD3 | 850 | 155 | 225.119 | 879.916 | 0.294 | 0.7877 |   | 230.301 |   |   |
|   |   | WD3 | 900 | 730 | 1060.24 | 929.106 | 0.3663 | 0.8101 |   | 233.198 |   |   |
|   |   | WD3 | 950 | 426 | 618.714 | 965.939 | 0.4205 | 0.826 |   | 235.195 |   |   |
|   |   | WD3 | 1000 | 11 | 15.9762 | 1010.55 | 0.4861 | 0.8475 |   | 238.345 |   |   |
|   |   | SA1 | 900 | 24 | 30 | 936.667 | 0.2292 | 0.7675 | 0.7697 | 294.646 |   |   |
|   |   | SA1 | 950 | 89 | 111.25 | 977.584 | 0.2657 | 0.78 | 0.7796 | 297.203 |   |   |
|   |   | SA1 | 1000 | 79 | 98.75 | 1019.32 | 0.303 | 0.7902 | 0.7913 | 299.573 |   |   |
|   |   | SA2 | 850 | 7 | 8.75 | 887.714 | 0.1855 | 0.7545 | 0.7553 | 291.671 |   |   |
|   |   | SA2 | 900 | 25 | 31.25 | 931.08 | 0.2242 | 0.7662 | 0.7672 | 294.328 |   |   |
|   |   | SA2 | 950 | 107 | 133.75 | 973.822 | 0.2623 | 0.7785 | 0.7781 | 296.934 |   |   |
|   |   | SA2 | 1000 | 47 | 58.75 | 1018.45 | 0.3022 | 0.7906 | 0.7902 | 299.355 |   |   |
|   |   | SA2 | 1050 | 6 | 7.5 | 1063.67 | 0.3426 | 0.8026 | 0.7968 | 301.35 |   |   |
|   |   | DOWN | 500 | 1632 | 2424 | 520.068 |   |   |   | 123.618 |   |   |
|   |   | Total |   | 6031 | 8760 |   |   |   |   |   |   |   |

**Sheet: Calendar**

| 2027 operating calendar and hours by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: as issued by Production Planning 28 May 2026. Right: day counts by month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Code | Note | Month | First day | 3-shift weekdays | Saturdays worked | Down days | WD1 | WD2 | WD3 | SA1 | SA2 | DOWN |
| 2027-01-01 | Fri | 0 | New Year's Day | Jan | 2027-01-01 | 20 | 3 | 8 | 160 | 160 | 160 | 24 | 24 | 216 |
| 2027-01-02 | Sat | 0 |   | Feb | 2027-02-01 | 20 | 2 | 6 | 160 | 160 | 160 | 16 | 16 | 160 |
| 2027-01-03 | Sun | 0 |   | Mar | 2027-03-01 | 22 | 3 | 6 | 176 | 176 | 176 | 24 | 24 | 168 |
| 2027-01-04 | Mon | 3 |   | Apr | 2027-04-01 | 22 | 2 | 6 | 176 | 176 | 176 | 16 | 16 | 160 |
| 2027-01-05 | Tue | 3 |   | May | 2027-05-01 | 20 | 3 | 8 | 160 | 160 | 160 | 24 | 24 | 216 |
| 2027-01-06 | Wed | 3 |   | Jun | 2027-06-01 | 22 | 3 | 5 | 176 | 176 | 176 | 24 | 24 | 144 |
| 2027-01-07 | Thu | 3 |   | Jul | 2027-07-01 | 17 | 2 | 12 | 136 | 136 | 136 | 16 | 16 | 304 |
| 2027-01-08 | Fri | 3 |   | Aug | 2027-08-01 | 22 | 3 | 6 | 176 | 176 | 176 | 24 | 24 | 168 |
| 2027-01-09 | Sat | 2 |   | Sep | 2027-09-01 | 21 | 2 | 7 | 168 | 168 | 168 | 16 | 16 | 184 |
| 2027-01-10 | Sun | 0 |   | Oct | 2027-10-01 | 21 | 4 | 6 | 168 | 168 | 168 | 32 | 32 | 176 |
| 2027-01-11 | Mon | 3 |   | Nov | 2027-11-01 | 20 | 2 | 8 | 160 | 160 | 160 | 16 | 16 | 208 |
| 2027-01-12 | Tue | 3 |   | Dec | 2027-12-01 | 17 | 1 | 13 | 136 | 136 | 136 | 8 | 8 | 320 |
| 2027-01-13 | Wed | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-14 | Thu | 3 |   | Year |   | 244 | 30 | 91 | 1952 | 1952 | 1952 | 240 | 240 | 2424 |
| 2027-01-15 | Fri | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-16 | Sat | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-17 | Sun | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-18 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-19 | Tue | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-20 | Wed | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-21 | Thu | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-22 | Fri | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-23 | Sat | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-24 | Sun | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-25 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-26 | Tue | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-27 | Wed | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-28 | Thu | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-29 | Fri | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-30 | Sat | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-01-31 | Sun | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-01 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-02 | Tue | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-03 | Wed | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-04 | Thu | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-05 | Fri | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-06 | Sat | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-07 | Sun | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-08 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-09 | Tue | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-10 | Wed | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-11 | Thu | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-12 | Fri | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-13 | Sat | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-14 | Sun | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-15 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-16 | Tue | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-17 | Wed | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-18 | Thu | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-19 | Fri | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-20 | Sat | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-21 | Sun | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-22 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-23 | Tue | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-24 | Wed | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-25 | Thu | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027-02-26 | Fri | 3 |   |   |   |   |   |   |   |   |   |   |   |   |

… (308 more rows in the original file)

**Sheet: Leaks**

| Leak survey: which tags ECM-1 repairs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Tag list as received (Haverly, 5-6 May 2026). Columns I to K are formulas. |   |   |   |   |   |   |   |   |   |   |
| Scale factor: night meter reading against survey |   |   |   |   |   |   |   |   |   |   |
| All 89 tags as listed (what Haverly used) |   |   |   |   | 496 |   |   |   |   |   |
| Open, always-pressurized side (H), survey cfm |   |   |   |   | 314.5 |   |   |   |   |   |
| Night flow less purge and steady uses = real H-side leaks, cfm |   |   |   |   | 230.068 |   |   |   |   |   |
| Scale factor |   |   |   |   | 0.7315 |   |   |   |   |   |
| H-side leaks repaired by ECM-1, real cfm |   |   |   |   | 194.954 |   |   |   |   |   |
| M-side leaks repaired when every machine is crewed, real cfm |   |   |   |   | 68.0328 |   |   |   |   |   |
| Tag | Location | Component | Side (H/M) | dB | Est. cfm | Status | Remarks | Open now? | Repaired by ECM-1? | Machine (M side) |
| L-001 | Branch 4, gluer aisle | threaded union | H | 50 | 4.5 | Open |   | 1 | 1 |   |
| L-002 | Bale room | cylinder rod seal | H | 42 | 3 | Open |   | 1 | 0 |   |
| L-003 | Branch 2, press hall | abandoned drop, valve passing | H | 47 | 4.5 | Open |   | 1 | 1 |   |
| L-004 | BC-3 | push-in fitting, 6 mm | M | 57 | 5.5 | Open | hard to hear over vacuum pump | 1 | 1 | BC-3 |
| L-005 | FG-3 | suction-cup arm rotary union | M | 47 | 2.5 | Open |   | 1 | 0 | FG-3 |
| L-006 | ST-1 | cylinder rod seal | M | 49 | 3.5 | Open |   | 1 | 0 | ST-1 |
| L-007 | Ink kitchen | diaphragm pump air valve | H | 56 | 5 | Open |   | 1 | 1 |   |
| L-008 | Branch 5, die-cut aisle | filter-regulator bowl seal | H | 38 | 1.5 | Open |   | 1 | 0 |   |
| L-009 | FG-1 | suction-cup arm rotary union | M | 38 | 2 | Open | hard to hear over vacuum pump | 1 | 0 | FG-1 |
| L-010 | Maintenance shop | blow gun | H | 40 | 2.5 | Open |   | 1 | 0 |   |
| L-011 | Plate room | quick coupler | H | 46 | 2.5 | Open |   | 1 | 0 |   |
| L-012 | Dry receiver T-2 | auto drain passing | H | 56 | 5 | Open |   | 1 | 1 |   |
| L-013 | Main header, bay C2 | Victaulic coupling | H | 45 | 3.5 | Open |   | 1 | 0 |   |
| L-014 | Hose reel HR-11 | quick coupler | H | 77 | 14.5 | Open |   | 1 | 1 |   |
| L-015 | Bale room | solenoid valve exhaust | H | 83 | 18 | Open |   | 1 | 1 |   |
| L-016 | FG-3 | FRL bowl O-ring | M | 58 | 7.5 | Open | near walkway, check for hose trip hazard | 1 | 1 | FG-3 |
| L-017 | Branch 2, press hall | tee, threaded | H | 68 | 10 | Open |   | 1 | 1 |   |
| L-018 | Main header, bay D7 | threaded union | H | 42 | 3 | Open |   | 1 | 0 |   |
| L-019 | Branch 3, north wall | ball valve stem | H | 41 | 2 | Open | ladder needed | 1 | 0 |   |
| L-020 | BC-5 | cylinder rod seal | M | 54 | 5 | Open |   | 1 | 1 | BC-5 |
| L-021 | PR-3 | push-in fitting, 6 mm | M | 54 | 4.5 | Open | hard to hear over vacuum pump | 1 | 1 | PR-3 |
| L-022 | Branch 4, gluer aisle | threaded union | H | 64 | 11 | Open |   | 1 | 1 |   |
| L-023 | Plate room | quick coupler | H | 52 | 5.5 | Open |   | 1 | 1 |   |
| L-024 | Warehouse dock 9 | quick coupler | H | 53 | 6.5 | Open |   | 1 | 1 |   |
| L-025 | PR-4 | push-in fitting, 8 mm | M | 49 | 4 | Open |   | 1 | 1 | PR-4 |
| L-026 | Hose reel HR-07 | swivel | H | 46 | 3 | Open |   | 1 | 0 |   |
| L-027 | Starch/adhesive room | quick coupler | H | 50 | 5.5 | Open |   | 1 | 1 |   |
| L-028 | Branch 2, press hall | abandoned drop, valve passing | H | 51 | 4 | Open |   | 1 | 1 |   |
| L-029 | FG-3 | push-in fitting, 6 mm | M | 41 | 2.5 | Open |   | 1 | 0 | FG-3 |
| L-030 | Ink kitchen | regulator diaphragm | H | 68 | 10.5 | Open | behind guard, machine down to reach | 1 | 1 |   |
| L-031 | Maintenance shop | blow gun | H | 46 | 3 | Fixed on spot | tightened | 0 | 0 |   |
| L-032 | Hose reel HR-04 | hose-to-barb clamp | H | 72 | 13 | Open | behind guard, machine down to reach | 1 | 1 |   |
| L-033 | Branch 5, die-cut aisle | filter-regulator bowl seal | H | 57 | 6 | Open |   | 1 | 1 |   |
| L-034 | Branch 3, north wall | ball valve stem | H | 45 | 4 | Open |   | 1 | 1 |   |
| L-035 | Ink kitchen | diaphragm pump air valve | H | 63 | 9.5 | Open |   | 1 | 1 |   |
| L-036 | Plate room | quick coupler | H | 43 | 3 | Open |   | 1 | 0 |   |
| L-037 | Bale room | solenoid valve exhaust | H | 71 | 12 | Open |   | 1 | 1 |   |
| L-038 | Maintenance shop | blow gun | H | 44 | 2.5 | Fixed on spot | tightened | 0 | 0 |   |
| L-039 | PR-2 | vacuum generator supply fitting | M | 44 | 2.5 | Open |   | 1 | 0 | PR-2 |
| L-040 | BC-2 | cylinder rod seal | M | 48 | 3 | Open | hard to hear over vacuum pump | 1 | 0 | BC-2 |
| L-041 | Plate room | quick coupler | H | 61 | 9 | Open |   | 1 | 1 |   |
| L-042 | Bale room | solenoid valve exhaust | H | 54 | 6.5 | Fixed on spot | new washer | 0 | 0 |   |
| L-043 | Main header, bay B4-B9 | drop-leg drain valve | H | 64 | 8 | Open |   | 1 | 1 |   |
| L-044 | Starch/adhesive room | quick coupler | H | 75 | 16 | Open |   | 1 | 1 |   |
| L-045 | Branch 2, press hall | tee, threaded | H | 39 | 2.5 | Open | parts on order | 1 | 0 |   |
| L-046 | PR-2 | vacuum generator supply fitting | M | 50 | 4.5 | Open |   | 1 | 1 | PR-2 |
| L-047 | PR-1 | tubing chafed at cable chain | M | 49 | 5 | Open |   | 1 | 1 | PR-1 |
| L-048 | BC-4 | vacuum generator supply fitting | M | 49 | 5 | Open |   | 1 | 1 | BC-4 |
| L-049 | FG-5 | push-in fitting, 8 mm | M | 35 | 1.5 | Open |   | 1 | 0 | FG-5 |
| L-050 | WP-2 | vacuum generator supply fitting | M | 50 | 3.5 | Open |   | 1 | 0 | WP-2 |

… (39 more rows in the original file)

**Sheet: Users**

| Air use by machine and shift |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Machine averages and crewing from M. Choi's inventory; tube flows measured 12 May. Bottom table shows how the pieces add up against the meter. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Machine | Avg cfm when crewed | Regulator psig | Unregulated? (1 = yes) | Blow-off tubes | cfm per tube | Blow-off cfm today | M-side leaks open, real cfm | of which repaired by ECM-1 | WD1 | WD2 | WD3 | SA1 | SA2 |
| FG-1 | 12 | 70 | 0 | 4 | 10.4 | 41.6 | 8.0469 | 6.5838 | 1 | 1 | 1 | 1 | 1 |
| FG-2 | 12 | 70 | 0 | 4 | 10.4 | 41.6 | 5.8523 | 5.8523 | 1 | 1 | 1 | 1 | 1 |
| FG-3 | 12 | 70 | 0 | 6 | 13.1 | 78.6 | 9.1442 | 5.4865 | 1 | 1 | 1 | 1 | 1 |
| FG-4 | 12 | 70 | 0 | 4 | 10.4 | 41.6 | 5.1208 | 5.1208 | 1 | 1 | 0 | 1 | 1 |
| FG-5 | 12 | 70 | 0 | 4 | 10.4 | 41.6 | 5.8523 | 4.755 | 1 | 1 | 0 | 0 | 0 |
| FG-6 | 12 | 70 | 0 | 2 | 10.4 | 20.8 | 4.3892 | 4.3892 | 1 | 0 | 0 | 0 | 0 |
| BC-1 | 22 | none | 1 | 0 | 0 | 0 | 4.3892 | 4.3892 | 1 | 1 | 1 | 1 | 1 |
| BC-2 | 22 | none | 1 | 0 | 0 | 0 | 6.2181 | 4.0234 | 1 | 1 | 1 | 1 | 1 |
| BC-3 | 22 | none | 1 | 0 | 0 | 0 | 4.0234 | 4.0234 | 1 | 1 | 1 | 0 | 0 |
| BC-4 | 22 | none | 1 | 0 | 0 | 0 | 3.6577 | 3.6577 | 1 | 1 | 1 | 1 | 1 |
| BC-5 | 22 | none | 1 | 0 | 0 | 0 | 4.755 | 3.6577 | 1 | 0 | 0 | 0 | 0 |
| PR-1 | 20 | 72 | 0 | 0 | 0 | 0 | 3.6577 | 3.6577 | 1 | 1 | 1 | 1 | 1 |
| PR-2 | 20 | 72 | 0 | 0 | 0 | 0 | 5.1208 | 3.2919 | 1 | 1 | 1 | 1 | 1 |
| PR-3 | 20 | 72 | 0 | 0 | 0 | 0 | 3.2919 | 3.2919 | 1 | 1 | 1 | 1 | 1 |
| PR-4 | 20 | 72 | 0 | 0 | 0 | 0 | 2.9261 | 2.9261 | 1 | 1 | 0 | 0 | 0 |
| WP-1 | 14 | 65 | 0 | 0 | 0 | 0 | 5.1208 | 2.9261 | 1 | 1 | 1 | 0 | 0 |
| WP-2 | 14 | 65 | 0 | 0 | 0 | 0 | 2.5604 | 0 | 1 | 0 | 0 | 0 | 0 |
| ST-1 | 40 | 70 | 0 | 0 | 0 | 0 | 5.4865 | 0 | 1 | 1 | 0 | 1 | 1 |
| Totals by period, cfm |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | Machine use, inventory | Unregulated part (die-cutters) | Blow-offs today | Tubes blowing | M-side leaks | M-side leaks repaired | H-side leaks | Steady uses | Dryer purge | Sum of pieces | Meter FM-1 | Difference | Difference % |
| WD1 | 330 | 110 | 265.8 | 24 | 89.6131 | 68.0328 | 230.068 | 50 | 240 | 1205.48 | 1198.97 | 6.5083 | 0.0054 |
| WD2 | 282 | 88 | 245 | 22 | 77.9086 | 59.9859 | 230.068 | 50 | 240 | 1124.98 | 1118.03 | 6.9476 | 0.0062 |
| WD3 | 198 | 88 | 161.8 | 14 | 58.5229 | 47.1841 | 230.068 | 50 | 240 | 938.391 | 934.306 | 4.0851 | 0.0044 |
| SA1 | 214 | 66 | 203.4 | 18 | 59.9859 | 45.3552 | 230.068 | 50 | 240 | 997.454 | 989.641 | 7.8133 | 0.0079 |
| SA2 | 214 | 66 | 203.4 | 18 | 59.9859 | 45.3552 | 230.068 | 50 | 240 | 997.454 | 978.849 | 18.605 | 0.019 |
| DOWN | 0 | 0 | 0 | 0 | 0 | 0 | 230.068 | 50 | 240 | 520.068 | 520.068 | 0 | 0 |
| The calculation uses the meter for the total and takes machine use as what is left after purge, leaks, blow-offs and steady uses. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Compressors**

| Compressor power curves |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| C-1, load / unload |   |   | Power to make a given flow, at 100 psig (chart data) |   |   |   |   |   |
| Night point in the log: flow, cfm | 520.068 |   | Flow, cfm | C-1 (used) | C-1 slow unloading | C-1 straight to night point | NV-75A | C-2 throttling |
| Night point in the log: power, kW | 123.618 |   | 1 | 36.0964 | 36.3726 | 35.9689 | 14.2569 | 91.4776 |
| What a straight line from the data sheet would give, kW | 105.856 |   | 40 | 47.2476 | 57.6073 | 42.5543 | 16.4778 | 93.7247 |
| Exponent n that passes the curve through the night point | 2.2021 |   | 80 | 57.8664 | 75.2558 | 49.3087 | 19.541 | 96.0294 |
| Slow-unloading curve parameter a (low case) | 0.3072 |   | 120 | 67.6671 | 87.6985 | 56.063 | 25.7462 | 98.3341 |
| check: slow-unloading curve at night point less log, kW | -0.0193 |   | 160 | 76.6613 | 96.4642 | 62.8174 | 32.0667 | 100.639 |
| C-1 saves very little when it unloads: at 76% of its flow it still draws 97% of its power. The log sets the curve, not the data sheet alone. |   |   | 200 | 84.8607 | 102.864 | 69.5717 | 38.7333 | 102.944 |
|   |   |   | 240 | 92.2782 | 107.708 | 76.3261 | 45.5538 | 105.248 |
| C-2 and C-3, inlet modulation (fit to production flow bands on the Profile sheet) |   |   | 280 | 98.9275 | 111.49 | 83.0804 | 52.6308 | 107.553 |
| C-2: power share at zero flow (intercept) | 0.6979 |   | 320 | 104.823 | 114.52 | 89.8348 | 60.3032 | 109.858 |
| C-2: slope | 0.3055 |   | 360 | 109.981 | 116.999 | 96.5891 |   | 112.162 |
| C-3: power share at zero flow (intercept, 1st and 2nd shift) | 0.7044 |   | 400 | 114.419 | 119.063 | 103.344 |   | 114.467 |
| C-3: slope | 0.2887 |   | 440 | 118.155 | 120.809 | 110.098 |   | 116.772 |
| Both fit 0.70 + 0.30 x load. A throttled machine doing no work still draws 70% of full power. |   |   | 480 | 121.212 | 122.303 | 116.852 |   | 119.076 |
|   |   |   | 520 | 123.615 | 123.597 | 123.606 |   | 121.381 |
| NV-75A, variable speed (data sheet) |   |   | 560 | 125.391 | 124.727 | 124.562 |   | 123.686 |
| Capacity, cfm | Power, kW | Slope to next point, kW/cfm | 600 | 126.577 | 125.724 | 125.508 |   | 125.991 |
| 0 | 14.2 | 0.0569 | 640 | 127.221 | 126.609 | 126.454 |   | 128.295 |
| 72 | 18.3 | 0.1551 | 680 | 127.4 | 127.4 | 127.4 |   | 130.6 |
| 150 | 30.4 | 0.1667 |   |   |   |   |   |   |
| 225 | 42.9 | 0.1769 |   |   |   |   |   |   |
| 290 | 54.4 | 0.1968 |   |   |   |   |   |   |
| 352 | 66.6 | 0 |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Pressure**

| ECM-4: how low can the header go and keep BC-4 at 80 psig? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tested at the hardest reading in the log. Set point used = lowest whole psi from 85 up at which BC-4 still gets its minimum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest flow in the log, cfm | 1397 | 2026-05-18 13:05 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Header sag below set point at that reading, psi | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drop, psi per (1,000 cfm)^1.85, log average | 11.6441 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: BC-4 pressure predicted / logged at that reading | 82.7499 | 82.6 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Machine use at that reading (what is left), cfm | 521.519 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C-1 also swings about 8 psi as it loads and unloads. At 85 psig the bottom of the swing would leave BC-4 below 80 even at average first-shift flow; at the set point used it does not (column X, Y). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Fixed header air, cfm | Scales with header pressure, cfm | ECM-4 in? | Override | BC-4 psig at peak flow if header is at: | 85 | 86 | 87 | 88 | 89 | 90 | 91 | 92 | 93 | 94 |
| 0 | 727.319 | 429.681 | 0 |   |   | 69.0918 | 70.0041 | 70.9161 | 71.828 | 72.7395 | 73.6508 | 74.5619 | 75.4726 | 76.3832 | 77.2935 |
| PKG | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| A1 | 727.319 | 166.694 | 0 |   |   | 73.9582 | 74.9303 | 75.9023 | 76.8744 | 77.8463 | 78.8183 | 79.7902 | 80.7621 | 81.7339 | 82.7057 |
| A2 | 727.319 | 429.681 | 0 |   |   | 69.0918 | 70.0041 | 70.9161 | 71.828 | 72.7395 | 73.6508 | 74.5619 | 75.4726 | 76.3832 | 77.2935 |
| A3 | 552.389 | 429.681 | 0 |   |   | 72.9021 | 73.8264 | 74.7504 | 75.6742 | 76.5977 | 77.521 | 78.4439 | 79.3667 | 80.2891 | 81.2114 |
| A4 | 727.319 | 429.681 | 1 |   |   | 69.0918 | 70.0041 | 70.9161 | 71.828 | 72.7395 | 73.6508 | 74.5619 | 75.4726 | 76.3832 | 77.2935 |
| A5 | 727.319 | 429.681 | 0 |   |   | 69.0918 | 70.0041 | 70.9161 | 71.828 | 72.7395 | 73.6508 | 74.5619 | 75.4726 | 76.3832 | 77.2935 |
| A6 | 727.319 | 429.681 | 0 |   |   | 69.0918 | 70.0041 | 70.9161 | 71.828 | 72.7395 | 73.6508 | 74.5619 | 75.4726 | 76.3832 | 77.2935 |
| S1 | 552.389 | 429.681 | 1 |   |   | 72.9021 | 73.8264 | 74.7504 | 75.6742 | 76.5977 | 77.521 | 78.4439 | 79.3667 | 80.2891 | 81.2114 |
| S2 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| S3 | 727.319 | 166.694 | 1 |   |   | 73.9582 | 74.9303 | 75.9023 | 76.8744 | 77.8463 | 78.8183 | 79.7902 | 80.7621 | 81.7339 | 82.7057 |
| S4 | 552.389 | 166.694 | 0 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| S5 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| S6 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| L1 | 552.389 | 232.441 | 1 |   |   | 76.0864 | 77.052 | 78.0176 | 78.983 | 79.9484 | 80.9137 | 81.8789 | 82.844 | 83.8091 | 84.774 |
| L2 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| L3 | 552.389 | 166.694 | 1 | 95 |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| L4 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| L5 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| L6 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| L7 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| L8 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| H2 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| H3 | 552.389 | 166.694 | 1 | 85 |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| H4 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| H6 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| H7 | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |
| TRY | 552.389 | 166.694 | 1 |   |   | 77.024 | 78.0009 | 78.9778 | 79.9547 | 80.9315 | 81.9082 | 82.885 | 83.8617 | 84.8383 | 85.8149 |

… (more columns in the original file)

**Sheet: Heat**

| ECM-6: warehouse gas displaced by compressor heat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Heat only saves gas in hours when the warehouse calls for it, and never more than the warehouse needs in that hour. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month |   |   | Gas metered 2025, therms | Water heater, therms | Heating, therms | Typical outdoor temp, degF | Degrees short of 60, hourly average | Hours in month | Gas per hour per degree |   |   |   |   |   |   |
| Jan |   |   | 6240 | 84.3333 | 6155.67 | 44.8 | 15.48 | 744 | 0.5345 |   |   |   |   |   |   |
| Feb |   |   | 5180 | 84.3333 | 5095.67 | 48.5 | 12.121 | 672 | 0.6256 |   |   |   |   |   |   |
| Mar |   |   | 2890 | 84.3333 | 2805.67 | 55.6 | 6.5695 | 744 | 0.574 |   |   |   |   |   |   |
| Apr |   |   | 905 | 84.3333 | 820.667 | 63.2 | 2.592 | 720 | 0.4398 |   |   |   |   |   |   |
| May |   |   | 172 | 84.3333 | 87.6667 | 71.2 | 0.6595 | 744 | 0.1787 |   |   |   |   |   |   |
| Jun |   |   | 88 | 84.3333 | 3.6667 | 78 | 0.1428 | 720 | 0.0357 |   |   |   |   |   |   |
| Jul |   |   | 81 | 84.3333 | 0 | 80.9 | 0.0665 | 744 | 0 |   |   |   |   |   |   |
| Aug |   |   | 84 | 84.3333 | 0 | 80.2 | 0.0805 | 744 | 0 |   |   |   |   |   |   |
| Sep |   |   | 96 | 84.3333 | 11.6667 | 74.9 | 0.2998 | 720 | 0.054 |   |   |   |   |   |   |
| Oct |   |   | 612 | 84.3333 | 527.667 | 64.7 | 2.0721 | 744 | 0.3423 |   |   |   |   |   |   |
| Nov |   |   | 2960 | 84.3333 | 2875.67 | 54.2 | 7.5422 | 720 | 0.5295 |   |   |   |   |   |   |
| Dec |   |   | 5515 | 84.3333 | 5430.67 | 47.3 | 13.1851 | 744 | 0.5536 |   |   |   |   |   |   |
| Year |   |   | 24823 | 1012 | 23814.7 |   |   | 8760 |   |   |   |   |   |   |   |
| How it works: outdoor temperature in a month is spread around its average. For each period, the gas displaced is the smaller of what the warehouse needs and what the compressors can supply, averaged over that spread. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compressor supply is in gas terms: input kW x share delivered x 0.0341 therm/kWh / 80% heater efficiency. Fans run only while that heat is being used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Period | Hours/yr | Recoverable machine kW, average | Ducts in use, average | Supply, therms of gas per hour | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct |
| 0 | WD1 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | WD2 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | WD3 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | SA1 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | SA2 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | DOWN | 2424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PKG | WD1 | 1952 | 119.342 | 1.0294 | 4.0721 | 564.874 | 515.432 | 382.206 | 161.127 | 18.8282 | 0.8963 | 0 | 0 | 2.7222 | 107.558 |
| PKG | WD2 | 1952 | 116.624 | 1 | 3.9794 | 553.324 | 505.138 | 375.727 | 159.359 | 18.8227 | 0.8963 | 0 | 0 | 2.7222 | 106.781 |
| PKG | WD3 | 1952 | 101.23 | 1 | 3.4541 | 486.499 | 445.399 | 337.098 | 148.07 | 18.7626 | 0.8963 | 0 | 0 | 2.7222 | 101.482 |
| PKG | SA1 | 240 | 110.364 | 1 | 3.7658 | 78.9653 | 48.1138 | 49.1479 | 14.0943 | 2.8208 | 0.1222 | 0 | 0 | 0.2593 | 19.9656 |
| PKG | SA2 | 240 | 107.561 | 1 | 3.6701 | 77.1404 | 47.0262 | 48.1891 | 13.9077 | 2.8192 | 0.1222 | 0 | 0 | 0.2593 | 19.7825 |
| PKG | DOWN | 2424 | 20.837 | 1 | 0.711 | 142.333 | 98.1406 | 77.308 | 39.1817 | 14.5958 | 0.7324 | 0 | 0 | 2.9072 | 35.4603 |
| A1 | WD1 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A1 | WD2 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A1 | WD3 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A1 | SA1 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A1 | SA2 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A1 | DOWN | 2424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | WD1 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | WD2 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | WD3 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | SA1 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | SA2 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A2 | DOWN | 2424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3 | WD1 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3 | WD2 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3 | WD3 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3 | SA1 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3 | SA2 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3 | DOWN | 2424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4 | WD1 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4 | WD2 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4 | WD3 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4 | SA1 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4 | SA2 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4 | DOWN | 2424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A5 | WD1 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A5 | WD2 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A5 | WD3 | 1952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A5 | SA1 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A5 | SA2 | 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (127 more rows and more columns in the original file)

**Sheet: Demand**

| Demand charge: what is billed, month by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Billing Demand = greatest of this month, 95% of any June-September peak in the prior 11 months, 60% of any other month in the prior 11, and 1,500 kW. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bill month | kWh | Peak, kW | Billing demand on bill, kW | Bill, \$ | Bill rebuilt from the rate, \$ | Difference, \$ |   |   |   |   |   |   |   |   |   |
| 2025-01-01 | 1092921 | 2410 | 2757 | 99501.4 | 99501.4 | 0.0045 |   |   |   |   |   |   |   |   |   |
| 2025-02-01 | 1081814 | 2385 | 2757 | 98896.1 | 98896.1 | 0.003 |   |   |   |   |   |   |   |   |   |
| 2025-03-01 | 1083307 | 2440 | 2757 | 98977.5 | 98977.5 | 0.0015 |   |   |   |   |   |   |   |   |   |
| 2025-04-01 | 1099825 | 2520 | 2757 | 99877.7 | 99877.7 | 0.0025 |   |   |   |   |   |   |   |   |   |
| 2025-05-01 | 1159962 | 2705 | 2757 | 103155 | 103155 | -0.001 |   |   |   |   |   |   |   |   |   |
| 2025-06-01 | 1248588 | 2840 | 2840 | 109168 | 109168 | -0.004 |   |   |   |   |   |   |   |   |   |
| 2025-07-01 | 1185076 | 2893 | 2893 | 106462 | 106462 | 0.002 |   |   |   |   |   |   |   |   |   |
| 2025-08-01 | 1256043 | 2931 | 2931 | 110871 | 110871 | 0.0035 |   |   |   |   |   |   |   |   |   |
| 2025-09-01 | 1198510 | 2796 | 2796 | 105812 | 105812 | 0.005 |   |   |   |   |   |   |   |   |   |
| 2025-10-01 | 1177275 | 2560 | 2784 | 104483 | 104483 | -0.0025 |   |   |   |   |   |   |   |   |   |
| 2025-11-01 | 1092050 | 2435 | 2784 | 99838.7 | 99838.7 | -0.005 |   |   |   |   |   |   |   |   |   |
| 2025-12-01 | 966327 | 2390 | 2784 | 92986.8 | 92986.8 | 0.0015 |   |   |   |   |   |   |   |   |   |
| 2026-01-01 | 1067155 | 2418 | 2784 | 98481.9 | 98481.9 | -0.0025 |   |   |   |   |   |   |   |   |   |
| 2026-02-01 | 1092085 | 2379 | 2784 | 99840.6 | 99840.6 | 0.0025 |   |   |   |   |   |   |   |   |   |
| 2026-03-01 | 1118976 | 2451 | 2784 | 101306 | 101306 | 0.002 |   |   |   |   |   |   |   |   |   |
| 2026-04-01 | 1151965 | 2533 | 2784 | 103104 | 103104 | 0.0025 |   |   |   |   |   |   |   |   |   |
| 2026-05-01 | 1193119 | 2712 | 2784 | 105347 | 105347 | -0.0045 |   |   |   |   |   |   |   |   |   |
| Average cost, last 12 bills, \$/kWh |   |   |   | 0.09 |   |   |   |   |   |   |   |   |   |   |   |
| Plant peaks used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Jan-May 2026 and Jun-Dec 2025 as metered |   |   |   |   |   |   |   |   |   |   |   |   | Same peaks, also assumed for calendar 2026 (summer 2026 not yet known) |
| Month |   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |   | Jan |
| Peak today, kW |   | 2418 | 2379 | 2451 | 2533 | 2712 | 2840 | 2893 | 2931 | 2796 | 2560 | 2435 | 2390 |   | 2418 |
| June-September? (1 = yes) |   | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |   | 0 |
| Normal year: the measures have been running long enough that the summer peak behind the 95% rule is already the lower one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027: January to July bills still carry the summer 2026 peak, set before the measures were in. So the demand saving starts in June and is full from August. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Billing demand, NORMAL YEAR, kW |   |   |   |   |   |   |   |   |   |   |   |   | Billing demand, 2027, kW |
| Case | Peak kW saved | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Sum kW-months | Jan |
| 0 | 0 | 2784.45 | 2784.45 | 2784.45 | 2784.45 | 2784.45 | 2840 | 2893 | 2931 | 2796 | 2784.45 | 2784.45 | 2784.45 | 33735.6 | 2784.45 |
| PKG | 188.709 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2651.29 | 2704.29 | 2742.29 | 2607.29 | 2605.18 | 2605.18 | 2605.18 | 31546.6 | 2784.45 |
| A1 | 14.8662 | 2770.33 | 2770.33 | 2770.33 | 2770.33 | 2770.33 | 2825.13 | 2878.13 | 2916.13 | 2781.13 | 2770.33 | 2770.33 | 2770.33 | 33563.2 | 2784.45 |
| A2 | 4.9597 | 2779.74 | 2779.74 | 2779.74 | 2779.74 | 2779.74 | 2835.04 | 2888.04 | 2926.04 | 2791.04 | 2779.74 | 2779.74 | 2779.74 | 33678.1 | 2784.45 |
| A3 | 9.4292 | 2775.49 | 2775.49 | 2775.49 | 2775.49 | 2775.49 | 2830.57 | 2883.57 | 2921.57 | 2786.57 | 2775.49 | 2775.49 | 2775.49 | 33626.2 | 2784.45 |
| A4 | 5.5354 | 2779.19 | 2779.19 | 2779.19 | 2779.19 | 2779.19 | 2834.46 | 2887.46 | 2925.46 | 2790.46 | 2779.19 | 2779.19 | 2779.19 | 33671.4 | 2784.45 |
| A5 | 65.2805 | 2722.43 | 2722.43 | 2722.43 | 2722.43 | 2722.43 | 2774.72 | 2827.72 | 2865.72 | 2730.72 | 2722.43 | 2722.43 | 2722.43 | 32978.3 | 2784.45 |
| A6 | 0 | 2784.45 | 2784.45 | 2784.45 | 2784.45 | 2784.45 | 2840 | 2893 | 2931 | 2796 | 2784.45 | 2784.45 | 2784.45 | 33735.6 | 2784.45 |
| S1 | 155.013 | 2637.19 | 2637.19 | 2637.19 | 2637.19 | 2637.19 | 2684.99 | 2737.99 | 2775.99 | 2640.99 | 2637.19 | 2637.19 | 2637.19 | 31937.5 | 2784.45 |
| S2 | 181.161 | 2612.35 | 2612.35 | 2612.35 | 2612.35 | 2612.35 | 2658.84 | 2711.84 | 2749.84 | 2614.84 | 2612.35 | 2612.35 | 2612.35 | 31634.1 | 2784.45 |
| S3 | 170.29 | 2622.67 | 2622.67 | 2622.67 | 2622.67 | 2622.67 | 2669.71 | 2722.71 | 2760.71 | 2625.71 | 2622.67 | 2622.67 | 2622.67 | 31760.2 | 2784.45 |
| S4 | 181.171 | 2612.34 | 2612.34 | 2612.34 | 2612.34 | 2612.34 | 2658.83 | 2711.83 | 2749.83 | 2614.83 | 2612.34 | 2612.34 | 2612.34 | 31634 | 2784.45 |
| S5 | 44.7001 | 2741.98 | 2741.98 | 2741.98 | 2741.98 | 2741.98 | 2795.3 | 2848.3 | 2886.3 | 2751.3 | 2741.98 | 2741.98 | 2741.98 | 33217.1 | 2784.45 |
| S6 | 188.709 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2651.29 | 2704.29 | 2742.29 | 2607.29 | 2605.18 | 2605.18 | 2605.18 | 31546.6 | 2784.45 |
| L1 | 185.082 | 2608.62 | 2608.62 | 2608.62 | 2608.62 | 2608.62 | 2654.92 | 2707.92 | 2745.92 | 2610.92 | 2608.62 | 2608.62 | 2608.62 | 31588.7 | 2784.45 |
| L2 | 188.479 | 2605.39 | 2605.39 | 2605.39 | 2605.39 | 2605.39 | 2651.52 | 2704.52 | 2742.52 | 2607.52 | 2605.39 | 2605.39 | 2605.39 | 31549.2 | 2784.45 |
| L3 | 184.596 | 2609.08 | 2609.08 | 2609.08 | 2609.08 | 2609.08 | 2655.4 | 2708.4 | 2746.4 | 2611.4 | 2609.08 | 2609.08 | 2609.08 | 31594.3 | 2784.45 |
| L4 | 187.405 | 2606.41 | 2606.41 | 2606.41 | 2606.41 | 2606.41 | 2652.59 | 2705.59 | 2743.59 | 2608.59 | 2606.41 | 2606.41 | 2606.41 | 31561.7 | 2784.45 |
| L5 | 175.29 | 2617.92 | 2617.92 | 2617.92 | 2617.92 | 2617.92 | 2664.71 | 2717.71 | 2755.71 | 2620.71 | 2617.92 | 2617.92 | 2617.92 | 31702.2 | 2784.45 |
| L6 | 188.709 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2651.29 | 2704.29 | 2742.29 | 2607.29 | 2605.18 | 2605.18 | 2605.18 | 31546.6 | 2784.45 |
| L7 | 188.709 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2651.29 | 2704.29 | 2742.29 | 2607.29 | 2605.18 | 2605.18 | 2605.18 | 31546.6 | 2784.45 |
| L8 | 102.317 | 2687.25 | 2687.25 | 2687.25 | 2687.25 | 2687.25 | 2737.68 | 2790.68 | 2828.68 | 2693.68 | 2687.25 | 2687.25 | 2687.25 | 32548.7 | 2784.45 |
| H2 | 190.841 | 2603.15 | 2603.15 | 2603.15 | 2603.15 | 2603.15 | 2649.16 | 2702.16 | 2740.16 | 2605.16 | 2603.15 | 2603.15 | 2603.15 | 31521.8 | 2784.45 |
| H3 | 191.451 | 2602.57 | 2602.57 | 2602.57 | 2602.57 | 2602.57 | 2648.55 | 2701.55 | 2739.55 | 2604.55 | 2602.57 | 2602.57 | 2602.57 | 31514.8 | 2784.45 |
| H4 | 189.583 | 2604.35 | 2604.35 | 2604.35 | 2604.35 | 2604.35 | 2650.42 | 2703.42 | 2741.42 | 2606.42 | 2604.35 | 2604.35 | 2604.35 | 31536.4 | 2784.45 |
| H6 | 188.709 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2651.29 | 2704.29 | 2742.29 | 2607.29 | 2605.18 | 2605.18 | 2605.18 | 31546.6 | 2784.45 |
| H7 | 188.709 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2651.29 | 2704.29 | 2742.29 | 2607.29 | 2605.18 | 2605.18 | 2605.18 | 31546.6 | 2784.45 |
| TRY | 188.709 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2605.18 | 2651.29 | 2704.29 | 2742.29 | 2607.29 | 2605.18 | 2605.18 | 2605.18 | 31546.6 | 2784.45 |

… (more columns in the original file)

… (4 more sheets in the original file: Range, Haverly, Checks, Log)

## CR-27-014\_Savings\_Memo.docx

[Open the file](output/CR-27-014_Savings_Memo.docx) · Word document, 39 KB

**Memo**

**To:** Lorraine OBrien **From:** Jason Ruiz **Date:** June 2026  
**Subject:** CR-27-014, Plant 2 compressed air package: what it saves

All six measures together save about **\$112,000 in a normal year**, by cutting the air compressors' electricity 63% and saving some warehouse gas. **Carlos should put \$95,000 in the 2027 budget.** The new compressor and its sequencer, the controller that starts and stops all the machines (ECM-5), matter most: without them the package is worth about \$42,000 a year.

##### What the package saves

|                 | **kWh**                | **Peak kW** | **Therms of gas** | **Dollars**           |
|-----------------|------------------------|-------------|-------------------|-----------------------|
| **Normal year** | **1,332,000**          | **189**     | **8,600**         | **\$111,700**         |
| Low to high     | 1,215,000 to 1,366,000 | 101 to 192  | 6,500 to 9,600    | \$95,400 to \$114,000 |
| Calendar 2027   | 1,332,000              | 189         | 8,600             | \$95,900              |

**Why 2027 is lower.** Part of the power bill is based on the plant's highest half hour of use, and a summer high carries into the next 11 months at 95%. Bills into July 2027 still carry the summer of 2026, before the measures are in. The demand saving is \$31,200 in a normal year but only \$15,400 in 2027. It starts in June and is complete from August. The \$95,000 is \$95,900 rounded down, about \$87,000 electric and \$8,000 gas, with everything running from January 1. Haverly needs the order by August 1 to finish by Thanksgiving. The 2027 range is \$87,000 to \$97,900.

##### Each measure alone, and what striking it costs

|                             | **The only one approved** |             |            |               | **Struck: what the package loses** |             |            |               | **2027 budget** |
|-----------------------------|---------------------------|-------------|------------|---------------|------------------------------------|-------------|------------|---------------|-----------------|
| **Measure**                 | **kWh**                   | **Peak kW** | **Therms** | **\$ a year** | **kWh**                            | **Peak kW** | **Therms** | **\$ a year** | **drops by**    |
| ECM-1 Leak repair           | 136,000                   | 15          | 0          | \$9,900       | 303,000                            | 34          | -2,900     | \$19,500      | \$16,200        |
| ECM-2 Dryer purge control   | 76,000                    | 5           | 0          | \$5,000       | 161,000                            | 8           | -1,700     | \$8,500       | \$7,700         |
| ECM-3 Gluer nozzles         | 54,000                    | 9           | 0          | \$4,500       | 135,000                            | 18          | -1,100     | \$9,400       | \$7,600         |
| ECM-4 Header pressure       | 39,000                    | 6           | 0          | \$3,000       | 57,000                             | 8           | -500       | \$3,900       | \$3,100         |
| ECM-5 Compressor, sequencer | 414,000                   | 65          | 0          | \$33,400      | 904,000                            | 144         | -3,200     | \$70,100      | \$57,400        |
| ECM-6 Heat recovery         | -9,000                    | 0           | 14,500     | \$12,900      | -7,000                             | 0           | 8,600      | \$7,600       | \$7,600         |

A minus sign means that line goes the other way: the heat recovery fans use some power, and when an electric measure is struck the compressors give off more heat, so a little more gas is saved.

**The lines do not add up to the package, so please do not add or subtract two of them.** Leaks, dryer, nozzles and pressure reduce the air the plant needs. But today nobody shuts a compressor off during a shift, and the two older compressors (C-2 and C-3) still draw about 70% of full power with nothing to do. The sequencer turns machines off, which is what turns less air into a smaller bill. For any other combination, use section 5 of the workbook's Summary sheet.

**ECM-4 cannot go to 85 psig as written.** Die-cutter BC-4 is at the far end of the air line, where pressure is lowest. It needs 80 psig and would fault at busy times. With the other measures in, 89 is the lowest setting that would have held it through the May logging, and my figures use that. The cost of stopping at 89 is about \$1,300 a year. If leak repair is struck the setting has to be 93; if the nozzles are struck, 92. On its own, ECM-4 gets only from 100 to 97.

##### What moves the number

**Down.** One half hour with the standby compressor (C-2) running at the plant's summer peak costs about \$14,100 over the following year, and is why the low peak saving is only 101 kW. Letting the new compressor idle beside C-1 costs \$6,200. If a quarter of the leaks come back between surveys, \$3,800. If air pressure can only come down to 95 psig, \$2,200. The first two depend on how the sequencer is set up, so they should be written into the order.

**Up.** C-1 may use less at part load than I assumed (\$1,600), and 85 psig may hold after all (\$1,300).

##### Why Haverly shows \$206,746

| **Haverly's total**                                                                                                                                                                                                                                                       | **\$206,746** |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Gas. They claim 36,800 therms. The whole warehouse meter read 24,823 last year, and the compressors will give off less heat once the other measures are in.                                                                                                               | -\$25,900     |
| Electricity. They added six separate estimates, to over 90% of all the power the compressors use. They count leaks already fixed or listed twice, and leaks the scope leaves open. They cut to zero the air the dryer uses to dry itself out, which it cannot do without. | -\$53,000     |
| Price. They value each kWh at 9.0 cents, our average bill. A kWh saved takes 5.45 cents off the bill, plus the separate demand saving, which we count.                                                                                                                    | -\$16,100     |
| **Our total, normal year**                                                                                                                                                                                                                                                | **\$111,700** |

##### What I assumed

May's logging stands for the whole year (Monique confirms), on the 2027 calendar. Summer 2026 plant peaks repeat 2025. 80% of the air-cooled compressors' power reaches the warehouse as heat; this is my estimate, as the folder has no figure. The new nozzles fit the six larger tubes on gluer FG-3; Haverly should confirm. Everything else, with sources, is on the Inputs sheet.
