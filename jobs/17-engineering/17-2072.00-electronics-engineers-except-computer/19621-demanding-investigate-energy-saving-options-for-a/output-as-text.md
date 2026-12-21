# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC30\_ECO\_energy\_workbook.xlsx

[Open the file](output/CC30_ECO_energy_workbook.xlsx) · Excel workbook, 534 KB

**Sheet: Read me**

| CC-30 ECO energy workbook, WO-26-0143 |   |
|---|---|
| What it does | Works out where a CC-30 cart's electricity goes over the 2025-26 school year at three schools, and what each option would save. |
| To try a change | Go to Inputs, change a yellow cell, look at Summary. To replace a bench value, type in the Override column; clear it to go back. |
| Summary | The answer: kWh, dollars, savings and added cost for every option. |
| Inputs | Everything that can be changed, with where it came from. |
| Model | Hours in each state times measured watts. No inputs, nothing hidden. |
| Firmware | Option D: does the overnight run finish in time, do the relays last, what does the circuit carry. |
| Sensitivity | What happens to the saving if laptops or prices differ. |
| FS-9921 | The Mulberry Creek Monday problem, and the mornings to expect it. |
| LoggerCheck | Why the logger kWh cannot be used as kWh, and where the 61 % and \$75 came from. |
| Crosscheck | A second calculation done a different way, and the model against it. |
| Calendar, Bench, T1T2, Docks, Logger | The source data, with the formulas that reduce it. |
| Assumptions | 1. All laptops behave like LAB-07, the only one tested. Field check: its drain predicts bank B at Mulberry Creek on Mondays to within 2 points. |
|   | 2. December use is typical of the whole school year. |
|   | 3. Laptops stay asleep, not shut down, through weekends, breaks and summer (except Iron Avenue summer). |
|   | 4. At Mulberry Creek the laptops spend summer in the unplugged cart and need one full refill in August. |
|   | 5. Dollars are energy charge only. |
|   | 6. Option D engineering hours are twice the last firmware change. Nobody has quoted them. |
|   | 7. Option B is built from parts measured separately. No full cart has been run. |
| Colours | Yellow: change me. Green: totals and the recommended option. |

**Sheet: Summary**

| CC-30 ECO: kWh and dollars per cart per year |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Live: every number below follows the yellow cells on Inputs and Calendar. |   |   |   |   |   |   |   |
| Electricity, kWh per year |   |   |   |   |   |   |   |
|   | Coronado Heights | Mulberry Creek, as it is today | Mulberry Creek, always-live outlet | Iron Avenue | Added cost per cart | Years to pay back, best school | Meets PR-11 (ready at first bell)? |
| Today's cart (firmware 1.4) | 412.299 | 189.658 | 283.438 | 283.07 | 0 |   | Yes, if outlet is always live |
| A  Lumenwright GaN bricks | 352.085 | 175.53 | 242.17 | 243.951 | 202.5 | 30.0267 | Yes, same as today |
| B  Corvane Titanium supply, 48 V bus | 439.983 | 204.664 | 307.658 | 326.714 | 227 | never | Yes, not tested as a full cart |
| C  Halvern cut-off, button pressed daily \* | 225.672 | 165.46 | 168.99 | 175.016 | 41.8 | n/a, fails | NO |
| D  New SEQ-2 firmware (recommended) | 273.603 | 178.276 | 190.412 | 200.503 | 4.1507 | 0.2672 | Yes, to be proved on the prototype |
| A + D  New firmware and GaN bricks | 259.503 | 168.297 | 180.133 | 189.477 | 206.651 | 12.0755 | Yes, to be proved on the prototype |
| Electricity cost, \$ per year |   |   |   |   |   |   |   |
|   | Coronado Heights | Mulberry Creek, as it is today | Mulberry Creek, always-live outlet | Iron Avenue |   |   |   |
| Today's cart (firmware 1.4) | 46.1775 | 22.9486 | 34.296 | 31.7039 |   |   |   |
| A  Lumenwright GaN bricks | 39.4335 | 21.2391 | 29.3026 | 27.3225 |   |   |   |
| B  Corvane Titanium supply, 48 V bus | 49.2781 | 24.7643 | 37.2266 | 36.592 |   |   |   |
| C  Halvern cut-off, button pressed daily \* | 25.2753 | 20.0206 | 20.4478 | 19.6017 |   |   |   |
| D  New SEQ-2 firmware (recommended) | 30.6436 | 21.5714 | 23.0398 | 22.4563 |   |   |   |
| A + D  New firmware and GaN bricks | 29.0643 | 20.364 | 21.7961 | 21.2214 |   |   |   |
| Saved against today's cart on the same outlet, kWh per year |   |   |   |   |   |   |   |
|   | Coronado Heights | Mulberry Creek, as it is today | Mulberry Creek, always-live outlet | Iron Avenue |   |   |   |
| A  Lumenwright GaN bricks | 60.2143 | 14.128 | 41.2681 | 39.1197 |   |   |   |
| B  Corvane Titanium supply, 48 V bus | -27.6836 | -15.006 | -24.2196 | -43.6434 |   |   |   |
| C  Halvern cut-off, button pressed daily \* | 186.627 | 24.198 | 114.449 | 108.055 |   |   |   |
| D  New SEQ-2 firmware (recommended) | 138.696 | 11.382 | 93.0265 | 82.5676 |   |   |   |
| A + D  New firmware and GaN bricks | 152.796 | 21.3608 | 103.305 | 93.5937 |   |   |   |
| Saved, \$ per year |   |   |   |   |   |   |   |
|   | Coronado Heights | Mulberry Creek, as it is today | Mulberry Creek, always-live outlet | Iron Avenue |   |   |   |
| A  Lumenwright GaN bricks | 6.744 | 1.7095 | 4.9934 | 4.3814 |   |   |   |
| B  Corvane Titanium supply, 48 V bus | -3.1006 | -1.8157 | -2.9306 | -4.8881 |   |   |   |
| C  Halvern cut-off, button pressed daily \* | 20.9022 | 2.928 | 13.8483 | 12.1022 |   |   |   |
| D  New SEQ-2 firmware (recommended) | 15.5339 | 1.3772 | 11.2562 | 9.2476 |   |   |   |
| A + D  New firmware and GaN bricks | 17.1132 | 2.5847 | 12.4999 | 10.4825 |   |   |   |
| Saved, % |   |   |   |   |   |   |   |
|   | Coronado Heights | Mulberry Creek, as it is today | Mulberry Creek, always-live outlet | Iron Avenue |   |   |   |
| A  Lumenwright GaN bricks | 0.146 | 0.0745 | 0.1456 | 0.1382 |   |   |   |
| B  Corvane Titanium supply, 48 V bus | -0.0671 | -0.0791 | -0.0854 | -0.1542 |   |   |   |
| C  Halvern cut-off, button pressed daily \* | 0.4526 | 0.1276 | 0.4038 | 0.3817 |   |   |   |
| D  New SEQ-2 firmware (recommended) | 0.3364 | 0.06 | 0.3282 | 0.2917 |   |   |   |
| A + D  New firmware and GaN bricks | 0.3706 | 0.1126 | 0.3645 | 0.3306 |   |   |   |
| \* C is shown at its best case. Nobody can rely on it: its low kWh comes from laptops left to run down over weekends, breaks and summer. Without the daily button press the cart simply stays off. |   |   |   |   |   |   |   |
| Mulberry Creek today is low only because the building cuts its outlet every night and weekend. That is also why its laptops are low on Mondays (see FS-9921). |   |   |   |   |   |   |   |
| Iron Avenue excludes the projector and document camera on J2. They are on the logger but they are not cart load. |   |   |   |   |   |   |   |
| Savings follow one 11.6 in. Chromebook (LAB-07). Sensitivity shows what a thirstier laptop does. |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells are yours to change. Bench constants: type a number in the Override column and the whole workbook follows.  CH = Coronado Heights, MC = Mulberry Creek, IA = Iron Avenue. |   |   |   |   |   |
| 1. Electrical constants |   |   |   |   |   |
| Constant | Measured | Override | Used | Unit | Where it comes from |
| Laptop full and asleep on OEM brick, AC | 1.0437 |   | 1.0437 | W | T3-01 to 03, integrator |
| Laptop full and asleep on LX-45G, AC | 0.7971 |   | 0.7971 | W | T3-04 to 06, integrator |
| OEM brick, nothing connected | 0.075 |   | 0.075 | W | T3-07, 08 |
| LX-45G, nothing connected | 0.0304 |   | 0.0304 | W | T3-09, 10 |
| SEQ-2 board, both relays open | 1.8 |   | 1.8 | W | T3-11 |
| SEQ-2 board, one relay closed | 2.33 |   | 2.33 | W | T3-12 |
| SEQ-2 board, both relays closed | 2.86 |   | 2.86 | W | T3-13 |
| CPS-1200T with supervisor board, bus up, no modules | 10.8 |   | 10.8 | W | T3-14 |
| CPS-1200T loss at zero load, sweep extrapolated | 9.5923 |   | 9.5923 | W | T5 sweep |
| of which supervisor board | 1.2077 |   | 1.2077 | W | T3-14 minus the CPS sweep extrapolated to zero load |
| PDM-60 module, laptop full and asleep, 48 V side | 0.844 |   | 0.844 | W | T5 |
| PDM-60 module, nothing connected, 48 V side | 0.06 |   | 0.06 | W | T5 |
| VS-2, outlet off | 0.9 |   | 0.9 | W | T3-15 |
| VS-2, outlet on | 1.62 |   | 1.62 | W | T3-16 |
| AC Wh per Wh put in the battery, OEM brick | 1.2296 |   | 1.2296 | Wh/Wh | T1, 8 % to full, 44.3 Wh laptop |
| AC Wh per Wh put in the battery, LX-45G | 1.1755 |   | 1.1755 | Wh/Wh | T2, same laptop |
| Battery drain of a sleeping laptop with no power | 0.3199 |   | 0.3199 | W | T4, all six runs |
| AC Wh to put back one hour of that drain, OEM brick | 0.3971 |   | 0.3971 | Wh/h | T4, all six runs. Follows the row above if you override it |
| Power factor while a bank is charging | 0.57 |   | 0.57 |   | T1 PF column, 0.575 falling to 0.55 in the tail |
| 2. The carts |   |   |   |   |   |
|   | CH | MC as it is today (outlet switched by the building) | MC on an always-live outlet | IA | Source / note |
| School name (must match Docks) | Coronado Heights Middle School | Mulberry Creek Elementary | Mulberry Creek Elementary | Iron Avenue High School |   |
| Laptops in the cart | 30 | 28 | 28 | 22 | Calendar file, Carts sheet |
| Laptops go out | 07:44 | 07:46 | 07:46 | 07:36 | Carts sheet, typical |
| Laptops come back | 15:04 | 15:10 | 15:10 | 14:50 | Carts sheet, typical |
| First bell | 07:55 | 07:55 | 07:55 | 07:45 | Carts sheet |
| Outlet goes live (hour of day; 0 = always live) | 0 | 6.3333 | 0 | 0 | MC: building system 06:20 to 22:00 on I and T days, confirmed by 0 V in the logger |
| Outlet goes dead (hour of day; 24 = always live) | 24 | 22 | 24 | 24 | as above |
| Outlet live on weekends, holidays, breaks? (1 yes, 0 no) | 1 | 0 | 1 | 1 | as above |
| Cart plugged in over summer? (1 yes, 0 no) | 1 | 0 | 0 | 1 | Carts sheet |
| Laptops in cart over summer? (1 yes, 0 no) | 1 | 1 | 1 | 0 | Carts sheet. MC: in the unplugged cart, assumed, so they need one full refill in August |
| Energy charge, \$/kWh | 0.112 | 0.121 | 0.121 | 0.112 | Carts sheet. Energy charge only, no demand or fixed charges |
| Battery energy used per laptop per school day, Wh | 25.7055 | 19.7609 | 19.7609 | 27.7131 | Docks sheet, averaged over nine school days. Overwrite to try another school |
| Average full-charge capacity, Wh | 44.07 | 43.2643 | 43.2643 | 43.2366 | Docks sheet |
| Time to charge both banks after return, h | 3.32 | 2.96 | 2.96 | 3.23 | Measured on the loggers: laptops back to both relays closed, mean of ten days |
| Morning top-up when the outlet comes back, h | 0 | 1.15 | 0 | 0 | MC logger, 06:20 to 07:24 on ordinary days, longer on Mondays |
| 3. Option D, SEQ-2 firmware schedule (our proposal) |   |   |   |   |   |
| Overnight run starts at | 01:00 |   |   |   | Monday to Friday, every week of the year |
| Morning look at the cart | 08:30 |   |   |   | Monday to Friday |
| Stop waiting for laptops | 18:00 |   |   |   | If nothing has been docked by then |
| Both banks on at the end of each run (settling), h | 0.55 |   |   |   | Average from the minute-by-minute simulation; today it is indefinite |
| Overnight run, weekday average incl. Monday, h | 1.3 |   |   |   | Simulation: about 1.0 h Tue to Fri, 2.6 h Monday |
| 4. Money and engineering time |   |   |   |   |   |
| OEM brick, \$ each | 7.85 |   |   |   | PO 118824 |
| LX-45G, \$ each | 14.6 |   |   |   | LWQ-5521, needs 40k/yr; price held to 31 March |
| CPS-1200T, \$ | 214 |   |   |   | CQ-90417, 14 weeks |
| PDM-60 module, \$ each | 9.35 |   |   |   | CQ-90417 |
| 48 V bus, fusing, harness, \$ | 61 |   |   |   | In-house estimate |
| Credit, outlet strips and SEQ-2 out, \$ | -93 |   |   |   | Std cost. Bricks are credited separately |
| VS-2, \$ | 41.8 |   |   |   | HC-2026-014 |
| Carts per year | 1380 |   |   |   | Shipped in 2025 |
| Embedded engineering, \$/h | 96 |   |   |   |   |
| Electronics lab, \$/h | 78 |   |   |   |   |
| Option D embedded hours | 140 |   |   |   | ASSUMPTION: twice ECO-2231 (70 h). Ashley to confirm |
| Option D lab hours | 48 |   |   |   | ASSUMPTION: twice ECO-2231 (24 h). Opal to confirm |
| Years to spread the firmware cost over | 3 |   |   |   | ASSUMPTION |

