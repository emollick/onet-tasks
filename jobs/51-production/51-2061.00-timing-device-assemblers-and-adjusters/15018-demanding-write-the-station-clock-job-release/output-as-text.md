# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Job\_Release\_PO\_2604-117.xlsx

[Open the file](output/Job_Release_PO_2604-117.xlsx) · Excel workbook, 751 KB

**Sheet: Read first**

| Job release, PO 2604-117. 16 station clocks, Yuba &amp; Emigrant Railway |   |
|---|---|
| Islais Creek Time &amp; Signal Co. to WI-07 rev 9. Issue 1, 16 April 2026. Goes with the letter of the same date. |   |
| Where the job stands |   |
| Truck 1, Fri 15 May 2026 | 13 clocks: 01 to 10, 12, 15 and 16. Clocks 03 and 06 are on it only if the oak boards are cleared by Fri 8 May (hold 1). |
| Truck 2, Fri 12 June 2026 | 3 clocks: 11, 13 and 14. All upper line, installed 23 and 24 June. Clock 11 is ready from Fri 5 June. The later date needs the railway's written agreement (hold 2). |
| 30 seconds | 14 clocks hold it on the setting visits as issued. Clocks 13 and 14 hold it only until 2 March 2027 unless a visit is added (hold 3). |
| Holds. Nothing on hold is built until the railway answers the letter |   |
| Hold 1. Clocks 03, 06 | DO NOT strip, clean, file or open the box of old brass hands. The luminous fill is of an age to be radium. Box stays shut and labelled until a licensed survey. Boards stay wrapped until the same survey clears them. Both clocks are released with our stock hands, H-24-3, not the old ones. |
| Hold 2. Clocks 11, 13, 14 | Not enough IM-7-X movements. 3 free, 6 needed. The 3 free go to 01 and 10, because the lower line opens first. The other three clocks are built when their parts are in and the second shipment is agreed in writing (PO B2). |
| Hold 3. Clocks 13, 14 | Emigrant Summit goes 154 days with no setting. No controller we make holds 30 seconds that long. Released with compensated controllers and one added setting visit, 30 Dec 2026 to 2 Mar 2027. |
| Buy on Friday 17 April 2026 |   |
| 3 x IM-7-X | For 11 and 13. In Fri 29 May. |
| 2 x TC-2T | For 13 and 14. In Fri 5 June. If this order waits a week, both clocks miss the 19 June date the upper line needs. |
| 1 x BR-1 | For 13. In Fri 1 May. |
| Who uses which sheet |   |
| Signal gang | Release (one line per clock), then Install steps, then Pictures. |
| Our bench and stores | Release, Bench steps, Pictures, Parts list, Ship dates. |
| Mason, to check | Error summary, Every gap, Controller choice, Rate curves, Drift, Daily temps, Agent temps, Readings, Arbor stacks, Hand unbalance, Line current. The sums are live. Change a yellow cell on Error summary and the error follows through to the Release. |
| What I assumed |   |
| Error figure | Taken at the moment the minute hand steps, against true Pacific time. Between steps a minute-impulse hand stands still. |
| Last year's weather | Stands for this year's, same day or same month (WI-07). |
| Agent sheets | Average and daily swing. A day that swings from H to L costs the same as its average plus (H - L) squared over 8. The five logged stations gave 0.126 to 0.131 of (H - L) squared where this uses 0.125. |
| Cold snaps, agent sheets | The sheets do not show how the days differ inside a month. If I allow for that from the "lowest all month" column, 15 goes from 25.2 to 29.4 s, 16 from 23.6 to 28.2 s and 05 from 18.4 to 19.1 s. All still inside 30. Put 1 in the yellow cell on Agent temps to see it. |
| Logger holes | One reading missing at Port Yuba (3 Oct), three days at Lake Siding (9 to 12 Aug). Filled from the same hour on days either side. No effect on any setting here. |
| Controller 0620 | Not used. Its rate moved 5.1 ppm between the two ambient steps. The others moved less than 0.1. |
| Clock 02 | Counterpoise fitted though the logger never went under freezing. Its lowest was 0.4 C, and without the counterpoise the hand is over the cold rating. |
| Clocks 12, 14, 16 | Long-arbor movement with a 10 mm spacer, because 14 medium arbors are needed and 11 are free. It needs 50 mm clear behind the dial. The drawings do not give the depth of the dial A wall case, so the bench measures it before building. |
| Printing | Print Read first to Ship dates for the field. The sheets behind them are long and meant for the screen. |
| Not in the stock count | Cases, glass, wire, ferrules, fuses, cells and set keys are not on the 15 April count. Stores to confirm before 8 May. Clocks 03, 04 and 06 need a set key at the desk, and the inspector needs one. |
| Catch-up after storage | The manual does not say how long the hands may run by themselves at first switch-on. The bench times it on the 72 hour run and writes it on each tag. |
| Holidays | Memorial Day (25 May) and Juneteenth (19 June) are not counted as working days. |
| Released by (bench lead):  \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_      Date:  \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |

**Sheet: Release**

| Release. One line per clock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trim, jumpers and hands are set at our bench. In the field check them, do not change them. Orange lines are on hold, see Read first. "Each face" means twice on a two-face clock. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CLOCK |   |   | CONTROLLER AND SETTINGS |   |   |   |   |   |   |   |   |   |   | WHAT IS BUILT IN |   |
| Clock | Station | Where | Faces, dial | Controller | Serial | Firm-ware | Trim code | J2 pulse | J3 | J4 | J5 day-light | J6 | Daylight time | Picture | Movement |
| 01 | Port Yuba | Platform 1, post | 2 faces, dial C, 36 in | TC-2 | 0628 | 2.1 | -4 | B, 2 s | ON | ON | ON | OFF | Sets itself | B4 | IM-7-X |
| 02 | Port Yuba | Concourse, east wall | 1 face, dial A, 24 in | TC-2 | 0617 | 2.1 | 1 | A, 1 s | ON | ON | ON | OFF | Sets itself | B1 | IM-3-M |
| 03 | Port Yuba | Dispatcher's office | 1 face, dial D, 24 in | TC-2 | 0618 | 1.8 | 11 | A, 1 s | ON | ON | OFF | OFF | By set key, 1 Nov 2026 and 14 Mar 2027. Install steps, part 4 | B5 | IM-3-X |
| 04 | Port Yuba | Crew room | 1 face, dial A, 24 in | TC-2 | 0614 | 1.8 | -3 | A, 1 s | ON | ON | OFF | OFF | By set key, 1 Nov 2026 and 14 Mar 2027. Install steps, part 4 | B1 | IM-3-M |
| 05 | Smartsville Jct | Platform, post | 2 faces, dial B, 24 in | TC-2 | 0615 | 2.1 | 23 | A, 1 s | ON | ON | ON | OFF | Sets itself | B3 | IM-3-M |
| 06 | Smartsville Jct | Waiting room | 1 face, dial D, 24 in | TC-2 | 0622 | 1.8 | -7 | A, 1 s | ON | ON | OFF | OFF | By set key, 1 Nov 2026 and 14 Mar 2027. Install steps, part 4 | B5 | IM-3-X |
| 07 | Bridgeport Canyon | Platform, post | 2 faces, dial B, 24 in | TC-2T | T-0207 | 2.1 | 0 | A, 1 s | ON | ON | ON | OFF | Sets itself | B3 | IM-3-M |
| 08 | Bridgeport Canyon | Shelter, trackside | 1 face, dial A, 24 in | TC-2T | T-0208 | 2.1 | 0 | A, 1 s | ON | ON | ON | OFF | Sets itself | B1 | IM-3-M |
| 09 | Washington Bar | Platform, post | 2 faces, dial B, 24 in | TC-2 | 0621 | 2.1 | -11 | A, 1 s | ON | ON | ON | OFF | Sets itself | B3 | IM-3-M |
| 10 | Washington Bar | Depot front | 1 face, dial C, 36 in | TC-2 | 0611 | 2.1 | 15 | B, 2 s | ON | ON | ON | OFF | Sets itself | B4 | IM-7-X |
| 11 | Lake Siding | Platform end wall | 1 face, dial C, 36 in | TC-2T | T-0211 | 2.1 | 0 | B, 2 s | ON | ON | ON | OFF | Sets itself | B4 | IM-7-X |
| 12 | Lake Siding | Lodge lobby | 1 face, dial A, 24 in | TC-2 | 0631 | 2.1 | 12 | A, 1 s | ON | ON | ON | OFF | Sets itself | B2 | IM-3-L |
| 13 | Emigrant Summit | Snowshed platform, post | 2 faces, dial C, 36 in | TC-2T | T- on order | 2.1 | 0 | B, 2 s | ON | ON | ON | OFF | Sets itself | B4 | IM-7-X |
| 14 | Emigrant Summit | Waiting room | 1 face, dial A, 24 in | TC-2T | T- on order | 2.1 | 0 | A, 1 s | ON | ON | ON | OFF | Sets itself | B2 | IM-3-L |
| 15 | Sardine Valley | Platform, post | 2 faces, dial B, 24 in | TC-2 | 0624 | 2.1 | 24 | A, 1 s | ON | ON | ON | OFF | Sets itself | B3 | IM-3-M |
| 16 | Sardine Valley | Freight house front | 1 face, dial A, 24 in | TC-2 | 0612 | 2.1 | -1 | A, 1 s | ON | ON | ON | OFF | Sets itself | B2 | IM-3-L |

