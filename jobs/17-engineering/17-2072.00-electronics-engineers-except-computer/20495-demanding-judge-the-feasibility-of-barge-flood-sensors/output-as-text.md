# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Void\_sensor\_numbers.xlsx

[Open the file](output/Void_sensor_numbers.xlsx) · Excel workbook, 154 KB

**Sheet: Answer**

| Void sensors: the numbers behind the report |   |   |   |
|---|---|---|---|
| Chain of Rocks Barge Line. Everything here reads from the other tabs. Change yellow cells on Inputs (and Schedule, column B) and this page moves. |   |   |   |
| The recommended build: wired floats and one cellular hub on the older hoppers |   |   |   |
| Barges fitted | 104 |   | Hoppers built 1999 or earlier, not marked for scrap or retirement |
| Sensors | 1040 |   | One in every void on those barges |
| Five-year cost, everything in | 480835 |   | Development, hardware, install, warranty, data, damage allowance |
| per barge | 4623.42 |   | You asked for \$2,000 |
| of which development, once | 214000 |   |   |
| Expected saving, five years | 547981 |   | Your own money, after the deductible. Underwriters' share not counted. |
| Saving less cost | 67145.9 |   |   |
| Present value | -18151.6 |   | At the discount rate on Inputs |
| Rough odds it pays for itself | 0.6294 |   |   |
| Running by the deadline | 52 |   | Production installs plus four pilot barges |
| Whole program finished in the week of | 2027-05-03 |   |   |
| The other ways to do it |   |   |   |
|   | Five-year cost | Expected saving | In short |
| A: radio sensor in every void, all 412 barges | 1,535,864.50 | 213247 | Cheapest to buy, not to keep. Deaf outside your own fleets and tows, loses messages at the head of the tow, resets in the cold. |
| B: LoRa hub, older hoppers | 430097 | 126966 | Tougher than A. Still deaf at the places where most of the money is lost. |
| C: cellular hub, older hoppers (recommended) | 480835 | 547981 | Heard at 25 of the 27 places your barges sit. |
| C: cellular hub, all 318 hoppers you are keeping | 1,017,563.96 | 613404 | The newer hulls do not leak enough to pay for it. |
| What is on each tab |   |   |   |
| Inputs | Every price and assumption, with its source. Start here. |   |   |
| Compare | Six versions side by side |   |   |
| Savings | Where the losses went and what a sensor could have stopped |   |   |
| What-if | One change at a time, and cash by year |   |   |
| Losses | Raul's log with a verdict on each event |   |   |
| Roster / Off roster / Install list | Which barges, and in what order |   |   |
| Places / Survey | Pump response and cell signal |   |   |
| Battery | Why check-ins are every six hours |   |   |
| Radio | Winter trial, message length, collisions |   |   |
| Schedule | Week by week to the last barge |   |   |
| Examples to try on Inputs: set the year cut to 2023 for every hopper, the save share to 75%, the deductible to \$250,000, or skip the middle wings. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow = change it. Prices are what you pay, Carondelet Q2 2026. "Judgment" marks a number we chose, not one somebody measured. |   |   |   |
| Which barges |   |   |   |
| Item | Value | Unit | Where it came from |
| Fit hoppers built in this year or earlier | 1999 | year | The roster has no hoppers built 2000 to 2003, so 1999 is a natural break. Set 2023 for every hopper. That pools old and new hulls, so it reads a bit kinder than column F of Compare, which keeps them apart. |
| Skip the four middle wing tanks (P2, P3, S2, S3)? | N | Y or N | Not recommended. Set Y to see six sensors a barge. |
| Sensors dropped per barge if skipped | 4 | voids | Follows from the line above |
| What a sensor could have saved |   |   |   |
| Item | Value | Unit | Where it came from |
| Your deductible, per occurrence | 100000 | \$ | Loss log, line 2. Matches every row of the log. |
| Share of the sinking time used up before water reaches 6 in. | 0.15 |   | Judgment. The log has 4 ft in a wing with the deck edge under after 16 h, so 6 in. is about an eighth of the way. |
| Alarm sent and phone answered | 0.5 | hours | Judgment. 10 minutes for the alarm, 20 for a person to act on it. |
| Time the pump needs to be running before it is too late | 1 | hours | Judgment |
| Pump response with a boat alongside (in tow) | 1 | hours | Judgment. The Places tab has the rest. |
| Events at or under this cost were already being caught by hand | 6000 | \$ | Natural gap in the log: nothing falls between \$5,712 and \$11,965. |
| Share of catchable events that end in a save | 0.9 |   | Judgment. Covers a dead hub, a missed call, a pump that will not start. |
| Years counted | 5 | years | Your yard cycle |
| Discount rate for the present-value line | 0.08 |   | Placeholder. Put in your own. |
| Start of loss log | 2021-04-01 |   | Loss log title |
| End of loss log | 2026-03-31 |   | Loss log title |
| Prices that do not depend on quantity |   |   |   |
| Item | Value | Unit | Where it came from |
| Field labor | 92 | \$/man-hour | Includes travel to a St. Louis yard |
| Five-year hardware warranty | 0.08 | of hardware | Covers workmanship, not damage by lines, cranes or buckets |
| Freight and commissioning | 60 | \$/barge | All versions |
| LoRa gateway, installed | 2400 | \$ each | Radio versions only. One per line boat and one per home fleet. |
| Gateways needed | 22 | each | 19 line boats and 3 home fleets |
| Portal, radio versions | 3 | \$/barge/month |   |
| Portal and cellular data, cellular hub | 5.1 | \$/barge/month |   |
| Man-hours: one radio sensor in a hatch lid | 0.45 | per void |   |
| Man-hours: mount and commission a hub | 1.5 | per barge |   |
| Man-hours: one wired float | 0.9 | per void | Includes opening, ventilating and gas testing. No hot work. |
| Development, radio sensor in every void (A) | 42000 | \$ once |   |
| Development, LoRa hub (B) | 126000 | \$ once |   |
| Development, cellular hub (C) | 214000 | \$ once | \$58,000 electronics, \$49,000 firmware and portal, \$26,000 enclosure, \$19,000 environmental test, \$44,000 certification, \$18,000 pilot |
| Damage and replacement (not in any warranty) |   |   |   |
| Item | Value | Unit | Where it came from |
| Hubs replaced for damage | 0.03 | per year | Judgment. The inboard coaming is the quiet spot, but your log has a bucket strike there. |
| Wired floats or cables replaced | 0.01 | per year | Judgment |
| Deck-top radio sensors replaced | 0.26 | per year | Low end. The winter trial had 4 deck strikes in 4.2 sensor-years, about 0.95 a year. 0.26 is the bottom of the 95% range for a count of 4. |
| Deck-top radio sensors: rate the trial actually saw | 0.95 | per year | 4 strikes in 36,753 sensor-hours. Used only for one comparison line on Compare. |
| Prices that step with quantity, each |   |   |   |
| Item | Quantity from | Price \$ | Note |
| Radio sensor for one void (A) | 100 | 111.37 | As trialed. The cold-weather fix it needs is not in this price. |
| Radio sensor for one void (A) | 1000 | 94.52 |   |
| LoRa hub (B) | 25 | 306.61 | One per barge |
| LoRa hub (B) | 100 | 263.23 |   |
| LoRa hub (B) | 250 | 235.81 |   |
| Cellular hub (C) | 25 | 329.35 | One per barge |
| Cellular hub (C) | 100 | 282.26 |   |
| Cellular hub (C) | 250 | 251.85 |   |
| Cold-weather power buffer, added to B and C | 25 | 15.81 | Not in the original hub design. Added because of the battery findings (Battery tab). |
| Cold-weather power buffer, added to B and C | 100 | 13.87 |   |
| Cold-weather power buffer, added to B and C | 250 | 12.74 |   |
| Wired float sensor kit | 50 | 88.06 | One per void: float, 35 ft armored cable, gland, bracket |
| Wired float sensor kit | 250 | 77.1 |   |
| Wired float sensor kit | 1000 | 71.45 |   |

**Sheet: Compare**

| What each version costs and saves over five years |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Same arithmetic for every column. The recommended build is the shaded column. |   |   |   |   |   |   |   |
|   | A: radio sensor in every void, whole fleet (as asked) | A: same, older hoppers only | B: LoRa hub, older hoppers | C: cellular hub, older hoppers (recommended) | C: cellular hub, every hopper you are keeping | C: cellular hub, all 412 (no tank approval) | Notes |
| Version | A | A | B | C | C | C |   |
| Barges fitted | 412 | 104 | 104 | 104 | 318 | 412 | From Roster and the year cut on Inputs |
| Voids fitted | 4192 | 1040 | 1040 | 1040 | 3180 | 4192 |   |
| Hub or sensor price, each \$ | 94.52 | 94.52 | 263.23 | 282.26 | 251.85 | 251.85 | Price step follows the quantity |
| Cold-weather buffer, each \$ | 0 | 0 | 13.87 | 13.87 | 12.74 | 12.74 | In our design for B and C. Version A needs one too, not priced here. |
| Wired float kit price, each \$ | 0 | 0 | 71.45 | 71.45 | 71.45 | 71.45 |   |
| Hubs or radio sensors | 396228 | 98300.8 | 28818.4 | 30797.5 | 84139.6 | 109011 |   |
| Wired float kits | 0 | 0 | 74308 | 74308 | 227211 | 299518 |   |
| Five-year warranty | 31698.2 | 7864.06 | 8250.11 | 8408.44 | 24908 | 32682.4 |   |
| Installation labor | 173549 | 43056 | 100464 | 100464 | 307188 | 403954 |   |
| Freight and commissioning | 24720 | 6240 | 6240 | 6240 | 19080 | 24720 |   |
| Gateways | 52800 | 52800 | 52800 | 0 | 0 | 0 | One per line boat and per home fleet |
| Portal and data, five years | 74160 | 18720 | 18720 | 31824 | 97308 | 126072 |   |
| Development, once | 42000 | 42000 | 126000 | 214000 | 214000 | 214000 |   |
| Damage and replacement allowance | 740710 | 183764 | 14496.6 | 14793.4 | 43729.3 | 57210.9 | Not in any price list or warranty. See Inputs. |
| Five-year cost, everything in | 1,535,864.50 | 452745 | 430097 | 480835 | 1,017,563.96 | 1,267,168.30 |   |
| Per barge | 3727.83 | 4353.31 | 4135.55 | 4623.42 | 3199.89 | 3075.65 | Includes development, as you asked |
| Per barge without development | 3625.88 | 3949.47 | 2924.01 | 2565.72 | 2526.93 | 2556.23 |   |
| Expected saving, five years | 213247 | 126966 | 126966 | 547981 | 613404 | 901893 | From Savings, scaled to barges fitted, times the share that end in a save |
| Saving less cost | -1,322,617.49 | -325778 | -303131 | 67145.9 | -404160 | -365275 | Positive = it pays |
| Hears barges in other people's fleets? | No | No | No | Yes, where there is cell signal | Yes, where there is cell signal | Yes, where there is cell signal | Two big fleets refused receivers |
| Meets \$2,000 a barge? | No | No | No | No | No | No |   |
| Version A before damage and replacement, per barge | 1929.99 |   |   |   |   |   | This is the \$1,900 figure. It leaves out replacing what gets knocked off the deck. |
| Version A at the damage rate the trial actually saw (0.95 a year), per barge | 8499.01 |   |   |   |   |   | See Inputs. Four strikes is a small sample, so the table above uses the low end. |
| Extra cost of adding the newer hoppers to C |   |   |   |   | 536729 |   |   |
| Extra saving from adding them |   |   |   |   | 65422.5 |   | Newer hulls do not leak enough to pay for this. |
| Extra cost of adding the tank barges to C, before any approval work |   |   |   |   |   | 196805 |   |
| Extra saving from adding them |   |   |   |   |   | 172570 | Close to even, before hazardous-area approval nobody has priced. Next in line, not first. |