… (2 more rows in the original file)

**Sheet: Model**

| Model: hours in each state x measured watts |   |   |   |   |   |
|---|---|---|---|---|---|
| No inputs here. Every row is hours or kWh per year for one cart. The four columns are the same as on Inputs. |   |   |   |   |   |
|   | CH | MC as it is today | MC on always-live outlet | IA | How |
| Calendar and hours |   |   |   |   |   |
| Instruction days | 174 | 166 | 166 | 174 | Calendar |
| Teacher days | 8 | 8 | 8 | 8 | Calendar |
| Weekend, holiday and break days | 103 | 103 | 103 | 103 | Calendar |
| Summer days | 80 | 88 | 88 | 80 | Calendar |
| Weekdays the cart is plugged in | 261 | 199 | 199 | 261 | Mon-Fri, less summer if unplugged |
| Summer weekdays with an empty, plugged-in cart | 0 | 0 | 0 | 56 | IA only |
| Hours the outlet is live, cart plugged in | 8760 | 2726 | 6648 | 8760 |   |
| of which cart empty | 1276 | 1228.4 | 1228.4 | 3178.6 | school hours, plus summer at IA |
| of which laptops in the cart | 7484 | 1497.6 | 5419.6 | 5581.4 |   |
| of which today's charging runs | 577.68 | 691.46 | 491.36 | 562.02 | return charge, plus the 06:20 top-up at MC |
| AC Wh per laptop to undo hours with no power | 0 | 1432.81 | 53.1961 | 0 | MC: Calendar column O; one full refill in August if left unplugged all summer |
| Today's cart, firmware 1.4 |   |   |   |   |   |
| Charging: energy the laptops used at school | 164.986 | 112.934 | 112.934 | 130.439 |   |
| Charging: replacing battery drain while power was off | 3.4406 | 42.8502 | 4.2209 | 2.4547 | waiting for the other bank, plus dead-outlet hours |
| Keeping full laptops on their bricks (HOLD) | 216.254 | 23.5594 | 144.028 | 115.257 | the part nobody needs |
| Bricks with no laptop on them | 2.871 | 2.8848 | 3.5031 | 10.1635 |   |
| SEQ-2 board | 24.7474 | 7.4299 | 18.7529 | 24.7557 |   |
| TOTAL kWh per year | 412.299 | 189.658 | 283.438 | 283.07 |   |
| Option A, LX-45G bricks, firmware 1.4 |   |   |   |   |   |
| Charging: energy the laptops used at school | 157.736 | 107.971 | 107.971 | 124.707 |   |
| Charging: replacing battery drain while power was off | 3.2894 | 40.9673 | 4.0354 | 2.3468 | waiting for the other bank, plus dead-outlet hours |
| Keeping full laptops on their bricks (HOLD) | 165.147 | 17.9917 | 109.99 | 88.019 | the part nobody needs |
| Bricks with no laptop on them | 1.1643 | 1.17 | 1.4207 | 4.1219 |   |
| SEQ-2 board | 24.7474 | 7.4299 | 18.7529 | 24.7557 |   |
| TOTAL kWh per year | 352.085 | 175.53 | 242.17 | 243.951 |   |
| Option B, CPS-1200T and 30 PDM-60 modules, no sequencing |   |   |   |   |   |
| AC Wh per Wh put in the battery | 1.2006 | 1.2006 | 1.2006 | 1.2031 | T1T2 sheet: T1 charge through the measured modules and supply |
| Hours to charge a laptop from its average return level | 1.7333 | 1.5833 | 1.5833 | 1.8333 | T1, all 30 at once |
| Watts, all laptops full and asleep | 36.5841 | 34.9854 | 34.9854 | 30.1991 | module draw on the supply at 2 % load |
| Watts, cart empty | 12.6342 | 12.6342 | 12.6342 | 12.6342 |   |
| Charging: energy the laptops used at school | 161.1 | 110.272 | 110.272 | 127.635 |   |
| Charging: replacing battery drain while power was off | 0 | 39.1734 | 1.4544 | 0 |   |
| Keeping full laptops topped up, incl. supply | 262.762 | 39.6985 | 180.411 | 158.919 |   |
| Supply running with no laptops | 16.1212 | 15.5198 | 15.5198 | 40.1589 |   |
| SEQ-2 board (removed) | 0 | 0 | 0 | 0 |   |
| TOTAL kWh per year | 439.983 | 204.664 | 307.658 | 326.714 |   |
| Option C, VS-2 at 1.0 A, IF somebody presses its button every time laptops come back |   |   |   |   |   |
| Hours on per school day | 4.12 | 3.76 | 3.76 | 4.03 | charge, settle, 15 min trip delay |
| Charging: use and drain together, capped at a flat battery | 211.053 | 157.036 | 157.036 | 161.527 | Calendar columns J to L |
| (included above) | 0 | 0 | 0 | 0 |   |
| Full laptops until it trips | 4.3587 | 3.8811 | 3.8811 | 3.1964 |   |
| Bricks with no laptop on them | 0 | 0.0199 | 0.0199 | 0.0835 |   |
| SEQ-2 board and VS-2 | 10.2605 | 4.5225 | 8.0523 | 10.2085 |   |
| TOTAL kWh per year | 225.672 | 165.46 | 168.99 | 175.016 | Low because laptops go flat over weekends and breaks. Fails PR-11, so not a fair saving |
| Option D, new SEQ-2 firmware, present bricks |   |   |   |   |   |
| Runs per year, overnight (or when a switched outlet comes back) | 261 | 174 | 199 | 205 |   |
| Hours both banks on, settling | 239.25 | 187 | 200.75 | 208.45 |   |
| Hours each laptop is actually charging | 458.49 | 358.78 | 375.03 | 414.26 |   |
| Hours laptops rest on their own batteries, outlet live | 6786.26 | 951.82 | 4843.82 | 4958.69 |   |
| Hours waiting for laptops, cart empty, banks on | 1142.6 | 1106.67 | 1106.67 | 1634 |   |
| Charging: energy the laptops used at school | 164.986 | 112.934 | 112.934 | 130.439 |   |
| Charging: replacing battery drain while resting | 80.8363 | 50.7008 | 55.3414 | 43.3156 |   |
| Full laptops on bricks while settling | 7.4915 | 5.4651 | 5.8669 | 4.7865 |   |
| Bricks with no laptop on them | 2.5709 | 2.5181 | 2.5201 | 3.8016 |   |
| SEQ-2 board | 17.7188 | 6.6584 | 13.7498 | 18.1601 |   |
| TOTAL kWh per year | 273.603 | 178.276 | 190.412 | 200.503 |   |

