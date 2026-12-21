# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TS-8\_Power\_Supply\_Note\_to\_Bonnie.docx

[Open the file](output/TS-8_Power_Supply_Note_to_Bonnie.docx) · Word document, 38 KB

**TS-8 power supply: before you sign**

To Bonnie Bradley. Ticket 26-118. Goes with TS8-PSS-001 Rev A and the power budget workbook.

**I recommend you sign.** Order nine **KR400-72F-12.12.24.54-A-3B-Z** with 27 HX418 modules: \$1,709 a set, **\$15,381** in all. Approval by **Friday 22 May** brings them in about 10 July. The next slot is August. One promise to the railway has to change, and Carl should agree to it first, but no answer of his would change the order. The engine start promise holds, with three full 15 second attempts in a row, at ten years old and −25 °C.

##### Carl needs to decide: one promise we cannot keep

SR-04 promises inference on all eight cameras down to 50 V. In freezing weather, with every camera heater on, that takes 9.1 A at 50 V, and his rule allows 8. We reach the limit at about 56 V. Dimming the display carries all eight to about 54.5 V. Below that, inference on cameras 5 to 8 stops. Recording, and inference on cameras 1 to 4, carry on to 50 V. The hostler has seen under 55 V on a battery trip home, so this will happen. With the heaters off, all eight hold to 50 V. **Ask Carl to accept:** with heaters on, all eight to 55 V and cameras 1 to 4 to 50 V.

##### Carl and Crystal need to know: the ground on 2043 on 1 April was ours

The P1 prototype ties battery negative to its case. When Anthony unplugged it the ground lamps evened out, and when he plugged it back in the ground returned. We left it connected that afternoon and it rode the next day. Their older wandering ground may still be real, but that day's reading should not count against the sander wiring. The new supply floats both poles. **Please tell them this week, and keep P1 off locomotives.**

##### What each of us needs to do

- **Kavita:** the KR-400 does not cut its outputs at 8 A, so only her load shedding keeps us inside the rule. No TS-8 should be fitted until that code is tested.

- **Richard:** Load List Rev 4 still has the four-camera figures for the CPU and accelerators. At eight, 12 V is 170 W, not 129 W. I worked that out from the four-stream bench run, and it leaves the CPU under 1 W below its limit when hot. Run eight streams hot to confirm. The order need not wait, because the supply covers those parts at their enforced limits. Also revise SR-04, and keep the 54 V return separate from 0 V on the carrier. P1 joins them.

- **Joe:** add a 12 V sense pair to harness W3. Without it the CPU module can fall below its 11.4 V minimum.

- **Donna:** ask Robert to confirm section 11 of the specification when he accepts, above all the 516 W peak for 10 ms. His data sheet does not cover it.

- **All of us:** this is the largest build that fits, and it is full. With every tolerance against us, about 1 W more on anything that stays on through an engine start would break the ten-year, −25 °C promise. New loads go through the workbook first.

- **For Carl's file (M-310 1.2):** worst steady current 8.0 A, parked drain 1.1 Ah a day against 2 allowed. We still owe him a finished weight and the wiring diagram.

##### Numbers for Kavita

| **When**                                  | **Do this**                                                                                                                                        |
|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Input amps, 60 s average, over 7.9**    | One step each time: dim display, then card B off, then card A off. If terminals stay under 47.5 V for 1 s, go straight to card B off               |
| **Average under 6.9 A (7.5 for display)** | Undo one step, in reverse order. Do not shed on INPUT_LIMIT alone. It is set at 7.8 A and comes up whenever the charger is held back               |
| **Input lost (RIDE)**                     | HU_LOW is set at 27.0 V. That gives at least 15.2 s before DOWN, about 22 s when new. DOWN then has the 17 s it needs                              |
| **Input back**                            | Heaters on at once. Cards off and display dimmed until hold-up reaches 40.5 V (about 40 s) or terminals pass 66 V                                  |
| **Wake**                                  | Enable 12 V, then 24 V, then 54 V. HU_LOW will be up until the hold-up passes 27 V. Open no recording files before 28 V. Cards as for "Input back" |
| **Ethernet switch**                       | STATIC. Ports 1, 2, 3, 5, 6: 27 W. Port 4: 25 W. Ports 7, 8: 10 W. Budget 185 W. Left in CLASS, cameras 7 and 8 stay dark                          |
| **Baseplate temperature**                 | Over 74 °C: heaters off. Over 82 °C: card B off. Over 84 °C: card A off                                                                            |

## TS8-PSS-001\_RevA\_Power\_Budget.xlsx

[Open the file](output/TS8-PSS-001_RevA_Power_Budget.xlsx) · Excel workbook, 59 KB

**Sheet: Summary**

| TS-8 power budget, behind TS8-PSS-001 Rev A |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every figure here is a live formula. Change the blue cells on Inputs, Loads, PoE, Bench or Setpoints and this page moves. |   |   |   |   |   |   |
| Order code |   |   |   |   |   |   |
| KR400-72F-12.12.24.54-A-3B-Z |   |   |   |   |   |   |
| Check | Value | Unit | Limit | Margin | Result | Meaning |
| Total output, RUN, heaters on | 373.088 | W | 400 | 26.9119 | OK | Cold weather. Baseplate below 74 °C |
| Total output, RUN, no heaters, 55 °C cabinet, 50 V panel | 326.164 | W | 339.791 | 13.6272 | OK | Hot weather, derated for wall temperature |
| Same, with CPU and cards at their enforced limits | 333.208 | W | 334.295 | 1.087 | OK | If the eight-stream estimate is low, the supply still holds |
| Cold wall, hottest case | 80.0348 | °C | 85 | 4.9652 | OK | SR-43 |
| 12 V, CPU boost for 28 s | 16.416 | A | 28 | 11.584 | OK | One 15 A card is not enough |
| 12 V, all 10 ms peaks together | 25.8907 | A | 40 | 14.1093 | OK |   |
| 54 V card, all cameras, heaters and infrared | 3.0895 | A | 3.5 | 0.4105 | OK |   |
| 24 V card | 1.3333 | A | 4 | 2.6667 | OK |   |
| Switch STATIC port limits, total | 180 | W | 185 | 5 | OK | Switch must not be left in CLASS |
| Input current at 50 V panel, RUN, heaters on | 9.061 | A | 8 | -1.061 | OVER | SR-04 cannot be kept here. Needs the shed steps |
| Input current at 50 V panel, RUN, no heaters | 7.825 | A | 8 | 0.175 | OK |   |
| Input current at 50 V panel, display dimmed and card B off | 7.8475 | A | 8 | 0.1525 | OK | Steps 1 and 2 are enough for the whole range |
| Energy for a 15 s attempt plus a 17 s shutdown | 5364.27 | J | 5991.66 | 627.388 | OK | End of life, -25 °C |
| Port power in the first 0.2 s after input is lost | 405.531 | W | 450 | 44.4695 | OK |   |
| RIDE time, end of life, -25 °C, tolerances against us | 15.2143 | s | 15.14 | 0.0743 | OK | SR-31, SR-32 |
| DOWN time, end of life, -25 °C, tolerances against us | 17.3195 | s | 17 | 0.3195 | OK | SR-30, SR-34 |
| Ready for the next attempt at 60 V panel, cards held off | 36.9772 | s | 120 | 83.0228 | OK | SR-33 |
| Full from empty at CHG\_W | 102.838 | s | 300 | 197.162 | OK | SR-06 |
| Heater time lost in three attempts | 45.42 | s | 60 | 14.58 | OK | SR-08 |
| Parked drain | 1.0875 | Ah/day | 2 | 0.9125 | OK | M-310 5.1 |
| CPU module, eight streams, hot | 61.2646 | W | 62 | 0.7354 | OK | Estimate from four streams. Bench it |
| Set-points inside their windows | 12 | of 12 | 12 | 0 | OK | See Setpoints |
| Where inference on cameras 5 to 8 has to stop | Panel volts |   |   |   |   |   |
| Heaters on, display bright: 7.9 A reached at | 56.0591 |   |   |   |   |   |
| Heaters on, display dimmed: 7.9 A reached at | 54.3871 |   |   |   |   | Below this, card B goes off |
| Heaters on, display dimmed, card B off: 7.9 A reached at | 49.7236 |   |   |   |   | Cameras 1 to 4 keep inference to 50 V |
| No heaters, display bright: 7.9 A reached at | 49.6054 |   |   |   |   | Warm weather: all eight to 50 V |
| As issued, one line is marked OVER. It is the promise in SR-04 that the 8 A rule does not let us keep, and it is what the shed steps are for. |   |   |   |   |   |   |