**Sheet: Savings**

| From the loss log to a five-year saving |   |   |   |   |   |
|---|---|---|---|---|---|
| Losses tab decides each event. This tab adds them up, then scales to the barges fitted. |   |   |   |   |   |
| Cost of an event that is caught in time |   |   |   |   |   |
| Pump and patch, middle value of the events crews already catch | 2840 |   |   |   | Taken off every save. Still costs you this much when the alarm works. |
| Where five years of losses went |   |   |   |   |   |
|   | Events | Gross \$ | Cost to you \$ |   |   |
| Not a void leak (covers, rain, fire, dock claims) | 14 | 328594 | 328594 |   |   |
| Holed or hit, sinks too fast for any sensor | 12 | 1722924 | 1024182 |   |   |
| Crews already catch these by hand | 17 | 52975 | 52975 |   |   |
| Slow leak, but no cell signal there | 2 | 312377 | 147312 |   |   |
| Slow leak, void not fitted | 0 | 0 | 0 |   |   |
| Slow leak, tank barge | 4 | 267945 | 203105 |   |   |
| Slow leak, newer hopper | 3 | 81215 | 81215 |   |   |
| Slow leak, older hopper | 14 | 1401251 | 790724 |   |   |
| Total | 66 | 4167281 | 2628107 |   | \$4.17 million is the gross figure. Underwriters paid \$1.54 million of it. |
| Check: log's own total, cost to you |   |   | 2628107 |   | Ties to the log at a \$100,000 deductible. It will differ if you change the deductible. |
| Scaling the history to the barges fitted |   |   |   |   |   |
|   | Older hopper | Newer hopper | Tank | All |   |
| On the roster today | 126 | 214 | 72 | 412 |   |
| Average in the fleet while the log was kept | 128.271 | 214.01 | 72 | 414.281 | Newer barges built during the log period are counted as if here all along. Small effect, only on the newer group. |
| Not marked for scrap or retirement | 104 | 214 | 72 | 390 |   |
| Log: saved by a cellular hub on every barge, \$ | 750964 | 72695 | 191745 | 1015404 | Before scaling for barges now gone and for misses. |
| Log: saved by receivers in the three home fleets only, \$ | 173997 | 0 | 66025 | 240022 |   |
| How tight is the timing? |   |   |   |   |   |
| Least time to spare on any catchable event, hours | 2.3 |   |   |   | The events split cleanly: the fast ones are over in 2.5 hours or less, the slow ones take 8 or more. |
| Catchable events within one hour of being missed | 0 |   |   |   |   |

**Sheet: What-if**

| What moves the answer, and the cash by year |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each row changes one thing from the base case for the recommended build. |   |   |   |   |   |   |   |
| One change at a time, recommended build |   |   |   |   |   |   |   |
| Change | Five-year cost | Expected saving | Saving less cost |   |   |   | Note |
| Base case | 480835 | 547981 | 67145.9 |   |   |   |   |
| Only 75% of catchable events end in a save | 480835 | 456651 | -24184.3 |   |   |   | Hub dead, nobody answers the phone, no pump |
| The log had one fewer \$100,000 loss | 480835 | 477083 | -3752.16 |   |   |   | Four events make up half the saving |
| The log had one more \$100,000 loss | 480835 | 618879 | 138044 |   |   |   |   |
| The weak-signal places turn out not to work | 480835 | 444541 | -36294.8 |   |   |   | Island 8, Uniontown, Louisiana Bend, Victoria Bend, Naples |
| Older hulls leak 25% more often than they used to | 480835 | 684977 | 204141 |   |   |   | They will be five years older |
| No shrinking for barges now gone, every event saved | 480835 | 750964 | 270129 |   |   |   | What sensors would have saved in the last five years |
| Development costs 25% more | 534335 | 547981 | 13645.9 |   |   |   |   |
| Damage runs at three times the allowance | 510422 | 547981 | 37559 |   |   |   |   |
| Leave out the four middle wing tanks | 415065 | 526528 | 111463 |   |   |   | Saves money on paper, on the strength of two events. See report. |
| Count what underwriters would have paid too | 480835 | 993485 | 512650 |   |   |   | Not your money, but a fair point to raise at renewal |
| Cash by year, base case |   |   |   |   |   |   |   |
|   | Up front | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Note |
| Money out | -434218 | -9323.49 | -9323.49 | -9323.49 | -9323.49 | -9323.49 | Up front runs June 2026 to spring 2027 |
| Expected saving | 0 | 109596 | 109596 | 109596 | 109596 | 109596 | Average year. Real years will be lumpy. |
| Net for the year | -434218 | 100273 | 100273 | 100273 | 100273 | 100273 |   |
| Running total | -434218 | -333945 | -233672 | -133400 | -33126.9 | 67145.9 |   |
| Present value at your discount rate | -18151.6 |   |   |   |   |   | Savings taken at mid-year |
| Rate of return | 0.0499 |   |   |   |   |   | Savings taken at year-end, so a little harsh |
| Average saving per event caught | 53640.3 |   |   |   |   |   |   |
| Saves needed in five years to pay for it | 8.9641 |   |   |   |   |   |   |
| Saves expected in five years | 10.2159 |   |   |   |   |   |   |
| Rough odds that five years of savings beat the cost | 0.6294 |   |   |   |   |   | Luck of the draw only: number and size of events vary as in the log |
| What is committed before the pilot proves out, and after |   |   |   |   |   |   |   |
|   | Before | After |   |   |   |   | Note |
| Development | 214000 | 0 |   |   |   |   | Most is spent by the time the pilot hubs are built |
| Hub hardware | 30797.5 | 0 |   |   |   |   | Long-lead parts ordered with the PO, the rest by September 21 |
| Four pilot barges: floats, install, freight | 6962 | 0 |   |   |   |   |   |
| Everything else up front | 0 | 182458 |   |   |   |   | Float kits, installation, freight, warranty. Released November 9. |
| Total | 251760 | 182458 |   |   |   |   |   |

**Sheet: Losses**