… (7 more rows in the original file)

**Sheet: Firmware**

| Option D timing and relay checks |   |   |
|---|---|---|
| Does the overnight run finish in time, and do the relays last? Live. |   |   |
| Worst case: every laptop flat at the start of the overnight run |   |   |
| Battery capacity of the biggest laptop seen, Wh | 46.8 | Docks |
| Minutes for a bank of 15 from flat until it draws under 1.0 A | 133.817 | T1 profile, scaled to the biggest battery; first 8 % at the bulk rate |
| Handover wait, minutes | 10 | Firmware 1.4 |
| Both banks done at | 05:47 | bank A, then bank B |
| Earliest laptops out at any of the three schools | 07:36 |   |
| Margin, hours | 1.8061 | Must cover a clock that is an hour wrong. It does |
| Ordinary morning: how far does a laptop fall after the overnight run? |   |   |
| Latest finish of a normal run (Monday) | 04:00 | Simulation: 2.6 h plus settling |
| Hours to the latest first bell | 5.4167 | Tue to Fri, run done by about 02:30 |
| Smallest battery seen, Wh | 39.4 | Docks |
| Level at first bell, smallest battery, from 99 % | 94.6014 | PR-11 needs 90 |
| Drain a laptop could have and still make 90 %, W | 0.6546 | Measured drain is on Inputs row 22 |
| Relay life, K1 (the busier one) |   |   |
| Closings per school day | 5 | overnight run 2, morning look 1, return charge 2 |
| Closings per other weekday | 7 | overnight run 2, five looks |
| Closings per year at CH | 1479 | Today: about 3 a day, 1,100 a year |
| Rated closings with 15-brick inrush | 50000 | SD-0412 |
| Years to reach the rating | 33.8066 |   |
| Circuit current, A at 120 V |   |   |
| One bank of 15 charging | 7.401 | T1 |
| Both banks charging at once | 14.802 | Over the 12 A continuous limit of a 15 A circuit. Keep the banks interlocked |
| Two banks, all laptops full | 0.7606 | Logger reads 0.75 A at CH |

**Sheet: Sensitivity**

| What if? Coronado Heights, today against option D |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Change the yellow multipliers. 1.00 is the measured value. |   |   |   |   |   |   |   |   |   |   |
| Case | Laptop use | Awake/ asleep draw on a full laptop | Drain with no power | SEQ-2 board | \$/kWh | Today, kWh | Option D, kWh | Saved kWh | Saved % | Saved \$ |
| As measured | 1 | 1 | 1 | 1 | 0.112 | 412.299 | 273.603 | 138.696 | 0.3364 | 15.5339 |
| Laptops used 25 % less at school | 0.75 | 1 | 1 | 1 | 0.112 | 371.053 | 232.357 | 138.696 | 0.3738 | 15.5339 |
| Laptops used 25 % more | 1.25 | 1 | 1 | 1 | 0.112 | 453.546 | 314.85 | 138.696 | 0.3058 | 15.5339 |
| Laptops drain half as much when unpowered | 1 | 1 | 0.5 | 1 | 0.112 | 410.579 | 233.185 | 177.394 | 0.4321 | 19.8681 |
| Laptops drain 50 % more when unpowered | 1 | 1 | 1.5 | 1 | 0.112 | 414.019 | 314.022 | 99.9978 | 0.2415 | 11.1998 |
| Laptops drain twice as much when unpowered | 1 | 1 | 2 | 1 | 0.112 | 415.74 | 354.44 | 61.3 | 0.1474 | 6.8656 |
| Laptops drain twice as much, on and off power | 1 | 2 | 2 | 1 | 0.112 | 631.994 | 361.931 | 270.063 | 0.4273 | 30.247 |
| Laptops that really sleep: half the draw on and off power | 1 | 0.5 | 0.5 | 1 | 0.112 | 302.452 | 229.439 | 73.0123 | 0.2414 | 8.1774 |
| Electricity at \$0.20/kWh | 1 | 1 | 1 | 1 | 0.2 | 412.299 | 273.603 | 138.696 | 0.3364 | 27.7391 |
| Your own case | 1 | 1 | 1 | 1 | 0.112 | 412.299 | 273.603 | 138.696 | 0.3364 | 15.5339 |
| Drain with no power is the number to worry about. Firmware D saves by letting laptops live off their own batteries between runs, so a laptop that drains twice as fast gives back more than half the saving. |   |   |   |   |   |   |   |   |   |   |

**Sheet: FS-9921**

| FS-9921: low laptops at Mulberry Creek, Monday mornings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Dock report, average battery % when laptops leave. Bank A is bays 1 to 15, bank B is bays 16 to 30. |   |   |   |   |   |   |
| Morning | Day | Bank A % | Bank B % | Lowest laptop % | Laptops under 90 % | Hours outlet was dead first |
| 2025-12-08 | Mon | 98.1429 | 66.1429 | 63 | 14 | 56.3333 |
| 2025-12-09 | Tue | 97.7857 | 100 | 97 | 0 | 8.3333 |
| 2025-12-10 | Wed | 97.5 | 99.9286 | 97 | 0 | 8.3333 |
| 2025-12-11 | Thu | 97.5 | 100 | 97 | 0 | 8.3333 |
| 2025-12-12 | Fri | 98.0714 | 99.9286 | 97 | 0 | 8.3333 |
| 2025-12-15 | Mon | 98.2143 | 66.1538 | 62 | 13 | 56.3333 |
| 2025-12-16 | Tue | 98.0769 | 99.9286 | 97 | 0 | 8.3333 |
| 2025-12-17 | Wed | 97.5714 | 99.8571 | 97 | 0 | 8.3333 |
| 2025-12-18 | Thu | 98.0714 | 100 | 97 | 0 | 8.3333 |
| 2025-12-19 | Fri | 97.7857 | 99.9231 | 97 | 0 | 8.3333 |
| Mornings to expect low laptops if the cart stays on that outlet (from the calendar and bench drain) |   |   |   |   |   |   |
| Morning | Day | Hours dead | Level at 06:20, % | Minutes bank A needs | Minutes left for bank B | Bank B at 07:46, % |
| 2026-01-12 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-01-20 | Tue | 80.3333 | 40.5925 | 95 | 0 | 40.5925 |
| 2026-01-26 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-02-02 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-02-09 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-02-17 | Tue | 80.3333 | 40.5925 | 95 | 0 | 40.5925 |
| 2026-02-23 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-03-02 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-03-16 | Mon | 224.333 | 0 | 126 | 0 | 0 |
| 2026-03-23 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-03-30 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-04-07 | Tue | 104.333 | 22.8442 | 112 | 0 | 22.8442 |
| 2026-04-13 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-04-20 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-04-27 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-05-04 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-05-11 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| 2026-05-18 | Mon | 56.3333 | 58.3408 | 77 | 9 | 67.955 |
| Check on the method: the same sum gives 68 % for 8 and 15 December. The dock report shows bank B at 66 % on both. |   |   |   |   |   |   |

**Sheet: LoggerCheck**

| What the plug loggers really say |   |   |   |   |
|---|---|---|---|---|
| Two weeks, 6 to 19 December. The kWh on the logger is really kVAh: volts times amps with power factor left at 1.00. |   |   |   |   |
|   | CH | MC | IA | How |
| Logger "kWh" for two weeks (kVAh) | 43.4445 | 25.3867 | 43.8431 | matches the last line of each logger file |
| of which below 1 A | 26.3103 | 9.4263 | 23.0671 |   |
| share below 1 A (the 61 % on the sell sheet) | 0.6056 | 0.3713 | 0.5261 | CH |
| below 1 A, times 365/14 (the 690 kWh on the sell sheet) | 685.947 | 245.756 | 601.392 |   |
| Hours under 1 A with laptops in the cart | 230.8 | 44.8667 | 231.933 |   |
| Hours under 1 A with the cart empty | 73 | 73.6667 | 42.5 |   |
| Hours with something running on J2 | 0 | 0 | 29.8333 | IA projector and camera, about 1.3 A on six of ten school days |
| kVAh of that J2 load, not cart | 0 | 0 | 4.7721 |   |
| Charging, kVAh above 1 A without J2 | 17.1342 | 15.9605 | 13.8734 |   |
| Real kWh: charging | 9.7665 | 9.0975 | 7.9078 | x bench power factor |
| Real kWh: full laptops on HOLD, bricks and SEQ-2 | 7.887 | 1.4463 | 6.1283 | hours x bench watts |
| Real kWh: empty cart | 0.373 | 0.3764 | 0.3696 | hours x bench watts |
| Real kWh for two weeks, cart only | 18.0265 | 10.9202 | 14.4057 |   |
| Logger overstates the cart by a factor of | 2.41 | 2.3248 | 3.0435 |   |
| Amps overnight, logger | 0.7521 | 0.7523 | 0.7104 |   |
| Amps overnight, predicted from T3 bench readings | 0.758 | 0.7474 | 0.7156 | bench and field agree |
| Sell sheet arithmetic, Coronado Heights |   |   |   |   |
| C2 claim: saves more than, \$ per year | 75 |   |   | 690 kWh x \$0.112 = \$77 |
| What the whole cart costs to run for a year | 46.1775 |   |   | so \$75 cannot be saved |
| What option D saves | 15.5339 |   |   |   |
| C1 claim: up to | 0.61 |   |   |   |
| What option D saves | 0.3364 |   |   |   |

**Sheet: Crosscheck**