… (more columns in the original file)

**Sheet: Install steps**

| Install steps for the signal gang |   |
|---|---|
| Use with the Release line for your clock and the Pictures sheet. You need a GPS watch, the set key, ferrules and a phone camera. |   |
| 1. Hang and wire |   |
| 1 | Lock off the 120 V feed and prove it dead. It stays off until part 2. |
| 2 | Check the clock number on the tag, and the controller serial against the Release. One controller belongs to one clock. They are not interchangeable. |
| 3 | Do not touch the hands, the trim or the encoder. Photograph the jumpers and check them against the Release: J2, J3, J4, J5, J6. |
| 4 | 36 in dials (01, 10, 11, 13) weigh 14.2 kg each. Two people to lift. On the double-face posts the controller goes in the post behind the hand hole. |
| 5 | Do not seal the drain at the bottom of the case. The case breathes through it. |
| 6 | Wire the minute line as the picture named on the Release: W1, W2 or W3. 18 AWG, 30 m at most. Ferrule on every stranded end. Tug each one. |
| 7 | Two-face clocks: T1 goes with T1 and T2 with T2. If one movement is reversed, the two faces will not step together. |
| 8 | Clocks 01 and 13: both movements run off the line repeater, BR-1, on the rail beside the TC-2. They draw 76 mA and the TC-2 gives 60. The BR-1 has its own supply. Connect it as its label says. |
| 9 | 120 V line to L, neutral to N, case earth to G. Do not put a meter across L1 and L2 while a pulse is out. The controller reads it as a fault. |
| 2. Start it |   |
| 10 | Each movement moves the hands one minute per pulse, and the pulses alternate: one kind for even minutes, the other for odd. If the first pulse is the wrong kind the hands do not move and the clock is a minute slow. Steps 11 to 13 prevent that. |
| 11 | Look in the index window at the back of each movement. The clock left our bench with hands at 12:00. 24 in clocks: the dot SHOWS at 12:00. 36 in clocks (01, 10, 11, 13): the dot does NOT show at 12:00. It is the other way round on purpose. |
| 12 | If a hand was knocked in transit, check it against this table. If hands and dot disagree, or two faces do not read the same, stop. Do not power up and do not push the hand round. The minute hand has to be lifted off and re-fitted with the arbor held from behind. |
|   | 24 in clocks (IM-3):   dot showing = hands on an EVEN minute.   No dot = hands on an ODD minute. |
|   | 36 in clocks (IM-7):   dot showing = hands on an ODD minute.   No dot = hands on an EVEN minute. |
| 13 | Switch on while the GPS watch is in the same kind of minute as the hands show. Hands at 12:00 are even, so switch on between, say, 10:42:05 and 10:42:50. The next pulse is then for 10:43, odd, and the hands step. |
| 14 | The controller may now run the hands forward by itself, one step every two seconds, to catch up the time it was off. Let it finish. The tag on the clock says whether to expect this, and how long it can take. |
| 15 | Bring the hands to the right minute with the set key. One turn right is one step. Hold right to run forward. Hold left to stop. |
| 16 | At the start of a minute on the GPS watch, press the key in. That zeros the seconds. Check the hands show that minute. If not, step them. |
| 17 | Watch three minutes go by. Every face must step every minute, within a second of the watch. Then look in the index window and check the dot against the table once more. |
| 18 | Photograph the face, the watch and the index window. Write down the time. Seal the case. |
| 3. At every setting visit |   |
| 19 | Outside set key only. Step the hands to the right minute, press in at the start of a minute, watch two steps. Note how many seconds it was off before you set it. Send us that figure for the first three visits and we can check our curves. |
| 20 | Keep to the dates. The error on the Release is for the gap as scheduled. Each extra week adds about 2 s on a compensated controller (07, 08, 11, 13, 14) and up to 5 s on the others. After the last visit on the schedule, keep the same spacing. |
| 21 | Clocks 13 and 14: one more setting between 30 December 2026 and 2 March 2027, best in the last week of January, if the Superintendent agrees it. |
| 4. Daylight time |   |
| 22 | 13 clocks change themselves: 1 November 2026 and 14 March 2027, 2:00 am. Do nothing. |
| 23 | Clocks 03, 04 (dispatcher) and 06 (agent) are changed by key. Their controllers carry the pre-2007 dates, so J5 is OFF. Leave it OFF. If nobody is there at 2:00 am, do it on arrival. |
| 24 | Sunday 14 March 2027, forward one hour: hold the key right for 60 steps. Check the hour and the minute. Do not press in. |
| 25 | Sunday 1 November 2026, back one hour: at 2:00 am hold left until it is 2:00 again by the new time, then let go. Or run forward 11 hours, 660 steps. Check the minute. Do not press in unless you have a GPS watch. |
| 5. After a power cut |   |
| 26 | Do nothing. The controller keeps time on its cell for up to 60 days and steps the hands back to the right time when power returns. |

**Sheet: Bench steps**