| Raul's loss log, with a verdict on each event |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to H are from the log. I to R are worked out here. Verdict = what a cellular hub could have done. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Log no. | Date | Barge | Where | Cargo | First water in | Hours | Gross cost \$ | Cost to you \$ | Barge type | Built | Group | Pump response, h | Cell signal | Hours to spare | Verdict (cellular hub) |
| 21-01 | 2021-04-19 | CRB 1427 | In tow, UMR 109.9 | Corn | S1 | 0.3 | 236340 | 100000 | Dry hopper, rake | 2008 | Newer | 1 | In tow | -2.245 | Too fast for any sensor |
| 21-02 | 2021-05-03 | CRB 594 | F01 | Light | P1 | 30 | 1740 | 1740 | Dry hopper, rake | 1996 | Older | 1.5 | Good | 22.5 | Crew already caught it |
| 21-03 | 2021-05-28 | CRB 1216 | T10 | Corn | Hopper |   | 41675 | 41675 | Dry hopper, rake | 2004 | Newer | 3 | Good |   | Not a void leak |
| 21-04 | 2021-06-11 | CRB 298 | T10 | Corn | Stern rake | 9 | 412312 | 100000 | Dry hopper, rake | 1988 | Older | 3 | Good | 3.15 | Catchable |
| 21-05 | 2021-07-07 | CRB 348 | In tow, UMR 241.0 | Corn | P2 | 26 | 3112 | 3112 | Dry hopper, box | 1989 | Older | 1 | In tow | 19.6 | Crew already caught it |
| 21-06 | 2021-08-05 | CRB 2236 | L03 | Coal | - |   | 16440 | 16440 | Dry hopper, rake | 2019 | Newer | 4 | Good |   | Not a void leak |
| 21-07 | 2021-08-23 | CRB 305 | T07 | Corn | Bow rake | 2.5 | 188412 | 100000 | Dry hopper, rake | 1989 | Older | 6 | Weak | -5.375 | Too fast for any sensor |
| 21-08 | 2021-09-16 | CRB 2232 | F01 | Soybeans | Hopper |   | 22712 | 22712 | Dry hopper, rake | 2019 | Newer | 1.5 | Good |   | Not a void leak |
| 21-09 | 2021-10-12 | CRB T197 | In tow, LMR 311.5 | Gasoline | P3 | 0.5 | 310775 | 100000 | Tank, double hull | 2012 | Tank | 1 | In tow | -2.075 | Too fast for any sensor |
| 21-10 | 2021-10-25 | CRB 397 | F02 | Light | Stern rake | 40 | 2675 | 2675 | Dry hopper, box | 1991 | Older | 1.5 | Good | 31 | Crew already caught it |
| 21-11 | 2021-11-29 | CRB 571 | F03 | Soybeans | Bow rake | 13 | 71240 | 71240 | Dry hopper, box | 1996 | Older | 2 | Good | 7.55 | Catchable |
| 21-12 | 2021-12-30 | CRB 2152 | In tow, LMR 663.2 | Soybeans | Bow rake | 0.4 | 198100 | 100000 | Dry hopper, box | 2015 | Newer | 1 | In tow | -2.16 | Too fast for any sensor |
| 22-01 | 2022-01-20 | CRB 432 | In tow, ILR 101.2 | Salt | Bow rake | 22 | 2475 | 2475 | Dry hopper, rake | 1992 | Older | 1 | In tow | 16.2 | Crew already caught it |
| 22-02 | 2022-02-08 | CRB 460 | F01 | Corn | S4 | 26 | 3912 | 3912 | Dry hopper, box | 1993 | Older | 1.5 | Good | 19.1 | Crew already caught it |
| 22-03 | 2022-03-18 | CRB 307 | T02 | Soybeans | P1 | 11 | 268440 | 100000 | Dry hopper, rake | 1989 | Older | 3.5 | Good | 4.35 | Catchable |
| 22-04 | 2022-04-13 | CRB 1381 | F01 | Light | - |   | 27765 | 27765 | Dry hopper, box | 2009 | Newer | 1.5 | Good |   | Not a void leak |
| 22-05 | 2022-04-24 | CRB 370 | T06 | DDGS | Hopper |   | 38275 | 38275 | Dry hopper, rake | 1990 | Older | 3 | Good |   | Not a void leak |
| 22-06 | 2022-05-09 | CRB 688 | In tow, UMR 182.5 | Salt | P1 | 0.2 | 173875 | 100000 | Dry hopper, rake | 1997 | Older | 1 | In tow | -2.33 | Too fast for any sensor |
| 22-07 | 2022-06-05 | CRB 658 | F03 | Coal | P4 | 16 | 18812 | 18812 | Dry hopper, rake | 1998 | Older | 2 | Good | 10.1 | Catchable |
| 22-08 | 2022-07-30 | CRB 1267 | In tow, LMR 702.8 | Soybeans | S3 | 30 | 1975 | 1975 | Dry hopper, rake | 2006 | Newer | 1 | In tow | 23 | Crew already caught it |
| 22-09 | 2022-08-01 | CRB 1360 | T09 | Fertilizer (MAP) | Hopper |   | 29365 | 29365 | Dry hopper, rake | 2009 | Newer | 3 | Good |   | Not a void leak |
| 22-10 | 2022-08-26 | CRB 612 | T13 | Corn | Bow rake | 20 | 4400 | 4400 | Dry hopper, rake | 1997 | Older | 3 | Good | 12.5 | Crew already caught it |
| 22-11 | 2022-09-14 | CRB 588 | F01 | Fertilizer (urea) | S1 | 9 | 57865 | 57865 | Dry hopper, rake | 1996 | Older | 1.5 | Good | 4.65 | Catchable |
| 22-12 | 2022-10-18 | CRB 2204 | In tow, LMR 756.0 | Corn | S2 | 0.5 | 151275 | 100000 | Dry hopper, box | 2018 | Newer | 1 | In tow | -2.075 | Too fast for any sensor |
| 22-13 | 2022-11-03 | CRB T147 | T09 | Ethanol | Stern rake | 14 | 164840 | 100000 | Tank, double hull | 2005 | Tank | 3 | Good | 7.4 | Catchable |
| 22-14 | 2022-12-11 | CRB 417 | T08 | Corn | P3 | 13 | 21840 | 21840 | Dry hopper, box | 1992 | Older | 4 | Good | 5.55 | Catchable |
| 23-01 | 2023-01-15 | CRB 691 | L05 | Soybeans | P1 | 18 | 265065 | 100000 | Dry hopper, rake | 1998 | Older | 7 | None | 6.8 | No cell signal |
| 23-02 | 2023-02-19 | CRB 1253 | F01 | Light | P2 | 48 | 1212 | 1212 | Dry hopper, box | 2006 | Newer | 1.5 | Good | 37.8 | Crew already caught it |
| 23-03 | 2023-03-11 | CRB 519 | In tow, OHR 961.4 | Coal | Stern rake | 19 | 4565 | 4565 | Dry hopper, rake | 1995 | Older | 1 | In tow | 13.65 | Crew already caught it |
| 23-04 | 2023-04-02 | CRB 493 | T06 | DDGS | Bow rake | 8 | 186275 | 100000 | Dry hopper, rake | 1994 | Older | 3 | Good | 2.3 | Catchable |
| 23-05 | 2023-04-28 | CRB 2124 | T10 | Light | - |   | 9165 | 9165 | Dry hopper, box | 2014 | Newer | 3 | Good |   | Not a void leak |
| 23-06 | 2023-05-25 | CRB 1296 | In tow, OHR 938.9 | Coal | P4 | 0.5 | 127600 | 100000 | Dry hopper, box | 2007 | Newer | 1 | In tow | -2.075 | Too fast for any sensor |
| 23-07 | 2023-06-13 | CRB 420 | L01 | Wheat | Hopper |   | 33900 | 33900 | Dry hopper, box | 1992 | Older | 4.5 | Weak |   | Not a void leak |
| 23-08 | 2023-07-08 | CRB 427 | T02 | Coal | S1 | 18 | 5712 | 5712 | Dry hopper, box | 1992 | Older | 3.5 | Good | 10.3 | Crew already caught it |
| 23-09 | 2023-07-21 | CRB 1402 | T09 | Corn | S1 | 10 | 44275 | 44275 | Dry hopper, rake | 2011 | Newer | 3 | Good | 4 | Catchable |
| 23-10 | 2023-08-17 | CRB T143 | F02 | Naphtha | P2 | 20 | 59565 | 59565 | Tank, double hull | 2005 | Tank | 1.5 | Good | 14 | Catchable |
| 23-11 | 2023-09-02 | CRB 325 | In tow, UMR 318.7 | Corn | S1 | 24 | 2840 | 2840 | Dry hopper, box | 1989 | Older | 1 | In tow | 17.9 | Crew already caught it |
| 23-12 | 2023-10-27 | CRB 475 | T11 | Corn | Stern rake | 12 | 46400 | 46400 | Dry hopper, box | 1993 | Older | 4 | Good | 4.7 | Catchable |
| 23-13 | 2023-11-20 | CRB 2180 | T10 | Corn | Hopper |   | 18240 | 18240 | Dry hopper, rake | 2016 | Newer | 3 | Good |   | Not a void leak |
| 23-14 | 2023-12-04 | CRB 616 | T05 | Scrap | P1 | 2 | 63765 | 63765 | Dry hopper, box | 1997 | Older | 5 | Good | -4.8 | Too fast for any sensor |
| 24-01 | 2024-01-16 | CRB 573 | F02 | Coal | - |   | 12775 | 12775 | Dry hopper, rake | 1996 | Older | 1.5 | Good |   | Not a void leak |
| 24-02 | 2024-02-13 | CRB 367 | T04 | Scrap | P1 | 15 | 38312 | 38312 | Dry hopper, rake | 1990 | Older | 5 | Weak | 6.25 | Catchable |
| 24-03 | 2024-03-22 | CRB 402 | F03 | Light | Bow rake | 36 | 2100 | 2100 | Dry hopper, rake | 1991 | Older | 2 | Good | 27.1 | Crew already caught it |
| 24-04 | 2024-04-11 | CRB 667 | F01 | Aggregate | S4 | 0.3 | 112365 | 100000 | Dry hopper, box | 1998 | Older | 1.5 | Good | -2.745 | Too fast for any sensor |
| 24-05 | 2024-05-07 | CRB 1345 | F02 | Salt | Hopper |   | 11540 | 11540 | Dry hopper, box | 2008 | Newer | 1.5 | Good |   | Not a void leak |
| 24-06 | 2024-06-22 | CRB T235 | T10 | Gasoline | S1 | 16 | 31400 | 31400 | Tank, double hull | 2019 | Tank | 3 | Good | 9.1 | Catchable |
| 24-07 | 2024-07-03 | CRB 508 | F01 | Coal | S2 | 12 | 13240 | 13240 | Dry hopper, box | 1994 | Older | 1.5 | Good | 7.2 | Catchable |
| 24-08 | 2024-08-19 | CRB 1326 | In tow, LMR 520.6 | Wheat | P4 | 28 | 2200 | 2200 | Dry hopper, box | 2008 | Newer | 1 | In tow | 21.3 | Crew already caught it |
| 24-09 | 2024-09-09 | CRB 1206 | T12 | Soybeans | Stern rake | 12 | 21300 | 21300 | Dry hopper, rake | 2004 | Newer | 4 | Good | 4.7 | Catchable |
| 24-10 | 2024-10-06 | CRB 1255 | In tow, LMR 846.3 | Wheat | Bow rake | 0.6 | 73165 | 73165 | Dry hopper, rake | 2006 | Newer | 1 | In tow | -1.99 | Too fast for any sensor |
| 24-11 | 2024-11-02 | CRB 568 | L02 | Corn | Stern rake | 14 | 47312 | 47312 | Dry hopper, rake | 1996 | Older | 5 | None | 5.4 | No cell signal |
| 24-12 | 2024-12-08 | CRB 525 | L04 | Corn | S4 | 14 | 143500 | 100000 | Dry hopper, box | 1995 | Older | 4.5 | Weak | 5.9 | Catchable |
| 24-13 | 2024-12-29 | CRB 498 | F01 | Salt | P4 | 22 | 4765 | 4765 | Dry hopper, rake | 1994 | Older | 1.5 | Good | 15.7 | Crew already caught it |
| 25-01 | 2025-01-28 | CRB 435 | In tow, LMR 940.1 | Scrap | P1 | 20 | 5140 | 5140 | Dry hopper, box | 1992 | Older | 1 | In tow | 14.5 | Crew already caught it |
| 25-02 | 2025-02-17 | CRB 1316 | T14 | Corn | S4 | 2.5 | 52340 | 52340 | Dry hopper, box | 2007 | Newer | 4.5 | Good | -3.875 | Too fast for any sensor |
| 25-03 | 2025-03-06 | CRB 2165 | T06 | Wheat | Bow rake | 9 | 15640 | 15640 | Dry hopper, rake | 2016 | Newer | 3 | Good | 3.15 | Catchable |
| 25-04 | 2025-04-04 | CRB 543 | T02 | Soybeans | Hopper |   | 30812 | 30812 | Dry hopper, rake | 1996 | Older | 3.5 | Good |   | Not a void leak |

… (10 more rows and more columns in the original file)

**Sheet: Roster**