**Sheet: Setpoints**

| KR-400 set-points: value, window and what the factory default would do |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Lower and upper are the live limits the value has to sit between. Values in blue are what goes in TS8-PSS-001. |   |   |   |   |   |   |   |   |   |   |
| Set-point | Value | Unit | Range low | Range high | Lower limit | Upper limit | Value OK? | Factory default | Default OK? | Where the limits come from |
| VIN\_XFER | 46 | V | 43 | 60 | 45.53 | 47.1014 | OK | 43 | Fails | Above the highest crank sample, so the supply stays on stored energy for the whole attempt. Below the terminal voltage at 50 V panel and 8 A |
| VIN\_HYST | 3.5 | V | 1 | 6 | 2.8623 | 4 | OK | 1.5 | Fails | More than the cable drop that returns with the load. VIN\_XFER plus VIN\_HYST no higher than 50 V, so it always comes back at the bottom of the range |
| ICL | 7.8 | A | 5 | 12 | 5.9478 | 8 | OK | 12 | Fails | Below the 8 A rule, above the highest steady current at 72 V. Charger holds off below the 7.9 A shed point |
| CHG\_W | 100 | W | 25 | 200 | 34.2792 | 111.505 | OK | 25 | Fails | Refill in 2 minutes between attempts and from empty in 5 minutes. Low enough to stay under ICL with everything on at 72 V |
| HU\_LOW | 27 | V | 20 | 48 | 26.3014 | 28.7984 | OK | 30 | Fails | Below: the shutdown does not finish. Above: a 15 s start attempt does not finish. Both at end of life and -25 °C |
| V12 | 12 | V | 11.8 | 12.4 | 11.9372 | 12.0574 | OK | 12 | OK | CPU module window 11.4 to 12.6 V with every tolerance against us, share code A, sense at the carrier |
| V24 | 24 | V | 23 | 26 | 23 | 26 | OK | 24 | OK | Display window 20 to 30 V, inside the card trim range |
| V54 | 54 | V | 52 | 57 | 52.551 | 54.5455 | OK | 54 | OK | At least 50 V at every Type 2 port and never over 57 V, with every tolerance against us |
| T\_12 | 100 | ms | 0 | 5000 | 50 | 200 | OK | 0 | Fails | CPU module needs 5 V valid 50 ms before 12 V |
| T\_24 | 500 | ms | 0 | 5000 | 200 | 5000 | OK | 0 | Fails | After 12 V, so the cards do not all start at once |
| T\_PoE | 1000 | ms | 0 | 5000 | 600 | 5000 | OK | 0 | Fails | After 24 V. Ports stay dark until PORT\_EN, about 9 s after 12 V |
| T\_POK | 200 | ms | 20 | 500 | 100 | 500 | OK | 20 | Fails | CPU module wants power good no sooner than 100 ms after 12 V is in range |
| V48 is not fitted on this build. Charge setting B (41.4 V) and three HX418 are part of the order code. |   |   |   |   |   |   |   |   |   |   |
| Numbers for the firmware |   |   |   |   |   |   |   |   |   |   |
| Name | Value | Unit |   |   |   |   |   |   |   | Use |
| Shed | 7.9 | A |   |   |   |   |   |   |   | One step down when input amps average more than this for 60 s |
| Restore B, A | 6.9 | A |   |   |   |   |   |   |   | One step back when input amps average less than this for 60 s |
| Restore disp. | 7.5 | A |   |   |   |   |   |   |   | Display back to full brightness when input amps average less than this for 60 s |
| HU ready | 40.5 | V |   |   |   |   |   |   |   | Hold-up volts at which the next start attempt is covered |
| Charging | 66 | V |   |   |   |   |   |   |   | Terminal volts above which the auxiliary generator is carrying the load and inference need not wait for the hold-up |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on cream = typed in. Everything else in the workbook is calculated. Source in column D. |   |   |   |
| Item | Value | Unit | Source |
| Railway circuit |   |   |   |
| Lowest continuous panel voltage | 50 | V | RFW M-310 2.1, SRS SR-21 |
| Highest continuous panel voltage | 82 | V | RFW M-310 2.1 |
| Lowest normal voltage, engine running | 72 | V | RFW M-310 2.1 |
| Battery voltage between start attempts | 60 | V | Start log 2 Apr: 59.9 to 60.7 V in the first seconds after the starter drops out |
| Battery voltage laid over | 64 | V | RFW M-310 2.1 nominal. Site notes read 63.4 V |
| Breaker rating | 10 | A | RFW M-310 3.1 |
| Continuous fraction of breaker allowed | 0.8 |   | RFW M-310 3.2. Continuous means three minutes or longer |
| Continuous current allowed | 8 | A | Calculated |
| Cable, one way | 62 | ft | Site notes 1 Apr, measured on a pull string |
| 14 AWG copper at 20 °C | 2.525 | ohm/1000 ft | Standard copper table |
| Conductor temperature | 60 | °C | Assumed: 55 °C cabinet plus about 5 °C self-heating at 8 A |
| Cable loop resistance | 0.3623 | ohm | Calculated, out and back |
| Longest start attempt | 15 | s | RFW M-310 4.2 |
| Time allowed between attempts | 120 | s | RFW M-310 4.2 |
| Attempts in a series | 3 |   | RFW M-310 4.2 |
| Delay from starter release to return above 49.5 V | 0.14 | s | Start log: the panel is back above 50 V within 0.13 s of starter release on all four starts |
| Highest single sample while cranking | 45.53 | V | Start log, start 3 (100 samples a second, steady cranking, not the edges) |
| Parked drain allowed | 2 | Ah/day | RFW M-310 5.1 |
| Box |   |   |   |
| Cabinet air, highest | 55 | °C | SRS SR-10 |
| Cold wall rise per watt inside | 0.115 | °C/W | Schmidt 5 May, soak test |
| Cold wall limit | 85 | °C | SRS SR-43, and the KR-400 and HX418 limit |
| HX418 modules that fit | 3 |   | Schmidt 5 May |
| Harness W3 round trip | 0.0055 | ohm | Schmidt 5 May, measured with contacts |
| CPU module and accelerator cards |   |   |   |
| CPU module steady limit at the 45 W setting | 62 | W | Component data 1. Enforced by the module |
| CPU module boost, up to 28 s | 88 | W | Component data 1 |
| CPU module peak, up to 10 ms | 138 | W | Component data 1 |
| CPU module, eight streams, no inference | 44 | W | Gilbert 4 May, measured |
| CPU rise for the same work when hot | 0.06 |   | Component data 1, 80 °C against 30 °C |
| Accelerator steady limit per card | 30 | W | Component data 2. Enforced by the card |
| Accelerator peak per card, up to 10 ms | 48 | W | Component data 2 |
| Accelerator rise when hot | 0.1 |   | Component data 2, 80 °C against 30 °C |
| Accelerator gated off, per card | 0.1 | W | Component data 2 |
| Streams in production | 8 |   | SRS SR-01, SR-03 |
| Carrier converter efficiency | 0.9 |   | SRS SR-23 |
| 12 V rail average through DOWN | 68 | W | Gilbert 4 May, measured at the 12 V input |
| Supervisor in DOWN and RUN | 4 | W | Load list, 5V standby tab; Gilbert 4 May |
| Supervisor in PARKED | 0.8 | W | Load list, 5V standby tab |
| Longest observed shutdown | 13.6 | s | Gilbert 4 May, run 14 of 24 |
| Shutdown design time | 17 | s | SRS SR-34, longest run plus 25 percent |
| Firmware reaction on INPUT\_LOST | 0.2 | s | Gilbert 4 May, SRS SR-25 |
| Switch and cameras |   |   |   |
| Switch port path resistance | 0.4 | ohm | Component data 3 |
| Camera cable loop, 24 AWG Cat 5e on two pairs, 20 °C | 0.0938 | ohm/m | 9.38 ohm per 100 m per conductor, the cable category limit; two in parallel each way |
| Camera cable temperature | 55 | °C | Assumed worst |
| Camera cable loop, hot | 0.1067 | ohm/m | Calculated |
| Lowest port voltage, Type 2 | 50 | V | IEEE 802.3, Type 2 power sourcing equipment |
| Highest port voltage | 57 | V | IEEE 802.3 and component data 3 |
| KR-400 (data sheet Issue 7) |   |   |   |
| Rated output to 70 °C baseplate | 400 | W | Section 1 |
| Baseplate where derating starts | 70 | °C | Section 1 |
| Derating | 6 | W/°C | Section 1 |
| Output at 43 V | 320 | W | Section 1, straight line to the full rating at 50 V |
| Short time allowance, 30 s | 1.1 |   | Section 1 |
| 12 V card, continuous | 15 | A | Section 4 |