| Bench steps, our shop |   |
|---|---|
| Build from the Release line and the picture it names. Nothing on hold is built. |   |
| Before any build |   |
| 1 | Customer hands, shoe box under bench 2: leave shut. Bag the box, label it "Suspect radium. Do not open." Keep people and food away from it. The bench it was opened on is out of use until surveyed: no brushing, blowing, vacuuming or wiping. Wash hands if you have touched it. |
| 2 | Oak boards, rack E-4: leave wrapped until the same survey clears them. |
| 3 | Clocks 12, 14, 16: measure the wall case behind the dial. The movement with its spacer and gasket takes 49.9 mm at worst. If there is not room, stop and tell the bench lead. These three are not installed until late June, so an IM-3-M can be bought in three weeks. |
| Controllers |   |
| 4 | Load the trim on the Release whatever the register holds now. 0612, 0615, 0618, 0622, 0624 and 0628 still have an old code in them. Hold S1, turn the encoder, release S1. Wait a full 32 s frame. Hold S1 and read it back. |
| 5 | TC-2T: leave at 0. Check the display says 0 and the firmware is 2.1. The two on order get the same check, then their serials go on the Release. |
| 6 | Set the memory to Pacific time and date. Set J2 to J6 as the Release. J5 OFF on 0614, 0618 and 0622 only. |
| 7 | Do not use 0620. Tag it for a re-run. 0625, 0627 and 0630 are spare after this job. 0627 and 0630 (firmware 1.8) can only go where someone has a key every day. |
| Build |   |
| 8 | Stack in the order in the picture. Arbor marks: IM-3-M two grooves, IM-3-L and IM-7-L three grooves, IM-3-X and IM-7-X plain. No IM-7-L on this job: the hour hand would clear the raised numerals by only 2.6 mm at worst, and we need 3.0. |
| 9 | Dial B is opal acrylic. Nut finger tight plus a quarter turn, no more. It crazes. Hands for dial B are white on the back. |
| 10 | CP-1 goes on the tail of every minute hand on 02, 05, 07, 08, 09, 14, 15 and 16. Two M3 screws. 12 in all. They come separately, not with the hands. |
| 11 | Put each movement in the right state before pressing on hands at 12:00. IM-3: last pulse T1 positive, dot showing. IM-7: last pulse T1 positive, dot NOT showing. Hold the arbor from behind. |
| 12 | Turn the hands through 12 hours by key. Check the hour hand over the screws or numerals, and the cap nut to the glass. |
| 13 | 72 hour run, all faces stepping together. During it take the mains off one clock for 13 hours and time the catch-up. The manual does not say whether the controller leaves out whole turns of 12 hours. If it does not, a clock stored 40 days could run for a day or more when switched on. Write on every … |
| 14 | After the run, bring the hands to 12:00, check the dot, and take the mains off in that same minute. Tag the clock: number, serial, trim, "hands 12:00". |

**Sheet: Pictures**

- Pictures. Wiring W1 to W3, builds B1 to B5
- The Release names the picture for each clock.

**Sheet: Parts list**

| Parts list for the job, against free stock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stock counted 15 April 2026. Free = on hand less reserved. Nothing is taken from another job's reserve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part | Description | Unit | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 |
| IM-3-S | Movement, short arbor | ea |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IM-3-M | Movement, medium arbor | ea |   | 1 |   | 1 | 2 |   | 2 | 1 | 2 |   |   |   |   |
| IM-3-L | Movement, long arbor | ea |   |   |   |   |   |   |   |   |   |   |   | 1 |   |
| IM-3-X | Movement, extra long arbor | ea |   |   | 1 |   |   | 1 |   |   |   |   |   |   |   |
| IM-7-L | Movement, high torque, long arbor | ea |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IM-7-X | Movement, high torque, extra long arbor | ea | 2 |   |   |   |   |   |   |   |   | 1 | 1 |   | 2 |
| TC-2 | Controller, see bench log (0620 not fit to use) | ea | 1 | 1 | 1 | 1 | 1 | 1 |   |   | 1 | 1 |   | 1 |   |
| TC-2T | Controller, compensated | ea |   |   |   |   |   |   | 1 | 1 |   |   | 1 |   | 1 |
| BR-1 | Line repeater | ea | 1 |   |   |   |   |   |   |   |   |   |   |   | 1 |
| SP-2 | Spacer plate 2 mm | ea |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SP-4 | Spacer plate 4 mm | ea | 4 |   |   |   |   |   |   |   |   | 2 | 2 |   | 4 |
| SP-6 | Spacer plate 6 mm | ea |   |   | 1 |   |   | 1 |   |   |   |   |   |   |   |
| SP-10 | Spacer plate 10 mm | ea |   |   |   |   |   |   |   |   |   |   |   | 1 |   |
| H-24-3 | Hands, 24 in dial, bored IM-3 | pair |   | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 2 |   |   | 1 |   |
| H-36-7 | Hands, 36 in dial, bored IM-7 | pair | 2 |   |   |   |   |   |   |   |   | 1 | 1 |   | 2 |
| CP-1 | Counterpoise with screws | ea |   | 1 |   |   | 2 |   | 2 | 1 | 2 |   |   |   |   |
| DL-A | Dial A, finished | ea |   | 1 |   | 1 |   |   |   | 1 |   |   |   | 1 |   |
| DL-B | Dial B, finished | ea |   |   |   |   | 2 |   | 2 |   | 2 |   |   |   |   |
| DL-C | Dial C, finished | ea | 2 |   |   |   |   |   |   |   |   | 1 | 1 |   | 2 |
| G-15 | Gasket, 1.5 clamped | ea |   | 1 |   | 1 | 4 |   | 4 | 1 | 4 |   |   | 1 |   |
| G-20 | Gasket, 2.0 clamped | ea | 2 |   |   |   |   |   |   |   |   | 1 | 1 |   | 2 |
| NW-3 | Nut, washer, cap nut set, IM-3 | set |   | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 2 |   |   | 1 |   |
| NW-7 | Nut, washer, cap nut set, IM-7 | set | 2 |   |   |   |   |   |   |   |   | 1 | 1 |   | 2 |
| From the railway, already here: 2 oak boards (03, 06). The 2 pair of old brass hands are not used and are not to be opened. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IM-3-M: 14 faces could take it, 11 are free. 12, 14 and 16 take IM-3-L with SP-10 instead, so nothing is bought and nothing waits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IM-7-X: the 3 free go to 01 (two faces) and 10 (one), because the lower line opens on 23 May. 11 and 13 wait for the 3 on order. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BR-1: the 1 free goes to 01. The 1 on order goes to 13. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-2T: the 3 in stock go to 07, 08 and 11. The 2 on order go to 13 and 14. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nothing to spare in IM-3-M, dial A, dial C or H-36-7 hands. A broken dial C is 8 weeks. Handle them accordingly. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-2 left over: 0620 (not fit to use), 0625, 0627 and 0630. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not on the stock count, so not checked: cases, glass, 18 AWG wire, ferrules, rail, fuses, cells and set keys. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Ship dates**

| Ship date for every clock |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Last part in, plus 5 working days for the build and the 72 hour run (WI-07). Nothing leaves before the PO date, Fri 15 May 2026. |   |   |   |   |   |   |   |   |   |
| Clock | Station | Install date | Waits for | Last part in | Ready at dock | PO date | Leaves our dock | Truck | Condition |
| 01 | Port Yuba | 2026-05-19 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 02 | Port Yuba | 2026-05-19 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 03 | Port Yuba | 2026-05-19 | Boards cleared by Fri 8 May | 2026-05-08 | 2026-05-15 | 2026-05-15 | 2026-05-15 | 1 | Hold 1. If the boards are cleared later, 5 working days after that. |
| 04 | Port Yuba | 2026-05-19 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 05 | Smartsville Jct | 2026-05-20 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 06 | Smartsville Jct | 2026-05-20 | Boards cleared by Fri 8 May | 2026-05-08 | 2026-05-15 | 2026-05-15 | 2026-05-15 | 1 | Hold 1. As 03. |
| 07 | Bridgeport Canyon | 2026-05-21 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 08 | Bridgeport Canyon | 2026-05-21 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 09 | Washington Bar | 2026-05-21 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 10 | Washington Bar | 2026-05-21 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 11 | Lake Siding | 2026-06-23 | IM-7-X | 2026-05-29 | 2026-06-05 | 2026-05-15 | 2026-06-12 | 2 | Hold 2. Ready 5 June. Held a week so one truck takes all three. |
| 12 | Lake Siding | 2026-06-23 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 13 | Emigrant Summit | 2026-06-24 | IM-7-X, BR-1, TC-2T | 2026-06-05 | 2026-06-12 | 2026-05-15 | 2026-06-12 | 2 | Holds 2 and 3. |
| 14 | Emigrant Summit | 2026-06-24 | TC-2T | 2026-06-05 | 2026-06-12 | 2026-05-15 | 2026-06-12 | 2 | Holds 2 and 3. |
| 15 | Sardine Valley | 2026-06-25 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| 16 | Sardine Valley | 2026-06-25 | Nothing, all in stock | in stock | by 15 May | 2026-05-15 | 2026-05-15 | 1 | Released. |
| Holidays left out: |   | 2026-05-25 | 2026-06-19 |   |   |   |   |   |   |
| Upper line clocks are wanted in hand by Fri 19 June. Truck 2 is a week inside that. |   |   |   |   |   |   |   |   |   |
| If the TC-2T order goes in a week late (24 April), parts come 12 June and five working days runs to Mon 22 June. Too late. |   |   |   |   |   |   |   |   |   |
| Why 01 and 10 before 11 and 13: lower line opens 23 May, upper line 27 June. |   |   |   |   |   |   |   |   |   |