| Barge roster and which ones get fitted |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I are from the roster. J to M are worked out from the yellow cells on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barge | Type | Built | Size, ft | Covers | Usual service | Home fleet | Voids | Plan | Group | Fit it? 1 = yes | Slow leaks in log | Install order | sort key |
| CRB 313 | Dry hopper, box | 1989 | 195 x 35 | Fiberglass lift | Grain | Hartford | 10 |   | Older | 1 | 0 | 24 | 110.999 |
| CRB 315 | Dry hopper, rake | 1989 | 195 x 35 | Open | Scrap / pig iron | Gray Point | 10 |   | Older | 1 | 0 | 25 | 110.999 |
| CRB 318 | Dry hopper, rake | 1989 | 195 x 35 | Fiberglass lift | Grain / fertilizer | Sauget | 10 |   | Older | 1 | 0 | 26 | 110.999 |
| CRB 321 | Dry hopper, rake | 1989 | 195 x 35 | Fiberglass lift | Grain | Gray Point | 10 |   | Older | 1 | 0 | 27 | 110.999 |
| CRB 325 | Dry hopper, box | 1989 | 200 x 35 | Fiberglass lift | Grain | Gray Point | 10 | Scrap 2027 | Older | 0 | 1 |   | -0.0009 |
| CRB 328 | Dry hopper, box | 1989 | 195 x 35 | Steel roll | Grain / fertilizer | Gray Point | 10 |   | Older | 1 | 0 | 28 | 110.999 |
| CRB 331 | Dry hopper, rake | 1989 | 195 x 35 | Fiberglass lift | Grain / fertilizer | Gray Point | 10 |   | Older | 1 | 0 | 29 | 110.999 |
| CRB 333 | Dry hopper, box | 1989 | 200 x 35 | Steel roll | Salt | Sauget | 10 |   | Older | 1 | 0 | 30 | 110.999 |
| CRB 337 | Dry hopper, rake | 1989 | 195 x 35 | Fiberglass lift | Grain / fertilizer | Gray Point | 10 |   | Older | 1 | 0 | 31 | 110.999 |
| CRB 340 | Dry hopper, rake | 1989 | 195 x 35 | Open | Aggregate | Gray Point | 10 |   | Older | 1 | 0 | 32 | 110.999 |
| CRB 343 | Dry hopper, box | 1989 | 195 x 35 | Open | Aggregate | Gray Point | 10 |   | Older | 1 | 0 | 33 | 110.999 |
| CRB 346 | Dry hopper, rake | 1989 | 195 x 35 | Steel roll | Cement clinker | Sauget | 10 |   | Older | 1 | 1 | 1 | 1111 |
| CRB 348 | Dry hopper, box | 1989 | 195 x 35 | Steel roll | Cement clinker | Sauget | 10 |   | Older | 1 | 1 | 2 | 1111 |
| CRB 351 | Dry hopper, rake | 1989 | 195 x 35 | Open | Scrap / pig iron | Hartford | 10 | Scrap 2027 | Older | 0 | 0 |   | -0.0018 |
| CRB 355 | Dry hopper, rake | 1989 | 195 x 35 | Open | Aggregate | Sauget | 10 |   | Older | 1 | 0 | 34 | 110.998 |
| CRB 357 | Dry hopper, box | 1990 | 195 x 35 | Fiberglass lift | Grain | Gray Point | 10 |   | Older | 1 | 0 | 35 | 109.998 |
| CRB 360 | Dry hopper, rake | 1990 | 195 x 35 | Fiberglass lift | Grain | Gray Point | 10 |   | Older | 1 | 0 | 36 | 109.998 |
| CRB 364 | Dry hopper, rake | 1990 | 195 x 35 | Fiberglass lift | Grain | Sauget | 10 |   | Older | 1 | 0 | 37 | 109.998 |
| CRB 367 | Dry hopper, rake | 1990 | 195 x 35 | Open | Aggregate | Gray Point | 10 |   | Older | 1 | 1 | 3 | 1110 |
| CRB 370 | Dry hopper, rake | 1990 | 195 x 35 | Steel roll | Grain / fertilizer | Sauget | 10 | Scrap 2026 | Older | 0 | 0 |   | -0.0024 |
| CRB 373 | Dry hopper, rake | 1990 | 195 x 35 | Steel roll | Salt | Sauget | 10 |   | Older | 1 | 0 | 38 | 109.998 |
| CRB 375 | Dry hopper, box | 1990 | 195 x 35 | Open | Aggregate | Gray Point | 10 |   | Older | 1 | 0 | 39 | 109.997 |
| CRB 379 | Dry hopper, rake | 1990 | 195 x 35 | Open | Aggregate | Gray Point | 10 | Scrap 2027 | Older | 0 | 0 |   | -0.0027 |
| CRB 381 | Dry hopper, rake | 1990 | 195 x 35 | Fiberglass lift | Salt | Sauget | 10 |   | Older | 1 | 0 | 40 | 109.997 |
| CRB 384 | Dry hopper, rake | 1990 | 200 x 35 | Steel roll | Grain / fertilizer | Sauget | 10 |   | Older | 1 | 0 | 41 | 109.997 |
| CRB 388 | Dry hopper, box | 1991 | 195 x 35 | Open | Coal | Gray Point | 10 | Scrap 2026 | Older | 0 | 0 |   | -0.003 |
| CRB 390 | Dry hopper, rake | 1991 | 195 x 35 | Steel roll | Grain | Gray Point | 10 |   | Older | 1 | 0 | 42 | 108.997 |
| CRB 393 | Dry hopper, rake | 1991 | 195 x 35 | Fiberglass lift | Cement clinker | Sauget | 10 |   | Older | 1 | 0 | 43 | 108.997 |
| CRB 397 | Dry hopper, box | 1991 | 195 x 35 | Steel roll | Grain / fertilizer | Sauget | 10 |   | Older | 1 | 1 | 4 | 1109 |
| CRB 399 | Dry hopper, box | 1991 | 195 x 35 | Steel roll | Grain | Sauget | 10 |   | Older | 1 | 0 | 44 | 108.997 |
| CRB 402 | Dry hopper, rake | 1991 | 195 x 35 | Steel roll | Cement clinker | Sauget | 10 |   | Older | 1 | 1 | 5 | 1109 |
| CRB 406 | Dry hopper, box | 1991 | 195 x 35 | Fiberglass lift | Grain / fertilizer | Hartford | 10 |   | Older | 1 | 0 | 45 | 108.996 |
| CRB 409 | Dry hopper, box | 1991 | 195 x 35 | Open | Coal | Sauget | 10 |   | Older | 1 | 0 | 46 | 108.996 |
| CRB 412 | Dry hopper, rake | 1991 | 195 x 35 | Fiberglass lift | Grain / fertilizer | Sauget | 10 |   | Older | 1 | 0 | 47 | 108.996 |
| CRB 415 | Dry hopper, rake | 1991 | 195 x 35 | Steel roll | Grain | Gray Point | 10 |   | Older | 1 | 0 | 48 | 108.996 |
| CRB 417 | Dry hopper, box | 1992 | 200 x 35 | Fiberglass lift | Cement clinker | Gray Point | 10 |   | Older | 1 | 1 | 6 | 1108 |
| CRB 420 | Dry hopper, box | 1992 | 195 x 35 | Steel roll | Grain | Sauget | 10 | Retire 2028 | Older | 0 | 0 |   | -0.0041 |
| CRB 423 | Dry hopper, rake | 1992 | 195 x 35 | Steel roll | Cement clinker | Sauget | 10 |   | Older | 1 | 0 | 49 | 107.996 |
| CRB 427 | Dry hopper, box | 1992 | 195 x 35 | Open | Aggregate | Sauget | 10 | Scrap 2027 | Older | 0 | 1 |   | -0.0043 |
| CRB 429 | Dry hopper, box | 1992 | 195 x 35 | Fiberglass lift | Grain / fertilizer | Sauget | 10 |   | Older | 1 | 0 | 50 | 107.996 |
| CRB 432 | Dry hopper, rake | 1992 | 195 x 35 | Fiberglass lift | Salt | Sauget | 10 | Scrap 2026 | Older | 0 | 1 |   | -0.0045 |
| CRB 435 | Dry hopper, box | 1992 | 200 x 35 | Open | Coal | Sauget | 10 |   | Older | 1 | 1 | 7 | 1108 |
| CRB 438 | Dry hopper, rake | 1992 | 195 x 35 | Fiberglass lift | Grain | Gray Point | 10 | Scrap 2026 | Older | 0 | 0 |   | -0.0047 |
| CRB 442 | Dry hopper, rake | 1992 | 195 x 35 | Fiberglass lift | Grain / fertilizer | Sauget | 10 |   | Older | 1 | 0 | 51 | 107.995 |
| CRB 445 | Dry hopper, rake | 1992 | 195 x 35 | Fiberglass lift | Grain | Sauget | 10 |   | Older | 1 | 0 | 52 | 107.995 |
| CRB 447 | Dry hopper, rake | 1992 | 200 x 35 | Steel roll | Grain | Hartford | 10 |   | Older | 1 | 0 | 53 | 107.995 |
| CRB 451 | Dry hopper, rake | 1992 | 200 x 35 | Fiberglass lift | Grain / fertilizer | Sauget | 10 |   | Older | 1 | 0 | 54 | 107.995 |
| CRB 454 | Dry hopper, rake | 1992 | 195 x 35 | Open | Scrap / pig iron | Gray Point | 10 |   | Older | 1 | 0 | 55 | 107.995 |
| CRB 456 | Dry hopper, rake | 1993 | 195 x 35 | Fiberglass lift | Cement clinker | Sauget | 10 | Scrap 2027 | Older | 0 | 0 |   | -0.0053 |
| CRB 460 | Dry hopper, box | 1993 | 195 x 35 | Fiberglass lift | Grain | Sauget | 10 |   | Older | 1 | 1 | 8 | 1106.99 |
| CRB 463 | Dry hopper, rake | 1993 | 195 x 35 | Fiberglass lift | Cement clinker | Hartford | 10 |   | Older | 1 | 0 | 56 | 106.995 |
| CRB 465 | Dry hopper, rake | 1993 | 195 x 35 | Fiberglass lift | Salt | Hartford | 10 | Retire 2028 | Older | 0 | 0 |   | -0.0056 |
| CRB 468 | Dry hopper, rake | 1993 | 195 x 35 | Steel roll | Grain | Gray Point | 10 |   | Older | 1 | 0 | 57 | 106.994 |
| CRB 471 | Dry hopper, rake | 1993 | 195 x 35 | Steel roll | Grain | Sauget | 10 | Scrap 2026 | Older | 0 | 0 |   | -0.0058 |
| CRB 475 | Dry hopper, box | 1993 | 195 x 35 | Steel roll | Grain / fertilizer | Sauget | 10 |   | Older | 1 | 1 | 9 | 1106.99 |
| CRB 477 | Dry hopper, rake | 1993 | 195 x 35 | Fiberglass lift | Grain / fertilizer | Hartford | 10 |   | Older | 1 | 0 | 58 | 106.994 |
| CRB 480 | Dry hopper, box | 1993 | 195 x 35 | Fiberglass lift | Cement clinker | Sauget | 10 |   | Older | 1 | 1 | 10 | 1106.99 |

… (355 more rows in the original file)

**Sheet: Install list**