… (22 more rows in the original file)

**Sheet: Bench**

| Bench run of 19 March, carried from four streams to eight |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Load list Rev 4 kept the four-stream figures (43.4 W, 15.2 W a card). Production runs eight streams, four on each card. |   |   |   |   |   |   |
| Stage | Streams | CPU module W | Both cards W | Rest of 12 V W | Fit, CPU W | Note |
| Stage 1, mean of the last 10 minutes | 0 | 29.016 | 12.001 | 21.61 | 29.0696 | First 3 minutes of each stage left out while it settles |
| Stage 2, mean of the last 10 minutes | 1 | 32.746 | 16.559 | 22.111 | 32.6605 |   |
| Stage 3, mean of the last 10 minutes | 2 | 36.226 | 21.149 | 22.607 | 36.2514 |   |
| Stage 4, mean of the last 10 minutes | 3 | 39.851 | 25.8 | 23.114 | 39.8423 |   |
| Stage 5, mean of the last 10 minutes | 4 | 43.418 | 30.404 | 23.611 | 43.4332 |   |
| Straight-line fit |   |   |   |   |   |   |
| CPU W per stream | 3.5909 |   |   |   |   |   |
| CPU W with no streams | 29.0696 |   |   |   |   |   |
| Both cards, W per stream | 4.6047 |   |   |   |   |   |
| Each card, W with no streams | 5.9866 |   |   |   |   |   |
| Production, eight streams |   |   |   |   |   |   |
| CPU module, bench temperature | 57.7968 |   |   |   |   |   |
| CPU module, hot | 61.2646 | Capped at the module limit |   |   |   |   |
| Margin to the module limit | 0.7354 | Very little. Above the limit the module slows down. Prove it with an eight-stream hot run |   |   |   |   |
| Share of CPU power that is inference, per stream | 1.7246 | Fit at eight streams less Kavita's 44 W with no inference |   |   |   |   |
| Each accelerator card, four streams, bench temperature | 24.4054 |   |   |   |   |   |
| Each accelerator card, four streams, hot | 26.8459 |   |   |   |   |   |

**Sheet: Loads**

| Loads on 12 V, 24 V and 5 V standby |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Watts are at the item. Carrier items are divided by converter efficiency to bring them to 12 V. To change a load, type over a blue cell. |   |   |   |   |   |   |   |   |
| Item | Qty | Load list Rev 4, W each | This budget, W each | Peak W each | Path efficiency | Steady W at rail | Peak W at rail | Basis |
| CPU module CHM-7, 45 W setting | 1 | 43.4 | 61.2646 | 138 | 1 | 61.2646 | 138 | Bench fit to eight streams, hot. Load list figure is four streams |
| Accelerator VA-30, cards A and B | 2 | 15.2 | 26.8459 | 48 | 1 | 53.6919 | 96 | Bench fit to four streams a card, hot. Load list figure is two streams a card |
| Ethernet switch NS-8P, logic only | 1 | 8.5 | 8.5 | 9 | 1 | 8.5 | 9 | Measured |
| Crash-hardened memory | 1 | 7 | 7 | 10 | 1 | 7 | 10 | Maker |
| Stirrer fans, internal | 2 | 2.4 | 2.4 | 2.4 | 1 | 4.8 | 4.8 | Measured |
| Spare line, direct 12 V | 1 | 0 | 0 | 0 | 1 | 0 | 0 | For Richard. A watt here runs through every state but DOWN |
| Recording drive, NVMe | 2 | 7.2 | 7.2 | 11 | 0.9 | 16 | 24.4444 | Measured, eight-stream write |
| LTE/5G modem | 1 | 5.5 | 5.5 | 10.5 | 0.9 | 6.1111 | 11.6667 | Maker |
| GNSS receiver | 1 | 0.6 | 0.6 | 0.6 | 0.9 | 0.6667 | 0.6667 | Maker |
| Wi-Fi radio | 1 | 2.5 | 2.5 | 4 | 0.9 | 2.7778 | 4.4444 | Maker |
| Carrier logic and clocks | 1 | 4 | 4 | 4.5 | 0.9 | 4.4444 | 5 | Measured |
| USB, audio, keypad | 1 | 4.5 | 4.5 | 6 | 0.9 | 5 | 6.6667 | Estimate |
| 12 V total |   | 129.1 |   |   |   | 170.256 | 310.689 | Column C total shows what Rev 4 as issued would have given |
| 12 V current |   | 10.7583 |   |   |   | 14.188 | 25.8907 |   |
| 12 V with CPU boost, up to 28 s |   |   |   |   |   | 196.992 | 16.416 | Above one 15 A card, so two cards in parallel |
| Carrier items, total at 12 V |   |   |   |   |   | 35 |   |   |
| 24 V and 5 V | Qty | Load list Rev 4, W each | This budget, W each | Peak W each |   | Steady W at rail | Peak W at rail | Basis |
| Cab display CD-10, full brightness | 1 | 26 | 26 | 28 |   | 26 | 28 | Maker |
| Cab display CD-10, dimmed | 1 | 14 | 14 | 14 |   | 14 | 14 | Maker. Still readable |
| Sensors: door, horn, bell, hand brake | 1 | 6 | 6 | 6 |   | 6 | 6 | Measured on P1 |
| Supervisor board, 5 V standby |   |   |   |   |   | 4 | 4 | Typed on Inputs |

**Sheet: PoE**