| Cross-check against a second, separate calculation |   |   |   |   |
|---|---|---|---|---|
| A minute-by-minute simulation of the whole year, laptop by laptop (relay states, T1 charge curve, return levels from the dock report). It uses the same bench readings but none of the Model sheet arithmetic. Its results are pasted values; the model is live. |   |   |   |   |
|   | Coronado Heights | Mulberry Creek, as it is today | Mulberry Creek, always-live outlet | Iron Avenue |
| Simulation, kWh per year (values) |   |   |   |   |
| Today's cart (firmware 1.4) | 412.7 | 188.6 | 283.3 | 283 |
| A  Lumenwright GaN bricks | 352.4 | 174.4 | 241.8 | 243.8 |
| B  Corvane Titanium supply, 48 V bus | 441 | 204.8 | 308.3 | 327.6 |
| C  Halvern cut-off, button pressed daily \* | 224.4 | 163.9 | 167.4 | 174.5 |
| D  New SEQ-2 firmware (recommended) | 273 | 176.1 | 189.5 | 200.8 |
| A + D  New firmware and GaN bricks | 258.4 | 165.9 | 178.8 | 189.2 |
| Model minus simulation, % |   |   |   |   |
| Today's cart (firmware 1.4) | -0.001 | 0.0056 | 0.0005 | 0.0002 |
| A  Lumenwright GaN bricks | -0.0009 | 0.0065 | 0.0015 | 0.0006 |
| B  Corvane Titanium supply, 48 V bus | -0.0023 | -0.0007 | -0.0021 | -0.0027 |
| C  Halvern cut-off, button pressed daily \* | 0.0057 | 0.0095 | 0.0095 | 0.003 |
| D  New SEQ-2 firmware (recommended) | 0.0022 | 0.0124 | 0.0048 | -0.0015 |
| A + D  New firmware and GaN bricks | 0.0043 | 0.0144 | 0.0075 | 0.0015 |
| Simulation against the loggers, two weeks, kVAh |   |   |   |   |
| Simulated | 43.4 | 25.2 |   | 39.2 |
| Logger, J2 removed at IA | 43.4445 | 25.3867 |   | 39.071 |
| Lowest laptop at first bell in the simulated year, % / mornings with any laptop under 90 % |   |   |   |   |
| Today's cart (firmware 1.4) | 97 / 0 | 0 / 33 | 97 / 0 | 97 / 0 |
| A  Lumenwright GaN bricks | 97 / 0 | 0 / 33 | 97 / 0 | 97 / 0 |
| B  Corvane Titanium supply, 48 V bus | 100 / 0 | 84 / 2 | 100 / 0 | 100 / 0 |
| C  Halvern cut-off, button pressed daily \* | 0 / 173 | 0 / 165 | 0 / 165 | 0 / 173 |
| D  New SEQ-2 firmware (recommended) | 95 / 0 | 0 / 33 | 94 / 0 | 95 / 0 |
| A + D  New firmware and GaN bricks | 95 / 0 | 0 / 33 | 94 / 0 | 94 / 0 |

**Sheet: Calendar**

| School calendars 2025-26 and how long each cart goes without power |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Codes in columns C to E are copied from school\_calendars\_2025-26.xlsx and can be changed. I instruction, T teacher day, W weekend, H holiday, B break, S summer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Option C: days since last school day |   |   | Option C: AC Wh per laptop at the button press |   |   | MC today: outlet goes dead |   |   |
| Date | Day | CH | MC | IA | Mon-Fri? | CH | MC | IA | CH | MC | IA | Days since last live | Hours dead before 06:20 | AC Wh to put back, per laptop |
| 2025-07-01 | Tue | S | S | S | 1 | 99 | 99 | 99 | 0 | 0 | 0 | 99 | 0 | 0 |
| 2025-07-02 | Wed | S | S | S | 1 | 100 | 100 | 100 | 0 | 0 | 0 | 100 | 0 | 0 |
| 2025-07-03 | Thu | S | S | S | 1 | 101 | 101 | 101 | 0 | 0 | 0 | 101 | 0 | 0 |
| 2025-07-04 | Fri | S | S | S | 1 | 102 | 102 | 102 | 0 | 0 | 0 | 102 | 0 | 0 |
| 2025-07-05 | Sat | S | S | S | 0 | 103 | 103 | 103 | 0 | 0 | 0 | 103 | 0 | 0 |
| 2025-07-06 | Sun | S | S | S | 0 | 104 | 104 | 104 | 0 | 0 | 0 | 104 | 0 | 0 |
| 2025-07-07 | Mon | S | S | S | 1 | 105 | 105 | 105 | 0 | 0 | 0 | 105 | 0 | 0 |
| 2025-07-08 | Tue | S | S | S | 1 | 106 | 106 | 106 | 0 | 0 | 0 | 106 | 0 | 0 |
| 2025-07-09 | Wed | S | S | S | 1 | 107 | 107 | 107 | 0 | 0 | 0 | 107 | 0 | 0 |
| 2025-07-10 | Thu | S | S | S | 1 | 108 | 108 | 108 | 0 | 0 | 0 | 108 | 0 | 0 |
| 2025-07-11 | Fri | S | S | S | 1 | 109 | 109 | 109 | 0 | 0 | 0 | 109 | 0 | 0 |
| 2025-07-12 | Sat | S | S | S | 0 | 110 | 110 | 110 | 0 | 0 | 0 | 110 | 0 | 0 |
| 2025-07-13 | Sun | S | S | S | 0 | 111 | 111 | 111 | 0 | 0 | 0 | 111 | 0 | 0 |
| 2025-07-14 | Mon | S | S | S | 1 | 112 | 112 | 112 | 0 | 0 | 0 | 112 | 0 | 0 |
| 2025-07-15 | Tue | S | S | S | 1 | 113 | 113 | 113 | 0 | 0 | 0 | 113 | 0 | 0 |
| 2025-07-16 | Wed | S | S | S | 1 | 114 | 114 | 114 | 0 | 0 | 0 | 114 | 0 | 0 |
| 2025-07-17 | Thu | S | S | S | 1 | 115 | 115 | 115 | 0 | 0 | 0 | 115 | 0 | 0 |
| 2025-07-18 | Fri | S | S | S | 1 | 116 | 116 | 116 | 0 | 0 | 0 | 116 | 0 | 0 |
| 2025-07-19 | Sat | S | S | S | 0 | 117 | 117 | 117 | 0 | 0 | 0 | 117 | 0 | 0 |
| 2025-07-20 | Sun | S | S | S | 0 | 118 | 118 | 118 | 0 | 0 | 0 | 118 | 0 | 0 |
| 2025-07-21 | Mon | S | S | S | 1 | 119 | 119 | 119 | 0 | 0 | 0 | 119 | 0 | 0 |
| 2025-07-22 | Tue | S | S | S | 1 | 120 | 120 | 120 | 0 | 0 | 0 | 120 | 0 | 0 |
| 2025-07-23 | Wed | S | S | S | 1 | 121 | 121 | 121 | 0 | 0 | 0 | 121 | 0 | 0 |
| 2025-07-24 | Thu | S | S | S | 1 | 122 | 122 | 122 | 0 | 0 | 0 | 122 | 0 | 0 |
| 2025-07-25 | Fri | S | S | S | 1 | 123 | 123 | 123 | 0 | 0 | 0 | 123 | 0 | 0 |
| 2025-07-26 | Sat | S | S | S | 0 | 124 | 124 | 124 | 0 | 0 | 0 | 124 | 0 | 0 |
| 2025-07-27 | Sun | S | S | S | 0 | 125 | 125 | 125 | 0 | 0 | 0 | 125 | 0 | 0 |
| 2025-07-28 | Mon | S | S | S | 1 | 126 | 126 | 126 | 0 | 0 | 0 | 126 | 0 | 0 |
| 2025-07-29 | Tue | S | S | S | 1 | 127 | 127 | 127 | 0 | 0 | 0 | 127 | 0 | 0 |
| 2025-07-30 | Wed | S | S | S | 1 | 128 | 128 | 128 | 0 | 0 | 0 | 128 | 0 | 0 |
| 2025-07-31 | Thu | S | S | S | 1 | 129 | 129 | 129 | 0 | 0 | 0 | 129 | 0 | 0 |
| 2025-08-01 | Fri | S | S | S | 1 | 130 | 130 | 130 | 0 | 0 | 0 | 130 | 0 | 0 |
| 2025-08-02 | Sat | S | S | S | 0 | 131 | 131 | 131 | 0 | 0 | 0 | 131 | 0 | 0 |
| 2025-08-03 | Sun | S | S | S | 0 | 132 | 132 | 132 | 0 | 0 | 0 | 132 | 0 | 0 |
| 2025-08-04 | Mon | S | S | S | 1 | 133 | 133 | 133 | 0 | 0 | 0 | 133 | 0 | 0 |
| 2025-08-05 | Tue | S | S | S | 1 | 134 | 134 | 134 | 0 | 0 | 0 | 134 | 0 | 0 |
| 2025-08-06 | Wed | S | S | S | 1 | 135 | 135 | 135 | 0 | 0 | 0 | 135 | 0 | 0 |
| 2025-08-07 | Thu | S | S | S | 1 | 136 | 136 | 136 | 0 | 0 | 0 | 136 | 0 | 0 |
| 2025-08-08 | Fri | S | S | S | 1 | 137 | 137 | 137 | 0 | 0 | 0 | 137 | 0 | 0 |
| 2025-08-09 | Sat | S | S | S | 0 | 138 | 138 | 138 | 0 | 0 | 0 | 138 | 0 | 0 |
| 2025-08-10 | Sun | S | S | S | 0 | 139 | 139 | 139 | 0 | 0 | 0 | 139 | 0 | 0 |
| 2025-08-11 | Mon | T | S | T | 1 | 140 | 140 | 140 | 0 | 0 | 0 | 140 | 0 | 0 |
| 2025-08-12 | Tue | T | S | T | 1 | 141 | 141 | 141 | 0 | 0 | 0 | 141 | 0 | 0 |
| 2025-08-13 | Wed | T | S | T | 1 | 142 | 142 | 142 | 0 | 0 | 0 | 142 | 0 | 0 |
| 2025-08-14 | Thu | I | S | I | 1 | 143 | 143 | 143 | 54.1867 | 0 | 53.1621 | 143 | 0 | 0 |
| 2025-08-15 | Fri | I | S | I | 1 | 1 | 144 | 1 | 36.5883 | 0 | 39.1322 | 144 | 0 | 0 |
| 2025-08-16 | Sat | W | S | W | 0 | 1 | 145 | 1 | 0 | 0 | 0 | 145 | 0 | 0 |
| 2025-08-17 | Sun | W | S | W | 0 | 2 | 146 | 2 | 0 | 0 | 0 | 146 | 0 | 0 |
| 2025-08-18 | Mon | I | T | I | 1 | 3 | 147 | 3 | 54.1867 | 0 | 53.1621 | 147 | 3512.33 | 53.1961 |
| 2025-08-19 | Tue | I | T | I | 1 | 1 | 148 | 1 | 36.5883 | 0 | 39.1322 | 1 | 8.3333 | 3.3088 |
| 2025-08-20 | Wed | I | I | I | 1 | 1 | 149 | 1 | 36.5883 | 53.1961 | 39.1322 | 1 | 8.3333 | 3.3088 |
| 2025-08-21 | Thu | I | I | I | 1 | 1 | 1 | 1 | 36.5883 | 29.3955 | 39.1322 | 1 | 8.3333 | 3.3088 |
| 2025-08-22 | Fri | I | I | I | 1 | 1 | 1 | 1 | 36.5883 | 29.3955 | 39.1322 | 1 | 8.3333 | 3.3088 |
| 2025-08-23 | Sat | W | W | W | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 2025-08-24 | Sun | W | W | W | 0 | 2 | 2 | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| 2025-08-25 | Mon | I | I | I | 1 | 3 | 3 | 3 | 54.1867 | 48.4543 | 53.1621 | 3 | 56.3333 | 22.3676 |