**Sheet: Error summary**

| Error summary. Largest error for every clock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are the choices. Change a serial or a trim and everything follows. Error = drift since setting + 1.0 ppm the bad way + 2 s. Sums on Drift. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clock | Station | Temps from | Controller | Trim code | Type | Largest error, s | On | Drift by then, s (+ fast) | Runs | Last set | Next setting | Days in gap | Within 30 s? | If trim one lower | At this trim |
| 01 | Port Yuba | PYB | 0628 | -4 | TC-2 | 15.5012 | 2027-01-19 | -10.4772 | slow | 2026-12-15 | 2027-01-19 | 35 | Yes | 18.3851 | 15.5012 |
| 02 | Port Yuba | PYB | 0617 | 1 | TC-2 | 15.8673 | 2026-08-18 | 10.8433 | fast | 2026-07-14 | 2026-08-18 | 35 | Yes | 17.8207 | 15.8673 |
| 03 | Port Yuba | HEAT | 0618 | 11 | TC-2 | 5.2426 | 2026-08-18 | 0.2186 | fast | 2026-07-14 | 2026-08-18 | 35 | Yes | 7.6893 | 5.2426 |
| 04 | Port Yuba | HEAT | 0614 | -3 | TC-2 | 5.6791 | 2026-08-18 | 0.6551 | fast | 2026-07-14 | 2026-08-18 | 35 | Yes | 7.2528 | 5.6791 |
| 05 | Smartsville Jct | SMJ | 0615 | 23 | TC-2 | 18.3924 | 2026-08-19 | 13.3684 | fast | 2026-07-15 | 2026-08-19 | 35 | Yes | 20.3792 | 18.3924 |
| 06 | Smartsville Jct | HEAT | 0622 | -7 | TC-2 | 5.7326 | 2026-08-19 | -0.7086 | slow | 2026-07-15 | 2026-08-19 | 35 | Yes | 8.6166 | 5.7326 |
| 07 | Bridgeport Canyon | BPC | T-0207 | 0 | TC-2T | 25.5872 | 2026-08-20 | 15.7248 | either way | 2026-05-21 | 2026-08-20 | 91 | Yes | book | book |
| 08 | Bridgeport Canyon | BPC | T-0208 | 0 | TC-2T | 25.5872 | 2026-08-20 | 15.7248 | either way | 2026-05-21 | 2026-08-20 | 91 | Yes | book | book |
| 09 | Washington Bar | WBR | 0621 | -11 | TC-2 | 24.7711 | 2026-09-23 | 19.1423 | fast | 2026-08-12 | 2026-09-23 | 42 | Yes | 26.3429 | 24.7711 |
| 10 | Washington Bar | WBR | 0611 | 15 | TC-2 | 25.9481 | 2026-09-23 | 20.3193 | fast | 2026-08-12 | 2026-09-23 | 42 | Yes | 27.4847 | 25.9481 |
| 11 | Lake Siding | LSP | T-0211 | 0 | TC-2T | 18.848 | 2027-03-11 | 11.232 | either way | 2027-01-05 | 2027-03-11 | 65 | Yes | book | book |
| 12 | Lake Siding | HEAT | 0631 | 12 | TC-2 | 8.5512 | 2027-03-11 | 0.9352 | fast | 2027-01-05 | 2027-03-11 | 65 | Yes | 12.0366 | 8.5512 |
| 13 | Emigrant Summit | EMS | T- on order | 0 | TC-2T | 41.9168 | 2027-04-17 | 26.6112 | either way | 2026-11-14 | 2027-04-17 | 154 | No | book | book |
| 14 | Emigrant Summit | EMS | T- on order | 0 | TC-2T | 41.9168 | 2027-04-17 | 26.6112 | either way | 2026-11-14 | 2027-04-17 | 154 | No | book | book |
| 15 | Sardine Valley | SDV | 0624 | 24 | TC-2 | 25.2192 | 2026-08-27 | 20.1952 | fast | 2026-07-23 | 2026-08-27 | 35 | Yes | 27.566 | 25.2192 |
| 16 | Sardine Valley | SDV | 0612 | -1 | TC-2 | 23.6309 | 2027-01-21 | -18.6069 | slow | 2026-12-17 | 2027-01-21 | 35 | Yes | 26.5148 | 23.6309 |
| Clocks 13 and 14 again, with a setting visit added on Fri 29 January 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13, 14 added visit | Emigrant Summit | EMS | T- on order | 0 | TC-2T | 22.2176 | 2027-04-17 | 13.4784 | either way | 2027-01-29 | 2027-04-17 | 78 | Yes | book | book |
| The last three columns show that the trim is the best whole number: one lower and one higher are both worse. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clocks 13 and 14 pass 30 s on 3 March 2027 and reach 41.9 s by 17 April 2027 if nobody sets them. The compensated controller stays inside 30 s for 108 days: 2 s + 108 x 0.259 s = 30.0 s. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| So the added visit must be no more than 108 days after 14 November (2 March) and no more than 108 days before 17 April (30 December). On 29 January the gaps are 76 and 78 days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Emigrant Summit with the best ordinary TC-2 (0612, trim +7) would be 53.8 s on the visits as issued, and no better than 48 s with the winter visit. A compensated controller is needed either way. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 30 s test is on the error at each day's end. A TC-2T is taken at its book limit, 2.0 ppm, in the bad direction, plus the same allowances. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Every gap**