| Cameras on the 54 V card |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Constant-power cameras, so each port current is solved from V54, the port path and the cable. Infrared can be on in any season (SR-09). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Camera | Model | Base W | Infrared W | Heater W | Cable m | Cable ohm | Port A, all on | Port W, all on | Card W, all on | Volts at camera | Port A, no heater | Port W, no heater | Card W, no heater | STATIC limit W | CLASS would reserve W |
| 1 Nose, left | EC-62 | 11.2 | 5.3 | 8 | 18 | 1.9206 | 0.4629 | 24.9116 | 24.9973 | 52.9257 | 0.3097 | 16.6842 | 16.7225 | 27 | 30 |
| 2 Nose, right | EC-62 | 11.2 | 5.3 | 8 | 18 | 1.9206 | 0.4629 | 24.9116 | 24.9973 | 52.9257 | 0.3097 | 16.6842 | 16.7225 | 27 | 30 |
| 3 Cab roof, forward | EC-62 | 11.2 | 5.3 | 8 | 14 | 1.4938 | 0.4612 | 24.8177 | 24.9028 | 53.1266 | 0.3089 | 16.6425 | 16.6807 | 27 | 30 |
| 4 Nose, thermal imager | TL-9 | 17.6 | 0 | 5.4 | 17 | 1.8139 | 0.4336 | 23.3411 | 23.4163 | 53.04 | 0.3304 | 17.798 | 17.8417 | 25 | 30 |
| 5 Cab side, left | EC-62 | 11.2 | 5.3 | 8 | 14 | 1.4938 | 0.4612 | 24.8177 | 24.9028 | 53.1266 | 0.3089 | 16.6425 | 16.6807 | 27 | 30 |
| 6 Long hood, rear | EC-62 | 11.2 | 5.3 | 8 | 24 | 2.5609 | 0.4656 | 25.0551 | 25.1418 | 52.6215 | 0.3109 | 16.7475 | 16.7861 | 27 | 30 |
| 7 Cab, control stand | IC-20 | 6.8 | 2.4 | 0 | 7 | 0.7469 | 0.171 | 9.2218 | 9.2335 | 53.8039 | 0.171 | 9.2218 | 9.2335 | 10 | 15.4 |
| 8 Cab, helper side | IC-20 | 6.8 | 2.4 | 0 | 9 | 0.9603 | 0.1711 | 9.2281 | 9.2398 | 53.7672 | 0.1711 | 9.2281 | 9.2398 | 10 | 15.4 |
| Total |   | 87.2 | 31.3 | 45.4 |   |   | 3.0895 | 166.305 | 166.832 |   | 2.2205 | 119.649 | 119.908 | 180 | 210.8 |
| 54 V card, watts available at V54 |   |   |   |   |   |   |   | 189 | 3.5 A card |   |   |   |   |   |   |
| Switch budget register |   |   |   |   |   |   |   | 185 | Above the sum of the port limits, below the card. Number for Kavita |   |   |   |   |   |   |
| Sum of the STATIC port limits |   |   |   |   |   |   |   | 180 | Must be no more than the budget register |   |   |   |   |   |   |
| CLASS default reservation, all eight |   |   |   |   |   |   |   | 210.8 | More than the card can give. In port order, the ports that do not fit stay dark |   |   |   |   |   |   |
| Cameras lost if the switch is left in CLASS |   |   |   |   |   |   |   | 2 | Running total by port number against the budget register |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Running total |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Port 1 | 30 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Port 2 | 60 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Port 3 | 90 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Port 4 | 120 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Port 5 | 150 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Port 6 | 180 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Port 7 | 195.4 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Port 8 | 210.8 |

**Sheet: States**

| Load by state |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Switches in blue say what is on. Temperature factor 1 uses hot silicon figures, 0 uses bench figures. Heaters-on cases keep hot figures, because the cabinet can be warm while the nose is freezing. |   |   |   |   |   |   |   |   |
|   | RUN, heaters on | RUN, no heaters | Step 1: display dimmed | Step 2: and card B off | Step 3: and card A off, or recharge hold | RIDE | DOWN | Note |
| Accelerator cards running | 2 | 2 | 2 | 1 | 0 | 0 | 0 | SR-07: card B (cameras 5 to 8) goes before card A |
| Camera heaters on | 1 | 0 | 1 | 1 | 1 | 0 | 0 |   |
| Display dimmed | 0 | 0 | 1 | 1 | 1 | 1 | 0 | SR-07 allows dimming. 14 W is still readable |
| Hot silicon factor | 1 | 1 | 1 | 1 | 1 | 0 | 0 |   |
| Cameras and 24 V on | 1 | 1 | 1 | 1 | 1 | 1 | 0 |   |
| Watts at the supply outputs |   |   |   |   |   |   |   |   |
| CPU module | 61.2646 | 61.2646 | 61.2646 | 53.9523 | 46.64 | 44 |   |   |
| Accelerator cards | 53.6919 | 53.6919 | 53.6919 | 26.9459 | 0.2 | 0.2 |   |   |
| Switch logic, crash memory, fans, spare | 20.3 | 20.3 | 20.3 | 20.3 | 20.3 | 20.3 |   |   |
| Carrier 3.3 V and 5 V items, at 12 V | 35 | 35 | 35 | 35 | 35 | 35 |   |   |
| 12 V total | 170.256 | 170.256 | 170.256 | 136.198 | 102.14 | 99.5 | 68 | DOWN: measured rail average, all boards |
| 12 V amps | 14.188 | 14.188 | 14.188 | 11.3499 | 8.5117 | 8.2917 | 5.6667 |   |
| 5 V auxiliary | 4 | 4 | 4 | 4 | 4 | 4 | 4 |   |
| 24 V | 32 | 32 | 20 | 20 | 20 | 20 | 0 |   |
| 54 V | 166.832 | 119.908 | 166.832 | 166.832 | 166.832 | 119.908 | 0 |   |
| All outputs | 373.088 | 326.164 | 361.088 | 327.03 | 292.972 | 243.408 | 72 |   |
| Short-time loads, RUN |   |   |   |   |   |   |   |   |
| All outputs with CPU boost, up to 28 s | 399.824 | 352.9 |   |   |   |   |   |   |
| Short-time rating at 70 °C baseplate or cooler | 440 | 440 |   |   |   |   |   |   |
| 12 V amps, every 10 ms peak at once | 25.8907 | 25.8907 |   |   |   |   |   |   |
| All outputs, every 10 ms peak at once | 515.52 | 468.597 |   |   |   |   |   | Above 110 percent for 10 ms. Within each card peak. Tested for in TS8-PSS-001 |
| Efficiency at this output power, by input voltage |   |   |   |   |   |   |   |   |
| At 43 V | 0.8763 | 0.8787 | 0.8769 | 0.8786 | 0.8793 | 0.8743 | 0.835 |   |
| At 50 V | 0.8858 | 0.8872 | 0.8862 | 0.8872 | 0.8874 | 0.8835 | 0.845 |   |
| At 74 V | 0.9005 | 0.9015 | 0.9008 | 0.9015 | 0.9012 | 0.8952 | 0.85 |   |
| At 100 V | 0.896 | 0.896 | 0.896 | 0.896 | 0.895 | 0.8881 | 0.835 | Straight-line between data sheet points. DOWN is below 100 W, shown at 100 W |

**Sheet: Input current**