… (309 more rows in the original file)

**Sheet: Bench**

| Bench tests T3, T4, T5 and what they reduce to |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied from bench\_tests\_CC30.xlsx. Average watts use the WT310E integrator (Wh / h), not the front-panel reading, which jumps between 0.3 and 2.5 W at this level. |   |   |   |   |   |   |   |   |   |   |
| Run | Item | Condition | Hours | AC A | Display W (not used) | Integrated Wh | Average W | PF | PDM-60 out W | PDM-60 in W |
| T3-01 | OEM brick, sample OEM-1 | Device docked, full, asleep | 8 | 0.0241 | 0.58 | 8.42 | 1.0525 | 0.3639 | 0 | 0.06 |
| T3-02 | OEM brick, sample OEM-2 | Device docked, full, asleep | 8 | 0.0239 | 0.49 | 8.25 | 1.0312 | 0.3596 | 0.55 | 0.844 |
| T3-03 | OEM brick, sample OEM-3 | Device docked, full, asleep | 8 | 0.0241 | 0.61 | 8.38 | 1.0475 | 0.3622 | 0.9 | 1.202 |
| T3-04 | LX-45G, sample LW-1 | Device docked, full, asleep | 8 | 0.0212 | 1.37 | 6.38 | 0.7975 | 0.3135 | 2.25 | 2.587 |
| T3-05 | LX-45G, sample LW-2 | Device docked, full, asleep | 8 | 0.0213 | 0.31 | 6.46 | 0.8075 | 0.3159 | 4.5 | 4.898 |
| T3-06 | LX-45G, sample LW-3 | Device docked, full, asleep | 8 | 0.0211 | 1.21 | 6.29 | 0.7863 | 0.3105 | 11.25 | 11.851 |
| T3-07 | OEM brick, sample OEM-1 | Nothing connected to the USB-C plug | 12 | 0.0187 | 0.07 | 0.89 | 0.0742 | 0.0331 | 22.5 | 23.543 |
| T3-08 | OEM brick, sample OEM-2 | Nothing connected to the USB-C plug | 12 | 0.0187 | 0.08 | 0.91 | 0.0758 | 0.0338 | 33.75 | 35.28 |
| T3-09 | LX-45G, sample LW-1 | Nothing connected to the USB-C plug | 12 | 0.0178 | 0.03 | 0.37 | 0.0308 | 0.0144 | 45 | 47.223 |
| T3-10 | LX-45G, sample LW-2 | Nothing connected to the USB-C plug | 12 | 0.0178 | 0.03 | 0.36 | 0.03 | 0.014 |   |   |
| T3-11 | SEQ-2 board, off its own supply | Both bank relays open | 4 | 0.03 | 1.8 | 7.2 | 1.8 | 0.5 |   |   |
| T3-12 | SEQ-2 board, off its own supply | One bank relay closed, nothing on the bank | 4 | 0.034 | 2.3 | 9.32 | 2.33 | 0.5711 | CPS-1200T out W | CPS-1200T in W |
| T3-13 | SEQ-2 board, off its own supply | Both bank relays closed, nothing on the banks | 4 | 0.038 | 2.9 | 11.44 | 2.86 | 0.6272 | 0 | 9.5923 |
| T3-14 | Corvane CPS-1200T (option B), incl. cart supervisor board | Bus up, no modules fitted | 4 | 0.146 | 10.8 | 43.2 | 10.8 | 0.6164 | 12 | 21.82 |
| T3-15 | Halvern VS-2 (option C) | Outlet off, waiting | 12 | 0.012 | 0.9 | 10.8 | 0.9 | 0.625 | 24 | 34.03 |
| T3-16 | Halvern VS-2 (option C) | Outlet on, no load | 4 | 0.018 | 1.6 | 6.48 | 1.62 | 0.75 | 36 | 46.27 |
|   |   |   |   |   |   |   |   |   | 60 | 70.71 |
| Run | Rest and refill (T4) |   | Hours off | Start % | After rest % | AC Wh to refill | AC Wh per h off | Battery W while resting | 120 | 132.17 |
| T4-1 | LAB-07, asleep, 44.3 Wh |   | 14 | 100 | 90 | 5.5 | 0.3929 | 0.3164 | 240 | 255.38 |
| T4-2 | LAB-07, asleep, 44.3 Wh |   | 14 | 100 | 90 | 5.3 | 0.3786 | 0.3164 | 600 | 629.03 |
| T4-3 | LAB-07, asleep, 44.3 Wh |   | 38 | 100 | 73 | 15 | 0.3947 | 0.3148 | 900 | 945.62 |
| T4-4 | LAB-07, asleep, 44.3 Wh |   | 64 | 100 | 53 | 25.7 | 0.4016 | 0.3253 | 1200 | 1266.83 |
| T4-5 | LAB-07, asleep, 44.3 Wh |   | 64 | 100 | 54 | 25.2 | 0.3937 | 0.3184 | 0 W row is extrapolated from the four lowest loads. |   |
| T4-6 | LAB-07, asleep, 44.3 Wh |   | 112 | 100 | 19 | 44.8 | 0.4 | 0.3204 |   |   |
|   | All six runs together |   |   |   |   |   | 0.3971 | 0.3199 |   |   |
|   | T5 efficiency sweeps, 115 V |   | Load % | Out W | In W | Efficiency % |   |   |   |   |
|   | OEM brick OEM-2, AC in, 20 V out at cable end |   | 100 | 45 | 51.627 | 87.1637 |   |   |   |   |
|   | OEM brick OEM-2, AC in, 20 V out at cable end |   | 75 | 33.75 | 38.285 | 88.1546 |   |   |   |   |
|   | OEM brick OEM-2, AC in, 20 V out at cable end |   | 50 | 22.5 | 25.341 | 88.7889 |   |   |   |   |
|   | OEM brick OEM-2, AC in, 20 V out at cable end |   | 25 | 11.25 | 12.725 | 88.4086 |   |   |   |   |
|   | OEM brick OEM-2, AC in, 20 V out at cable end |   | 10 | 4.5 | 5.321 | 84.5706 |   |   |   |   |
|   | OEM brick OEM-2, AC in, 20 V out at cable end |   | 5 | 2.25 | 2.876 | 78.2337 |   |   |   |   |
|   | OEM brick OEM-2, AC in, 20 V out at cable end |   | 2 | 0.9 | 1.418 | 63.4697 |   |   |   |   |
|   | LX-45G LW-1, AC in, 20 V out at cable end |   | 100 | 45 | 49.262 | 91.3483 |   |   |   |   |
|   | LX-45G LW-1, AC in, 20 V out at cable end |   | 75 | 33.75 | 36.705 | 91.9493 |   |   |   |   |
|   | LX-45G LW-1, AC in, 20 V out at cable end |   | 50 | 22.5 | 24.332 | 92.4708 |   |   |   |   |
|   | LX-45G LW-1, AC in, 20 V out at cable end |   | 25 | 11.25 | 12.149 | 92.6002 |   |   |   |   |
|   | LX-45G LW-1, AC in, 20 V out at cable end |   | 10 | 4.5 | 4.958 | 90.7624 |   |   |   |   |
|   | LX-45G LW-1, AC in, 20 V out at cable end |   | 5 | 2.25 | 2.585 | 87.0406 |   |   |   |   |
|   | LX-45G LW-1, AC in, 20 V out at cable end |   | 2 | 0.9 | 1.167 | 77.1208 |   |   |   |   |
|   | Corvane PDM-60 module, 48 V in, 20 V out at cable end |   | 100 | 45 | 47.223 | 95.2925 |   |   |   |   |
|   | Corvane PDM-60 module, 48 V in, 20 V out at cable end |   | 75 | 33.75 | 35.28 | 95.6633 |   |   |   |   |
|   | Corvane PDM-60 module, 48 V in, 20 V out at cable end |   | 50 | 22.5 | 23.543 | 95.5698 |   |   |   |   |
|   | Corvane PDM-60 module, 48 V in, 20 V out at cable end |   | 25 | 11.25 | 11.851 | 94.9287 |   |   |   |   |
|   | Corvane PDM-60 module, 48 V in, 20 V out at cable end |   | 10 | 4.5 | 4.898 | 91.8742 |   |   |   |   |
|   | Corvane PDM-60 module, 48 V in, 20 V out at cable end |   | 5 | 2.25 | 2.587 | 86.9733 |   |   |   |   |
|   | Corvane PDM-60 module, 48 V in, 20 V out at cable end |   | 2 | 0.9 | 1.202 | 74.8752 |   |   |   |   |
|   | Corvane PDM-60 module, 48 V in, 20 V out at cable end (device asleep and full) |   |   | 0.55 | 0.844 | 65.1659 |   |   |   |   |
|   | Corvane PDM-60 module, 48 V in, 20 V out at cable end, nothing connected |   | 0 | 0 | 0.06 |   |   |   |   |   |
|   | Corvane CPS-1200T, AC in, 48 V out |   | 100 | 1200 | 1266.83 | 94.7246 |   |   |   |   |
|   | Corvane CPS-1200T, AC in, 48 V out |   | 75 | 900 | 945.62 | 95.1757 |   |   |   |   |
|   | Corvane CPS-1200T, AC in, 48 V out |   | 50 | 600 | 629.03 | 95.385 |   |   |   |   |
|   | Corvane CPS-1200T, AC in, 48 V out |   | 20 | 240 | 255.38 | 93.9776 |   |   |   |   |
|   | Corvane CPS-1200T, AC in, 48 V out |   | 10 | 120 | 132.17 | 90.7922 |   |   |   |   |
|   | Corvane CPS-1200T, AC in, 48 V out |   | 5 | 60 | 70.71 | 84.8536 |   |   |   |   |
|   | Corvane CPS-1200T, AC in, 48 V out |   | 3 | 36 | 46.27 | 77.8042 |   |   |   |   |
|   | Corvane CPS-1200T, AC in, 48 V out |   | 2 | 24 | 34.03 | 70.526 |   |   |   |   |