| Suggested install order |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Barges with a slow leak already in the log go first, then oldest first. Live: follows the Roster tab. |   |   |   |   |   |   |   |
| Order | Barge | Type | Built | Covers | Usual service | Home fleet | Slow leaks in log |
| 1 | CRB 346 | Dry hopper, rake | 1989 | Steel roll | Cement clinker | Sauget | 1 |
| 2 | CRB 348 | Dry hopper, box | 1989 | Steel roll | Cement clinker | Sauget | 1 |
| 3 | CRB 367 | Dry hopper, rake | 1990 | Open | Aggregate | Gray Point | 1 |
| 4 | CRB 397 | Dry hopper, box | 1991 | Steel roll | Grain / fertilizer | Sauget | 1 |
| 5 | CRB 402 | Dry hopper, rake | 1991 | Steel roll | Cement clinker | Sauget | 1 |
| 6 | CRB 417 | Dry hopper, box | 1992 | Fiberglass lift | Cement clinker | Gray Point | 1 |
| 7 | CRB 435 | Dry hopper, box | 1992 | Open | Coal | Sauget | 1 |
| 8 | CRB 460 | Dry hopper, box | 1993 | Fiberglass lift | Grain | Sauget | 1 |
| 9 | CRB 475 | Dry hopper, box | 1993 | Steel roll | Grain / fertilizer | Sauget | 1 |
| 10 | CRB 480 | Dry hopper, box | 1993 | Fiberglass lift | Cement clinker | Sauget | 1 |
| 11 | CRB 493 | Dry hopper, rake | 1994 | Fiberglass lift | Cement clinker | Sauget | 1 |
| 12 | CRB 495 | Dry hopper, rake | 1994 | Steel roll | Grain | Gray Point | 1 |
| 13 | CRB 498 | Dry hopper, rake | 1994 | Steel roll | Grain / fertilizer | Sauget | 1 |
| 14 | CRB 508 | Dry hopper, box | 1994 | Open | Coal | Gray Point | 1 |
| 15 | CRB 519 | Dry hopper, rake | 1995 | Open | Scrap / pig iron | Hartford | 1 |
| 16 | CRB 523 | Dry hopper, rake | 1995 | Fiberglass lift | Cement clinker | Hartford | 1 |
| 17 | CRB 525 | Dry hopper, box | 1995 | Fiberglass lift | Grain | Sauget | 1 |
| 18 | CRB 568 | Dry hopper, rake | 1996 | Steel roll | Salt | Gray Point | 1 |
| 19 | CRB 571 | Dry hopper, box | 1996 | Steel roll | Cement clinker | Hartford | 1 |
| 20 | CRB 588 | Dry hopper, rake | 1996 | Open | Scrap / pig iron | Hartford | 1 |
| 21 | CRB 594 | Dry hopper, rake | 1996 | Fiberglass lift | Cement clinker | Gray Point | 1 |
| 22 | CRB 612 | Dry hopper, rake | 1997 | Steel roll | Grain | Hartford | 1 |
| 23 | CRB 658 | Dry hopper, rake | 1998 | Open | Scrap / pig iron | Gray Point | 1 |
| 24 | CRB 313 | Dry hopper, box | 1989 | Fiberglass lift | Grain | Hartford | 0 |
| 25 | CRB 315 | Dry hopper, rake | 1989 | Open | Scrap / pig iron | Gray Point | 0 |
| 26 | CRB 318 | Dry hopper, rake | 1989 | Fiberglass lift | Grain / fertilizer | Sauget | 0 |
| 27 | CRB 321 | Dry hopper, rake | 1989 | Fiberglass lift | Grain | Gray Point | 0 |
| 28 | CRB 328 | Dry hopper, box | 1989 | Steel roll | Grain / fertilizer | Gray Point | 0 |
| 29 | CRB 331 | Dry hopper, rake | 1989 | Fiberglass lift | Grain / fertilizer | Gray Point | 0 |
| 30 | CRB 333 | Dry hopper, box | 1989 | Steel roll | Salt | Sauget | 0 |
| 31 | CRB 337 | Dry hopper, rake | 1989 | Fiberglass lift | Grain / fertilizer | Gray Point | 0 |
| 32 | CRB 340 | Dry hopper, rake | 1989 | Open | Aggregate | Gray Point | 0 |
| 33 | CRB 343 | Dry hopper, box | 1989 | Open | Aggregate | Gray Point | 0 |
| 34 | CRB 355 | Dry hopper, rake | 1989 | Open | Aggregate | Sauget | 0 |
| 35 | CRB 357 | Dry hopper, box | 1990 | Fiberglass lift | Grain | Gray Point | 0 |
| 36 | CRB 360 | Dry hopper, rake | 1990 | Fiberglass lift | Grain | Gray Point | 0 |
| 37 | CRB 364 | Dry hopper, rake | 1990 | Fiberglass lift | Grain | Sauget | 0 |
| 38 | CRB 373 | Dry hopper, rake | 1990 | Steel roll | Salt | Sauget | 0 |
| 39 | CRB 375 | Dry hopper, box | 1990 | Open | Aggregate | Gray Point | 0 |
| 40 | CRB 381 | Dry hopper, rake | 1990 | Fiberglass lift | Salt | Sauget | 0 |
| 41 | CRB 384 | Dry hopper, rake | 1990 | Steel roll | Grain / fertilizer | Sauget | 0 |
| 42 | CRB 390 | Dry hopper, rake | 1991 | Steel roll | Grain | Gray Point | 0 |
| 43 | CRB 393 | Dry hopper, rake | 1991 | Fiberglass lift | Cement clinker | Sauget | 0 |
| 44 | CRB 399 | Dry hopper, box | 1991 | Steel roll | Grain | Sauget | 0 |
| 45 | CRB 406 | Dry hopper, box | 1991 | Fiberglass lift | Grain / fertilizer | Hartford | 0 |
| 46 | CRB 409 | Dry hopper, box | 1991 | Open | Coal | Sauget | 0 |
| 47 | CRB 412 | Dry hopper, rake | 1991 | Fiberglass lift | Grain / fertilizer | Sauget | 0 |
| 48 | CRB 415 | Dry hopper, rake | 1991 | Steel roll | Grain | Gray Point | 0 |
| 49 | CRB 423 | Dry hopper, rake | 1992 | Steel roll | Cement clinker | Sauget | 0 |
| 50 | CRB 429 | Dry hopper, box | 1992 | Fiberglass lift | Grain / fertilizer | Sauget | 0 |
| 51 | CRB 442 | Dry hopper, rake | 1992 | Fiberglass lift | Grain / fertilizer | Sauget | 0 |
| 52 | CRB 445 | Dry hopper, rake | 1992 | Fiberglass lift | Grain | Sauget | 0 |
| 53 | CRB 447 | Dry hopper, rake | 1992 | Steel roll | Grain | Hartford | 0 |
| 54 | CRB 451 | Dry hopper, rake | 1992 | Fiberglass lift | Grain / fertilizer | Sauget | 0 |
| 55 | CRB 454 | Dry hopper, rake | 1992 | Open | Scrap / pig iron | Gray Point | 0 |
| 56 | CRB 463 | Dry hopper, rake | 1993 | Fiberglass lift | Cement clinker | Hartford | 0 |
| 57 | CRB 468 | Dry hopper, rake | 1993 | Steel roll | Grain | Gray Point | 0 |

… (271 more rows in the original file)

**Sheet: Places**

| Where the barges sit: pump response and cell signal |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I from Raul. J to N from the March 2026 river survey (Survey tab). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Place | River | Mile | Bank | Operator | Kind | Pump response, h | Most barges at once | Notes | Average signal, dBm | Tries | Connected | Cell signal |
| F01 | Sauget Fleet | UMR | 178.6 | L | CRBL | Fleet | 1.5 | 150 | Home fleet. Shore power at the office barge. | -95.6667 | 30 | 30 | Good |
| F02 | Hartford Fleet | UMR | 197.4 | L | CRBL | Fleet | 1.5 | 64 | Deckhand on days only | -94 | 30 | 30 | Good |
| F03 | Gray Point Fleet | UMR | 46.8 | R | CRBL | Fleet | 2 | 41 | Nobody there nights or Sundays | -96.3333 | 30 | 30 | Good |
| T01 | Arsenal Island Fleeting | UMR | 176.2 | R | Third party | Fleet | 2 | 18 |   | -94 | 30 | 30 | Good |
| T02 | Angelo Towhead Harbor | OHR | 978.4 | R | Third party | Fleet | 3.5 | 35 | Billed per check | -98 | 30 | 30 | Good |
| T03 | Ledbetter Harbor Service | OHR | 931.7 | L | Third party | Fleet | 3.5 | 22 |   | -88.3333 | 30 | 30 | Good |
| T04 | Island 8 Fleeting | LMR | 912.5 | L | Third party | Fleet | 5 | 12 |   | -120.333 | 30 | 30 | Weak |
| T05 | Barfield Fleet | LMR | 809 | R | Third party | Fleet | 5 | 10 |   | -93 | 30 | 30 | Good |
| T06 | McKellar Lake Fleeting | LMR | 725.9 | L | Third party | Fleet | 3 | 26 |   | -97 | 30 | 30 | Good |
| T07 | Victoria Bend Fleet | LMR | 595.3 | L | Third party | Fleet | 6 | 9 | Barges turn slow here at harvest | -118 | 30 | 30 | Weak |
| T08 | Lake Ferguson Harbor | LMR | 537.1 | L | Third party | Fleet | 4 | 14 |   | -101.667 | 30 | 30 | Good |
| T09 | Port Allen Midstream | LMR | 228.4 | R | Third party | Fleet | 3 | 24 |   | -89.6667 | 30 | 30 | Good |
| T10 | Convent Bend Fleet | LMR | 161.5 | L | Third party | Fleet | 3 | 38 | Export elevators | -95.6667 | 30 | 30 | Good |
| T11 | Beardstown Boat Store | ILR | 88.6 | R | Third party | Fleet | 4 | 16 |   | -89.6667 | 30 | 30 | Good |
| T12 | Liverpool Fleet | ILR | 128 | R | Third party | Fleet | 4 | 11 |   | -87.6667 | 30 | 30 | Good |
| T13 | Pekin Harbor Service | ILR | 152.9 | L | Third party | Fleet | 3 | 15 |   | -90.6667 | 30 | 30 | Good |
| T14 | Hennepin Bend Fleet | ILR | 207.3 | L | Third party | Fleet | 4.5 | 13 |   | -90.3333 | 30 | 30 | Good |
| T15 | Craig Island Fleet | UMR | 408.6 | R | Third party | Fleet | 5 | 8 | Closed Dec-Mar | -96.3333 | 30 | 30 | Good |
| T16 | Dallas City Fleeting | UMR | 390.4 | L | Third party | Fleet | 5 | 7 | Closed Dec-Mar | -99.3333 | 30 | 30 | Good |
| T17 | Louisiana Bend Fleet | UMR | 282.1 | R | Third party | Fleet | 4 | 9 |   | -118.667 | 30 | 29 | Weak |
| L01 | Naples Grain landing | ILR | 65.4 | R | Customer dock | Landing | 4.5 | 6 |   | -120 | 30 | 29 | Weak |
| L02 | New Madrid Bend landing | LMR | 888.2 | R | Customer dock | Landing | 5 | 5 |   | none | 30 | 0 | None |
| L03 | Joppa coal dock | OHR | 952.3 | R | Customer dock | Landing | 4 | 8 |   | -94.6667 | 30 | 30 | Good |
| L04 | Uniontown landing | OHR | 842.5 | L | Customer dock | Landing | 4.5 | 5 |   | -117.667 | 30 | 30 | Weak |
| L05 | Wilson Point landing | LMR | 481.6 | R | Customer dock | Landing | 7 | 4 | Gravel road, 40 min from anything | none | 30 | 0 | None |
| L06 | Tiptonville landing | LMR | 871 | L | Customer dock | Landing | 5 | 6 |   | -97 | 30 | 30 | Good |
| L07 | Kingston Mines landing | ILR | 145.2 | L | Customer dock | Landing | 4 | 5 |   | -102.667 | 30 | 30 | Good |
| What the survey adds up to |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Places surveyed |   |   |   |   |   | 27 |   |   |   |   |   |   |
|   | Places with service |   |   |   |   |   | 25 |   |   |   |   |   |   |
|   | of which weak signal |   |   |   |   |   | 5 |   |   |   |   |   |   |
|   | First-try connections where there is service |   |   |   |   |   | 0.9973 |   |   |   |   |   |   |
|   | River points checked under way |   |   |   |   |   | 255 |   |   |   |   |   |   |
|   | with service |   |   |   |   |   | 237 |   |   |   |   |   |   |
|   | share of points with service |   |   |   |   |   | 0.9294 |   |   |   |   |   |   |