| Input current against panel voltage, through the 62 ft cable |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Amps at the breaker. Terminal volts solved from panel volts, cable drop and efficiency (three passes, no circular reference). |   |   |   |   |   |   |   |
|   | RUN, heaters on | RUN, no heaters | Step 1: display dimmed | Step 2: and card B off | Step 3: and card A off | RIDE load |   |
| Output watts | 373.088 | 326.164 | 361.088 | 327.03 | 292.972 | 243.408 |   |
| Amps at 50 V panel | 9.061 | 7.825 | 8.7417 | 7.8475 | 6.9774 | 5.7684 | Over 8.0 A is outside M-310 3.2 |
| Terminal volts at 50 V panel | 46.717 | 47.1649 | 46.8327 | 47.1567 | 47.472 | 47.91 |   |
| Input watts at terminals, 50 V panel | 423.305 | 369.063 | 409.399 | 370.06 | 331.229 | 276.365 |   |
| Panel volts where current reaches 8 A | 55.4537 | 49.0922 | 53.801 | 49.2092 | 44.5471 | 37.6973 | Below 43 V terminals the efficiency is held at the 43 V figure |
| Panel volts where current reaches the shed point | 56.0591 | 49.6054 | 54.3871 | 49.7236 | 45.0381 | 38.1016 |   |
| Parked drain |   |   |   |   |   |   |   |
| Watts from the battery, asleep, hold-up kept charged | 2.9 |   |   |   |   |   |   |
| Ampere-hours a day | 1.0875 | Limit 2. Supervisor 0.8 W is inside the 1 W allowance |   |   |   |   |   |
| Ampere-hours a day without the sleep option | 4.125 | Why the order code ends in Z |   |   |   |   |   |
| Limits used on Setpoints |   |   |   |   |   |   |   |
| Highest steady current at 72 V panel, heaters on, A | 5.9478 |   | 69.845 | terminal volts |   |   |   |
| Most charge power that stays under ICL at 72 V panel, W | 111.505 |   |   |   |   |   |   |
| Working: terminal volts at 50 V panel |   |   |   |   |   |   |   |
| Pass 1 | 46.7212 | 47.1663 | 46.8361 | 47.1581 | 47.4721 | 47.9087 |   |
| Pass 2 | 46.717 | 47.1649 | 46.8327 | 47.1567 | 47.472 | 47.91 |   |
| Pass 3 | 46.717 | 47.1649 | 46.8327 | 47.1567 | 47.472 | 47.91 |   |
| Working: terminal volts at 8 A |   |   |   |   |   |   |   |
| Pass 1 | 52.648 | 45.9534 | 50.934 | 46.0767 | 41.2665 | 34.4391 |   |
| Pass 2 | 52.5516 | 46.21 | 50.9013 | 46.3266 | 41.6485 | 34.7987 |   |
| Pass 3 | 52.5551 | 46.1936 | 50.9024 | 46.3106 | 41.6485 | 34.7987 |   |
| Working: terminal volts at the shed point |   |   |   |   |   |   |   |
| Pass 1 | 53.3145 | 46.5351 | 51.5787 | 46.6599 | 41.7889 | 34.875 |   |
| Pass 2 | 53.1923 | 46.7574 | 51.5228 | 46.8752 | 42.1757 | 35.2392 |   |
| Pass 3 | 53.1968 | 46.7431 | 51.5248 | 46.8613 | 42.1757 | 35.2392 |   |
| Panel volts | RUN, heaters on | RUN, no heaters | Step 1: display dimmed | Step 2: and card B off | Step 3: and card A off | 8 A limit |   |
| 50 | 9.06 | 7.8247 | 8.741 | 7.8472 | 6.9773 | 8 |   |
| 51 | 8.841 | 7.6405 | 8.5311 | 7.6624 | 6.8157 | 8 |   |
| 52 | 8.6324 | 7.4648 | 8.3311 | 7.4861 | 6.6614 | 8 |   |
| 53 | 8.4334 | 7.2989 | 8.1408 | 7.3196 | 6.5167 | 8 |   |
| 54 | 8.2509 | 7.1439 | 7.9657 | 7.1641 | 6.3801 | 8 |   |
| 55 | 8.0765 | 6.9955 | 7.7981 | 7.0153 | 6.2492 | 8 |   |
| 56 | 7.9096 | 6.8533 | 7.6375 | 6.8726 | 6.1236 | 8 |   |
| 57 | 7.7495 | 6.7168 | 7.4836 | 6.7357 | 6.003 | 8 |   |
| 58 | 7.5959 | 6.5857 | 7.3359 | 6.6041 | 5.8871 | 8 |   |
| 60 | 7.3066 | 6.3384 | 7.0575 | 6.3561 | 5.6683 | 8 |   |
| 62 | 7.0387 | 6.1091 | 6.7996 | 6.1261 | 5.4652 | 8 |   |
| 64 | 6.7899 | 5.8958 | 6.5601 | 5.9122 | 5.2762 | 8 |   |
| 66 | 6.5581 | 5.6969 | 6.3368 | 5.7127 | 5.0997 | 8 |   |
| 68 | 6.3416 | 5.5109 | 6.1282 | 5.5261 | 4.9346 | 8 |   |
| 70 | 6.1389 | 5.3366 | 5.9329 | 5.3513 | 4.7797 | 8 |   |
| 72 | 5.9487 | 5.1728 | 5.7495 | 5.1871 | 4.6341 | 8 |   |
| 74 | 5.7697 | 5.0187 | 5.5769 | 5.0325 | 4.497 | 8 |   |
| 76 | 5.6011 | 4.8741 | 5.4143 | 4.8875 | 4.3691 | 8 |   |
| 78 | 5.4516 | 4.7456 | 5.2704 | 4.7586 | 4.2548 | 8 |   |
| 80 | 5.3105 | 4.624 | 5.1344 | 4.6366 | 4.1464 | 8 |   |
| 82 | 5.1767 | 4.5087 | 5.0054 | 4.521 | 4.0437 | 8 |   |

(1 chart on this sheet)

**Sheet: HoldUp**

| Stored energy: start attempt, shutdown and refill |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Order: ride the whole start attempt first, then still have the full shutdown in hand. Judged at end of life and -25 °C (SR-32). |   |   |   |   |   |   |   |
| What has to come out of the hold-up port |   |   |   |   |   |   |   |
| HX418 modules fitted | 3 | Order code 3B |   |   |   |   |   |
| RIDE load at the outputs, W | 243.408 |   |   |   |   |   |   |
| RIDE energy at the port: attempt plus recovery, J | 4005.64 |   |   |   |   |   |   |
| Extra while firmware reacts (RUN load for 0.2 s), J | 28.1914 |   |   |   |   |   |   |
| Start attempt, total at the port, J | 4033.84 |   |   |   |   |   |   |
| Shutdown load at the outputs, W | 72 |   |   |   |   |   |   |
| Shutdown energy at the port for 17.0 s, J | 1330.43 |   |   |   |   |   |   |
| Needed in all, J | 5364.27 |   |   |   |   |   |   |
| What three modules give, setting B |   |   |   |   |   |   |   |
| Capacitance, end of life, -25 °C, F | 9.12 |   |   |   |   |   |   |
| Usable from 41.4 V to 20 V, J | 5991.66 |   |   |   |   |   |   |
| Margin, J | 627.388 |   |   |   |   |   |   |
| Where HU\_LOW can sit |   |   |   |   |   |   |   |
| Lowest HU\_LOW that still finishes the shutdown, V | 26.3014 |   |   |   |   |   |   |
| Highest HU\_LOW that still finishes the start attempt, V | 28.7984 |   |   |   |   |   |   |
| Port volts at the end of a 15 s attempt, V | 28.7984 |   |   |   |   |   |   |
| Refill |   |   |   |   |   |   |   |
| Port volts needed at the start of an attempt, V | 40.1698 | Must be at or below the HU ready figure given to firmware |   |   |   |   |   |
| Energy from end of attempt to HU ready, J | 3697.72 |   |   |   |   |   |   |
| Energy used by one attempt, J | 4033.84 |   |   |   |   |   |   |
| Energy from empty to full, new modules, J | 10283.8 |   |   |   |   |   |   |
| Charge power needed between attempts, W | 33.6153 |   |   |   |   |   |   |
| Seconds to refill after an attempt at CHG\_W | 40.3384 |   |   |   |   |   |   |
| Seconds from empty to full at CHG\_W | 102.838 | SR-06 allows 300 s |   |   |   |   |   |
| Charge power needed from empty in five minutes, W | 34.2792 |   |   |   |   |   |   |
| Seconds to refill after an attempt at the 25 W factory default | 161.353 | The second attempt would start short |   |   |   |   |   |
| Charge power available under ICL, by panel voltage | Everything on, W | Cards held off, W | Everything on, s to ready | Cards held off, s to ready | From empty, all on, s | From empty, held, s |   |
| 50 | 0 | 32.9376 | not in time | 112.264 | not in time | 312.22 |   |
| 55 | 0 | 69.5575 | not in time | 53.1606 | not in time | 147.845 |   |
| 60 | 24.17 | 100 | 152.988 | 36.9772 | 425.476 | 102.838 | At 60 V with everything on it misses the 120 s |
| 64 | 53.2874 | 100 | 69.3919 | 36.9772 | 192.987 | 102.838 | Hence the recharge hold in firmware |
| 74 | 100 | 100 | 36.9772 | 36.9772 | 102.838 | 102.838 |   |
| Other builds, end of life, -25 °C | Modules | Charge V | Usable J | Margin J | Discharge limit W | Port W, first 0.2 s | Verdict |
| Two modules, setting B | 2 | 41.4 | 3994.44 | -1369.83 | 300 | 405.531 | No: short of energy or power |
| Three modules, setting B (this build) | 3 | 41.4 | 5991.66 | 627.388 | 450 | 405.531 | OK |
| Four modules, setting B | 4 | 41.4 | 7988.88 | 2624.61 | 600 | 405.531 | No: will not fit |
| Three modules, setting A | 3 | 48.6 | 8946.54 | 3582.27 | 450 | 405.531 | No: wall is above 65 °C |
| How long it lasts | Capacitance F | RIDE, s | DOWN, s | Start V | HU\_LOW V |   |   |
| New, 25 °C | 12 | 22.2304 | 25.2233 | 41.4 | 27 |   |   |
| End of life, -25 °C | 9.12 | 16.8695 | 19.1697 | 41.4 | 27 |   |   |
| End of life, -25 °C, from HU ready | 9.12 | 15.5991 | 19.1697 | 40.5 | 27 |   |   |
| Tolerances, for RIDE: 5% low, 41.0 V, HU\_LOW +0.3 V | 8.664 | 15.2143 | 19.113 | 41 | 27.3 |   |   |
| Tolerances, for DOWN: 5% low, HU\_LOW -0.3 V | 8.664 | 16.2845 | 17.3195 | 41.4 | 26.7 |   |   |
| Acceptance, new at 25 °C: 11.4 F, 41.0 V, HU\_LOW +0.3 V | 11.4 | 20.0525 | 25.1486 | 41 | 27.3 |   |   |
| Acceptance, new at 25 °C: 11.4 F, HU\_LOW -0.3 V | 11.4 | 20.7505 | 22.7888 | 41 | 26.7 |   |   |
| End of life, hot box, CPU up 6% | 9.6 | 17.5724 | 20.1787 | 41.4 | 27 |   |   |
| Needed |   | 15.14 | 17 |   |   |   |   |
| Heater time lost in three attempts, s |   | 45.42 | SR-08 allows 60 s in any 10 minutes |   |   |   |   |