… (3 more rows in the original file)

**Sheet: T1T2**

| Charge cycles T1 (OEM brick) and T2 (LX-45G), LAB-07, 1-minute log |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to H are copied from bench\_tests\_CC30.xlsx. Columns I to N are formulas: the same DC charge put through the option B parts measured in T5. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minute | T1 AC A | T1 PF | T1 AC Wh | T1 DC Wh | Battery % | T2 AC A | T2 AC Wh | DC W to laptop | PDM-60 input W | CPS input W, CH | CPS input W, MC today | CPS input W, MC live outlet | CPS input W, IA |
| 0 | 0.4934 | 0.575 | 0 | 0 | 8 | 0.4726 | 0 |   |   |   |   |   |   |
| 1 | 0.4934 | 0.575 | 0.567 | 0.501 | 9 | 0.4726 | 0.543 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 2 | 0.4934 | 0.575 | 1.134 | 1.002 | 10 | 0.4726 | 1.086 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 3 | 0.4934 | 0.575 | 1.701 | 1.502 | 11 | 0.4726 | 1.629 | 30 | 31.3677 | 990.759 | 924.049 | 924.049 | 725.815 |
| 4 | 0.4934 | 0.575 | 2.268 | 2.003 | 12 | 0.4726 | 2.172 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 5 | 0.4934 | 0.575 | 2.835 | 2.504 | 13 | 0.4726 | 2.715 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 6 | 0.4934 | 0.575 | 3.402 | 3.005 | 14 | 0.4726 | 3.259 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 7 | 0.4934 | 0.575 | 3.969 | 3.506 | 15 | 0.4726 | 3.802 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 8 | 0.4934 | 0.575 | 4.536 | 4.007 | 16 | 0.4726 | 4.345 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 9 | 0.4934 | 0.575 | 5.103 | 4.508 | 17 | 0.4726 | 4.888 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 10 | 0.4934 | 0.575 | 5.67 | 5.008 | 18 | 0.4726 | 5.431 | 30 | 31.3677 | 990.759 | 924.049 | 924.049 | 725.815 |
| 11 | 0.4934 | 0.575 | 6.237 | 5.509 | 19 | 0.4726 | 5.974 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 12 | 0.4934 | 0.575 | 6.804 | 6.01 | 20 | 0.4726 | 6.517 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 13 | 0.4934 | 0.575 | 7.371 | 6.511 | 21 | 0.4726 | 7.06 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 14 | 0.4934 | 0.575 | 7.938 | 7.012 | 22 | 0.4726 | 7.603 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 15 | 0.4934 | 0.575 | 8.504 | 7.513 | 23 | 0.4726 | 8.146 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 16 | 0.4934 | 0.575 | 9.071 | 8.013 | 24 | 0.4726 | 8.689 | 30 | 31.3677 | 990.759 | 924.049 | 924.049 | 725.815 |
| 17 | 0.4934 | 0.575 | 9.638 | 8.514 | 25 | 0.4726 | 9.232 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 18 | 0.4934 | 0.575 | 10.205 | 9.015 | 26 | 0.4726 | 9.776 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 19 | 0.4934 | 0.575 | 10.772 | 9.516 | 28 | 0.4726 | 10.319 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 20 | 0.4934 | 0.575 | 11.339 | 10.017 | 29 | 0.4726 | 10.862 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 21 | 0.4934 | 0.575 | 11.906 | 10.517 | 30 | 0.4726 | 11.405 | 30 | 31.3677 | 990.759 | 924.049 | 924.049 | 725.815 |
| 22 | 0.4934 | 0.575 | 12.473 | 11.018 | 31 | 0.4726 | 11.948 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 23 | 0.4934 | 0.575 | 13.04 | 11.519 | 32 | 0.4726 | 12.491 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 24 | 0.4934 | 0.575 | 13.607 | 12.02 | 33 | 0.4726 | 13.034 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 25 | 0.4934 | 0.575 | 14.174 | 12.521 | 34 | 0.4726 | 13.577 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 26 | 0.4934 | 0.575 | 14.741 | 13.022 | 35 | 0.4726 | 14.12 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 27 | 0.4934 | 0.575 | 15.308 | 13.522 | 36 | 0.4726 | 14.663 | 30 | 31.3677 | 990.759 | 924.049 | 924.049 | 725.815 |
| 28 | 0.4934 | 0.575 | 15.875 | 14.023 | 37 | 0.4726 | 15.206 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 29 | 0.4934 | 0.575 | 16.442 | 14.524 | 38 | 0.4726 | 15.75 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 30 | 0.4934 | 0.575 | 17.009 | 15.025 | 39 | 0.4726 | 16.293 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 31 | 0.4934 | 0.575 | 17.576 | 15.526 | 40 | 0.4726 | 16.836 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 32 | 0.4934 | 0.575 | 18.143 | 16.027 | 41 | 0.4726 | 17.379 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 33 | 0.4934 | 0.575 | 18.71 | 16.527 | 42 | 0.4726 | 17.922 | 30 | 31.3677 | 990.759 | 924.049 | 924.049 | 725.815 |
| 34 | 0.4934 | 0.575 | 19.277 | 17.028 | 43 | 0.4726 | 18.465 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 35 | 0.4934 | 0.575 | 19.844 | 17.529 | 44 | 0.4726 | 19.008 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 36 | 0.4934 | 0.575 | 20.411 | 18.03 | 45 | 0.4726 | 19.551 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 37 | 0.4934 | 0.575 | 20.978 | 18.531 | 46 | 0.4726 | 20.094 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 38 | 0.4934 | 0.575 | 21.545 | 19.032 | 47 | 0.4726 | 20.637 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 39 | 0.4934 | 0.575 | 22.112 | 19.532 | 48 | 0.4726 | 21.18 | 30 | 31.3677 | 990.759 | 924.049 | 924.049 | 725.815 |
| 40 | 0.4934 | 0.575 | 22.679 | 20.033 | 49 | 0.4726 | 21.723 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 41 | 0.4934 | 0.575 | 23.246 | 20.534 | 50 | 0.4726 | 22.267 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 42 | 0.4934 | 0.575 | 23.813 | 21.035 | 51 | 0.4726 | 22.81 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 43 | 0.4934 | 0.575 | 24.38 | 21.536 | 52 | 0.4726 | 23.353 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 44 | 0.4934 | 0.575 | 24.946 | 22.037 | 53 | 0.4726 | 23.896 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 45 | 0.4934 | 0.575 | 25.513 | 22.537 | 54 | 0.4726 | 24.439 | 30 | 31.3677 | 990.759 | 924.049 | 924.049 | 725.815 |
| 46 | 0.4934 | 0.575 | 26.08 | 23.038 | 55 | 0.4726 | 24.982 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 47 | 0.4934 | 0.575 | 26.647 | 23.539 | 56 | 0.4726 | 25.525 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 48 | 0.4934 | 0.575 | 27.214 | 24.04 | 57 | 0.4726 | 26.068 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 49 | 0.4934 | 0.575 | 27.781 | 24.541 | 58 | 0.4726 | 26.611 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 50 | 0.4934 | 0.575 | 28.348 | 25.042 | 59 | 0.4726 | 27.154 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 51 | 0.4934 | 0.575 | 28.915 | 25.542 | 60 | 0.4726 | 27.697 | 30 | 31.3677 | 990.759 | 924.049 | 924.049 | 725.815 |
| 52 | 0.4934 | 0.575 | 29.482 | 26.043 | 61 | 0.4726 | 28.241 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 53 | 0.4934 | 0.575 | 30.049 | 26.544 | 62 | 0.4726 | 28.784 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 54 | 0.4934 | 0.575 | 30.616 | 27.045 | 63 | 0.4726 | 29.327 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 55 | 0.4934 | 0.575 | 31.183 | 27.546 | 64 | 0.4726 | 29.87 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |
| 56 | 0.4934 | 0.575 | 31.75 | 28.047 | 65 | 0.4726 | 30.413 | 30.06 | 31.4303 | 992.769 | 925.898 | 925.898 | 727.268 |

… (604 more rows in the original file)

… (2 more sheets in the original file: Docks, Logger)

## CC30\_ECO\_report.docx

[Open the file](output/CC30_ECO_report.docx) · Word document, 357 KB

For Margaret Welch, for the product meeting on 27 January 2026. Work order WO-26-0143.