**Sheet: Battery**

| Battery: why a cellular hub cannot report every 10 minutes |   |   |   |   |
|---|---|---|---|---|
| One KL-336D D cell. Currents are from the bench capture of March 19, 2026. |   |   |   |   |
| What was measured | Value | Unit |   | Where from |
| Asleep between float polls | 24.47 | uA |   | Bench capture, segment A, samples without a poll |
| Polling six floats every 5 seconds, average | 10.51 | uA |   | Segment A, what the polls add (bench board had six floats wired) |
| Floats on a real barge | 10 |   |   | Roster |
| Power buffer leakage allowance | 5 | uA |   | Judgment. To be measured. |
| Standing draw, ten floats | 46.9867 | uA |   | Poll cost scaled from six floats to ten |
| One report, good signal (-94 dBm) | 0.1905 | mAh |   | Segment B added up over 14.2 s |
| One report, weak signal (-119 dBm) | 1.1816 | mAh |   | Segment C added up over 47.6 s |
| Current in each transmit burst | 376 | mA |   | Segments B and C. Peaks to 394. |
| Longest burst | 0.2 | s |   | Segment C, 33 bursts in one report |
| Cell capacity at -20 C, 2 mA | 15.2 | Ah |   | Cell data sheet. 19.0 at room temperature. We plan on the cold figure all year. |
| Lost to self-discharge in five years | 0.1 |   |   | Judgment, 2% a year. Data sheet says under 1% for the first year in storage at 20 C; hot decks are worse. |
| Held in reserve | 0.2 |   |   | Judgment |
| Capacity we will plan on | 10.944 | Ah |   |   |
| Extra reports for tests, alarms and retries | 100 |   |   | Judgment |
| Hours in the service life | 43830 | h |   |   |
| Battery used in five years, by how often the hub checks in |   |   |   |   |
| Hours between check-ins | Used, good signal, Ah | Used, weak signal all the time, Ah | Life in good signal, years | Life in weak signal all the time, years |
| 0.1667 | 52.1762 | 312.915 | 1.0491 | 0.1749 |
| 1 | 10.4281 | 53.9671 | 5.257 | 1.0162 |
| 3 | 4.8617 | 19.4408 | 11.2996 | 2.8319 |
| 6 | 3.4701 | 10.8092 | 15.8561 | 5.1183 |
| 12 | 2.7743 | 6.4934 | 19.8604 | 8.5832 |
| 24 | 2.4264 | 4.3355 | 22.7306 | 12.9751 |
| Shaded row is the design point: it fits inside the planned capacity even if the barge never leaves weak signal. Life figures past ten years only mean the battery is not the limit. |   |   |   |   |
| Why the battery cannot drive the radio directly |   |   |   |   |
|   | Value | Unit |   | Where from |
| Most the cell is rated for, continuous | 100 | mA |   | Cell data sheet |
| Most the cell is rated for, 0.1 s pulse | 200 | mA |   | Cell data sheet: fresh cell, 20 C, and only "above 3.0 V" |
| Radio resets below | 3.1 | V |   | Bench notes |
| Cell voltage at 100 mA and -20 C | 2.86 | V |   | Read from the data sheet curve. Already under the reset point at a quarter of the burst current. |
| Capacitor in the first design | 470 | uF |   | Original hub design |
| How long it can carry a burst before the voltage drops half a volt | 0.625 | ms |   | Charge = capacitance x voltage drop |
| How long it needs to | 200 | ms |   |   |
| Charge drawn in one burst | 75.2 | mC |   | The buffer has to supply this, 33 times in one weak-signal report |

**Sheet: Radio**

| Radio: what the winter trial really showed |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Delivery is counted from the frame counter in each message, so a missing number is a missing message. |   |   |   |   |   |   |   |   |   |
| Delivery by barge |   |   |   |   |   |   |   |   |   |
| Barge | Place in tow | Empty: due | Empty: received | Empty: got through | Loaded: due | Loaded: received | Loaded: got through | Both | Cold resets |
| CRB 357 | 1 of 5 from the boat | 4762 | 4725 | 0.9922 | 4536 | 4513 | 0.9949 | 0.9935 | 7 |
| CRB 555 | 2 of 5 | 4777 | 4738 | 0.9918 | 4032 | 4015 | 0.9958 | 0.9936 | 5 |
| CRB 1319 | 4 of 5 | 5040 | 4978 | 0.9877 | 4218 | 4152 | 0.9844 | 0.9862 | 8 |
| CRB 2265 | 5 of 5, the lead barge | 5032 | 4244 | 0.8434 | 4356 | 2824 | 0.6483 | 0.7529 | 3 |
| All four |   | 19611 | 18685 | 0.9528 | 17142 | 15504 | 0.9044 | 0.9302 | 23 |
| Against every check-in planned (40 sensors x 42 days x 24) |   |   |   |   |   |   |   | 0.8479 |   |
| The dashboard said 99.2%. It counted a sensor as fine if one message out of 24 got through that day, and dropped dead sensors from the count after two days. |   |   |   |   |   |   |   |   |   |
| Sensor | Barge | Void | Empty: due | Empty: received | Loaded: due | Loaded: received | Cold resets | Got through |   |
| LR-0401 | CRB 357 | Bow rake | 504 | 502 | 504 | 503 | 0 | 0.997 |   |
| LR-0402 | CRB 357 | P1 | 504 | 503 | 504 | 501 | 0 | 0.996 |   |
| LR-0403 | CRB 357 | P2 | 504 | 500 | 504 | 502 | 0 | 0.994 |   |
| LR-0404 | CRB 357 | P3 | 504 | 503 | 504 | 500 | 0 | 0.995 |   |
| LR-0405 | CRB 357 | P4 | 226 | 225 | 0 | 0 | 0 | 0.9956 |   |
| LR-0406 | CRB 357 | S1 | 504 | 497 | 504 | 504 | 2 | 0.9931 |   |
| LR-0407 | CRB 357 | S2 | 504 | 503 | 504 | 503 | 0 | 0.998 |   |
| LR-0408 | CRB 357 | S3 | 504 | 501 | 504 | 499 | 1 | 0.9921 |   |
| LR-0409 | CRB 357 | S4 | 504 | 494 | 504 | 501 | 2 | 0.9871 |   |
| LR-0410 | CRB 357 | Stern rake | 504 | 497 | 504 | 500 | 2 | 0.9891 |   |
| LR-0411 | CRB 555 | Bow rake | 317 | 316 | 0 | 0 | 0 | 0.9968 |   |
| LR-0412 | CRB 555 | P1 | 504 | 501 | 504 | 502 | 0 | 0.995 |   |
| LR-0413 | CRB 555 | P2 | 504 | 493 | 504 | 500 | 2 | 0.9851 |   |
| LR-0414 | CRB 555 | P3 | 504 | 495 | 504 | 501 | 1 | 0.9881 |   |
| LR-0415 | CRB 555 | P4 | 504 | 499 | 504 | 502 | 1 | 0.9931 |   |
| LR-0416 | CRB 555 | S1 | 504 | 502 | 504 | 503 | 0 | 0.997 |   |
| LR-0417 | CRB 555 | S2 | 504 | 499 | 504 | 503 | 1 | 0.994 |   |
| LR-0418 | CRB 555 | S3 | 428 | 428 | 0 | 0 | 0 | 1 |   |
| LR-0419 | CRB 555 | S4 | 504 | 502 | 504 | 502 | 0 | 0.996 |   |
| LR-0420 | CRB 555 | Stern rake | 504 | 503 | 504 | 502 | 0 | 0.997 |   |
| LR-0421 | CRB 1319 | Bow rake | 504 | 479 | 504 | 488 | 1 | 0.9593 |   |
| LR-0422 | CRB 1319 | P1 | 504 | 504 | 504 | 494 | 0 | 0.9901 |   |
| LR-0423 | CRB 1319 | P2 | 504 | 492 | 39 | 37 | 2 | 0.9742 |   |
| LR-0424 | CRB 1319 | P3 | 504 | 504 | 504 | 499 | 1 | 0.995 |   |
| LR-0425 | CRB 1319 | P4 | 504 | 504 | 504 | 497 | 1 | 0.9931 |   |
| LR-0426 | CRB 1319 | S1 | 504 | 499 | 504 | 502 | 1 | 0.9931 |   |
| LR-0427 | CRB 1319 | S2 | 504 | 503 | 504 | 484 | 0 | 0.9792 |   |
| LR-0428 | CRB 1319 | S3 | 504 | 493 | 504 | 504 | 2 | 0.9891 |   |
| LR-0429 | CRB 1319 | S4 | 504 | 497 | 147 | 147 | 0 | 0.9892 |   |
| LR-0430 | CRB 1319 | Stern rake | 504 | 503 | 504 | 500 | 0 | 0.995 |   |
| LR-0431 | CRB 2265 | Bow rake | 504 | 501 | 504 | 384 | 1 | 0.878 |   |
| LR-0432 | CRB 2265 | P1 | 496 | 57 | 0 | 0 | 0 | 0.1149 |   |
| LR-0433 | CRB 2265 | P2 | 504 | 328 | 504 | 145 | 0 | 0.4692 |   |
| LR-0434 | CRB 2265 | P3 | 504 | 499 | 504 | 500 | 1 | 0.9911 |   |
| LR-0435 | CRB 2265 | P4 | 504 | 500 | 504 | 504 | 0 | 0.996 |   |
| LR-0436 | CRB 2265 | S1 | 504 | 502 | 504 | 497 | 1 | 0.9911 |   |
| LR-0437 | CRB 2265 | S2 | 504 | 504 | 324 | 197 | 0 | 0.8466 |   |
| LR-0438 | CRB 2265 | S3 | 504 | 465 | 504 | 70 | 0 | 0.5308 |   |
| LR-0439 | CRB 2265 | S4 | 504 | 501 | 504 | 504 | 0 | 0.997 |   |
| LR-0440 | CRB 2265 | Stern rake | 504 | 387 | 504 | 23 | 0 | 0.4067 |   |
| Due = hourly check-ins from a sensor until it was last heard. A cold reset is the message counter going back to zero: the radio pulled the battery down and the sensor restarted, losing 2 to 5 check-ins each time. |   |   |   |   |   |   |   |   |   |
| Message length against the FCC limit (400 ms on one channel) |   |   |   |   |   |   |   |   |   |
|   | As trialed | As planned for production |   |   |   |   |   |   |   |
| Message, bytes | 11 | 20 |   |   |   |   |   |   |   |
| LoRaWAN overhead, bytes | 13 | 13 |   |   |   |   |   |   |   |
| Spreading factor | 10 | 10 |   |   |   |   |   |   |   |
| Bandwidth, kHz | 125 | 125 |   |   |   |   |   |   |   |
| Time on the air, ms | 370.688 | 452.608 |   |   |   |   |   |   |   |