**Sheet: Thermal**

| Cold wall temperature and derated output |   |   |   |   |   |
|---|---|---|---|---|---|
| Heat inside = 12 V and 5 V loads + supply losses + switch port path + capacitor leakage. Camera, display and sensor power leaves the box. |   |   |   |   |   |
|   | No heaters, 74 V | No heaters, 82 V | No heaters, 50 V | CPU and cards at their enforced limits, 50 V | Note |
| Panel volts | 74 | 82 | 50 | 50 |   |
| Outputs, W | 326.164 | 326.164 | 326.164 | 333.208 |   |
| 12 V and 5 V, W | 174.256 | 174.256 | 174.256 | 181.3 |   |
| Input amps | 5.0208 | 4.5078 | 7.8211 | 8.0011 |   |
| Terminal volts | 72.1809 | 80.3667 | 47.1663 | 47.1011 |   |
| Supply loss, W | 36.244 | 36.1124 | 42.7284 | 43.6512 |   |
| Heat inside, W | 211.209 | 211.078 | 217.694 | 225.66 |   |
| Cabinet air, °C | 55 | 55 | 55 | 55 |   |
| Cold wall, °C | 79.2891 | 79.2739 | 80.0348 | 80.9509 | Above 65 °C, so HX418 setting A is out |
| Rating at that wall temperature, W | 344.266 | 344.356 | 339.791 | 334.295 | Data sheet: use the lower of the two, not the product |
| Rating at that terminal voltage, W | 400 | 400 | 367.614 | 366.869 |   |
| Margin, W | 18.1014 | 18.1923 | 13.6272 | 1.087 |   |
| Boost for 28 s: outputs, W | 352.9 | 352.9 | 352.9 | 359.208 |   |
| Boost: 110 percent of rating, W | 378.692 | 378.792 | 373.771 | 367.724 |   |
| Heaters on: hottest wall that still gives the load, °C | 74.4853 |   |   |   |   |
| Heaters on: hottest cabinet air for that, °C | 49.5947 | Heaters only run below 5 °C outside, so this is safe. Firmware holds heaters off above 74 °C wall as a guard |   |   |   |

**Sheet: Rails**

| Voltage windows with every tolerance against us |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Set-point, regulation, ripple and a load step all added in the worst direction. |   |   |   |   |   |   |   |   |
| Arrangement | Set V | Droop V | Harness V | Lowest V | Highest V | Load needs, low | Load needs, high | Result |
| 12 V pair, share A, sense at the carrier (this build) | 12 | 0 | 0 | 11.46 | 12.54 | 11.4 | 12.6 | OK |
| 12 V pair, share A, no sense | 12 | 0 | 0.1424 | 11.3176 | 12.54 | 11.4 | 12.6 | Fails |
| 12 V pair, share D, 12.0 V | 12 | 0.3107 | 0.1424 | 11.0069 | 12.54 | 11.4 | 12.6 | Fails |
| 12 V pair, share D, trimmed to 12.4 V | 12.4 | 0.321 | 0.1424 | 11.3786 | 12.958 | 11.4 | 12.6 | Fails |
| 24 V at the supply | 24 | 0 | 0 | 22.92 | 25.08 | 20 | 30 | OK |
| 54 V at the switch port, this build | 54 | 0 | 0.1862 | 51.3838 | 56.43 | 50 | 57 | OK |
| 48 V card at its highest trim, at the port | 50.4 | 0 | 0.1862 | 47.9458 | 52.668 | 50 | 57 | Fails |
| Droop and harness drop are taken at the 10 ms peak current. With share code A the sense leads take out the harness drop. |   |   |   |   |   |   |   |   |

**Sheet: Efficiency**

| KR-400 efficiency, input terminals to outputs |   |   |   |   |
|---|---|---|---|---|
| Data sheet Issue 7, section 6, typical production figures with mixed cards. Hold-up charging is extra. |   |   |   |   |
| Input volts / output watts | 100 W | 200 W | 300 W | 400 W |
| 43 | 0.835 | 0.87 | 0.88 | 0.875 |
| 50 | 0.845 | 0.88 | 0.888 | 0.885 |
| 74 | 0.85 | 0.89 | 0.902 | 0.9 |
| 100 | 0.835 | 0.882 | 0.896 | 0.896 |

## TS8-PSS-001\_RevA\_Power\_Supply\_Specification.docx

[Open the file](output/TS8-PSS-001_RevA_Power_Supply_Specification.docx) · Word document, 419 KB

**TS-8 Power Supply Specification**

TS8-PSS-001, Revision A, issued for approval May 2026

| **Supplier**   | Harrod Power Conversion, Evansville, Indiana. Attention Robert Jacobs                      |
|----------------|--------------------------------------------------------------------------------------------|
| **Order code** | **KR400-72F-12.12.24.54-A-3B-Z**                                                           |
| **Quantity**   | Nine supplies, each with three HX418 modules matched to it and tested with it (27 modules) |
| **Basis**      | KR-400 data sheet KR400-DS Issue 7, February 2026                                          |
| **Customer**   | Beargrass Rail Electronics LLC, Louisville, Kentucky. Donna Williams holds the order       |

#### 1. What this supply is for