**Do none of A, B or C. Change the firmware in the SEQ-2 board that every CC-30 already has.** Today the cart fills the laptops by about 18:30 and then leaves all 30 bricks on, all night, all weekend and all summer. At Coronado Heights, more than half of the year's electricity is used that way. New firmware (option D below) switches the bricks off when the laptops are full and tops them up at 01:00 every weekday, so they are ready at first bell.

It saves **83 to 139 kWh per cart per year, 29 to 34 %**. That is worth **\$9 to \$16 a year** to the school. It adds no parts.

| **kWh saved per cart per year** | **Coronado Heights** | **Mulberry Creek†** | **Iron Avenue** | **Worth to the school, per year** | **Added cost per cart**          | **Laptops ready at first bell?** |
|---------------------------------|----------------------|---------------------|-----------------|-----------------------------------|----------------------------------|----------------------------------|
| **A** Lumenwright GaN bricks    | 60                   | 41                  | 39              | \$4 to \$7                        | \$202.50                         | Yes                              |
| **B** Corvane Titanium supply   | −28                  | −24                 | −44             | costs \$3 to \$5 more             | \$227.00                         | Yes                              |
| **C** Halvern cut-off\*         | 187                  | 114                 | 108             | \$12 to \$21                      | \$41.80                          | **No**                           |
| **D** New SEQ-2 firmware        | 139                  | 93                  | 83              | \$9 to \$16                       | about \$4, engineering time only | Yes, to be proved in February    |

A minus sign means it uses more than today. \* Only if somebody presses its button every afternoon, and only because laptops are left to go flat. † On an outlet that stays live at night. Its present outlet does not; see the last point below.

**Money is not the selling point.** A whole cart costs a school only \$32 to \$46 a year to run. Sell it on about 30 % less electricity and laptops still ready on Monday.

##### What has to be true for it to work

- **The wall outlet stays live all night.** No cart can charge from a dead outlet.

- **School laptops sleep like the one we tested.** It loses 0.32 W with no power, about 10 % of its battery in 14 hours. If yours lose twice that, they are still ready, but the saving at Coronado Heights falls from 34 % to 15 %.

- **The cart's clock is within an hour of right.** If the clock fails, the cart goes back to today's behavior and stays on.

- **Ashley's prototype passes** in the bench time she has from 2 February.

##### What I need from the meeting

- Approve about 188 hours of firmware and lab work, roughly \$17,200. That is my estimate, twice the last firmware change.

- Stop work on A, B and C.

- Keep percentages and the first-bell promise off Kelly's printed sheet until the prototype has passed. Her printer date, 6 February, comes first.

**Mulberry Creek's low Mondays are explained, and the cart is fine.** The building switches that outlet off every night and all weekend. Folake should cancel the 28 January visit and have the school move the plug (section 6).

#### 1. Where the electricity goes

| **Today's cart, kWh per year**            | **Coronado Heights** | **Mulberry Creek, as it is now** | **Mulberry Creek, live outlet** | **Iron Avenue** |
|-------------------------------------------|----------------------|----------------------------------|---------------------------------|-----------------|
| Charging: what the laptops used at school | 165                  | 113                              | 113                             | 130             |
| Charging: battery drain while off power   | 3                    | 43                               | 4                               | 2               |
| Keeping full laptops on their bricks      | 216                  | 24                               | 144                             | 115             |
| Bricks with no laptop on them             | 3                    | 3                                | 4                               | 10              |
| SEQ-2 control board                       | 25                   | 7                                | 19                              | 25              |
| **Total, kWh per year**                   | **412**              | **190**                          | **283**                         | **283**         |

A full, sleeping laptop draws 1.04 W at the wall. Thirty of them plus the control board make 34 W, for about 6,900 hours a year at Coronado Heights. The same laptop running on its own battery uses 0.32 W, and putting that back costs 0.40 W at the wall. So leaving it plugged in costs two and a half times as much as letting it rest and topping it up. That gap is the saving. The rest, what students use, no cart can save.

(picture: Stacked bars of yearly kWh by use: today 412, A 352, B 440, C 226, D 274)

Figure 1. Coronado Heights, one cart, one year. C's green bar includes battery drain. C looks best only because it lets laptops run flat over weekends, breaks and summer.

##### The plug loggers do not read kWh

The loggers measure volts and amps. Their kWh column assumes a power factor of 1.00, and nobody changed the setting. These bricks run at 0.57 while charging and about 0.37 when the laptops are full. The Coronado Heights logger says 43.4 kWh for the two weeks; the real figure is about 18. I used the loggers for timing and current, and the lab's power meter readings for watts. The two agree: the bench readings predict 0.76 A overnight with 30 laptops, and the logger shows 0.75 A.

Iron Avenue's logger also caught the projector and document camera on J2, six days out of ten. I took those out, because they are not the cart.

#### 2. Every option at every school

| **kWh per year, and cost to the school** | **Coronado Heights** | **Mulberry Creek, as it is now** | **Mulberry Creek, live outlet** | **Iron Avenue** |
|------------------------------------------|----------------------|----------------------------------|---------------------------------|-----------------|
| Today's cart                             | 412 \$46             | 190 \$23                         | 283 \$34                        | 283 \$32        |
| A GaN bricks                             | 352 \$39             | 176 \$21                         | 242 \$29                        | 244 \$27        |
| B Titanium supply, 48 V bus              | 440 \$49             | 205 \$25                         | 308 \$37                        | 327 \$37        |
| C Cut-off, button pressed daily\*        | 226 \$25             | 165 \$20                         | 169 \$20                        | 175 \$20        |
| **D New SEQ-2 firmware**                 | 274 \$31             | 178 \$22                         | 190 \$23                        | 201 \$22        |
| A + D together                           | 260 \$29             | 168 \$20                         | 180 \$22                        | 189 \$21        |

2025-26 calendars, school rates of \$0.112 (Coronado Heights, Iron Avenue) and \$0.121 (Mulberry Creek) per kWh. \* Laptops are not ready on Mondays.

Mulberry Creek is listed twice because its building cuts the outlet every night and weekend. That keeps the bill down and causes the Monday complaint. Moving the plug adds about 94 kWh (\$11) a year with today's firmware. With the new firmware, the cart on a live outlet uses 190 kWh, the same as it uses now, and Mondays work.

#### 3. Why not the others

##### A: GaN bricks work, but cost too much for what they save

They are better bricks. On our bench they charge at 91 to 93 % against 87 to 89 %, and keep a full laptop going on 0.80 W instead of 1.04 W. That saves 39 to 60 kWh, or \$4 to \$7 a year, for \$202.50 a cart: 30 years to pay back at the best school. Once option D is in, the bricks save only another 10 to 14 kWh, under \$2 a year. The "60 % lower no-load power" is true, but it applies to bricks with no laptop on them, which is a small part of the bill. Look again if the price gets close to the present \$7.85.

##### B: the Titanium supply uses more electricity than today's cart

It would use 7 to 15 % more. A Titanium supply is efficient when it is busy, and the lowest load in the rating is 10 %. Our cart is busy for about 300 hours a year. The rest of the time it would ask a 1,200 W supply for about 25 W, which is 2 % load, where ours measured 70 %. With laptops full it would draw about 37 W, against 34 W today, and Corvane says its on/off pin is for faults only, so it cannot be scheduled.

To be fair to it: B can charge all 30 laptops at once on an ordinary circuit, and would have hidden most of the Mulberry Creek problem. It also adds \$227 a cart, takes 14 weeks to get, and has never been run as a full cart. For Beverly's question, it is not close.

##### C: the Halvern cut-off leaves laptops flat

It opens about 15 minutes after charging ends and stays open until a person presses the button. If nobody does, the next afternoon's laptops go back into a dead cart. Even with the button pressed every school day, laptops are at about 50 % on Monday mornings, nearly flat after a break, and some are just under 90 % even on ordinary mornings. That fails PR-11. It also cuts off the J2 outlet, which PR-15 says is always live. Setting the trip below the cart's 0.75 A overnight current means it never opens at all.

#### 4. How the cart should behave (for Ashley)

This is firmware 1.5 on the present SEQ-2: no new parts, no calendar to load. The cart treats every Monday to Friday as a possible school day, which covers breaks, holidays and the first day back.

(picture: Cart power and laptop battery level over a weekend, today and with option D)

Figure 2. Friday noon to Tuesday morning at Coronado Heights, calculated minute by minute. The two lines match while laptops charge. Laptops fall to about 60 % over the weekend and are full again by 04:00 on Monday.

|                                 | **What the cart does**                                                                                                                                                                                                  | **kWh, today → new**    |
|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| **School day**                  | 01:00 top-up, about an hour, then off. 08:30 look: cart is empty, so banks go on and wait. Laptops return, bank A charges, then bank B, as now. Both banks stay on briefly for late finishers, then off at about 19:00. | 9.1 → 6.8 a school week |
| **Weekend**                     | Off from Friday evening. 01:00 Monday top-up takes about three hours.                                                                                                                                                   | in the line above       |
| **Break, holiday, teacher day** | Same 01:00 top-up. The 08:30 look finds laptops still there, so banks go off again. Four more looks by 17:00 in case laptops went out and came back.                                                                    | 5.7 → 2.3 a week        |
| **Summer, laptops in the cart** | Same as a break.                                                                                                                                                                                                        | 5.7 → 2.3 a week        |
| **Summer, cart empty**          | The 01:00 run ends by itself after about 40 minutes. Banks on 08:30 to 18:00, waiting.                                                                                                                                  | 0.9 → 0.5 a week        |
| **Power cut or unplugged**      | When power returns, charge bank A then B straight away, as now. Unplugging and replugging is also the "charge now" button.                                                                                              |                         |
| **Clock dead or not set**       | Run as firmware 1.4: charge, then stay on.                                                                                                                                                                              | no saving, no risk      |

##### States