| Largest error in every gap between settings, seconds |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each station's gaps in order, with the largest error reached in each. Nothing over 30 except Emigrant Summit's winter gap. |   |   |   |   |   |   |   |
| Station | Set on | Next setting | Days | Clock 01 | Clock 02 | Clock 03 | Clock 04 |
| Port Yuba | 2026-05-19 | 2026-06-16 | 28 | 12.6119 | 14.1484 | 4.5941 | 4.9433 |
| Port Yuba | 2026-06-16 | 2026-07-14 | 28 | 12.1697 | 13.9361 | 4.5941 | 4.9433 |
| Port Yuba | 2026-07-14 | 2026-08-18 | 35 | 13.5627 | 15.8673 | 5.2426 | 5.6791 |
| Port Yuba | 2026-08-18 | 2026-09-15 | 28 | 12.1627 | 13.8249 | 4.5941 | 4.9433 |
| Port Yuba | 2026-09-15 | 2026-10-13 | 28 | 12.2862 | 13.5303 | 4.5941 | 4.9433 |
| Port Yuba | 2026-10-13 | 2026-11-17 | 35 | 9.3819 | 10.4531 | 5.2426 | 5.6791 |
| Port Yuba | 2026-11-17 | 2026-12-15 | 28 | 7.1344 | 6.6143 | 4.5941 | 4.9433 |
| Port Yuba | 2026-12-15 | 2027-01-19 | 35 | 15.5012 | 14.9368 | 5.2426 | 5.6791 |
| Port Yuba | 2027-01-19 | 2027-02-16 | 28 | 13.9092 | 13.4828 | 4.5941 | 4.9433 |
| Port Yuba | 2027-02-16 | 2027-03-16 | 28 | 7.5534 | 6.9991 | 4.5941 | 4.9433 |
| Port Yuba | 2027-03-16 | 2027-04-20 | 35 | 9.3979 | 10.4125 | 5.2426 | 5.6791 |
| Port Yuba | 2027-04-20 | 2027-05-18 | 28 | 12.1514 | 13.3184 | 4.5941 | 4.9433 |
| Station | Set on | Next setting | Days | Clock 05 | Clock 06 |   |   |
| Smartsville Jct | 2026-05-20 | 2026-06-17 | 28 | 15.3562 | 4.9861 |   |   |
| Smartsville Jct | 2026-06-17 | 2026-07-15 | 28 | 15.4602 | 4.9861 |   |   |
| Smartsville Jct | 2026-07-15 | 2026-08-19 | 35 | 18.3924 | 5.7326 |   |   |
| Smartsville Jct | 2026-08-19 | 2026-09-16 | 28 | 15.6946 | 4.9861 |   |   |
| Smartsville Jct | 2026-09-16 | 2026-10-14 | 28 | 14.7872 | 4.9861 |   |   |
| Smartsville Jct | 2026-10-14 | 2026-11-18 | 35 | 10.1968 | 5.7326 |   |   |
| Smartsville Jct | 2026-11-18 | 2026-12-16 | 28 | 10.2878 | 4.9861 |   |   |
| Smartsville Jct | 2026-12-16 | 2027-01-20 | 35 | 17.4952 | 5.7326 |   |   |
| Smartsville Jct | 2027-01-20 | 2027-02-17 | 28 | 11.5711 | 4.9861 |   |   |
| Smartsville Jct | 2027-02-17 | 2027-03-17 | 28 | 6.6994 | 4.9861 |   |   |
| Smartsville Jct | 2027-03-17 | 2027-04-21 | 35 | 8.9505 | 5.7326 |   |   |
| Smartsville Jct | 2027-04-21 | 2027-05-19 | 28 | 12.9183 | 4.9861 |   |   |
| Station | Set on | Next setting | Days | Clock 07 | Clock 08 |   |   |
| Bridgeport Canyon | 2026-05-21 | 2026-08-20 | 91 | 25.5872 | 25.5872 |   |   |
| Bridgeport Canyon | 2026-08-20 | 2026-11-19 | 91 | 25.5872 | 25.5872 |   |   |
| Bridgeport Canyon | 2026-11-19 | 2027-02-18 | 91 | 25.5872 | 25.5872 |   |   |
| Bridgeport Canyon | 2027-02-18 | 2027-05-20 | 91 | 25.5872 | 25.5872 |   |   |
| Station | Set on | Next setting | Days | Clock 09 | Clock 10 |   |   |
| Washington Bar | 2026-05-21 | 2026-07-01 | 41 | 22.7388 | 23.6833 |   |   |
| Washington Bar | 2026-07-01 | 2026-08-12 | 42 | 24.5439 | 25.865 |   |   |
| Washington Bar | 2026-08-12 | 2026-09-23 | 42 | 24.7711 | 25.9481 |   |   |
| Washington Bar | 2026-09-23 | 2026-11-04 | 42 | 17.4908 | 17.7436 |   |   |
| Washington Bar | 2026-11-04 | 2026-12-16 | 42 | 8.5746 | 9.1542 |   |   |
| Washington Bar | 2026-12-16 | 2027-01-27 | 42 | 22.8278 | 23.9807 |   |   |
| Washington Bar | 2027-01-27 | 2027-03-10 | 42 | 22.8822 | 24.024 |   |   |
| Washington Bar | 2027-03-10 | 2027-04-21 | 42 | 9.4638 | 9.1971 |   |   |
| Washington Bar | 2027-04-21 | 2027-06-02 | 42 | 23.5738 | 24.3212 |   |   |
| Station | Set on | Next setting | Days | Clock 11 | Clock 12 |   |   |
| Lake Siding | 2026-06-23 | 2026-07-21 | 28 | 9.2576 | 4.8221 |   |   |
| Lake Siding | 2026-07-21 | 2026-08-25 | 35 | 11.072 | 5.5276 |   |   |
| Lake Siding | 2026-08-25 | 2026-09-22 | 28 | 9.2576 | 4.8221 |   |   |
| Lake Siding | 2026-09-22 | 2026-10-20 | 28 | 9.2576 | 4.8221 |   |   |
| Lake Siding | 2026-10-20 | 2026-11-12 | 23 | 7.9616 | 4.3181 |   |   |
| Lake Siding | 2026-11-12 | 2026-12-10 | 28 | 9.2576 | 4.8221 |   |   |
| Lake Siding | 2026-12-10 | 2027-01-05 | 26 | 8.7392 | 4.6205 |   |   |
| Lake Siding | 2027-01-05 | 2027-03-11 | 65 | 18.848 | 8.5512 |   |   |
| Lake Siding | 2027-03-11 | 2027-04-15 | 35 | 11.072 | 5.5276 |   |   |
| Lake Siding | 2027-04-15 | 2027-05-13 | 28 | 9.2576 | 4.8221 |   |   |
| Lake Siding | 2027-05-13 | 2027-06-10 | 28 | 9.2576 | 4.8221 |   |   |
| Station | Set on | Next setting | Days | Clock 13 | Clock 14 |   |   |
| Emigrant Summit | 2026-06-24 | 2026-07-22 | 28 | 9.2576 | 9.2576 |   |   |
| Emigrant Summit | 2026-07-22 | 2026-08-26 | 35 | 11.072 | 11.072 |   |   |
| Emigrant Summit | 2026-08-26 | 2026-09-23 | 28 | 9.2576 | 9.2576 |   |   |
| Emigrant Summit | 2026-09-23 | 2026-10-21 | 28 | 9.2576 | 9.2576 |   |   |

… (27 more rows in the original file)

**Sheet: Controller choice**