… (10 more rows in the original file)

**Sheet: Schedule**

| Schedule: how many barges are running by the deadline |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Assumes six barges a week at Sauget. Set column B to 0 for any week the yard cannot take barges. |   |   |   |   |   |   |   |   |
| Build times |   |   |   |   |   |   |   |   |
|   |   | A as drawn | A with cold fix | B as drawn | B with cold fix | C recommended | C if PO is May 4 | Note |
| PO date |   | 2026-06-01 | 2026-06-01 | 2026-06-01 | 2026-06-01 | 2026-06-01 | 2026-05-04 | Long-lead parts are ordered the same day |
| Design, weeks |   | 8 | 8 | 10 | 10 | 11 | 11 |   |
| Pilot build, weeks |   | 0 | 0 | 4 | 4 | 5 | 5 | 12 hubs |
| Certification, weeks |   | 0 | 0 | 0 | 0 | 8 | 8 | PTCRB, then the carrier. Needs pilot hubs. |
| Longest part lead, weeks |   | 12 | 20 | 12 | 20 | 20 | 20 | 20 weeks is the power buffer. Only matters to the production lot. |
| Production lot, weeks |   | 6 | 6 | 6 | 6 | 6 | 6 |   |
| Slip, weeks |   | 0 | 0 | 0 | 0 | 0 | 0 | Type a delay here to see what it costs you |
| Pilot hubs ready |   | none | none | 2026-09-07 | 2026-09-07 | 2026-09-21 | 2026-08-24 |   |
| Production can start |   | 2026-08-24 | 2026-10-19 | 2026-09-07 | 2026-10-19 | 2026-11-16 | 2026-10-19 | Later of certificates in hand and parts in hand |
| Production lot ready |   | 2026-10-05 | 2026-11-30 | 2026-10-19 | 2026-11-30 | 2026-12-28 | 2026-11-30 |   |
| Barges in the program |   | 412 | 412 | 104 | 104 | 104 | 104 |   |
| Pilot barges running early |   | 0 | 0 | 0 | 0 | 4 | 4 | The four pilot hubs we can spare during certification. They get production hubs in turn. |
| Deadline | 2027-03-01 |   |   |   |   |   |   |   |
| Barges a week the yard can take | 6 |   |   |   |   |   |   |   |
| Production installs by the deadline |   | 114 | 66 | 102 | 66 | 48 | 66 |   |
| Running by the deadline, with pilots |   | 114 | 66 | 102 | 66 | 52 | 70 |   |
| Last barge finished in the week of |   | 2028-02-07 | 2028-04-03 | 2027-03-01 | 2027-04-12 | 2027-05-03 | 2027-04-12 |   |
| Week starting | Yard open? 1 = yes | A as drawn | A with cold fix | B as drawn | B with cold fix | C recommended | C if PO is May 4 | Note |
| 2026-09-07 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-09-14 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-09-21 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-09-28 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-10-05 | 1 | 6 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-10-12 | 1 | 6 | 0 | 0 | 0 | 0 | 0 |   |
| 2026-10-19 | 1 | 6 | 0 | 6 | 0 | 0 | 0 |   |
| 2026-10-26 | 1 | 6 | 0 | 6 | 0 | 0 | 0 |   |
| 2026-11-02 | 1 | 6 | 0 | 6 | 0 | 0 | 0 |   |
| 2026-11-09 | 1 | 6 | 0 | 6 | 0 | 0 | 0 |   |
| 2026-11-16 | 1 | 6 | 0 | 6 | 0 | 0 | 0 |   |
| 2026-11-23 | 1 | 6 | 0 | 6 | 0 | 0 | 0 |   |
| 2026-11-30 | 1 | 6 | 6 | 6 | 6 | 0 | 6 |   |
| 2026-12-07 | 1 | 6 | 6 | 6 | 6 | 0 | 6 |   |
| 2026-12-14 | 1 | 6 | 6 | 6 | 6 | 0 | 6 |   |
| 2026-12-21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Yard shut |
| 2026-12-28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Yard shut |
| 2027-01-04 | 1 | 6 | 6 | 6 | 6 | 6 | 6 |   |
| 2027-01-11 | 1 | 6 | 6 | 6 | 6 | 6 | 6 |   |
| 2027-01-18 | 1 | 6 | 6 | 6 | 6 | 6 | 6 |   |
| 2027-01-25 | 1 | 6 | 6 | 6 | 6 | 6 | 6 |   |
| 2027-02-01 | 1 | 6 | 6 | 6 | 6 | 6 | 6 |   |
| 2027-02-08 | 1 | 6 | 6 | 6 | 6 | 6 | 6 |   |
| 2027-02-15 | 1 | 6 | 6 | 6 | 6 | 6 | 6 |   |
| 2027-02-22 | 1 | 6 | 6 | 6 | 6 | 6 | 6 |   |
| 2027-03-01 | 1 | 6 | 6 | 2 | 6 | 6 | 6 |   |
| 2027-03-08 | 1 | 6 | 6 | 0 | 6 | 6 | 6 |   |
| 2027-03-15 | 1 | 6 | 6 | 0 | 6 | 6 | 6 |   |
| 2027-03-22 | 1 | 6 | 6 | 0 | 6 | 6 | 6 |   |
| 2027-03-29 | 1 | 6 | 6 | 0 | 6 | 6 | 6 |   |
| 2027-04-05 | 1 | 6 | 6 | 0 | 6 | 6 | 6 |   |
| 2027-04-12 | 1 | 6 | 6 | 0 | 2 | 6 | 2 |   |
| 2027-04-19 | 1 | 6 | 6 | 0 | 0 | 6 | 0 |   |
| 2027-04-26 | 1 | 6 | 6 | 0 | 0 | 6 | 0 |   |
| 2027-05-03 | 1 | 6 | 6 | 0 | 0 | 2 | 0 |   |
| 2027-05-10 | 1 | 6 | 6 | 0 | 0 | 0 | 0 |   |
| 2027-05-17 | 1 | 6 | 6 | 0 | 0 | 0 | 0 |   |
| 2027-05-24 | 1 | 6 | 6 | 0 | 0 | 0 | 0 |   |

… (135 more rows in the original file)

… (2 more sheets in the original file: Survey, Off roster)

## Void\_sensor\_report.docx

[Open the file](output/Void_sensor_report.docx) · Word document, 195 KB

*For Curtis Torres and Sharon Santiago, Chain of Rocks Barge Line. From Carondelet Instrument Company, St. Louis. April 2026. The numbers are in the workbook, Void_sensor_numbers.xlsx.*

#### The answer

**No, not the way the list is written. Yes to a smaller build:** a wired float in every void and one cellular hub on each of the **104 older hoppers** you plan to keep. Those barges are where most of the money a sensor can save gets lost, and cellular is the only version that can hear them in other people's fleets.

| Cost over five years, everything in | **\$481,000**, or \$4,623 a barge. You asked for \$2,000.                                                        |
|-------------------------------------|------------------------------------------------------------------------------------------------------------------|
| Expected saving over five years     | **\$548,000** of your own money, after what underwriters pay                                                     |
| Saving less cost                    | **\$67,000** ahead, about six chances in ten of paying for itself. At an 8% cost of money it is \$18,000 behind. |
| Running by March 1, 2027            | **52 barges, not 100.** The 100th is running in late April, the last in early May.                               |
| Proven today?                       | No. The hub is a bench board that has never run on its own battery.                                              |

Read that as break-even. It is worth doing if you want to stop losing \$100,000 at a time to slow leaks nobody saw. It is not worth doing for the return alone, and nobody should sell it to you that way.

**What we need from the April 30 meeting:**

1.  Approval to commit up to **\$252,000** on a June 1 PO: development, hub hardware and four pilot barges.

2.  Agreement that the other **\$182,000** (floats, installation, the rest) is released on November 9, and only if the pilot passes the tests under "What we want to see proven first".

3.  Somebody on your side who will answer the alarm at 2 a.m. and can get a pump moving. The savings depend on it.

#### What we would build, and on which barges

Each void gets a stainless float switch that trips at 6 in. of water. Armored cable runs to one sealed box on the inboard face of the hopper coaming, the quiet spot you pointed us to. The box looks at its floats every 5 seconds. When one trips, it calls out over the LTE-M cellular network, and the portal alerts the wheelhouse, the fleet office and your phone. Each float circuit is wired so that a cut cable shows up as a fault and not as a dry void.

| **Barges**                          | **Count** | **Fit them?** | **Why**                                                                                                                                                                                                                             |
|-------------------------------------|-----------|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Hoppers built 1989 to 1999, staying | 104       | **Yes**       | Hoppers this age had 14 slow leaks in five years that a sensor could have caught. They cost you \$791,000.                                                                                                                          |
| Hoppers built 2004 or later         | 214       | No            | Only 3 such leaks. Adding these barges costs \$537,000 to save \$65,000.                                                                                                                                                            |
| Tank barges                         | 72        | Not yet       | Close to even: about \$197,000 to save \$173,000. But gasoline and ethanol barges need equipment approved for hazardous areas. None of our designs has that approval and it is not in our prices. First in line for a second phase. |
| Marked scrap or retire              | 22        | No            | Gone before it pays                                                                                                                                                                                                                 |

The roster has no hoppers built from 2000 to 2003, so the line between old and new is a natural one. The workbook lists all 104 in a suggested order, starting with the barges that have already leaked once in Raul's log.

#### What you would be giving up

| **What you asked for**                          | **What you get**                                                                  | **Why**                                                                                                                                        |
|-------------------------------------------------|-----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Every void, every barge                     | Every void on 104 hoppers                                                         | The rest do not pay, or cannot be fitted yet                                                                                                   |
| 2\. Alarm at 6 in., in your hands in 10 minutes | **Kept** at 25 of the 27 places your barges sit                                   | No cell service at New Madrid Bend or Wilson Point, or at about 7% of the river points we checked. There the alarm waits until signal returns. |
| 3\. Check in every 10 minutes                   | Every 6 hours. Two misses in a row and the barge is flagged, so 12 hours at most. | Battery. Every 10 minutes would flatten it in about a year, or about two months where signal is weak. Alarms do not wait for a check-in.       |
| 4\. 99 of 100 get through, anywhere             | Kept where there is service, if the pilot proves it                               | 748 of 750 connections worked first try at the 25 places with service. Nothing gets through at the other two.                                  |
| 5\. Five years untouched                        | Kept on paper                                                                     | The battery fits with a fifth held in reserve, but only with a part we have to add. Damage still needs a visit.                                |
| 6\. -20 F to 140 F                              | Designed for it, not proven                                                       | The coldest the winter trial saw was -10 F                                                                                                     |
| 7\. \$2,000 a barge                             | **No.** \$4,623, or \$2,566 without development                                   | \$214,000 of development lands on 104 barges. Labor and floats alone run about \$1,700 a barge.                                                |
| 8\. 100 by March 1                              | **No.** 52                                                                        | Network certification, then two weeks with the yard shut                                                                                       |