The TS-8 is a sealed, fanless computer that records eight cameras on a diesel road-switcher locomotive (GP38-2) and runs vision software on the same pictures. One KR-400 feeds the whole box from the locomotive battery circuit. The battery also cranks the engine, so its voltage collapses for up to 15 seconds at every start. Recording has to carry on through that on stored energy, then still have enough in hand to close its files and shut down.

Section 2 shows the arrangement. Sections 3 and 7 are what to build and what to load. Section 10 is what to test to. Please build every unit the same. No set-point is left at your discretion, and none is to ship at factory default unless section 7 gives the default as the value.

#### 2. Power block diagram, production unit

The diagram is Figure 1 on the next page.

Grounding, because it decides version F:

- **Input.** Both poles float. Neither 17P nor 17N may have any DC path to the case. The railway checks every locomotive with ground lamps and cuts out equipment that shows a ground.

- **12 V.** Our carrier bonds the 12 V return to the case. The case is bonded to the carbody.

- **24 V.** The display bonds its own negative to its case, so the 24 V return meets the carbody in the cab.

- **54 V.** The return stays floating. The Ethernet switch has no barrier of its own, so the 54 V card provides the 1500 V AC isolation the camera ports need.

#### 3. Order code

**KR400-72F-12.12.24.54-A-3B-Z**

| **Field**      | **Choice** | **Why**                                                                                                                                                                        |
|----------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Input**      | 72         | The panel runs from 50 to 82 V and can reach 110 V for 1 s. Version 48 stops at 75 V, and version 110 needs 66 V.                                                              |
| **Common**     | F          | The battery must not touch the case. Version G would ground battery negative.                                                                                                  |
| **Slots 1, 2** | 12.12      | 12 V needs 14.2 A steady, 16.4 A for up to 28 s and 25.9 A for 10 ms. One card gives 15 A and 20 A.                                                                            |
| **Slot 3**     | 24         | Cab display and sensors on field wiring, isolated from the recording rails.                                                                                                    |
| **Slot 4**     | 54         | Six cameras need at least 50 V at the switch port (IEEE 802.3 Type 2). The 48 V card cannot hold that with its tolerances, and its isolation is 500 V DC.                      |
| **Share**      | A          | The CPU module needs 11.4 to 12.6 V. Droop share and harness drop together would take it to 11.0 V. Share A also gives remote sense.                                           |
| **Hold-up**    | 3B         | Three modules are needed for the energy and the 406 W port load at transfer, and three is all that fits. The cold wall reaches about 80 °C, so setting A (65 °C) is ruled out. |
| **Sleep**      | Z          | The railway allows 2 ampere-hours a day when parked. Without sleep the supply alone would take 4.1.                                                                            |

(picture: Power block diagram: RFW panel through F1 to the KR-400, its four cards and 5 V auxiliary, three HX418 modules, the loads, and where each return is bonded)

*Figure 1. TS8-PWR, production. Harrod supplies the KR-400 and the three HX418 modules. The connection drawn between the hold-up port and the cards shows function only. F1 is kept from the prototype. Its surge diode D1 is not needed, because the KR-400 takes the surges itself.*

#### 4. Input

| **Item**               | **Requirement**                                                                                                                                                                                                                   |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Source**             | 32-cell lead-acid battery, 64 V nominal, charged at 74 V. 10 A two-pole breaker, then 62 ft of 14 AWG pair each way. Loop resistance 0.36 ohm hot                                                                                 |
| **Continuous range**   | 50 to 82 V at the panel. With 8 A flowing, 50 V at the panel is 47.1 V at your terminals                                                                                                                                          |
| **Continuous current** | Not more than 8.0 A at any voltage in that range. The supply throttles its charger at ICL. Our firmware sheds load to do the rest                                                                                                 |
| **Surge**              | 110 V for 1 s, working throughout                                                                                                                                                                                                 |
| **Transients**         | 1.5 kV peak, 50 µs, 100 ohm source, either polarity                                                                                                                                                                               |
| **Reverse connection** | Survives without damage                                                                                                                                                                                                           |
| **Inrush**             | Not more than 15 A peak, under 8 A within 20 ms                                                                                                                                                                                   |
| **Engine start**       | Falls to 27 V at the first instant, then swings between about 36 and 45.5 V while cranking, for up to 15 s. Up to three attempts, two minutes apart. The supply is to go to stored energy once and come back once in each attempt |
| **Parked**             | Asleep with the hold-up kept charged: not more than 3.0 W from the battery at 64 V with 0.8 W on 5 V                                                                                                                              |

(picture: Measured panel voltage during an engine start, with the transfer and return levels marked)

*Figure 2. Panel voltage in a cold-morning start on locomotive 2043, 2 April 2026, measured with no TS-8 connected. Across four starts the highest sample while cranking was 45.5 V.*

#### 5. Outputs

[TABLE]

- **12 V sense.** Harness W3 is 300 mm, 5.5 milliohm round trip with contacts. Bring out a sense pair. It lands at the carrier connector, and the 12 V window is judged there.

- **"Everything included"** means set-point accuracy, line and load regulation, ripple and noise, and a load step of up to 15 A on 12 V, all in the worst direction.

- **Short circuits.** Each output survives a continuous short. A short on 24 V must leave 12 V, 54 V and 5 V inside their windows.

##### Output power by state

| **State**                                      | **12 V** | **24 V** | **54 V** | **5 V** | **Total** | **Condition**                              |
|------------------------------------------------|----------|----------|----------|---------|-----------|--------------------------------------------|
| **Run, cold weather, camera heaters on**       | 170      | 32       | 167      | 4       | **373 W** | Baseplate 74 °C or below                   |
| **Run, hot weather, no heaters**               | 170      | 32       | 120      | 4       | **326 W** | Baseplate 80 °C, where the rating is 340 W |
| **Run, hot, every load at its enforced limit** | 177      | 32       | 120      | 4       | **333 W** | Baseplate 81 °C, where the rating is 334 W |
| **Riding on stored energy**                    | 100      | 20       | 120      | 4       | **243 W** | Up to 15.2 s                               |
| **Shutting down**                              | 68       | 0        | 0        | 4       | **72 W**  | 17 s                                       |
| **Asleep**                                     | 0        | 0        | 0        | 0.8     | **0.8 W** | Cards off, 5 V live                        |

A CPU boost adds 27 W to the first three rows for up to 28 s, which is inside the 110 percent short-time rating.

#### 6. Hold-up

When the input falls through VIN_XFER, the supply runs every output from the modules with no disturbance. Our firmware cuts the load from 373 W to 243 W within 200 ms. If the input returns, the supply goes back to it and recharges. If the port falls to HU_LOW first, we start a shutdown that cannot be stopped.

| **What it must do**                     | **At the port**             | **Basis**                                                                           |
|-----------------------------------------|-----------------------------|-------------------------------------------------------------------------------------|
| **Ride one 15 s start attempt**         | 4034 J                      | 243 W for 15.14 s, plus 0.2 s at full load, at 92 percent                           |
| **Then complete a shutdown**            | 1330 J                      | 72 W for 17.0 s, at 92 percent                                                      |
| **Needed in all**                       | **5364 J**                  |                                                                                     |
| **Available, three modules, setting B** | **5992 J**                  | 12 F new, 80 percent at ten years, 95 percent at −25 °C: 9.12 F from 41.4 V to 20 V |
| **Recharge between attempts**           | Back to 40.5 V within 120 s | Takes about 40 s at CHG_W with our load cut back                                    |
| **Charge from empty**                   | Full within 5 minutes       | 103 s at CHG_W                                                                      |
| **Discharge rate**                      | 406 W at transfer           | Three modules at 150 W each give 450 W                                              |

#### 7. Set-points

Load the value. Accept a unit only if it measures inside the limits. The limits are ours where the data sheet gives no tolerance, and all the sums above hold at their worst ends.