| Which controller goes where, and why |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Largest error in the year, s, with the best trim for that place under it. Every unit tried in every place, every whole trim code. Green is chosen. Figures worked outside this file; to test one, put it on Error summary. |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Firm-ware | Clocks 01, 02<br>Port Yuba | Clocks 03, 04<br>Port Yuba<br>heated | Clocks 05<br>Smartsville Jct | Clocks 06<br>Smartsville Jct<br>heated | Clocks 07, 08<br>Bridgeport Canyon | Clocks 09, 10<br>Washington Bar | Clocks 11<br>Lake Siding | Clocks 12<br>Lake Siding<br>heated | Clocks 13, 14<br>Emigrant Summit | Clocks 15, 16<br>Sardine Valley | Use |
| 0611 | 2.1 | 14.2<br>(+12) | 6.0<br>(+8) | 12.9<br>(+13) | 6.0<br>(+8) | 49.5<br>(+15) | 25.9<br>(+15) | 48.3<br>(+27) | 9.4<br>(+8) | 69.3<br>(+32) | 31.9<br>(+22) | Clock 10. |
| 0612 | 2.1 | 9.9<br>(-9) | 5.3<br>(-12) | 10.3<br>(-8) | 5.3<br>(-12) | 34.3<br>(-6) | 18.2<br>(-7) | 37.6<br>(+2) | 8.1<br>(-12) | 53.8<br>(+7) | 23.6<br>(-1) | Clock 16. |
| 0614 | 1.8 | 9.9<br>(0) | 5.7<br>(-3) | 10.7<br>(0) | 5.7<br>(-3) | 35.3<br>(+2) | 18.4<br>(+2) | 38.1<br>(+11) | 8.8<br>(-3) | 55.0<br>(+16) | 23.8<br>(+8) | Clock 04. Old daylight table, so only where someone has a key every day. |
| 0615 | 2.1 | 18.4<br>(+22) | 5.3<br>(+17) | 18.4<br>(+23) | 5.3<br>(+17) | 64.5<br>(+25) | 32.1<br>(+25) | 53.9<br>(+39) | 8.1<br>(+17) | 77.6<br>(+46) | 38.4<br>(+33) | Clock 05. |
| 0617 | 2.1 | 15.9<br>(+1) | 5.3<br>(-4) | 16.7<br>(+1) | 5.3<br>(-4) | 58.0<br>(+4) | 29.1<br>(+4) | 49.3<br>(+16) | 8.0<br>(-4) | 70.8<br>(+22) | 34.2<br>(+11) | Clock 02. |
| 0618 | 1.8 | 15.7<br>(+16) | 5.2<br>(+11) | 16.1<br>(+16) | 5.2<br>(+11) | 57.7<br>(+18) | 28.9<br>(+18) | 49.7<br>(+31) | 8.0<br>(+11) | 71.6<br>(+37) | 34.2<br>(+26) | Clock 03. Old daylight table, so only where someone has a key every day. |
| 0620 | 2.1 | 13.0<br>(+4) | 5.1<br>(0) | 11.6<br>(+5) | 5.1<br>(0) | 43.9<br>(+7) | 23.2<br>(+7) | 46.7<br>(+18) | 7.8<br>(0) | 67.9<br>(+24) | 29.9<br>(+14) | NOT USED. Moved 5.1 ppm between ambient steps. Re-run first. |
| 0621 | 2.1 | 13.6<br>(-13) | 5.2<br>(-18) | 12.4<br>(-13) | 5.2<br>(-18) | 46.2<br>(-11) | 24.8<br>(-11) | 45.1<br>(0) | 7.9<br>(-18) | 66.1<br>(+6) | 31.1<br>(-4) | Clock 09. |
| 0622 | 1.8 | 18.4<br>(-2) | 5.7<br>(-7) | 18.4<br>(-1) | 5.7<br>(-7) | 63.6<br>(+1) | 31.7<br>(+1) | 53.5<br>(+15) | 8.9<br>(-7) | 77.4<br>(+22) | 37.1<br>(+9) | Clock 06. Old daylight table, so only where someone has a key every day. |
| 0624 | 2.1 | 11.3<br>(+15) | 5.6<br>(+12) | 10.2<br>(+16) | 5.6<br>(+12) | 35.6<br>(+18) | 21.0<br>(+17) | 40.4<br>(+27) | 8.6<br>(+12) | 59.6<br>(+33) | 25.2<br>(+24) | Clock 15. |
| 0625 | 2.1 | 20.2<br>(+11) | 5.7<br>(+6) | 21.1<br>(+11) | 5.7<br>(+6) | 67.0<br>(+14) | 33.4<br>(+14) | 56.1<br>(+28) | 8.9<br>(+6) | 78.1<br>(+35) | 39.5<br>(+22) | Spare. |
| 0627 | 1.8 | 13.7<br>(+23) | 6.1<br>(+19) | 12.8<br>(+24) | 6.1<br>(+19) | 49.2<br>(+26) | 26.0<br>(+26) | 47.1<br>(+37) | 9.7<br>(+19) | 67.1<br>(+43) | 31.9<br>(+33) | Spare. Old daylight table. |
| 0628 | 2.1 | 15.5<br>(-4) | 6.3<br>(-8) | 14.4<br>(-3) | 6.3<br>(-8) | 52.5<br>(-1) | 26.9<br>(-1) | 48.9<br>(+11) | 10.0<br>(-8) | 71.3<br>(+17) | 33.6<br>(+6) | Clock 01. |
| 0630 | 1.8 | 17.1<br>(+4) | 6.2<br>(0) | 16.1<br>(+5) | 6.2<br>(0) | 58.2<br>(+7) | 29.1<br>(+7) | 50.4<br>(+20) | 9.8<br>(0) | 73.5<br>(+26) | 35.4<br>(+15) | Spare. Old daylight table. |
| 0631 | 2.1 | 24.0<br>(+17) | 5.5<br>(+12) | 24.5<br>(+18) | 5.5<br>(+12) | 79.0<br>(+21) | 38.2<br>(+21) | 61.1<br>(+37) | 8.6<br>(+12) | 87.8<br>(+45) | 44.2<br>(+30) | Clock 12. |
| TC-2T | 2.1 | 11.1<br>(0) | 11.1<br>(0) | 11.1<br>(0) | 11.1<br>(0) | 25.6<br>(0) | 12.9<br>(0) | 18.8<br>(0) | 18.8<br>(0) | 41.9<br>(0) | 11.1<br>(0) | 3 in stock to 07, 08, 11. 2 to buy for 13, 14. |
| 1. Red is over 30 s. Grey is ruled out: 0620 is not steady, and firmware 1.8 changes on the pre-2007 daylight dates, so it can only go where someone has a key every day (03, 04, 06). |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. 07, 08 and 11: every TC-2 is over 30 s. They take the three TC-2T in stock. 07 and 08 come first because the lower line opens first. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. 15 and 16: only 0612 and 0624 have firmware 2.1 and hold 30 s, so they go there. 0611 and 0621 are the next best, and 09 and 10 are the next hardest places. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. 01, 02, 05 and 12 take 0628, 0617, 0615 and 0631. All have room to spare. 0631, the poorest in the cold, goes in the heated lobby. 0625 is left over. |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Count for the 13 clocks that must change themselves: 9 steady TC-2 with firmware 2.1 plus 3 TC-2T is 12. The two TC-2T on order for 13 and 14 cover the gap. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Rate curves**