#### Where the money went, and what a sensor would have done

Raul's log adds up to \$4.17 million. That is the gross figure. Underwriters paid \$1.54 million of it, so the five years cost you **\$2.63 million**. We went through all 66 events and asked one question of each: if the alarm had gone off at 6 in., was there time to get a pump running?

**Five years of losses, cost to you**

(picture: Bar chart of five years of losses by cause, cost to Chain of Rocks)

- **The biggest slice is out of reach.** Groundings, collisions, breakaways and one ice gouge. Those barges had 2.5 hours or less, some of them 20 minutes. No alarm and pump beats that.

- **Crews in tow already do this job.** Eight slow leaks started under way. The crew found every one, and they cost \$26,000 in all. The alarm in the wheelhouse is a comfort. The savings are at the dock.

- **The reachable money is in other people's fleets.** Nine of the 14 older-hopper leaks, and 76% of the dollars, were at third-party fleets and landings.

Those 14 leaks split cleanly from the fast ones: every one took 8 hours or more. With Raul's worst-case pump times, the tightest still had 2 hours to spare after allowing half an hour to answer the phone and an hour of pumping. From \$791,000 we take off the pump bill you would still pay (\$2,840 each), a fifth because you now run fewer of these barges, and a tenth for dead hubs and missed calls. That leaves \$548,000.

#### Why not the radio sensors from the winter trial

This was the cheap answer, and we wanted it to work. You may have heard the trial checked in at 99.2%. That dashboard counted a sensor as good for the day if one of its 24 messages got through, and it dropped dead sensors from the count within two days. We recounted from the message numbers. Of the check-ins due from sensors still alive, **93.0%** arrived. On the lead barge it was 84% empty and **65% loaded**. Measured against every check-in planned, it was 85%.

**Winter trial: share of check-ins received, one mark per sensor**

(picture: Dot chart of check-ins received by each of 40 trial sensors, barges empty and loaded)

- **It cannot hear most of your losses.** It needs a receiver nearby. The fleets you asked said no. With receivers in only your own three fleets, even a perfect radio system on the older hoppers saves \$127,000 in five years.

- **It drops out in the cold.** 17 of the 40 sensors restarted themselves, 23 times in all, nearly always below 14 F. Each restart lost two to five check-ins. Battery voltage looked fine because it was read before the radio came on. The load of transmitting is what pulls it down.

- **The deck eats it.** Seven of 40 were lost in six weeks. Four were hit by wires, ratchets, a scraped lid or a cover crane. At even the low end of what four strikes can tell us, replacements cost more than the sensors did.

- **The numbers do not fit the air.** With 150 barges at Sauget, ten sensors each, every 10 minutes, about one message in five collides with another. And the 20-byte message planned for production would be on the air 453 ms. The FCC limit is 400 ms per channel, and the radio standard caps that setting at 11 bytes.

For Raul: the trial's average level of -107 dBm only counts messages that arrived. Lead-barge messages came in 6 dB under the noise on average, with the weakest sensors 12 to 14 under, and this setting gives out at about 15. There is no slower US setting to fall back on.

**A LoRa hub with wired floats** (one radio box per barge, same receivers) fixes the deck damage and most of the collisions. It is still deaf in other people's fleets, so it saves the same \$127,000 for \$430,000. It might have made 100 barges by March 1 as first drawn, but it needs the same cold-weather fix, which brings it to 66.

#### Why the cellular hub works, and what holds it back

In March we took the same cellular radio down the rivers. It found service at 25 of your 27 places, though five of those are weak: Island 8, Uniontown, Louisiana Bend, Victoria Bend and Naples. The survey antenna sat 4 ft up in the open. The real one will sit on the coaming, sometimes under a closed steel cover, and 32 of the 104 barges have those. That has to be tested.

##### The battery decides how often it reports

We measured the bench board asleep and through full reports, then added up the charge. After cold, aging and a 20% reserve, the 19 Ah cell is good for about 11 Ah.

| **Check-in**               | **Battery used in 5 years, good signal** | **Battery used in 5 years, weak signal all the time** | **Lasts, good / weak**        |
|----------------------------|------------------------------------------|-------------------------------------------------------|-------------------------------|
| Every 10 minutes           | 52.2 Ah                                  | 312.9 Ah                                              | 1 year / 2 months             |
| Every hour                 | 10.4 Ah                                  | 54.0 Ah                                               | 5.3 years / 1 year            |
| Every 6 hours (our design) | 3.5 Ah                                   | 10.8 Ah                                               | over 10 years / 5.1 years     |
| Once a day                 | 2.4 Ah                                   | 4.3 Ah                                                | over 10 years / over 10 years |

##### The hub as first drawn would not run on its battery

When this radio transmits it pulls about 376 mA, for up to 200 ms at a time and 33 times in one weak-signal report. The cell is rated for 100 mA steady and 200 mA for a tenth of a second when fresh and warm. At -4 F its voltage is down to 2.86 V at 100 mA, and the radio resets below 3.1 V. The 470 uF capacitor in the design carries a burst for well under a millisecond. The bench board ran from a lab supply, so nobody saw this.

The fix is a hybrid layer capacitor, a part made to sit beside this kind of cell and supply the bursts. It adds about \$14 a hub and is in our price. It has a 20-week lead, so it goes on order with the PO. We have not yet tested it, which is why it is the first proof below.

#### The money

| **Recommended build, 104 barges**               | **Five years** | **Per barge** |
|-------------------------------------------------|----------------|---------------|
| Development, once                               | \$214,000      | \$2,058       |
| Hubs, with the power buffer                     | \$30,800       | \$296         |
| Floats, cable and fittings, 1,040 voids         | \$74,300       | \$714         |
| Installation labor                              | \$100,500      | \$966         |
| Cellular data and portal, five years            | \$31,800       | \$306         |
| Damage and replacement allowance (our estimate) | \$14,800       | \$142         |
| Five-year hardware warranty                     | \$8,400        | \$81          |
| Freight and commissioning                       | \$6,200        | \$60          |
| **Total**                                       | **\$480,800**  | **\$4,623**   |

| **Version**                           | **Cost**    | **Per barge** | **Saves** | **Net**      | **Running by March 1**           |
|---------------------------------------|-------------|---------------|-----------|--------------|----------------------------------|
| Radio sensor in every void, all 412   | \$1,536,000 | \$3,728       | \$213,000 | -\$1,323,000 | 114 as trialed, 66 with cold fix |
| LoRa hub, 104 older hoppers           | \$430,000   | \$4,136       | \$127,000 | -\$303,000   | 66 with cold fix                 |
| **Cellular hub, 104 older hoppers**   | \$481,000   | \$4,623       | \$548,000 | \$67,000     | 52                               |
| Cellular hub, all 318 hoppers staying | \$1,018,000 | \$3,200       | \$613,000 | -\$404,000   | 52                               |

Before replacing anything that gets knocked off the deck, the radio sensors come to \$1,930 a barge. That is the only version on this page that gets under \$2,000, and it still costs more than three times what it saves.

##### What moves the answer

| **If this changes**                              | **Cost**  | **Saves** | **Net**   |
|--------------------------------------------------|-----------|-----------|-----------|
| Base case                                        | \$481,000 | \$548,000 | \$67,000  |
| One more \$100,000 loss in the log               | \$481,000 | \$619,000 | \$138,000 |
| One fewer                                        | \$481,000 | \$477,000 | -\$4,000  |
| Only 75% of catchable leaks end in a save        | \$481,000 | \$457,000 | -\$24,000 |
| The five weak-signal places turn out not to work | \$481,000 | \$445,000 | -\$36,000 |
| Older hulls leak 25% more than they used to      | \$481,000 | \$685,000 | \$204,000 |
| Development runs 25% over                        | \$534,000 | \$548,000 | \$14,000  |
| Skip the four middle wing tanks                  | \$415,000 | \$527,000 | \$111,000 |

**Sharon, two things.** First, the savings rest on a handful of events. Four \$100,000 losses make up half of them. You need about nine saves in five years to pay for the system and we expect about ten. Second, we counted only your own money. The same saves would spare your underwriters about \$446,000, which is worth raising at renewal. The more you keep under your deductible, the better this looks.

**The one cut we would take seriously** is leaving out the four middle wing tanks (P2, P3, S2, S3). It improves the net by \$44,000, because only two of the 14 leaks started there. We would still fit all ten. Two events is thin evidence for leaving four compartments blind, and going back later means opening the barge again.

#### The schedule

| **Step**                        | **Done by**     | **What it waits on**                                      |
|---------------------------------|-----------------|-----------------------------------------------------------|
| PO, long-lead parts ordered     | June 1, 2026    | You                                                       |
| Design finished                 | August 17       | 11 weeks                                                  |
| Twelve pilot hubs built         | September 21    | Four go on your barges, the rest to the certification lab |
| Pilot result, floats released   | November 9      | Six weeks of data from four barges                        |
| PTCRB and carrier certification | November 16     | 8 weeks. No production before this is in hand.            |
| Production lot ready            | December 28     | 6 weeks. Yard shut that week and the one before.          |
| Installs start                  | January 4, 2027 | Six barges a week at Sauget, all ten voids open           |
| March 1                         | **52 running**  | Eight weeks at six, plus the four pilot barges            |
| Finished                        | Week of May 3   | Pilot barges get production hubs along the way            |

There is no slack in this. Each week lost costs six barges by March 1. The floats are released a week before the certificates are due because they take eight weeks to arrive. If certification slips, they wait on a shelf. The barges that matter most go first, so the 52 would include every barge on the list that has already leaked. A PO on May 4 would get 70 running by March 1, but you would be signing before the first proof is in.

#### What we want to see proven first

[TABLE]

If test 1 or 2 fails and we cannot fix it, stop there. If test 3 fails, stop before the \$182,000. Be clear about the risk, though: by then most of the \$252,000 is spent, and you do not get it back. That is why we want the bench tests done early. The PO should say what you owe if we stop after each one.

The pilot runs in the fall, so it will not see deep cold. The bench test stands in for that, and the first winter is when we will know.

#### What we assumed, and what could still bite

- **Our judgment, not measurement:** 6 in. of water shows up 15% of the way to sinking; nine catchable leaks in ten end in a save; 3% of hubs and 1% of floats are damaged each year. All are yellow cells in the workbook.

- **Pump times are Raul's** and worst case. If a fleet will not send a pump on your say-so, take that fleet out of the savings.

- **Keep sounding.** A stuck float looks dry, and New Madrid Bend and Wilson Point have no service. Slow leaks at those two places cost you \$147,000 in five years.

- **Grain dust.** The box sits inside the hopper. Before the design locks we need to settle with your insurer or surveyor whether it needs a dust rating. That is not in the price.

- **Coverage was one pass in March with one SIM.** Networks change, and high water or a nearby steel deck can take a weak place to nothing.

- **Prices** are our second-quarter 2026 prices at the quantities shown. Fewer than 100 barges moves you to a higher price step.