| **State**       | **Banks**                                 | **Leaves when**                                                                                | **Light**        |
|-----------------|-------------------------------------------|------------------------------------------------------------------------------------------------|------------------|
| CHARGE A        | K1 on, K2 off                             | Bank A under 1.0 A for 10 min → CHARGE B                                                       | Amber            |
| CHARGE B        | K2 on, K1 off                             | Bank B under 1.0 A for 10 min → SETTLE                                                         | Amber            |
| SETTLE (new)    | Both on                                   | Each bank under 0.6 A and down by less than 0.04 A in the last 20 min, or after 180 min → REST | Amber            |
| REST (new)      | Both off                                  | 01:00 Mon to Fri → CHARGE A. 08:30, 11:00, 13:00, 15:00, 17:00 Mon to Fri → LOOK               | Slow green blink |
| LOOK (new)      | K1 on 3 min, then K2 on 3 min, never both | Either bank over 4 A → CHARGE A. Both under 0.5 A (empty) → WAIT. Otherwise → REST             | Slow green blink |
| WAIT (old HOLD) | Both on                                   | Both banks together over 4 A → CHARGE A. At 18:00 → SETTLE                                     | Green            |
| FAULT           | Both off                                  | Unchanged: over 13 A for 30 s, latches                                                         | Red              |

**Details that matter**

- **The current sensors are after the relays**, so with the banks off the cart cannot see a laptop being docked. That is why LOOK and WAIT exist, and why the 01:00 run happens whatever the cart thinks is in it.

- **LOOK tells full from empty only after a rest.** A bank of 15 full laptops draws 0.36 A and a bare bank 0.28 A, too close for a 0.02 A sensor. After six hours off, 15 laptops pull over 1 A. If it guesses wrong, it wastes a little power until 18:00 and nothing else.

- **Why 01:00.** With every laptop flat, both banks are done by about 05:50, and the first school empties its cart at 07:36. That leaves 1.8 hours, enough to absorb a clock that is an hour out. Still, add a daylight-saving rule and a time-zone setting through J9. The clock is set to Salina time and has neither.

- **Never charge both banks at once.** Together they draw 14.8 A, and a 15 A circuit allows 12 A continuous. Close K1 and K2 at least a second apart.

- **Relays last.** About 1,500 closings a year on K1, against 1,100 now and a rating of 50,000.

- **Tell teachers** that a dark brick at night is normal, and that a laptop docked after the banks have gone off, or on a weekend, waits for the next 01:00 run.

##### Prototype tests

| **Test**                                                                                                             | **Pass**                                                                                          |
|----------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| **1. Do this first.** Repeat the T3 idle and T4 rest tests on at least three laptop models schools use               | Drain with no power is 0.65 W or less. Above that, some laptops may miss 90 %                     |
| 2\. One school week on 1.4 and one on 1.5, 30 laptops, WT310E in watt-hours                                          | At least 20 % less. I expect 9.1 and 6.8 kWh, 25 % less; breaks and summer bring the year to 34 % |
| 3\. Three-day weekend, off power 80 hours                                                                            | Every laptop 90 % or better at 07:45                                                              |
| 4\. All 30 flat at 01:00, then one flat laptop in a full bank                                                        | Both finished by 06:00; the single laptop also 90 % or better                                     |
| 5\. Pull the plug for six hours during the 01:00 run; remove the clock battery; set the clock an hour wrong each way | Charges when power returns; stays on with no clock; ready at 07:45 with a wrong one               |
| 6\. Leave 1, 3 and 8 laptops behind at 08:30                                                                         | Others charge when they return that afternoon, or by the next first bell                          |

**Carts already in schools.** The same firmware fits the 5,900 carts with an SEQ-2 and loads in ten minutes. Do it on visits already being made. A \$145 trip for this alone would take nine years or more to earn back.

#### 5. Kelly's sell sheet, claim by claim

The numbers below assume option D. Anything marked "after test" needs the February prototype results first.

| **Claim**                                                       | **Verdict**               | **Why**                                                                                                                                                                              | **Wording to use**                                                                                                                                         |
|-----------------------------------------------------------------|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **C1** Cuts energy use by up to 61 %                            | **No**                    | 61 % is how much of the logger reading came while the cart drew under 1 A. The reading is not kWh, and laptops taken off power still have to be topped up. Our figure is 29 to 34 %. | "Uses about 30 % less electricity than the CC-30 it replaces.¹" After test.                                                                                |
| **C2** Saves more than \$75 a year                              | **No**                    | The whole cart costs \$32 to \$46 a year to run. The 690 kWh came from the same logger setting.                                                                                      | Leave dollars off. If a bid asks: "about \$9 to \$16 a year at local rates of 11 to 12 cents."                                                             |
| **C3** Zero standby power                                       | **No**                    | The control board always draws 1.8 W.                                                                                                                                                | "Drops to under 2 watts between charges, from 34." After test.                                                                                             |
| **C4** ENERGY STAR compliant, with logo                         | **No. Remove the logo**   | The cart is not certified, and the mark is only for certified products. I know of no ENERGY STAR category for charging carts; confirm with EPA.                                      | Nothing on the sheet. For the bid that names it: "ENERGY STAR does not certify charging carts. Test data is available on request." Only once EPA confirms. |
| **C5** DOE Level VI certified high-efficiency supplies          | **Not yet, and reword**   | Level VI is the legal minimum for this kind of brick, not a distinction. Our sample measured 88.2 % average, consistent with it, but we have no certificate in the file.             | "Chargers meet US DOE Level VI efficiency." Once the brick maker's certificate is on file.                                                                 |
| **C6** 96 % efficient 80 PLUS Titanium                          | **No**                    | We are not using it. 96 % is also the supply alone, at 230 V and half load.                                                                                                          | Delete.                                                                                                                                                    |
| **C7** Eco-friendly and better for the planet                   | **No**                    | Broad green claims with no stated basis are what the FTC Green Guides warn against. The name "ECO" needs a specific claim next to it.                                                | Use the C1 line instead.                                                                                                                                   |
| **C8** All 30 at 90 % or better at first bell, every school day | **Yes, with a condition** | True today on a live outlet: every laptop on all ten mornings at two schools. Not true at Mulberry Creek, because of its outlet.                                                     | "Every docked laptop at 90 % or better at first bell, Monday to Friday, on an outlet that stays live overnight." After test.                               |

**Tagline.** "Gives a watt back" reads as if the cart returns power. Try: **"The charging cart that knows when to stop."**

**Opening line.** "Classroom laptops spend most of their lives parked. The CC-30 ECO switches its chargers off when the laptops are full, and tops them up before first bell."

**Footnote ¹, replacing both present ones.** "Compared with the CC-30 with firmware 1.4. Calculated from laboratory measurements for three Kansas schools with 22 to 30 laptops per cart, on outlets live day and night, 2025-26 school year. Results were 29 to 34 %. Yours will depend on your laptops and calendar."

**Print date.** Bench time starts four days before the 6 February deadline, so nothing will be proved by then. Either move the printer to early March, or print now with the tagline and opening line and hand out the numbers as an insert.

#### 6. Mulberry Creek, FS-9921 (for Folake)

**The cart is fine, and so were the eleven batteries. The outlet is switched off by the building.** It is on from 06:20 to 22:00 on school and teacher days, and dead at all other times. The logger reads 0 volts for 56 hours every weekend.

(picture: Logger current with outlet-dead periods shaded, and battery level by bank)

Figure 3. Mulberry Creek, 12 to 16 December. Top: the logger. Bottom: dots are measured battery levels as laptops left; lines are calculated.

Over the weekend the laptops run down to about 58 %. At 06:20 on Monday the cart starts again, bank A first. Bank B gets about eight minutes before the laptops go out at 07:46. On both Mondays in the dock report, **every laptop in bays 16 to 30 left at 62 to 69 %**, and every one in bays 1 to 15 at 97 % or better. On the other eight mornings nobody was under 97 %. The batteries hold as much as those at the other two schools.

**What to do**

1\. Cancel the 28 January visit and stop swapping batteries.

2\. Ask Madison Cook to move the plug to an outlet that is not on the building schedule, or have the controls contractor take that outlet off it. Switched outlets are usually marked "controlled" or with a power symbol. Do not assume the two other outlets on that circuit are any different.

3\. Check the new outlet with a lamp: still on after 22:00, and on Saturday.

4\. Pull the dock report for the next two Mondays. Bays 16 to 30 should all be at 97 % or better. Then close the ticket. If they are still low on a live outlet, I am wrong, so send somebody.

5\. Until the plug moves, use bays 1 to 15 first on Mondays.

**A quick test of this explanation:** Tuesday 20 January, after the Monday holiday, should be worse than a normal Monday, with bays 16 to 30 at about 40 %. On 16 March, after spring break, they would leave flat.

**Note to send.** "Madison, we found it. The outlet behind the Room 6 cart is on the building schedule and goes dead at 22:00 and all weekend. By Monday the laptops have run down, and only half the cart has time to recharge. Please move the plug to an outlet that stays on all the time, or have that one taken off the schedule. The cart and the batteries are fine. We would like to look at the battery levels again after two Mondays, and we will not need the visit on the 28th."

Add "does that outlet go off at night?" to the Field Service script, and "use an outlet that is always on" to the cart manual. Option D needs both.

#### 7. What I assumed, and how sure I am

- **One laptop stands for all.** Only LAB-07, an 11.6 in. Chromebook, was tested. The field supports it: its drain rate predicts 68 % for bank B on a Mulberry Creek Monday, and the dock report shows 66 %. Other models could differ; prototype test 1 settles it.

- **Two weeks in December stand for the school year.** A busier or quieter cart changes the percentage, not the kWh saved.

- **Laptops are asleep, not shut down.** If a school shuts them down for the summer, both carts use less. I have no measurement of that.

- **At Mulberry Creek laptops spend the summer in the unplugged cart** and need one full charge in August. The file does not say.

- **Option B is built up from its parts**, because no full cart was run.

- **Dollars are energy only.** No demand or fixed charges were supplied. The 188 hours and the three years I spread them over are mine. Ashley should confirm both.

- **ENERGY STAR, Level VI and FTC points are from general knowledge**, with no documents in the file. Have them checked before they go in a bid.

I ran the year a second way, minute by minute and laptop by laptop. It agrees with the workbook within about 1.5 % on every option, and matches the loggers' two-week volt-amp totals within 1 %. The workbook, CC30_ECO_energy_workbook.xlsx, is live: change a yellow cell on Inputs and read Summary.