| Rate curve of each controller, corrected |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight counter values from the bench log. Positive ppm is fast. Curve: rate = F0 - k x (T - T0) squared. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One trim code, ppm |   | 0.9537 | one cycle in a 32 s frame of 32 x 32 768 cycles |   |   |   |   |   |   |   |   |   |   |   |   |
| CTR-1 reads high by, ppm |   | 1.92 | report BMS-26-0388. Run 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| CTR-2 reads high by, ppm |   | -0.85 | report BMS-26-0389. Run 2. Minus is low |   |   |   |   |   |   |   |   |   |   |   |   |
| Aging and bench error, ppm |   | 1 | WI-07 |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting, s |   | 2 | WI-07 |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-2T book limit, ppm |   | 2 | TC-2 manual, part 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Firm-ware | Run | Test point | Trim as found | A ambient | B cold | C hot | D ambient | A, ppm | B, ppm | C, ppm | D, ppm | Temp A, C | Temp B, C | Temp C, C |
| 0611 | 2.1 | 1 | TP3 | 0 | 32767.8 | 32767.4 | 32767.4 | 32767.8 | -6.8028 | -19.254 | -20.8501 | -6.7845 | 24.8 | 5.3 | 44.7 |
| 0612 | 2.1 | 1 | TP5 | 14 | 1 | 1 | 1 | 1 | 10.7792 | 3.4389 | -8.0814 | 10.8092 | 24.8 | 5.3 | 44.7 |
| 0614 | 1.8 | 1 | TP3 | 0 | 32768.1 | 32767.9 | 32767.5 | 32768.1 | 2.5844 | -5.1304 | -15.6956 | 2.6546 | 24.8 | 5.3 | 44.7 |
| 0615 | 2.1 | 1 | TP3 | -9 | 32767.6 | 32767 | 32767.2 | 32767.6 | -15.0273 | -31.0826 | -25.8855 | -15.0242 | 24.8 | 5.3 | 44.7 |
| 0617 | 2.1 | 1 | TP5 | 0 | 1 | 1 | 1 | 1 | 4.64 | -9.3399 | -7.22 | 4.65 | 24.8 | 5.3 | 44.7 |
| 0618 | 1.8 | 1 | TP5 | 22 | 1 | 1 | 1 | 1 | -9.5907 | -23.4708 | -22.3608 | -9.6107 | 24.8 | 5.3 | 44.7 |
| 0620 | 2.1 | 1 | TP3 | 17 | 32768 | 32767.7 | 32767.5 | 32768.1 | -2.6097 | -11.0783 | -18.311 | 2.5173 | 24.8 | 5.3 | 44.7 |
| 0621 | 2.1 | 1 | TP3 | 0 | 32768.6 | 32768.3 | 32768.2 | 32768.6 | 17.5777 | 5.8681 | 2.9628 | 17.596 | 24.8 | 5.3 | 44.7 |
| 0622 | 1.8 | 2 | TP3 | 12 | 32768.2 | 32767.7 | 32767.9 | 32768.2 | 7.7775 | -9.1292 | -3.1722 | 7.7989 | 25.2 | 4.6 | 45.3 |
| 0624 | 2.1 | 2 | TP3 | 11 | 32767.6 | 32767.3 | 32767 | 32767.6 | -11.6897 | -21.0586 | -30.3878 | -11.6195 | 25.2 | 4.6 | 45.3 |
| 0625 | 2.1 | 2 | TP5 | -16 | 1 | 1 | 1 | 1 | -3.8308 | -22.0498 | -13.0904 | -3.7808 | 25.2 | 4.6 | 45.3 |
| 0627 | 1.8 | 2 | TP3 | 0 | 32767.4 | 32767 | 32766.9 | 32767.4 | -17.3263 | -30.4641 | -32.6278 | -17.3141 | 25.2 | 4.6 | 45.3 |
| 0628 | 2.1 | 2 | TP5 | 10 | 1 | 1 | 1 | 1 | 8.8236 | -5.6367 | -4.9367 | 8.7836 | 25.2 | 4.6 | 45.3 |
| 0630 | 1.8 | 2 | TP5 | 0 | 1 | 1 | 1 | 1 | 1.39 | -14.0598 | -11.1999 | 1.39 | 25.2 | 4.6 | 45.3 |
| 0631 | 2.1 | 2 | TP3 | 0 | 32767.7 | 32767 | 32767.5 | 32767.7 | -8.9614 | -30.2016 | -15.8431 | -8.9767 | 25.2 | 4.6 | 45.3 |
| 1. Counter. CTR-1 shows 19.2 Hz too much on 10 MHz, so every rate taken with it is 1.92 ppm too fast, and that comes off. CTR-2 shows 8.5 Hz too little, so 0.85 ppm goes back on. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. The correction is the same for period. A counter that reads frequency high reads period short by the same part, and a short period also looks like a fast clock. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Test point. TP3 is ahead of the trim gate and shows the bare crystal. TP5 is after it and has the trim as found in it. That trim is taken back out of the TP5 rates only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Ambient is the average of steps A and D. The curve goes exactly through the three temperatures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Every k comes out between 0.033 and 0.035, next to the book figure of 0.034, except 0620. That is the check that notes 1 to 3 are right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. The rate at 25 C after trim is deliberately a little fast on the outdoor clocks. Cold and heat both slow the crystal, and the trim is set for the year, not for the bench. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Arbor stacks**

| Arbor stack for each dial, worst case |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mm from datum M, the front of the movement. Every tolerance added straight, the bad way (40-000 note 6). Green is used. Red fails. |   |   |   |   |   |   |   |   |   |   |   |   |
| Dials |   |   |   |   |   |   |   |   |   |   |   |   |
| Dial | Rear gasket | +/- | Plate | +/- | Front gasket | +/- | Swept height | +/- | To glass | +/- | Between dial backs, and source |   |
| A | 1.5 | 0.3 | 3 | 0.2 | 0 | 0 | 0 | 0 | 33 | 1 | one face only. 40-210 |   |
| B | 1.5 | 0.3 | 6 | 0.3 | 1.5 | 0.3 | 5 | 0.3 | 30 | 1 | 96 +/-1. 40-210 | 96 |
| C | 2 | 0.3 | 8 | 0.3 | 0 | 0 | 14 | 0.5 | 45 | 1.5 | 141 +/-1. 40-230, 40-235 | 141 |
| D | 0 | 0 | 19.05 | 0.7937 | 0 | 0 | 0 | 0 | 31.75 | 1.5875 | one face only. Sketch, 2 Apr, in inches |   |
| Arbors, each +/- 0.3 (40-300). Spacers +/- 0.1 each (40-000 note 8) |   |   |   |   |   |   |   |   |   |   |   |   |
| Movement | Thread end LT | Hour hand HH | Cap nut MT | Depth max |   |   |   |   |   |   |   |   |
| IM-3-S | 10 | 14 | 24 | 38 |   |   |   |   |   |   |   |   |
| IM-3-M | 16 | 20 | 30 | 38 |   |   |   |   |   |   |   |   |
| IM-3-L | 24 | 28 | 38 | 38 |   |   |   |   |   |   |   |   |
| IM-3-X | 34 | 38 | 48 | 38 |   |   |   |   |   |   |   |   |
| IM-7-L | 24 | 28 | 42 | 58 |   |   |   |   |   |   |   |   |
| IM-7-X | 36 | 40 | 54 | 58 |   |   |   |   |   |   |   |   |
| Needed at worst: thread 5.0 past the last clamped part, hour hand 3.0 over what it sweeps, cap nut 5.0 to the glass, 2.0 between back-to-back movements. |   |   |   |   |   |   |   |   |   |   |   |   |
| Dial and faces | Movement | Spacers, mm | How many | Parts | Thread out, need 5.0 | Hour hand clear, need 3.0 | Cap nut to glass, need 5.0 | Back to back, need 2.0 | Passes? | Used | Remark |   |
| A, 1 face | IM-3-S | 0 | 0 | none | 4.7 | 8.7 | 11.7 | n/a | No |   | Thread 0.3 short |   |
| A, 1 face | IM-3-M | 0 | 0 | none | 10.7 | 14.7 | 5.7 | n/a | Yes | 02, 04, 08 | Build B1. Uses 3 of the 11 free |   |
| A, 1 face | IM-3-L | 0 | 0 | none | 18.7 | 22.7 | -2.3 | n/a | No |   | Too close to the glass |   |
| A, 1 face | IM-3-L | 10 | 1 | 1 x SP-10 | 8.6 | 12.6 | 7.6 | n/a | Yes | 12, 14, 16 | Build B2. From stock, because IM-3-M runs out |   |
| B, 2 faces | IM-3-S | 0 | 0 | none | -0.2 | 0.3 | 11.6 | 15.4 | No |   |   |   |
| B, 2 faces | IM-3-M | 0 | 0 | none | 5.8 | 6.3 | 5.6 | 15.4 | Yes | 05, 07, 09, 15 | Build B3. 8 of the 11 free |   |
| B, 2 faces | IM-3-L | 8 | 2 | 2 x SP-4 | 5.6 | 6.1 | 5.4 | -1 | No |   | Movements touch back to back |   |
| C, 2 faces | IM-7-L | 0 | 0 | none | 13.1 | 2.6 | 10.6 | 19.4 | No |   | Hour hand too close to raised numerals |   |
| C, 2 faces | IM-7-X | 0 | 0 | none | 25.1 | 14.6 | -1.4 | 19.4 | No |   | Too close to the glass |   |
| C, 2 faces | IM-7-X | 6 | 1 | 1 x SP-6 | 19 | 8.5 | 4.5 | 7.2 | No |   | Too close to the glass |   |
| C, 2 faces | IM-7-X | 8 | 2 | 2 x SP-4 | 16.9 | 6.4 | 6.4 | 3 | Yes | 01, 13 | Build B4. The only stack that passes with two faces |   |
| C, 2 faces | IM-7-X | 10 | 1 | 1 x SP-10 | 15 | 4.5 | 8.5 | -0.8 | No |   | Movements touch back to back |   |
| C, 1 face | IM-7-X | 8 | 2 | 2 x SP-4 | 16.9 | 6.4 | 6.4 | n/a | Yes | 10, 11 | Build B4. Same as 01 and 13 |   |
| D, 1 face | IM-3-L | 0 | 0 | none | 3.8563 | 7.8563 | 10.1188 | n/a | No |   | Arbor too short for the oak |   |
| D, 1 face | IM-3-X | 0 | 0 | none | 13.8562 | 17.8562 | 0.1187 | n/a | No |   | Too close to the glass |   |
| D, 1 face | IM-3-X | 4 | 1 | 1 x SP-4 | 9.7563 | 13.7562 | 4.0187 | n/a | No |   | Too close to the glass |   |
| D, 1 face | IM-3-X | 6 | 1 | 1 x SP-6 | 7.7563 | 11.7562 | 6.0187 | n/a | Yes | 03, 06 | Build B5 |   |
| D, 1 face | IM-3-X | 10 | 1 | 1 x SP-10 | 3.7563 | 7.7563 | 10.0188 | n/a | No |   | Not enough thread |   |
| D, 1 face | IM-7-L | 0 | 0 | none | 3.8563 | 7.8563 | 6.1188 | n/a | No |   | The stronger movement: arbor too short |   |
| D, 1 face | IM-7-X | 10 | 1 | 1 x SP-10 | 5.7563 | 9.7563 | 4.0187 | n/a | No |   | Too close to the glass |   |
| D, 1 face | IM-7-X | 12 | 2 | SP-10, SP-2 | 3.6563 | 7.6563 | 5.9187 | n/a | No |   | Not enough thread. No IM-7 fits dial D |   |
| Not more than two spacer plates in a stack. On dial A the gasket goes between the spacer and the dial. |   |   |   |   |   |   |   |   |   |   |   |   |