| **Set-point**    | **Value**      | **Accept**     | **Default** | **Reason for the value**                                                                                                                                                                            |
|------------------|----------------|----------------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **VIN_XFER**     | **46.0 V**     | 45.7 to 46.3   | 43.0        | Above the 45.5 V cranking peaks, so one start is one transfer. Below the 47.1 V left at the terminals with 50 V at the panel and 8 A. At 43.0 V it would switch back and forth all through a start. |
| **VIN_HYST**     | **3.5 V**      | 3.3 to 3.7     | 1.5         | More than the 2.9 V the cable drops when the load comes back, so it does not hunt. Returns by 49.5 V, so it always comes back at a 50 V panel.                                                      |
| **ICL**          | **7.8 A**      | 7.7 to 7.9     | 12.0        | Holds the charger under the railway's 8.0 A. Highest steady load current with the engine running is 5.9 A.                                                                                          |
| **CHG_W**        | **100 W**      | 90 to 110      | 25          | At least 34 W is needed to refill in two minutes and to fill from empty in five. Up to 111 W still fits under ICL at 72 V with everything on.                                                       |
| **HU_LOW**       | **27.0 V**     | 26.7 to 27.3   | 30.0        | Below 26.3 V the shutdown would not finish. Above 28.8 V a 15 s start would not finish. Both at ten years and −25 °C.                                                                               |
| **V12 (pair)**   | **12.00 V**    | 11.82 to 12.18 | 12.0        | Centre of the CPU module window. Only 11.94 to 12.06 V works with every tolerance against us.                                                                                                       |
| **V24**          | **24.0 V**     | 23.64 to 24.36 | 24.0        | Centre of the display's 20 to 30 V range.                                                                                                                                                           |
| **V54**          | **54.0 V**     | 53.19 to 54.81 | 54.0        | Never under 50 V at a camera port or over 57 V anywhere. The usable range is 52.6 to 54.5 V.                                                                                                        |
| **V48**          | **Not fitted** |                |             | No 48 V card on this build.                                                                                                                                                                         |
| **T_12**         | **100 ms**     | 80 to 150      | 0           | CPU module needs 5 V valid for 50 ms before 12 V.                                                                                                                                                   |
| **T_24**         | **500 ms**     | 450 to 600     | 0           | After 12 V has settled, so the cards do not all start at once.                                                                                                                                      |
| **T_PoE**        | **1000 ms**    | 900 to 1150    | 0           | After 24 V. Applies to the 54 V card. Our switch keeps its ports off until about 9 s.                                                                                                               |
| **T_POK**        | **200 ms**     | 150 to 300     | 20          | CPU module wants power good no sooner than 100 ms after 12 V is in range.                                                                                                                           |
| **Charge volts** | **41.4 V**     | 41.0 to 41.6   | By code     | Setting B, fixed by the order code.                                                                                                                                                                 |

V12, V24 and V54 limits are static: accuracy plus line and load regulation.

#### 8. Signals and sequence

| **Signal**      | **How we use it**                                                                                                                                                                                                               |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **INPUT_LOST**  | Within 1 ms of transfer. Our firmware cuts load on it                                                                                                                                                                           |
| **INPUT_LIMIT** | Up whenever input current is at ICL. The charger goes to zero first. Outputs are never cut back                                                                                                                                 |
| **HU_LOW**      | Port at 27.0 V, falling. Starts our shutdown                                                                                                                                                                                    |
| **PWR_OK**      | Rises T_POK after 12 V is in regulation. Falls at least 2 ms before 12 V leaves regulation (your data sheet gives 3 ms)                                                                                                         |
| **PMBus**       | Input volts and amps at the terminals, output volts and amps, baseplate temperature, hold-up volts, enable for each card, sleep command. Input amps within ±1 percent at 8 A, because we hold the breaker limit on that reading |

Order at power-up: 5 V auxiliary, 12 V, power good, 24 V, 54 V. On waking from sleep the 5 V is already live, and our supervisor enables the cards in the same order over PMBus.

#### 9. Environment and mounting

| **Item**                | **Requirement**                                                                                                                                              |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Baseplate**           | −25 to +85 °C working. About 80 °C in the hottest case, 81 °C with every load at its limit. HX418 modules bolt to the same wall and see the same temperature |
| **Storage**             | −40 to +85 °C, unpowered, modules discharged                                                                                                                 |
| **Shock and vibration** | IEC 61373 Category 1, Class B                                                                                                                                |
| **Altitude**            | To 2,000 m                                                                                                                                                   |
| **Life**                | 10 years at 5,500 hours a year with no internal replacement                                                                                                  |
| **Space**               | KR-400 case 210 x 150 x 48 mm. Three HX418, 180 x 62 x 70 mm, standing on edge beside it                                                                     |
| **Weight**              | 2.3 kg and 3 x 0.85 kg, 4.85 kg the set                                                                                                                      |

#### 10. Acceptance limits

Baseplate at 25 °C unless stated. "Source lead" means 0.36 ohm in series with the test supply. "Run load" is 12 V 170 W, 24 V 32 W, 54 V 167 W, 5 V 4 W (373 W). "Hot load" is the same with 12 V at 179 W and 54 V at 120 W (335 W). "Ride load" is 12 V 100 W, 24 V 20 W, 54 V 120 W, 5 V 4 W (244 W). Test each supply with its own three modules.

[TABLE]

| **No.** | **First unit only** | **Condition**                                             | **Limit**                            |
|---------|---------------------|-----------------------------------------------------------|--------------------------------------|
| **24**  | Surge               | 110 V for 1 s, run load                                   | Outputs in window                    |
| **25**  | Transient           | 1.5 kV, 50 µs, 100 ohm, both polarities, five each        | Outputs in window, no damage         |
| **26**  | Reverse input       | 82 V reversed, 5 minutes                                  | No damage. Passes test 6 after       |
| **27**  | Cold                | −25 °C soak, start at 50 V terminals, then tests 8 and 18 | Starts. Test 18 gives 19.0 s or more |

The hold-up times are for new modules at room temperature. A set that passes will still ride 15.2 s and shut down in 17.0 s after ten years at −25 °C.

#### 11. Where your data sheet is silent

None of these should need a call. Build to the right-hand column. If any of it cannot be met, please tell Donna before you accept the order, because it changes our design.

| **Point**                                   | **What we have taken**                                                                                                                                                                                  |
|---------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **10 ms peak of the whole supply**          | Each card has a 10 ms rating and ours are all inside it. Added together they reach 516 W, above the 440 W short-time figure. We take it that the card ratings hold together for 10 ms. Test 9 proves it |
| **Set-point and PMBus tolerance**           | Section 7 limits, and ±1 percent on PMBus readings                                                                                                                                                      |
| **5 V auxiliary tolerance**                 | ±5 percent                                                                                                                                                                                              |
| **Charger while asleep**                    | Keep the hold-up charged in sleep if the unit can. If it cannot, recharge on waking is acceptable                                                                                                       |
| **Hold-up port and isolation**              | HX418 terminals are insulated from the case. No path through the port may ground either input pole                                                                                                      |
| **Vibration, altitude, storage**            | Section 9 applies. A statement of compliance is enough                                                                                                                                                  |
| **Connectors, logic levels, PMBus address** | KR-400 standard. Send the interface sheet with the order acknowledgement                                                                                                                                |

#### 12. What ships with each unit

A test record with serial numbers of the supply and its three modules, the measured figure for every line in section 10, a printout of all locked set-points, and the order code on the label. A change to any card or set-point after potting is a new unit, so any departure from this document needs our written agreement first.

|                              | **Name**       | **Signature** | **Date** |
|------------------------------|----------------|---------------|----------|
| **Prepared by**              |                |               |          |
| **Approved, Beargrass Rail** | Bonnie Bradley |               |          |
| **Accepted, Harrod**         | Robert Jacobs  |               |          |