… (7 more sheets in the original file: Hand unbalance, Line current, Visits, Agent temps, Daily temps, Drift, Readings)

## Letter\_PO\_2604-117.docx

[Open the file](output/Letter_PO_2604-117.docx) · Word document, 39 KB

**Islais Creek Time & Signal Co.**

San Francisco, California

16 April 2026, for your desk Tuesday 21 April

Denise Jimenez, Superintendent, Signals & Communications  
Yuba & Emigrant Railway, 1 Depot Street, Port Yuba, California  
cc: Scott Barnes, Mason Schultz

**PO 2604-117, 16 station clocks: three answers needed by the end of Tuesday 21 April**

Dear Ms. Jimenez,

Thirteen of the 16 clocks can leave our dock on Friday 15 May as you ordered. Three points cannot go as the PO says, and I will not build past them until you answer. The job release goes with this letter.

| **Point**                                | **What I recommend**                                                                                                         | **Your answer**                                |
|------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| **1. Old brass hands,** clocks 03 and 06 | Do not strip them. They very likely carry radium. Fit our own black hands and have the old ones surveyed by a licensed firm. | Agree to our hands and to the survey           |
| **2. Clocks 11, 13 and 14**              | Leave our dock Friday 12 June, not 15 May.                                                                                   | Agree to two shipments                         |
| **3. Emigrant Summit,** clocks 13 and 14 | Add one setting visit in the winter, best in the last week of January 2027.                                                  | Agree to the visit, or accept up to 42 seconds |

Without an answer, 03, 06, 11, 13 and 14 stay on hold. The other 11 get built, but B2 keeps them on our dock until you agree to part shipments.

##### 1. The old brass hands (PO line 6, A6)

Line 6 asks us to strip the hands to bare brass. They are from 1927 with a luminous fill that has stopped glowing. In that period the fill was nearly always radium. The glow wears out but the radium does not. The paint is already coming off in bits, and the danger is in breathing or swallowing them. Nobody has measured these hands, so I am treating them as radium until someone does. The box stays shut.

They could not go on the new works even if they were clean. The minute hand weighs on the movement with 86 mN·m, and the movement that fits your oak boards is rated for 45. Our stronger movement does not fit between your boards and the glass.

I recommend:

- Our stock black 24 inch hands on 03 and 06, and line 6 (\$440) taken off the order. Your boards go back on the wall uncut.

- A firm licensed for radium surveys the hands, the boards and our receiving bench before anyone works on them. We book it on your word, once you and Scott have agreed the cost. You then choose sealed return or licensed disposal.

- The boards cleared by **Friday 8 May**. If that slips, 03 and 06 leave five working days after the boards are cleared.

**Please do this now, whatever you decide:** keep people out of the old clock cases at the dispatcher's office and the Smartsville waiting room, and out of wherever the hands were packed. Have the survey cover those places and the people who handled the hands.

##### 2. Three clocks on a second truck (B1, B2)

The 36 inch dials need six of one movement and we have three free. They go to clocks 01 and 10, because the lower line opens first. The other three reach us on 29 May, and the controllers for 13 and 14 on 5 June. I propose 01 to 10, 12, 15 and 16 on 15 May, and 11, 13 and 14 on one truck on **Friday 12 June**. That is a week before the 19 June your schedule needs for the upper line.

These parts are on our buy list for Friday 17 April, because the clocks need them whatever you answer. A week's delay in that order would miss 19 June.

##### 3. Emigrant Summit in winter (A2)

Nobody sets these two clocks from 14 November to 17 April, which is 154 days. The best controller we have can be up to 42 seconds out by then, and could pass 30 seconds on 3 March. One added setting between **30 December and 2 March** keeps both clocks inside 30. In the last week of January the most they would be out is about 22 seconds. It means a chartered snowcat, at the railway's cost, and the same again each winter.

If you would rather not, I need your written acceptance of up to 42 seconds on 13 and 14 from 3 March to 17 April 2027. We build the clocks the same way for either answer.

##### What else you should know

- **Daylight time on 03, 04 and 06 is changed by key,** by the dispatcher and the Smartsville agent, on 1 November and 14 March. A4 allows it. Each desk needs a set key. The other 13 clocks change themselves.

- **The other 14 clocks hold 30 seconds on your visit dates.** The closest are 10 (26 seconds), 07 and 08 (26) and 15 (25). A visit more than a week late can put 10 or 15 over. A hard cold spell at Sardine Valley could bring 15 to 29.

- **Error is judged when the minute hand steps.** These clocks step once a minute and stand still in between.

- **Prices.** I have none for our hands in place of line 6, the five compensated controllers (07, 08, 11, 13, 14) or the survey. Please settle those with Scott in writing.

##### Your reply

| 1   | ☐ Fit your stock hands, drop line 6, arrange the survey ☐ Other, see my note                               |
|-----|------------------------------------------------------------------------------------------------------------|
| 2   | ☐ 13 clocks on 15 May, and 11, 13 and 14 on 12 June ☐ Other, see my note                                   |
| 3   | ☐ I will add a visit, about \_\_\_\_\_\_\_\_\_\_\_\_ ☐ I accept up to 42 seconds, 3 March to 17 April 2027 |
|     | Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_    |

Yours truly,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Bench lead, Islais Creek Time & Signal Co. release@islaiscreektime.com
