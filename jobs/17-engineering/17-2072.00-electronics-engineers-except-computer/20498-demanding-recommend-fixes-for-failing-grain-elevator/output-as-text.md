# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TurkeyCreek\_GN-40\_Report.docx

[Open the file](output/TurkeyCreek_GN-40_Report.docx) · Word document, 310 KB

**To:** Martha Castillo, for Mary Wallace and Tyler Tidwell, Turkey Creek Producers Cooperative  
**From:** Jeffrey Pierce, Field Products Engineering, Redbed Controls **Date:** January 23, 2026

#### The short answer

Don’t replace all 64 boxes, and it isn’t mostly lightning. Three things are wrong, each on certain trunks, and each has its own fix. **The whole job is \$26,965.** It removes the cause of 59 of last year’s 60 trips and 68 of your 80 shop trips, and everybody is out of the boxes by Friday, May 22, the last workday before Memorial Day.

What we need from you:

1.  **By Friday, January 30: order Phase 1, \$19,460.** It includes eight isolated boxes for the loadout that take 15 weeks to build. Order by January 30 and they arrive May 15. Wait for the board and they arrive June 10, after wheat starts.

2.  **Show Mary the whole \$26,965 before you sign.** Phase 1 is under your \$20,000, but it is the first part of a job that is over it. Whether you can start ahead of the board is the co-op’s call.

3.  **On February 24: ask the board for Phase 2, \$7,505.**

#### Yes or no on each idea

| **Idea**                                    | **Answer**                                  | **Why**                                                                                                                                                                                                                                                                                                                                                                             |
|---------------------------------------------|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Turn the supplies up to 28 V                | **No**                                      | It would carry the far boxes through a cold morning. But the protector on each box’s 24 V input is rated for 24.0 V and can start to conduct at 26.7. At 28 V on a mild day, 15 boxes near the supplies on T1 and T2 would be over 26.7, and any trunk gets close to 28 when boxes are unplugged. A blown protector kills the box. It also does nothing for the other two problems. |
| Surge protectors on all 64                  | **No**                                      | \$19,832 installed. They clamp at the same 7 volts as the part that keeps failing, so your motor starts would work on them the same way. They do nothing for cold mornings or worn capacitors.                                                                                                                                                                                      |
| Isolated model everywhere                   | **No** for all 64. **Yes** for the 8 on T5. | \$138,560, and none before June. The isolated box draws more power (4.6 W against 3.2). On today’s wiring T3, T4, T5 and T6 could not hold it up on a cold morning. At the loadout it is the only thing that fits.                                                                                                                                                                  |
| 5-minute comm-loss timer                    | **No.** Leave it at 30 seconds.             | It would hide only the cold-morning trips. Those ran 94 seconds at most, and just 3 of the 19 trips from June through November were that kind. The rest were down 34 minutes or more. And for up to 5 minutes a hot bearing or a rubbing belt could run with nobody watching.                                                                                                       |
| Tyler’s question: a permanent ground jumper | **No** as the fix                           | Otis tried a 2/0 lead at Annex A. It cut the shift from 21.4 V to 11.6, still over 7. Separately, the bond around the rusted conduit outside Annex B is gone. **Put that back** because it is a safety ground.                                                                                                                                                                      |

#### How much of this it clears up

|                                   | **Last year or last 3 years** | **Cause removed**  | **What is left**                      |
|-----------------------------------|-------------------------------|--------------------|---------------------------------------|
| Trips, 2025                       | 60                            | 59 (29 by Phase 1) | 1, lightning                          |
| Trips, June through November 2025 | 19                            | 18                 | 1, lightning                          |
| Shop trips, 3 years               | 80                            | 68                 | 12: lightning, water, knocks, sensors |

Don’t promise anybody zero. Plan on a trip or two a year and about 4 shop trips a year, against 31 last year. Nothing here stops a direct lightning hit. Until each fix is in, that trunk will keep acting up: T4 through mid-March, and T5 motor starts until May. Keep the loaners on the shelf between batches.

Shop bills alone won’t pay for this. They run about \$5,700 a year and would drop by about \$3,400, so that takes 8 years. The case is legs that stay up in harvest. Over five years it pays if each trip avoided is worth about \$35 to you.

#### What is actually wrong

(picture: Left: 2025 trips by trunk and cause. Right: ground shift at motor start by trunk against the 7 volt clamp limit.)

**Cold mornings, low volts (T4, T5, T6): 40 trips.** Below about 40 °F inside the housing, each box turns on its own heater. That nearly doubles the current down a long 14-gauge run. Otis measured 15.4 to 16.3 V at the far boxes, and a box drops out at about 15.9 (some as high as 16.6). It restarts in 8 to 24 seconds, but when it takes longer than 30 to get back, the leg trips. Our shop has steady 24 V, so 25 of those boxes came back “no fault found.” Every one of those was pulled on a freezing day.

**Motor starts (T3, T4, T5): 11 trips.** Annex A, Annex B and the loadout each have their own ground. When the big leg motor starts, that building’s ground shifts away from the headhouse by more than the trunk clamp in each box can stand (D7 on Tyler’s drawing). Sooner or later a clamp shorts and the whole trunk goes dead. All 11 times last year, it happened 3 to 6 seconds after that building’s leg motor started.

**Worn capacitors (gallery boxes): 8 trips.** From 2022 to early 2025 we built these boxes with a lower-rated capacitor (C12). We went back to the better one in March 2025. Under hot gallery sheet metal the lower-rated part lasts about 2½ to 3½ years. Nine have failed, all in gallery spots, eight of them last year. More are due this year.

**Lightning** is real but small: 5 of 80 shop trips and 1 of 60 trips. Of the 34 shorted clamps, only 3 were on a day with a strike within 5 miles.

**Are the newer boxes junk?** On the capacitor, you have a point. Otherwise it is the same circuit in a worse spot. Your 2018 boxes are all on T1 and T2, with short runs and the headhouse ground. Four boxes of the old design sit out on T3, T4 and T5, and they have shorted 4 clamps in three years, about the same rate as the new ones.

#### Trunk by trunk

| **Trunk**              | **2025 trips** | **What to do**                                                                                                                                                                                                                                                                                                                                                                   | **Cost**     |
|------------------------|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| **T1** Headhouse       | 0              | Wiring is fine. New C12 in the 3 gallery boxes.                                                                                                                                                                                                                                                                                                                                  | \$495        |
| **T2** Pits, workhouse | 1              | Nothing to buy. Its one trip was lightning. Two boxes came in wet (T2-05, T2-11), so check the conduit hubs and gaskets.                                                                                                                                                                                                                                                         | \$0          |
| **T3** Annex A         | 10             | Put a BR-1 isolating repeater and its own PS-5 supply in the Annex A MCC room. That separates the annex ground from the trunk. New C12 in 4 boxes.                                                                                                                                                                                                                               | \$3,945      |
| **T4** Annex B         | 18             | Put a BR-1 in the Annex B MCC building and feed the trunk from it. That fixes the ground problem and the low volts together (15.7 V at the far box becomes about 22.8). New C12 in 2 boxes.                                                                                                                                                                                      | \$3,230      |
| **T5** Loadout         | 17             | **Now:** hook up the spare power pair. **May:** swap all 8 boxes for the isolated GN-40i. A BR-1 can’t go here. It isn’t rated for dust areas, putting one inside a dust-proof box isn’t approved, and the loadout has no room outside the dust area. The rail office is 310 ft away on its own ground. All 8 must change, because any GN-40 left out there still has the clamp. | \$18,060     |
| **T6** Dryer, wet leg  | 14             | Hook up the spare power pair (15.4 V at the far box becomes about 19.9). Ground is good. New C12 in 3 boxes.                                                                                                                                                                                                                                                                     | \$1,235      |
| **Total**              | **60**         |                                                                                                                                                                                                                                                                                                                                                                                  | **\$26,965** |

##### Which boxes go to the shop

Twelve boxes would pass the point where these capacitors start to fail before November 30. Each gets a new 105 °C capacitor (RC-112). You have 4 loaners, so they go 4 at a time, 10 business days a batch, worst first.

| **Batch**  | **Boxes**                  | **Why these**                                   |
|------------|----------------------------|-------------------------------------------------|
| 1, Phase 1 | T3-06, T3-07, T3-09, T6-05 | At or near the end of their calculated life now |
| 2, Phase 2 | T4-05, T6-08, T6-09, T4-04 | Will run out during the season                  |
| 3, Phase 2 | T3-05, T1-12, T1-13, T1-14 | Newer, but reach the failure range by fall      |

Leave the rest alone. The T5 boxes don’t need capacitors because they are being replaced. T3-04, T3-12 and T4-03 will be due next winter; that is another \$495, not in this budget.

#### What it costs and what order

| **Phase 1: order by January 30**          | **Cost**     | **Phase 2: board, February 24**        | **Cost**    |
|-------------------------------------------|--------------|----------------------------------------|-------------|
| 8 GN-40i boxes for T5 at \$1,980          | \$15,840     | 2 BR-1 repeaters at \$1,420            | \$2,840     |
| Swap day at T5                            | \$1,480      | PS-5 supply with box, Annex A          | \$385       |
| Spare pair on T5 and T6, one day for both | \$1,480      | Cutover, one day at each annex         | \$2,960     |
| C12, batch 1, 4 boxes at \$165            | \$660        | C12, batches 2 and 3, 8 boxes at \$165 | \$1,320     |
| **Phase 1**                               | **\$19,460** | **Phase 2**                            | **\$7,505** |

These are list prices, good through March 31. Not included: the 120 V circuits, conduit, box mounting and ground wire on your side.

| **When**         | **What**                                                                                      | **Who**                          |
|------------------|-----------------------------------------------------------------------------------------------|----------------------------------|
| Feb 2 to 13      | C12 batch 1                                                                                   | Tyler pulls and resets; our shop |
| Week of Feb 16   | Hook up spare pairs on T5 and T6. Cold-morning trips there should stop.                       | Our tech with Tyler              |
| Feb 24 and 25    | Board meets. Order Phase 2 the next day.                                                      | Martha                           |
| Feb 26 to Mar 25 | C12 batches 2 and 3                                                                           | Tyler; our shop                  |
| By Mar 13        | 120 V circuit, mounting and ground wire in both annex MCC rooms. Bond at the Annex B conduit. | Tyler                            |
| Week of Mar 16   | Cut over T4, then T3, one day each with those legs down                                       | Our tech with Tyler              |
| May 15           | GN-40i boxes arrive                                                                           | Our shop                         |
| May 18 to 21     | Swap the 8 loadout boxes, one day with the loadout down. Friday, May 22 is the spare.         | Our tech with Tyler              |

**If the GN-40i order slips past February 5,** skip the swap and wait until December. The spare pair will hold the loadout through cold weather, but expect two or three dead-trunk calls a year there until the swap. **If the board says no to Phase 2,** Phase 1 still stands by itself. T3 and T4 keep their ground problem, and T4 keeps its cold mornings.

#### For Tyler: how to land it

Kill the trunk before you open a box, keep the area clear of dust, and put all eight cover bolts back every time. T3-10 came in with bolts missing and dust on the board. When you put a loaner in, set it to the address of the box you pulled. Moving wires, setting the address and moving J3 are yours. No soldering on a box and no drilling a housing, or the label comes off.

##### T3 and T4: BR-1 in the annex MCC room, at the pull box

(picture: Wiring diagram for the BR-1 at Annex A and Annex B.)

- **Keep the two sides apart.** The HMU-side 24– goes to TB1-COM and nowhere else. If it touches TB3 –, the ground stud or the annex bus, the isolation is gone and clamps will keep failing.

- **Lift 24+ at the HMU and cap it at both ends.** Leave the HMU-side 24– landed at the HMU. The annex boxes now run on annex power, not the HMU’s UPS. If the annex loses power, that trunk trips.

- **T3 needs the PS-5.** It pulls 3.7 A on a cold morning and the BR-1’s own supply is good for 2.5. T4 pulls about 2 A, so it needs no PS-5. Use option B for T3 and option A for T4.

- **Shields:** take the HMU-side shield off the annex bus and tape it back; it stays landed at the HMU only. The shield going out to the boxes lands on the annex bus, at this end only.

- **Terminators:** SW1 and SW2 ship OFF, so turn them ON. Leave J3 on T3-12 and T4-07.

- **Before power-up:** with 24– lifted at the HMU, meter TB1-COM to the annex ground bus. It should read open. Then re-land it.

##### T5 and T6: spare pair

(picture: Spare pair on T5 and T6 joined at the supply and at the last box only.)

- **Join the spare to the working pair at two places only:** the supply terminals in the HMU cabinet, and J1 on the last box (T5-08, T6-11). Plus to plus, minus to minus.

- **Don’t land it at the boxes in between.** J1 takes two wires per terminal, and those boxes already use both. Leave it coiled and uncut there. Landing it everywhere would gain less than half a volt at the middle boxes and nothing at the last one.

- **T5 in May:** copy each box’s address to the new one, put J3 on the new T5-08, and land the spare pair again. The GN-40i shuts off below 18 V, so it can’t run on the single pair. After that, don’t leave a GN-40 loaner on T5 for more than a few days.

##### What your meter should read

| **Box**                           | **Otis, cold** | **After the fix, cold** | **After the fix, mild day** | **Box drops out at** |
|-----------------------------------|----------------|-------------------------|-----------------------------|----------------------|
| T3-12                             | 19.0           | 22.6                    | 23.3                        | 15.9 (16.6 worst)    |
| T4-07                             | 15.7           | 22.8                    | 23.4                        | 15.9 (16.6 worst)    |
| T5-08, spare pair landed, old box | 16.3           | 20.2                    | 22.0                        | 15.9 (16.6 worst)    |
| T5-08, spare pair landed, GN-40i  |                | 19.3                    | 21.0                        | 18.0                 |
| T6-11                             | 15.4           | 19.9                    | 21.7                        | 15.9 (16.6 worst)    |

Cold means about 18 °F outside by 7 AM; mild means heaters off. All supplies stay at 24.0 V. If a reading is more than half a volt low, look for a loose lug and call us. T5 has the least room. If T5-08 reads under 19.0 cold with the new boxes in, call us before touching the knob. With all eight isolated, we may trim that one supply to 26 V.

**Proof it worked:** after the cutover, let M-301 and M-401 go through their next ten normal starts and check the HMU log. Today most starts leave a burst of bad frames on T3 and T4. There should be none. Do the same with M-501 and T5 after the box swap.

#### What we assumed

- “No fault found” means low volts on a cold morning. That is our reading of the pattern, not a bench finding, but two of those boxes restarted in front of Otis at 15.4 and 15.7 V.

- Three temperature loggers stand in for all 64 boxes, and 2026 runs about like 2025. T4-07 is in a leg head and may run hotter than we figured. We suggest moving one logger there this summer.

- Voltages after the fix are calculated. The same math matches all of Otis’s readings within 0.2 V.

- The loadout ground shift was read on a meter, not a scope: 9.2 V AC, or about 13 V peak. It could be higher. The isolated boxes are good well past that.

## TurkeyCreek\_GN-40\_Workbook.xlsx

[Open the file](output/TurkeyCreek_GN-40_Workbook.xlsx) · Excel workbook, 218 KB

**Sheet: Summary**

| Turkey Creek Producers Cooperative, Enid Terminal: GN-40 node boxes |   |   |
|---|---|---|
| Numbers behind the report of January 23, 2026. Every figure here is linked to the sheet named beside it. |   |   |
| Result | Value | Sheet |
| Trips in 2025 | 60 | Causes |
| cold mornings, low volts (T4, T5, T6) | 40 | Causes |
| shorted trunk clamp D7 at a motor start (T3, T4, T5) | 11 | Causes |
| worn capacitor C12 | 8 | Causes |
| lightning | 1 | Causes |
| Trips whose cause the plan removes | 59 | Causes |
| Trips in the Jun 1 to Nov 30 run | 19 | Causes |
| Shop trips, 3 years | 80 | Causes |
| Shop trips whose cause the plan removes | 68 | Causes |
| Boxes for C12 exchange before harvest | 12 | C12\_life |
| Lowest box on T4, as found, cold (V) | 15.6335 | Voltage\_summary |
| Lowest box on T4, with the plan, cold (V) | 22.7604 | Voltage\_summary |
| Phase 1, Martha's signature | 19460 | Costs |
| Phase 2, board 02/24 | 7505 | Costs |
| Whole job | 26965 | Costs |
| GN-40i arrive if ordered 01/30 | 2026-05-15 | Schedule |
| GN-40i arrive if ordered after the board | 2026-06-10 | Schedule |

**Sheet: Costs**

| What it costs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prices from the 01/13/2026 budget list, good through 03/31/2026. No tax. Tyler's labor, 120 VAC circuits, conduit and ground wire are not included. |   |   |   |   |   |   |
|   |   |   |   |   | Unit prices |   |
| Line | Trunk | Qty | Each \$ | Cost \$ | Item | Each \$ |
| PHASE 1: order by Friday 01/30/2026 |   |   |   |   | GN-40i | 1980 |
| 8 GN-40i isolated boxes | T5 | 8 | 1980 | 15840 | BR-1 | 1420 |
| Swap all 8 boxes, 1 day | T5 | 1 | 1480 | 1480 | PS-5 with box | 385 |
| Land spare pair, 1/2 day | T5 | 0.5 | 1480 | 740 | SP-2 | 148 |
| Land spare pair, 1/2 day | T6 | 0.5 | 1480 | 740 | C12 depot exchange | 165 |
| C12 exchange, batch 1 (T3-06, T3-07, T3-09, T6-05) | T3, T6 | 4 | 165 | 660 | Field service day | 1480 |
| Phase 1 total |   |   |   | 19460 |   |   |
| Room under \$20,000 |   |   |   | 540 |   |   |
| PHASE 2: board, 02/24/2026 |   |   |   |   |   |   |
| BR-1 boundary repeater, one at each annex | T3, T4 | 2 | 1420 | 2840 |   |   |
| PS-5 supply with box, Annex A | T3 | 1 | 385 | 385 |   |   |
| Cut over each annex, 1 day each | T3, T4 | 2 | 1480 | 2960 |   |   |
| C12 exchange, batch 2 (T4-05, T4-04, T6-08, T6-09) | T4, T6 | 4 | 165 | 660 |   |   |
| C12 exchange, batch 3 (T1-12, T1-13, T1-14, T3-05) | T1, T3 | 4 | 165 | 660 |   |   |
| Phase 2 total |   |   |   | 7505 |   |   |
| WHOLE JOB |   |   |   | 26965 |   |   |
| C12 count agrees with C12\_life sheet? |   |   |   | Yes |   |   |
| By trunk |   |   |   |   |   |   |
| Trunk | C12 exchanges | C12 \$ | Other \$ | Total \$ |   |   |
| T1 | 3 | 495 | 0 | 495 |   |   |
| T2 | 0 | 0 | 0 | 0 |   |   |
| T3 | 4 | 660 | 3285 | 3945 |   |   |
| T4 | 2 | 330 | 2900 | 3230 |   |   |
| T5 | 0 | 0 | 18060 | 18060 |   |   |
| T6 | 3 | 495 | 740 | 1235 |   |   |
| Total | 12 | 1980 | 24985 | 26965 |   |   |
| Agrees with whole job? |   |   |   | Yes |   |   |
| What the other ideas would cost |   |   |   |   |   |   |
| Idea | Parts \$ | Field days | Field \$ | Total \$ |   |   |
| 28 V on the supplies | 0 | 0 | 0 | 0 |   |   |
| SP-2 on all 64 boxes | 9472 | 7 | 10360 | 19832 |   |   |
| GN-40i for all 64 boxes | 126720 | 8 | 11840 | 138560 |   |   |
| 5 minute timer | 0 | 0 | 0 | 0 |   |   |
| T3 with 12 GN-40i instead of a BR-1 (and it still fails on voltage) | 23760 | 1.5 | 2220 | 25980 |   |   |
| T4 with 7 GN-40i instead of a BR-1 (and it still fails on voltage; build minimum is 8) | 13860 | 1 | 1480 | 15340 |   |   |

**Sheet: Causes**

| What causes the trips and the shop trips, and how much the plan takes away |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts are live COUNTIFS on Trips\_2025 and Repairs\_3yr. |   |   |   |   |   |   |
| 2025 trips by trunk |   |   |   |   |   |   |
| Trunk | Cold, low volts | Shorted clamp (D7) | Worn capacitor (C12) | Lightning | Total |   |
| T1 | 0 | 0 | 0 | 0 | 0 |   |
| T2 | 0 | 0 | 0 | 1 | 1 |   |
| T3 | 0 | 6 | 4 | 0 | 10 |   |
| T4 | 13 | 3 | 2 | 0 | 18 |   |
| T5 | 15 | 2 | 0 | 0 | 17 |   |
| T6 | 12 | 0 | 2 | 0 | 14 |   |
| Total | 40 | 11 | 8 | 1 | 60 |   |
| Jun 1 to Nov 30 | 3 | 7 | 8 | 1 | 19 |   |
| Longest outage, s | 94 | 22740 | 6600 | 2040 |   |   |
| Shortest outage, s | 36 | 4080 | 2220 | 2040 |   |   |
| A 300 s timer would only have ridden through the cold trips. Every D7, C12 and lightning outage was longer than 300 s. |   |   |   |   |   |   |
| Shop trips, three years |   |   |   |   |   |   |
|   | Cold, low volts | Shorted clamp (D7) | Worn capacitor (C12) | Lightning | Other (water, knocks, sensors) | Total |
| T1 | 0 | 0 | 0 | 0 | 2 | 2 |
| T2 | 0 | 0 | 0 | 1 | 3 | 4 |
| T3 | 0 | 15 | 5 | 1 | 1 | 22 |
| T4 | 9 | 11 | 2 | 1 | 0 | 23 |
| T5 | 6 | 8 | 0 | 1 | 0 | 15 |
| T6 | 10 | 0 | 2 | 1 | 1 | 14 |
| Total | 25 | 34 | 9 | 5 | 7 | 80 |
| Billed \$ | 2375 | 6290 | 1485 | 5600 | 1470 | 17220 |
| On a day with lightning in 5 mi | 2 | 3 | 2 | 5 | 3 | 15 |
| Rev C boxes | 0 | 4 | 0 | 1 | 7 | 12 |
| Rev D boxes | 25 | 30 | 9 | 4 | 0 | 68 |
| Base rate: 158 of 1096 days (14%) had lightning within 5 miles. D7 failures landed on such days less often than chance. |   |   |   |   |   |   |
| What the plan takes away |   |   |   |   |   |   |
|   | Count | Share | How |   |   |   |
| 2025 trips whose cause the plan removes | 59 | 0.9833 | Cold (T4, T5, T6), D7 (T3, T4, T5) and C12 (exchange before it fails) |   |   |   |
| 2025 trips left | 1 | 0.0167 | One lightning hit on T2-09 |   |   |   |
| Removed by Phase 1 alone | 29 | 0.4833 | All T5 trips plus T6 cold trips |   |   |   |
| 3-yr shop trips whose cause the plan removes | 68 | 0.85 |   |   |   |   |
| Shop trips per year left, at the 3-yr average | 4 |   | Lightning, water, knocks, sensors. The plan does not touch these. |   |   |   |
| Shop billing per year, 3-yr average | 5740 |   |   |   |   |   |
| Shop billing per year left | 2356.67 |   |   |   |   |   |
| Shop billing saved per year | 3383.33 |   | At the 3-yr average |   |   |   |
| Years to pay back on shop billing alone | 7.97 |   | The case is uptime and protection, not shop bills |   |   |   |
| Value per avoided trip that makes it pay in 5 years | 34.0621 |   | Per trip avoided, at 2025 trip counts. Compare with what an unplanned shutdown costs you. |   |   |   |
| D7 and motor starts (2025 log) |   |   |   |   |   |   |
| Trunk | Big motor | Starts in 2025 | Comm error bursts, total | Bursts within 15 s of that motor | D7 trunk-down events | All within 3 to 6 s of that motor starting? |
| T1 | M-101 | 352 | 2 | 1 | 0 | none |
| T2 | M-201 | 351 | 1 | 1 | 0 | none |
| T3 | M-301 | 403 | 331 | 288 | 6 | Yes |
| T4 | M-401 | 351 | 255 | 255 | 3 | Yes |
| T5 | M-501 | 307 | 218 | 218 | 2 | Yes |
| T6 | M-601 | 135 | 1 | 0 | 0 | none |
| On T3 the other 43 bursts followed the 60 HP gallery belt motor M-304. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: C12\_life**

| C12 capacitor: how much life is used, and which boxes to exchange before harvest |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Life halves for every 10 C. Share used = hours on the capacitor x hours-weighted wear rate for that position. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Position | RC-085: share used per year | RC-112: share used per year | RC-085: calculated life, h | RC-085: Jan-Nov share | RC-112: Jan-Nov share |   |   |   |
| RC-085 rated life, h |   | 2000 |   | GAL | 0.2793 | 0.0279 | 31367.6 | 0.2726 | 0.0273 |   |   |   |
| RC-085 rated temp, C |   | 85 |   | INT | 0.1348 | 0.0135 | 64986.8 | 0.1301 | 0.013 |   |   |   |
| RC-112 rated life, h |   | 5000 |   | PIT | 0.0941 | 0.0094 | 93086.3 | 0.0875 | 0.0087 |   |   |   |
| RC-112 rated temp, C |   | 105 |   |   |   |   |   |   |   |   |   |   |
| C12 case rise over housing air, C |   | 8 |   |   |   |   |   |   |   |   |   |   |
| Change-out line (share of calculated life used by 11/30/2026) |   | 0.7 |   |   |   |   |   |   |   |   |   |   |
| Check against the nine real C12 failures (all RC-085, all GAL position) |   |   |   |   |   |   |   |   |   |   |   |   |
| Box | Hours at failure | Share of calculated life |   |   |   |   |   |   |   |   |   |   |
| T3-04 | 22727 | 0.7245 |   | The boxes failed between 72% and 100% of calculated life, so the line is set at 70%. |   |   |   |   |   |   |   |   |
| T3-08 | 28713 | 0.9154 |   | A good ESR reading does not clear a capacitor for a season: T4-06 read 0.34 ohm in Jan 2025 and was dead by Aug; T6-11 read 0.30 in Jan 2025 and was dead by Nov. |   |   |   |   |   |   |   |   |
| T3-11 | 29915 | 0.9537 |   | One logger stands in for each position. T4-07 (leg head enclosure, INT) could run warmer than T1-06; move a logger there this summer. |   |   |   |   |   |   |   |   |
| T4-06 | 25768 | 0.8215 |   |   |   |   |   |   |   |   |   |   |
| T3-03 | 29987 | 0.956 |   |   |   |   |   |   |   |   |   |   |
| T3-02 | 31227 | 0.9955 |   |   |   |   |   |   |   |   |   |   |
| T4-02 | 28558 | 0.9104 |   |   |   |   |   |   |   |   |   |   |
| T6-06 | 28034 | 0.8937 |   |   |   |   |   |   |   |   |   |   |
| T6-11 | 25176 | 0.8026 |   |   |   |   |   |   |   |   |   |   |
| Earliest | 22727 | 0.7245 |   |   |   |   |   |   |   |   |   |   |
| Latest | 31227 | 0.9955 |   |   |   |   |   |   |   |   |   |   |
| Tag | Device | Position | Rev | Serial | Box hours 12/31/2025 | Hours on this C12 | C12 part fitted | Used at 12/31/2025 | Used by 11/30/2026 | Action | Batch | Used by 11/30/2027 (if left) |
| T1-01 | Leg 1 boot hazard | INT | C | 40C-18-0314 | 66229 | 66229 | RC-112 | 0.1019 | 0.1149 | Leave |   | 0.1284 |
| T1-02 | Leg 1 knee | INT | C | 40C-18-0316 | 65551 | 65551 | RC-112 | 0.1009 | 0.1139 | Leave |   | 0.1274 |
| T1-03 | Leg 1 mid casing | INT | C | 40C-18-0319 | 66205 | 66205 | RC-112 | 0.1019 | 0.1149 | Leave |   | 0.1284 |
| T1-04 | Leg 1 head bearing lower | INT | C | 40C-18-0321 | 66301 | 66301 | RC-112 | 0.102 | 0.115 | Leave |   | 0.1285 |
| T1-05 | Leg 2 boot | INT | C | 40C-18-0323 | 66301 | 66301 | RC-112 | 0.102 | 0.115 | Leave |   | 0.1285 |
| T1-06 | Leg 2 knee | INT | C | 40C-18-0325 | 66420 | 66420 | RC-112 | 0.1022 | 0.1152 | Leave |   | 0.1287 |
| T1-07 | Leg 2 mid casing | INT | C | 40C-18-0327 | 66277 | 66277 | RC-112 | 0.102 | 0.115 | Leave |   | 0.1285 |
| T1-08 | Leg 2 head drive | INT | C | 40C-18-0329 | 66372 | 66372 | RC-112 | 0.1021 | 0.1151 | Leave |   | 0.1286 |
| T1-09 | Distributor floor N | GAL | C | 40C-18-0331 | 65767 | 65767 | RC-112 | 0.2097 | 0.2369 | Leave |   | 0.2649 |
| T1-10 | Distributor floor S | INT | C | 40C-18-0332 | 66324 | 66324 | RC-112 | 0.1021 | 0.1151 | Leave |   | 0.1285 |
| T1-11 | Scale floor | INT | C | 40C-18-0334 | 66205 | 66205 | RC-112 | 0.1019 | 0.1149 | Leave |   | 0.1284 |
| T1-12 | Gallery transfer HG-1 | GAL | D | 40D-24-1210 | 15562 | 15562 | RC-085 | 0.4961 | 0.7687 | EXCHANGE C12 | 3 |   |
| T1-13 | Gallery transfer HG-2 | GAL | D | 40D-24-1211 | 15538 | 15538 | RC-085 | 0.4954 | 0.768 | EXCHANGE C12 | 3 |   |
| T1-14 | Gallery tail HG-2 | GAL | D | 40D-24-1212 | 15538 | 15538 | RC-085 | 0.4954 | 0.768 | EXCHANGE C12 | 3 |   |
| T2-01 | Pit 1 drag tail | PIT | C | 40C-18-0337 | 64775 | 64775 | RC-112 | 0.0696 | 0.0783 | Leave |   | 0.0877 |
| T2-02 | Pit 1 drag head | PIT | C | 40C-18-0338 | 64537 | 64537 | RC-112 | 0.0693 | 0.0781 | Leave |   | 0.0875 |
| T2-03 | Pit 2 drag tail | PIT | C | 40C-18-0339 | 64656 | 64656 | RC-112 | 0.0695 | 0.0782 | Leave |   | 0.0876 |
| T2-04 | Pit 2 drag head | PIT | C | 40C-18-0341 | 64632 | 64632 | RC-112 | 0.0694 | 0.0782 | Leave |   | 0.0876 |
| T2-05 | Tunnel belt R-1 tail | PIT | C | 40C-18-0343 | 63808 | 63808 | RC-112 | 0.0685 | 0.0773 | Leave |   | 0.0867 |
| T2-06 | Tunnel belt R-1 takeup | PIT | C | 40C-18-0346 | 64775 | 64775 | RC-112 | 0.0696 | 0.0783 | Leave |   | 0.0877 |
| T2-07 | Workhouse leg 3 boot | INT | C | 40C-18-0349 | 64752 | 64752 | RC-112 | 0.0996 | 0.1126 | Leave |   | 0.1261 |
| T2-08 | Workhouse leg 3 mid | INT | C | 40C-18-0351 | 64360 | 64360 | RC-112 | 0.099 | 0.112 | Leave |   | 0.1255 |
| T2-09 | Workhouse leg 3 head | INT | D | 40D-25-1450 | 1907 | 1907 | RC-112 | 0.0029 | 0.0159 | Leave |   | 0.0294 |
| T2-10 | Tunnel belt R-2 tail | PIT | C | 40C-18-0355 | 64680 | 64680 | RC-112 | 0.0695 | 0.0782 | Leave |   | 0.0876 |
| T2-11 | Tunnel belt R-2 takeup | PIT | C | 40C-18-0356 | 63929 | 63929 | RC-112 | 0.0687 | 0.0774 | Leave |   | 0.0868 |
| T2-12 | Dust house fan | INT | C | 40C-18-0357 | 64752 | 64752 | RC-112 | 0.0996 | 0.1126 | Leave |   | 0.1261 |
| T3-01 | Annex A tunnel head | INT | C | 40C-22-0358 | 33031 | 33031 | RC-112 | 0.0508 | 0.0638 | Leave |   | 0.0773 |
| T3-02 | Gallery belt A-1 tail | GAL | D | 40D-22-1215 | 32275 | 1048 | RC-112 | 0.0033 | 0.0306 | Leave |   | 0.0585 |
| T3-03 | Gallery belt A-1 brg 2 | GAL | D | 40D-22-1218 | 31250 | 1263 | RC-112 | 0.004 | 0.0313 | Leave |   | 0.0592 |
| T3-04 | Gallery belt A-1 brg 3 | GAL | D | 40D-22-1219 | 31325 | 8598 | RC-085 | 0.2741 | 0.5467 | Leave |   | 0.826 |
| T3-05 | Gallery belt A-1 tripper | GAL | D | 40D-24-1394 | 14109 | 14109 | RC-085 | 0.4498 | 0.7224 | EXCHANGE C12 | 3 |   |
| T3-06 | Gallery belt A-1 head | GAL | D | 40D-22-1221 | 32393 | 32393 | RC-085 | 1.0327 | 1.3053 | EXCHANGE C12 | 1 |   |
| T3-07 | Gallery belt A-2 tail | GAL | D | 40D-22-1223 | 32099 | 32099 | RC-085 | 1.0233 | 1.2959 | EXCHANGE C12 | 1 |   |
| T3-08 | Gallery belt A-2 brg 2 | GAL | D | 40D-22-1226 | 31835 | 3122 | RC-112 | 0.01 | 0.0372 | Leave |   | 0.0651 |
| T3-09 | Gallery belt A-2 tripper | GAL | D | 40D-22-1229 | 32615 | 32615 | RC-085 | 1.0398 | 1.3124 | EXCHANGE C12 | 1 |   |
| T3-10 | Leg A boot | INT | C | 40C-22-0361 | 31048 | 31048 | RC-112 | 0.0478 | 0.0608 | Leave |   | 0.0743 |
| T3-11 | Gallery belt A-2 head | GAL | D | 40D-22-1230 | 32656 | 2741 | RC-112 | 0.0087 | 0.036 | Leave |   | 0.0639 |

… (29 more rows in the original file)

**Sheet: Voltage\_summary**

| Voltage results by trunk |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From the Voltage sheet. 10.0 is the floor the model stops at: the boxes pull more current as volts fall and the trunk runs away. |   |   |   |   |   |   |   |   |   |   |   |
| Does the model match what Otis measured? |   |   |   |   |   |   |   |   |   |   |   |
| Trunk | First box cold: measured | Model | Last box cold: measured | Model | Amps cold: measured | Model | Last box warm: measured | Model | Amps warm: measured | Model | Largest volt error |
| T1 | 23.1 | 23.0675 | 20.6 | 20.5455 | 4.2 | 4.1768 | 22.3 | 22.2895 | 2 | 1.9728 | 0.0545 |
| T2 | 23 | 22.951 | 21.4 | 21.4186 | 2.3 | 2.3491 | 22.2 | 22.1664 | 1.7 | 1.7056 | 0.049 |
| T3 | 20 | 19.9465 | 19 | 18.9001 | 3.6 | 3.599 | 21.4 | 21.3717 | 1.8 | 1.7806 | 0.0999 |
| T4 | 16.6 | 16.5294 | 15.7 | 15.6335 | 2.1 | 2.0626 | 19.3 | 19.14 | 1.2 | 1.1573 | 0.16 |
| T5 | 17.3 | 17.2494 | 16.3 | 16.1768 | 2.3 | 2.3459 | 19.6 | 19.5292 | 1.3 | 1.2961 | 0.1232 |
| T6 | 17.8 | 17.7038 | 15.4 | 15.3123 | 3.2 | 3.1725 | 19 | 18.9123 | 1.8 | 1.8152 | 0.0962 |
| Conductor temperature is set to 10 C for the cold case and 20 C for the warm case; that matches all 18 voltage readings within 0.2 V. |   |   |   |   |   |   |   |   |   |   |   |
| Lowest voltage and total amps by case |   |   |   |   |   |   |   |   |   |   |   |
| Trunk | As found, cold: lowest V | Holds? (16.6 V) | Plan, cold: lowest V | Plan, cold: last box V | Plan, cold: amps | Plan, worst case: lowest V | Plan, warm: last box V | Cutoff for boxes on that trunk, V | Margin, worst case, V | Supply rating, A | Supply OK? |
| T1 | 20.5455 | Yes | 20.5455 | 20.5455 | 4.1768 | 20.4036 | 22.2895 | 16.6 | 3.8036 | 5 | Yes |
| T2 | 21.4186 | Yes | 21.4186 | 21.4186 | 2.3491 | 20.168 | 22.1664 | 16.6 | 3.568 | 5 | Yes |
| T3 | 18.9001 | Yes | 22.5664 | 22.5664 | 3.7109 | 22.508 | 23.3177 | 16.6 | 5.908 | 5 | Yes |
| T4 | 15.6335 | NO | 22.7604 | 22.7604 | 1.929 | 22.6761 | 23.3966 | 16.6 | 6.0761 | 2.5 | Yes |
| T5 | 16.1768 | NO | 19.0691 | 19.2544 | 2.8485 | 18.6049 | 20.9681 | 18 | 0.6049 | 5 | Yes |
| T6 | 15.3123 | NO | 19.6142 | 19.875 | 3.0068 | 19.0727 | 21.7336 | 16.6 | 2.4727 | 5 | Yes |
| Worst case = every heater on, pit boxes included, and copper at 20 C. T3 amps include 3 W for the BR-1. T4 runs from the BR-1 internal 2.5 A supply; T3 would need 3.6 A from it, which is why T3 gets a PS-5. |   |   |   |   |   |   |   |   |   |   |   |
| Two ideas that do not work |   |   |   |   |   |   |   |   |   |   |   |
| Trunk | 28 V: lowest V, cold | 28 V: highest V, cold | 28 V: highest V, warm | Boxes above D2 24 V rating, warm | Boxes above 26.7 V (D2 can conduct), warm | All GN-40i, cold: lowest V | Holds 18 V? | All GN-40i, cold: amps | PS-5 5 A OK? |   |   |
| T1 | 24.5056 | 27.0547 | 27.6132 | 14 | 9 | 19.7449 | Yes | 5.1248 | NO |   |   |
| T2 | 25.5597 | 27.0233 | 27.3328 | 12 | 6 | 20.5622 | Yes | 3.1751 | Yes |   |   |
| T3 | 22.9148 | 23.9567 | 26.2672 | 12 | 0 | 17.5223 | NO | boxes shut off | n/a |   |   |
| T4 | 20.1024 | 20.9589 | 24.525 | 7 | 0 | 10.0565 | NO | boxes shut off | n/a |   |   |
| T5 | 20.5293 | 21.5641 | 24.8815 | 8 | 0 | 12.5649 | NO | boxes shut off | n/a |   |   |
| T6 | 19.8079 | 22.0863 | 25.0118 | 9 | 0 | 10 | NO | boxes shut off | n/a |   |   |
| Total |   |   |   | 62 | 15 |   |   |   |   |   |   |
| D2 (SMBJ24A): 24 V standoff, starts to conduct at 26.7 V minimum, from the part maker's published data. With boxes unplugged to hunt for a fault, every box left on the trunk sees close to the full 28 V. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Ground\_offset**

| Building ground vs headhouse ground at motor start, against what clamp D7 can stand |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Measured by Otis, 12/04 and 12/05/2025 (FSR 25-3382 section 3). |   |   |   |   |   |   |   |   |
| D7 / SP-2 working limit, negative side (V) |   |   |   | 7 |   |   |   |   |
| D7 / SP-2 working limit, positive side (V) |   |   |   | 12 |   |   |   |   |
| GN-40i and BR-1 port 1 clamp (V) |   |   |   | 90 |   |   |   |   |
| Trunk | Area ground | Motor | Reading | Reading type | Peak volts | Past the 7 V limit? | D7 failures in 3 yr | Result |
| T1 | Same bus | M-101 | 0.2 | peak | 0.2 | no | 0 | OK |
| T2 | Workhouse | M-201 | 1.3 | peak | 1.3 | no | 0 | OK |
| T3 | Annex A | M-301 | 21.4 | peak | 21.4 | YES | 15 | Clamp conducts every start |
| T4 | Annex B | M-401 | 26.8 | peak | 26.8 | YES | 11 | Clamp conducts every start |
| T5 | Loadout | M-501 | 9.2 | rms | 13.0108 | YES | 8 | Clamp conducts every start |
| T6 | Dryer | M-601 | 1.5 | peak | 1.5 | no | 0 | OK |
| T3 | Annex A with 2/0 jumper | M-301 | 11.6 | peak | 11.6 | YES |   | Clamp conducts every start |
| T5 was read on a meter (AC volts), so it is multiplied by 1.414 to compare with the scope readings. The meter can miss a short peak, so treat 13 V as a low estimate. |   |   |   |   |   |   |   |   |
| D7 (SM712) ties trunk wires A and B to the housing. The housing is at the local building ground; the trunk is referenced to the headhouse ground. The difference lands on D7. |   |   |   |   |   |   |   |   |
| The 2/0 lead nearly halved Annex A and still left 11.6 V peak, over the 7 V side. A permanent jumper is not a fix for D7. |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Order of work |   |   |   |   |
|---|---|---|---|---|
| Blue dates are inputs. GN-40i lead time is 15 weeks from order. |   |   |   |   |
|   |   | Phase 1 order date | 2026-01-30 |   |
|   |   | GN-40i lead, weeks | 15 |   |
|   |   | Memorial Day | 2026-05-25 |   |
|   |   | Board meeting | 2026-02-24 |   |
|   |   | GN-40i arrive | 2026-05-15 |   |
|   |   | Work days between arrival and Memorial Day | 5 |   |
|   |   | Arrival if the order waits for the day after the board | 2026-06-10 |   |
|   |   | Last order date that still lands them one work day ahead of Friday 05/22 | 2026-02-05 |   |
| Start | Finish | Work | Who | Needs |
| 2026-01-30 | 2026-01-30 | Place Phase 1 order. Ask for RC-112 on every C12 exchange. | Martha | Mary's OK to start ahead of the board |
| 2026-02-02 | 2026-02-13 | C12 batch 1: T3-06, T3-07, T3-09, T6-05 | Tyler pulls and resets, shop | All 4 coop loaners |
| 2026-02-16 | 2026-02-20 | Spare pair on T5 and T6, one day for both | Field tech, Tyler | 2 weeks notice |
| 2026-02-24 | 2026-02-25 | Board meets; place Phase 2 order the next day | Martha | Price list runs out 03/31 |
| 2026-02-26 | 2026-03-11 | C12 batch 2: T4-05, T4-04, T6-08, T6-09 | Tyler, shop | 4 loaners back from batch 1 |
| 2026-02-26 | 2026-03-13 | 120 VAC circuit, box mounting, 6 AWG ground tail at Annex A and Annex B. Bond around the rusted conduit at Annex B. | Tyler | LP-3 and LP-4 spaces |
| 2026-03-12 | 2026-03-25 | C12 batch 3: T1-12, T1-13, T1-14, T3-05 | Tyler, shop | 4 loaners back from batch 2 |
| 2026-03-16 | 2026-03-20 | Cut over T4, then T3, one day each | Field tech, Tyler | BR-1 stock is 2 weeks |
| 2026-05-15 | 2026-05-15 | GN-40i arrive | Shop | Order in by 01/30 |
| 2026-05-18 | 2026-05-21 | Swap all 8 T5 boxes, 1 day. Friday 05/22 is the spare day. | Field tech, Tyler | Loadout down for the day |
| 2026-06-01 | 2026-11-30 | Run. No planned box work. |   |   |
| 2026-12-01 | 2026-12-31 | First cold morning: read volts at T5-05, T5-08, T6-07, T6-11 by 7 AM. Then C12 on T3-04, T3-12, T4-03 over the winter. | Tyler | Not in this budget: 3 x \$165 |

**Sheet: Trips\_2025**

| Every comm-loss trip in the 2025 HMU log, sorted by cause |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 TRIP records. Evidence columns come from the log, logger T4-05, weather station and repair history. Cause (col O) is a formula on those columns. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Trunk | Equipment tripped | Boxes that went quiet | Boxes that reset | Box | Last motor start on trunk | Seconds since start | Gallery housing air, C | Day low, C | Lightning strikes in 5 mi | Matching shop trip | Matching box | Shop code / disposition | Cause | Outage, s |
| 2025-01-01 03:33 | T5 | LOADOUT | 0 | 1 | T5-06 |   |   | 5 | -16 | 0 |   |   |   | Cold, low volts | 53 |
| 2025-01-02 12:00 | T3 | LEG A | 12 | 0 | whole trunk | M-301 | 3 | 13 | -15 | 0 | R25-23378 | T3-07 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 4080 |
| 2025-01-03 04:06 | T6 | DRYER | 0 | 1 | T6-10 |   |   | 5.1 | -13.4 | 0 |   |   |   | Cold, low volts | 86 |
| 2025-01-03 04:20 | T4 | LEG B | 0 | 1 | T4-06 |   |   | 5.1 | -13.4 | 0 |   |   |   | Cold, low volts | 70 |
| 2025-01-04 05:09 | T4 | LEG B | 0 | 1 | T4-07 |   |   | 4.6 | -19.7 | 0 |   |   |   | Cold, low volts | 46 |
| 2025-01-04 05:21 | T4 | LEG B | 0 | 1 | T4-07 |   |   | 4.6 | -19.7 | 0 |   |   |   | Cold, low volts | 71 |
| 2025-01-20 05:40 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 5.1 | -7.9 | 0 |   |   |   | Cold, low volts | 69 |
| 2025-01-20 06:21 | T6 | DRYER | 0 | 1 | T6-11 |   |   | 6.2 | -7.9 | 0 |   |   |   | Cold, low volts | 85 |
| 2025-01-21 06:22 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 5.5 | -7.9 | 0 |   |   |   | Cold, low volts | 58 |
| 2025-01-21 06:36 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 5.5 | -7.9 | 0 |   |   |   | Cold, low volts | 42 |
| 2025-01-22 06:31 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 6.3 | -6.4 | 0 |   |   |   | Cold, low volts | 63 |
| 2025-01-22 06:38 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 6.3 | -6.4 | 0 |   |   |   | Cold, low volts | 37 |
| 2025-01-25 03:55 | T5 | LOADOUT | 0 | 1 | T5-07 |   |   | 7.9 | -4.8 | 0 |   |   |   | Cold, low volts | 51 |
| 2025-01-27 10:12 | T3 | LEG A | 12 | 0 | whole trunk | M-301 | 5 | 12.2 | -6.4 | 0 | R25-23390 | T3-05 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 18960 |
| 2025-01-28 07:16 | T6 | DRYER | 0 | 1 | T6-11 |   |   | 8.2 | -7.9 | 0 |   |   |   | Cold, low volts | 68 |
| 2025-01-29 04:36 | T6 | DRYER | 0 | 1 | T6-10 |   |   | 6.2 | -10 | 0 |   |   |   | Cold, low volts | 51 |
| 2025-02-02 04:59 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 8.2 | -21.6 | 0 |   |   |   | Cold, low volts | 43 |
| 2025-02-02 06:42 | T4 | LEG B | 0 | 1 | T4-07 |   |   | 5.6 | -21.6 | 0 |   |   |   | Cold, low volts | 48 |
| 2025-02-03 05:53 | T6 | DRYER | 0 | 1 | T6-11 |   |   | 6.2 | -20.1 | 0 |   |   |   | Cold, low volts | 58 |
| 2025-02-04 06:00 | T4 | LEG B | 0 | 1 | T4-06 |   |   | 6.7 | -15.1 | 0 |   |   |   | Cold, low volts | 47 |
| 2025-02-05 06:47 | T4 | LEG B | 0 | 1 | T4-07 |   |   | 6.9 | -8.1 | 0 |   |   |   | Cold, low volts | 76 |
| 2025-02-06 08:00 | T5 | LOADOUT | 0 | 1 | T5-07 |   |   | 6.7 | -13.6 | 0 |   |   |   | Cold, low volts | 45 |
| 2025-02-16 07:45 | T4 | LEG B | 0 | 1 | T4-07 |   |   | 9.9 | -5.6 | 0 |   |   |   | Cold, low volts | 91 |
| 2025-02-16 08:15 | T4 | LEG B | 0 | 1 | T4-07 |   |   | 4.9 | -5.6 | 0 |   |   |   | Cold, low volts | 89 |
| 2025-02-17 04:16 | T6 | DRYER | 0 | 1 | T6-08 |   |   | 6.7 | -10.1 | 0 |   |   |   | Cold, low volts | 54 |
| 2025-02-17 04:31 | T6 | DRYER | 0 | 1 | T6-08 |   |   | 6.7 | -10.1 | 0 |   |   |   | Cold, low volts | 67 |
| 2025-02-17 07:12 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 7.3 | -10.1 | 0 |   |   |   | Cold, low volts | 54 |
| 2025-02-17 07:33 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 7.3 | -10.1 | 0 |   |   |   | Cold, low volts | 66 |
| 2025-02-26 05:58 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 7.4 | -7.2 | 0 |   |   |   | Cold, low volts | 64 |
| 2025-02-27 04:42 | T4 | LEG B | 0 | 1 | T4-06 |   |   | 5.5 | -8.1 | 0 |   |   |   | Cold, low volts | 48 |
| 2025-02-27 07:12 | T4 | LEG B | 0 | 1 | T4-07 |   |   | 6.5 | -8.1 | 0 |   |   |   | Cold, low volts | 44 |
| 2025-02-27 08:01 | T5 | LOADOUT | 0 | 1 | T5-07 |   |   | 9.1 | -8.1 | 0 |   |   |   | Cold, low volts | 76 |
| 2025-03-07 06:45 | T6 | DRYER | 0 | 1 | T6-10 |   |   | 7.2 | -6.7 | 0 |   |   |   | Cold, low volts | 73 |
| 2025-03-08 07:06 | T4 | LEG B | 0 | 1 | T4-07 |   |   | 9 | -6.2 | 0 |   |   |   | Cold, low volts | 53 |
| 2025-03-08 07:26 | T6 | DRYER | 0 | 1 | T6-11 |   |   | 9 | -6.2 | 0 |   |   |   | Cold, low volts | 80 |
| 2025-04-09 12:53 | T3 | LEG A | 12 | 0 | whole trunk | M-301 | 4 | 32.2 | 8.6 | 12 | R25-23429 | T3-08 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 15900 |
| 2025-04-26 11:32 | T4 | LEG B | 7 | 0 | whole trunk | M-401 | 4 | 44.7 | 11.5 | 0 | R25-23444 | T4-05 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 14160 |
| 2025-06-19 10:14 | T4 | LEG B | 7 | 0 | whole trunk | M-401 | 4 | 48 | 18.1 | 0 | R25-23447 | T4-03 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 19200 |
| 2025-07-19 15:32 | T5 | LOADOUT | 8 | 0 | whole trunk | M-501 | 5 | 50 | 17.5 | 30 | R25-23456 | T5-04 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 7860 |
| 2025-07-22 06:39 | T3 | LEG A | 1 | 0 | T3-08 |   |   | 28.1 | 21.9 | 0 | R25-23463 | T3-08 | PWR / REPAIRED - C12 | Worn capacitor (C12) | 5580 |
| 2025-07-29 18:51 | T3 | LEG A | 12 | 0 | whole trunk | M-301 | 3 | 54.7 | 20 | 0 | R25-23469 | T3-04 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 20580 |
| 2025-08-15 06:18 | T3 | LEG A | 1 | 0 | T3-11 |   |   | 29.6 | 21.6 | 44 | R25-23473 | T3-11 | PWR / REPAIRED - C12 | Worn capacitor (C12) | 6180 |
| 2025-08-28 07:18 | T4 | LEG B | 1 | 0 | T4-06 |   |   | 30 | 21.2 | 0 | R25-23480 | T4-06 | PWR / REPAIRED - C12 | Worn capacitor (C12) | 6540 |
| 2025-09-02 13:01 | T3 | LEG A | 12 | 0 | whole trunk | M-301 | 6 | 55.5 | 16 | 0 | R25-23490 | T3-09 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 9720 |
| 2025-09-29 14:42 | T4 | LEG B | 7 | 0 | whole trunk | M-401 | 5 | 51.4 | 16.1 | 0 | R25-23500 | T4-01 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 22740 |
| 2025-10-07 05:12 | T3 | LEG A | 1 | 0 | T3-03 |   |   | 12.7 | 6 | 0 | R25-23507 | T3-03 | PWR / REPAIRED - C12 | Worn capacitor (C12) | 4260 |
| 2025-10-10 18:53 | T2 | R-1 | 1 | 0 | T2-09 |   |   | 31.3 | 8.8 | 37 | R25-23510 | T2-09 | SURGE / SCRAP - NEW UNIT | Lightning | 2040 |
| 2025-10-16 06:40 | T3 | LEG A | 1 | 0 | T3-02 |   |   | 22.2 | 14.2 | 5 | R25-23517 | T3-02 | PWR / REPAIRED - C12 | Worn capacitor (C12) | 3300 |
| 2025-10-22 05:31 | T4 | LEG B | 1 | 0 | T4-02 |   |   | 10.6 | 3.6 | 0 | R25-23520 | T4-02 | PWR / REPAIRED - C12 | Worn capacitor (C12) | 6600 |
| 2025-10-26 10:44 | T5 | LOADOUT | 8 | 0 | whole trunk | M-501 | 4 | 19.6 | 1.5 | 0 | R25-23523 | T5-07 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 9360 |
| 2025-11-01 14:01 | T3 | LEG A | 12 | 0 | whole trunk | M-301 | 5 | 36.7 | 7.4 | 0 | R25-23529 | T3-12 | SURGE / REPAIRED - D7 | Shorted clamp (D7) | 10200 |
| 2025-11-08 07:44 | T6 | DRYER | 1 | 0 | T6-06 |   |   | 21.9 | 14.3 | 0 | R25-23538 | T6-06 | PWR / REPAIRED - C12 | Worn capacitor (C12) | 2220 |
| 2025-11-14 08:54 | T6 | DRYER | 1 | 0 | T6-11 |   |   | 16.4 | 6.6 | 0 | R25-23546 | T6-11 | PWR / REPAIRED - C12 | Worn capacitor (C12) | 3000 |
| 2025-11-27 06:17 | T6 | DRYER | 0 | 1 | T6-11 |   |   | 4.5 | -14.8 | 0 |   |   |   | Cold, low volts | 93 |
| 2025-11-27 07:34 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 8.3 | -14.8 | 0 |   |   |   | Cold, low volts | 68 |
| 2025-11-27 07:40 | T5 | LOADOUT | 0 | 1 | T5-08 |   |   | 8.3 | -14.8 | 0 |   |   |   | Cold, low volts | 78 |
| 2025-12-04 05:08 | T4 | LEG B | 0 | 1 | T4-06 |   |   | 6.5 | -8.4 | 0 |   |   |   | Cold, low volts | 68 |

… (5 more rows and more columns in the original file)

**Sheet: Repairs\_3yr**

| 80 shop trips, 01/2023 to 12/2025, re-sorted by what was actually wrong |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shop code SURGE covers both a shorted clamp and a real lightning hit. The scrapped boards (burnt traces, missing parts) are the lightning; the rest are D7 alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RMA | Date pulled | Tag | Trunk | Rev | Hours at pull | Complaint | Bench finding | Shop code | Disposition | Billed \$ | Day low, C | Strikes that day | Cause |
| R23-23022 | 2023-01-25 | T5-08 | T5 | D | 2151 | offline at 6 am, back by itself | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.30, D7 OK. | NFF | RETURNED | 95 | -5.8 | 0 | Cold, low volts |
| R23-23027 | 2023-02-03 | T5-07 | T5 | D | 2413 | intermittent, tripped leg at start of shift | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.31, D7 OK. | NFF | RETURNED | 95 | -8.8 | 0 | Cold, low volts |
| R23-23037 | 2023-02-04 | T4-07 | T4 | D | 5416 | drops out early morning, fine by lunch | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.33, D7 OK. | NFF | RETURNED | 95 | -9.4 | 0 | Cold, low volts |
| R23-23044 | 2023-02-10 | T6-11 | T6 | D | 4222 | intermittent, tripped leg at start of shift | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.38. Returned as is. | NFF | RETURNED | 95 | -17.4 | 0 | Cold, low volts |
| R23-23051 | 2023-02-11 | T4-06 | T4 | D | 5559 | intermittent, tripped leg at start of shift | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.38. Returned as is. | NFF | RETURNED | 95 | -7.2 | 0 | Cold, low volts |
| R23-23056 | 2023-04-01 | T4-03 | T4 | D | 6946 | comms down, trip | D7 short A to chassis 0.3 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 185 | -3.1 | 0 | Shorted clamp (D7) |
| R23-23060 | 2023-04-09 | T5-01 | T5 | D | 3945 | lost comms on every box on the trunk | D7 short, heat discoloration under part. U7 passes loopback after D7 removed. Board otherwise clean. | SURGE | REPAIRED - D7 | 185 | 14.6 | 0 | Shorted clamp (D7) |
| R23-23070 | 2023-05-18 | T2-05 | T2 | C | 41692 | water in box | Water in housing thru conduit hub, corrosion at J1. Cleaned, new gasket. | MECH | REPAIRED | 210 | 14 | 16 | Other (water, knocks, sensors) |
| R23-23078 | 2023-06-07 | T5-01 | T5 | D | 4600 | lost comms on every box on the trunk | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | 14.2 | 0 | Shorted clamp (D7) |
| R23-23082 | 2023-06-27 | T4-04 | T4 | D | 8840 | storm last night, box dead | U7 and micro dead, D7 fragmented, R31 open, carbon on cover. Scrapped. | SURGE | SCRAP - NEW UNIT | 1120 | 20.2 | 26 | Lightning |
| R23-23088 | 2023-07-14 | T4-07 | T4 | D | 8718 | HMU shows all nodes offline | D7 shorted both legs to chassis (0.4 ohm), top of pkg discolored. U7 OK. F1 OK. R31/R32 OK. | SURGE | REPAIRED - D7 | 185 | 25.4 | 0 | Shorted clamp (D7) |
| R23-23097 | 2023-08-04 | T4-06 | T4 | D | 8977 | comms down, trip | D7 short A to chassis 0.6 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 185 | 20.2 | 0 | Shorted clamp (D7) |
| R23-23107 | 2023-08-22 | T3-07 | T3 | D | 12569 | whole trunk down, pulled this one and it came back | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | 22 | 0 | Shorted clamp (D7) |
| R23-23116 | 2023-09-05 | T4-01 | T4 | C | 10452 | HMU shows all nodes offline | A-chassis 1.0 ohm, D7. U7, U3 OK. No tracking or pitting anywhere. | SURGE | REPAIRED - D7 | 185 | 17 | 0 | Shorted clamp (D7) |
| R23-23124 | 2023-09-13 | T3-10 | T3 | C | 13000 | dead trunk again - found by unplugging one at a time | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | 13.2 | 0 | Shorted clamp (D7) |
| R23-23127 | 2023-09-26 | T1-09 | T1 | C | 46583 | RTD ch 3 reads -200 | Ch 3 input open, RTD terminal block cracked. Replaced TB. | SENSOR | REPAIRED | 210 | 11.4 | 12 | Other (water, knocks, sensors) |
| R23-23137 | 2023-10-08 | T6-10 | T6 | D | 10004 | storm, box dead, smells burnt | D7 blown open (half the pkg missing), U7 dead all pins, trace to J2-A vaporized. F1 open, D2 short. Scrap. | SURGE | SCRAP - NEW UNIT | 1120 | 8.2 | 48 | Lightning |
| R23-23145 | 2023-10-11 | T4-07 | T4 | D | 10113 | comm fail, trunk dead | D7 short A to chassis 0.3 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 185 | 16.6 | 0 | Shorted clamp (D7) |
| R23-23149 | 2023-11-13 | T4-02 | T4 | D | 12323 | dead trunk again - found by unplugging one at a time | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | 6.4 | 0 | Shorted clamp (D7) |
| R23-23155 | 2023-11-22 | T5-03 | T5 | D | 9428 | dead trunk again - found by unplugging one at a time | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | 1.4 | 0 | Shorted clamp (D7) |
| R23-23163 | 2023-12-12 | T6-11 | T6 | D | 11020 | intermittent, tripped leg at start of shift | NFF, all tests pass. C12 0.30 ohm. | NFF | RETURNED | 95 | -10.6 | 0 | Cold, low volts |
| R23-23173 | 2023-12-15 | T4-07 | T4 | D | 10978 | intermittent, tripped leg at start of shift | Tested good. Comms, rails, RTD channels all in spec. C12 ESR 0.38. Returned. | NFF | RETURNED | 95 | -7.5 | 0 | Cold, low volts |
| R23-23182 | 2023-12-30 | T3-04 | T3 | D | 15570 | comms down, trip | A-chassis 1.2 ohm, D7. U7, U3 OK. No tracking or pitting anywhere. | SURGE | REPAIRED - D7 | 185 | -8.9 | 0 | Shorted clamp (D7) |
| R24-23192 | 2024-01-02 | T5-08 | T5 | D | 9591 | drops out early morning, fine by lunch | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.29, D7 OK. | NFF | RETURNED | 95 | -10.6 | 0 | Cold, low volts |
| R24-23201 | 2024-01-21 | T6-10 | T6 | D | 2460 | intermittent, tripped leg at start of shift | NFF, all tests pass. C12 0.36 ohm. | NFF | RETURNED | 95 | -15.4 | 0 | Cold, low volts |
| R24-23205 | 2024-01-22 | T5-06 | T5 | D | 10875 | intermittent, tripped leg at start of shift | Tested good. Comms, rails, RTD channels all in spec. C12 ESR 0.33. Returned. | NFF | RETURNED | 95 | -13.9 | 0 | Cold, low volts |
| R24-23210 | 2024-01-22 | T5-03 | T5 | D | 10155 | comm fail, trunk dead | D7 shorted both legs to chassis (1.2 ohm), top of pkg discolored. U7 OK. F1 OK. R31/R32 OK. | SURGE | REPAIRED - D7 | 185 | -13.9 | 0 | Shorted clamp (D7) |
| R24-23218 | 2024-02-07 | T2-08 | T2 | C | 48273 | hit by skid steer | Housing cracked at hub. New housing. | MECH | REPAIRED | 210 | -13 | 0 | Other (water, knocks, sensors) |
| R24-23227 | 2024-02-09 | T4-07 | T4 | D | 11798 | HMU shows all nodes offline | D7 short A to chassis 0.4 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 185 | -8.4 | 0 | Shorted clamp (D7) |
| R24-23235 | 2024-02-10 | T6-08 | T6 | D | 12827 | drops out early morning, fine by lunch | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.33, D7 OK. | NFF | RETURNED | 95 | -13.3 | 0 | Cold, low volts |
| R24-23245 | 2024-02-13 | T6-09 | T6 | D | 13042 | intermittent, tripped leg at start of shift | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.33. Returned as is. | NFF | RETURNED | 95 | -9.5 | 0 | Cold, low volts |
| R24-23251 | 2024-03-02 | T6-11 | T6 | D | 12359 | offline at 6 am, back by itself | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.35, D7 OK. | NFF | RETURNED | 95 | -15.9 | 0 | Cold, low volts |
| R24-23259 | 2024-03-23 | T3-03 | T3 | D | 17795 | lost comms on every box on the trunk | D7 short A to chassis 1.2 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 185 | 10.8 | 0 | Shorted clamp (D7) |
| R24-23264 | 2024-04-01 | T3-05 | T3 | D | 18031 | dead after lightning, no LEDs | D7 blown open (half the pkg missing), U7 dead all pins, trace to J2-A vaporized. F1 open, D2 short. Scrap. | SURGE | SCRAP - NEW UNIT | 1120 | 7.4 | 26 | Lightning |
| R24-23268 | 2024-06-05 | T5-07 | T5 | D | 13458 | dead trunk again - found by unplugging one at a time | D7 short A to chassis 1.3 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 185 | 15.9 | 0 | Shorted clamp (D7) |
| R24-23278 | 2024-06-06 | T3-03 | T3 | D | 19090 | whole trunk down, pulled this one and it came back | D7 short, heat discoloration under part. U7 passes loopback after D7 removed. Board otherwise clean. | SURGE | REPAIRED - D7 | 185 | 12.5 | 0 | Shorted clamp (D7) |
| R24-23283 | 2024-06-11 | T4-07 | T4 | D | 14288 | comms down, trip | D7 short A to chassis 1.2 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 185 | 20.7 | 12 | Shorted clamp (D7) |
| R24-23287 | 2024-06-27 | T3-05 | T3 | D | 2040 | whole trunk down, pulled this one and it came back | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | 24.3 | 0 | Shorted clamp (D7) |
| R24-23293 | 2024-07-21 | T3-12 | T3 | D | 20553 | comms down, trip | D7 short A to chassis 0.8 ohm, body bubbled. U7 good with D7 pulled. No arc marks. | SURGE | REPAIRED - D7 | 185 | 15 | 0 | Shorted clamp (D7) |
| R24-23302 | 2024-08-08 | T5-05 | T5 | D | 15764 | dead trunk again - found by unplugging one at a time | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | 22.9 | 0 | Shorted clamp (D7) |
| R24-23310 | 2024-10-02 | T6-07 | T6 | C | 18362 | RTD channels jumping | Mux U5 bad. Replaced. | SENSOR | REPAIRED | 210 | 12.4 | 0 | Other (water, knocks, sensors) |
| R24-23320 | 2024-10-05 | T3-10 | T3 | C | 21620 | comms down, trip | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | 14.8 | 0 | Shorted clamp (D7) |
| R24-23328 | 2024-10-11 | T5-04 | T5 | D | 17054 | storm, box dead, smells burnt | Arc tracks J2 to chassis, U7 cracked, D2 short, F1 open. BER. | SURGE | SCRAP - NEW UNIT | 1120 | 15 | 27 | Lightning |
| R24-23331 | 2024-10-28 | T3-06 | T3 | D | 22932 | comms down, trip | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | 4.2 | 0 | Shorted clamp (D7) |
| R24-23336 | 2024-11-02 | T6-11 | T6 | D | 17512 | goes in and out when its cold | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.26. Returned as is. | NFF | RETURNED | 95 | -5.8 | 0 | Cold, low volts |
| R24-23340 | 2024-11-07 | T4-07 | T4 | D | 17415 | intermittent, tripped leg at start of shift | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.33. Returned as is. | NFF | RETURNED | 95 | -7 | 0 | Cold, low volts |
| R24-23349 | 2024-11-15 | T3-04 | T3 | D | 22727 | wont stay up | C12 vent raised, ESR 5.5 ohm, 103 uF. D7/U7 OK. | PWR | REPAIRED - C12 | 165 | 18.9 | 0 | Worn capacitor (C12) |
| R24-23359 | 2024-11-20 | T3-10 | T3 | C | 22135 | box full of dust, cover was loose | Cover bolts missing, dust on board. Cleaned, tested good. Remind customer re: cover bolts. | MECH | REPAIRED | 210 | 10.8 | 0 | Other (water, knocks, sensors) |
| R24-23369 | 2024-12-13 | T5-08 | T5 | D | 17389 | intermittent, tripped leg at start of shift | Tested good. Comms, rails, RTD channels all in spec. C12 ESR 0.35. Returned. | NFF | RETURNED | 95 | -10 | 0 | Cold, low volts |
| R25-23378 | 2025-01-02 | T3-07 | T3 | D | 24044 | HMU shows all nodes offline | D7 shorted both legs to chassis (1.1 ohm), top of pkg discolored. U7 OK. F1 OK. R31/R32 OK. | SURGE | REPAIRED - D7 | 185 | -15 | 0 | Shorted clamp (D7) |
| R25-23381 | 2025-01-20 | T4-06 | T4 | D | 21232 | goes in and out when its cold | Tested good. Comms, rails, RTD channels all in spec. C12 ESR 0.34. Returned. | NFF | RETURNED | 95 | -7.9 | 0 | Cold, low volts |
| R25-23390 | 2025-01-27 | T3-05 | T3 | D | 6721 | comms down, trip | D7 failed short, case swollen. Replaced D7 only, U7 original and passes. | SURGE | REPAIRED - D7 | 185 | -6.4 | 0 | Shorted clamp (D7) |
| R25-23395 | 2025-01-29 | T6-11 | T6 | D | 18971 | drops out early morning, fine by lunch | NFF. Runs 72 hr on 24 V bench supply. C12 ESR 0.30, D7 OK. | NFF | RETURNED | 95 | -10 | 0 | Cold, low volts |
| R25-23405 | 2025-02-03 | T4-07 | T4 | D | 18755 | offline at 6 am, back by itself | NFF, all tests pass. C12 0.26 ohm. | NFF | RETURNED | 95 | -20.1 | 0 | Cold, low volts |
| R25-23415 | 2025-02-16 | T6-10 | T6 | D | 11214 | drops out early morning, fine by lunch | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.35. Returned as is. | NFF | RETURNED | 95 | -5.6 | 0 | Cold, low volts |
| R25-23425 | 2025-02-16 | T4-05 | T4 | D | 23220 | offline at 6 am, back by itself | No fault found. Cold soak at -15 C on 24 V 24 hr no resets. ESR 0.27. Returned as is. | NFF | RETURNED | 95 | -5.6 | 0 | Cold, low volts |
| R25-23429 | 2025-04-09 | T3-08 | T3 | D | 26776 | dead trunk again - found by unplugging one at a time | D7 short, heat discoloration under part. U7 passes loopback after D7 removed. Board otherwise clean. | SURGE | REPAIRED - D7 | 185 | 8.6 | 12 | Shorted clamp (D7) |

… (23 more rows in the original file)

**Sheet: Voltage**

| Voltage at every box: as found, with the plan, at 28 V, and with isolated boxes everywhere |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each box is a constant-power load plus its 144 ohm heater. 14 passes of the same equation, columns N on. Conductor length counts out and back. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 AWG stranded copper at 75 C, ohm per 1000 ft |   |   |   |   |   |   | 3.14 |   |   |   |   |   |   |   |   |
| 12 AWG stranded copper at 75 C, ohm per 1000 ft |   |   |   |   |   |   | 1.98 |   |   |   |   |   |   |   |   |
| Temp coefficient per C |   |   |   |   |   |   | 0.0032 |   |   |   |   |   |   |   |   |
| GN-40 electronics, W |   |   |   |   |   |   | 3.2 |   |   |   |   |   |   |   |   |
| GN-40i electronics, W |   |   |   |   |   |   | 4.6 |   |   |   |   |   |   |   |   |
| Heater, ohm |   |   |   |   |   |   | 144 |   |   |   |   |   |   |   |   |
| GN-40 drops out at J1, typical, V  (1.10 V x 14 + 0.5 V) |   |   |   |   |   |   | 15.9 |   |   |   |   |   |   |   |   |
| GN-40 drops out at J1, highest, V  (1.15 V x 14 + 0.5 V) |   |   |   |   |   |   | 16.6 |   |   |   |   |   |   |   |   |
| GN-40i shuts off below, V |   |   |   |   |   |   | 18 |   |   |   |   |   |   |   |   |
| Case | Trunk | Box | Position | Cable ft from supply | Spare pair length ft (0 = none) | Wire AWG | Heater on | Box W | Conductor temp C | Supply V | Ohm per ft (one wire) | Start V | Pass 1 | Pass 2 | Pass 3 |
| As found, cold | T1 | T1-01 | INT | 45 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 23.0681 | 23.0675 | 23.0675 |
| As found, cold | T1 | T1-02 | INT | 67 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 22.645 | 22.6442 | 22.6442 |
| As found, cold | T1 | T1-03 | INT | 87 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 22.29 | 22.289 | 22.289 |
| As found, cold | T1 | T1-04 | INT | 109 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.932 | 21.9309 | 21.9309 |
| As found, cold | T1 | T1-05 | INT | 127 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.6657 | 21.6645 | 21.6645 |
| As found, cold | T1 | T1-06 | INT | 145 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.4261 | 21.4248 | 21.4248 |
| As found, cold | T1 | T1-07 | INT | 159 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.2604 | 21.259 | 21.259 |
| As found, cold | T1 | T1-08 | INT | 173 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.1154 | 21.1139 | 21.1139 |
| As found, cold | T1 | T1-09 | GAL | 193 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 20.9379 | 20.9363 | 20.9363 |
| As found, cold | T1 | T1-10 | INT | 207 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 20.8344 | 20.8327 | 20.8327 |
| As found, cold | T1 | T1-11 | INT | 227 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 20.716 | 20.7143 | 20.7143 |
| As found, cold | T1 | T1-12 | GAL | 247 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 20.6273 | 20.6254 | 20.6254 |
| As found, cold | T1 | T1-13 | GAL | 269 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 20.5622 | 20.5603 | 20.5603 |
| As found, cold | T1 | T1-14 | GAL | 279 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 20.5474 | 20.5455 | 20.5455 |
| As found, cold | T2 | T2-01 | PIT | 90 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 22.9382 | 22.9507 | 22.951 |
| As found, cold | T2 | T2-02 | PIT | 110 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 22.717 | 22.7313 | 22.7318 |
| As found, cold | T2 | T2-03 | PIT | 138 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 22.4278 | 22.4438 | 22.4443 |
| As found, cold | T2 | T2-04 | PIT | 164 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 22.1784 | 22.1952 | 22.1958 |
| As found, cold | T2 | T2-05 | PIT | 180 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 22.0367 | 22.0537 | 22.0544 |
| As found, cold | T2 | T2-06 | PIT | 202 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.858 | 21.875 | 21.8757 |
| As found, cold | T2 | T2-07 | INT | 220 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.7251 | 21.7418 | 21.7425 |
| As found, cold | T2 | T2-08 | INT | 244 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.5833 | 21.5998 | 21.6005 |
| As found, cold | T2 | T2-09 | INT | 262 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.5035 | 21.5199 | 21.5206 |
| As found, cold | T2 | T2-10 | PIT | 276 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.4623 | 21.4785 | 21.4792 |
| As found, cold | T2 | T2-11 | PIT | 290 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.4313 | 21.4474 | 21.4481 |
| As found, cold | T2 | T2-12 | INT | 310 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 21.4017 | 21.4178 | 21.4186 |
| As found, cold | T3 | T3-01 | INT | 360 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.9704 | 19.9471 | 19.9465 |
| As found, cold | T3 | T3-02 | GAL | 380 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.7652 | 19.7407 | 19.74 |
| As found, cold | T3 | T3-03 | GAL | 402 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.5599 | 19.5342 | 19.5335 |
| As found, cold | T3 | T3-04 | GAL | 412 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.476 | 19.4497 | 19.449 |
| As found, cold | T3 | T3-05 | GAL | 428 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.3566 | 19.3295 | 19.3287 |
| As found, cold | T3 | T3-06 | GAL | 440 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.2782 | 19.2506 | 19.2498 |
| As found, cold | T3 | T3-07 | GAL | 456 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.1887 | 19.1604 | 19.1596 |
| As found, cold | T3 | T3-08 | GAL | 472 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.1141 | 19.0852 | 19.0844 |
| As found, cold | T3 | T3-09 | GAL | 486 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.0618 | 19.0326 | 19.0318 |
| As found, cold | T3 | T3-10 | INT | 508 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 19.0003 | 18.9705 | 18.9697 |
| As found, cold | T3 | T3-11 | GAL | 532 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 18.9555 | 18.9254 | 18.9246 |
| As found, cold | T3 | T3-12 | INT | 558 | 0 | 12 | 1 | 3.2 | 10 | 24 | 0.0016 | 21.6 | 18.9312 | 18.901 | 18.9001 |
| As found, cold | T4 | T4-01 | PIT | 730 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 16.9842 | 16.6036 | 16.5422 |
| As found, cold | T4 | T4-02 | GAL | 746 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 16.8422 | 16.4565 | 16.394 |
| As found, cold | T4 | T4-03 | INT | 770 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 16.6647 | 16.2723 | 16.2086 |
| As found, cold | T4 | T4-04 | GAL | 808 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 16.4399 | 16.0387 | 15.9733 |
| As found, cold | T4 | T4-05 | GAL | 844 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 16.2801 | 15.8725 | 15.8059 |
| As found, cold | T4 | T4-06 | GAL | 880 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 16.1736 | 15.7617 | 15.6942 |
| As found, cold | T4 | T4-07 | INT | 910 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 16.1292 | 15.7155 | 15.6477 |
| As found, cold | T5 | T5-01 | PIT | 580 | 0 | 14 | 0 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 17.5679 | 17.2911 | 17.2551 |
| As found, cold | T5 | T5-02 | INT | 604 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 17.3193 | 17.0352 | 16.9981 |
| As found, cold | T5 | T5-03 | GAL | 632 | 0 | 14 | 1 | 3.2 | 10 | 24 | 0.0025 | 21.6 | 17.0708 | 16.779 | 16.7407 |

… (464 more rows and more columns in the original file)

**Sheet: Temp\_hours**

| Hours at each housing air temperature, 2025 loggers (1 C bins) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counted from enclosure\_temps\_2025\_hourly.csv, 8,760 hours per logger. 2026 is assumed to repeat 2025. |   |   |   |   |   |   |   |   |
| Housing air, C | GAL full year | INT full year | PIT full year | GAL Jan-Nov | INT Jan-Nov | PIT Jan-Nov | RC-085 life at that temp, h | RC-112 life at that temp, h |
| 4 | 66 | 58 | 0 | 52 | 47 | 0 | 315173 | 3,151,729.70 |
| 5 | 137 | 128 | 0 | 110 | 104 | 0 | 294067 | 2,940,667.79 |
| 6 | 198 | 208 | 0 | 163 | 166 | 0 | 274374 | 2,743,740.06 |
| 7 | 211 | 195 | 0 | 165 | 156 | 0 | 256000 | 2560000 |
| 8 | 271 | 311 | 0 | 203 | 255 | 0 | 238856 | 2,388,564.46 |
| 9 | 198 | 219 | 0 | 153 | 174 | 0 | 222861 | 2,228,609.44 |
| 10 | 161 | 218 | 0 | 119 | 165 | 0 | 207937 | 2,079,366.13 |
| 11 | 132 | 137 | 0 | 111 | 94 | 0 | 194012 | 1,940,117.21 |
| 12 | 180 | 164 | 0 | 146 | 114 | 0 | 181019 | 1,810,193.36 |
| 13 | 166 | 165 | 0 | 145 | 119 | 0 | 168897 | 1,688,970.13 |
| 14 | 215 | 213 | 0 | 171 | 167 | 0 | 157586 | 1,575,864.85 |
| 15 | 178 | 190 | 0 | 156 | 148 | 0 | 147033 | 1,470,333.89 |
| 16 | 212 | 280 | 254 | 192 | 220 | 254 | 137187 | 1,371,870.03 |
| 17 | 173 | 271 | 1446 | 143 | 231 | 1446 | 128000 | 1280000 |
| 18 | 204 | 296 | 974 | 179 | 255 | 712 | 119428 | 1,194,282.23 |
| 19 | 184 | 240 | 625 | 173 | 224 | 305 | 111430 | 1,114,304.72 |
| 20 | 233 | 292 | 689 | 207 | 272 | 527 | 103968 | 1,039,683.07 |
| 21 | 187 | 270 | 542 | 172 | 249 | 542 | 97005.9 | 970059 |
| 22 | 225 | 319 | 685 | 212 | 304 | 685 | 90509.7 | 905097 |
| 23 | 189 | 280 | 578 | 173 | 276 | 578 | 84448.5 | 844485 |
| 24 | 221 | 321 | 871 | 199 | 305 | 871 | 78793.2 | 787932 |
| 25 | 190 | 255 | 1070 | 175 | 246 | 1070 | 73516.7 | 735167 |
| 26 | 252 | 264 | 1026 | 235 | 259 | 1026 | 68593.5 | 685935 |
| 27 | 198 | 218 | 0 | 185 | 218 | 0 | 64000 | 640000 |
| 28 | 243 | 305 | 0 | 223 | 305 | 0 | 59714.1 | 597141 |
| 29 | 199 | 234 | 0 | 192 | 234 | 0 | 55715.2 | 557152 |
| 30 | 237 | 305 | 0 | 221 | 305 | 0 | 51984.2 | 519842 |
| 31 | 183 | 237 | 0 | 175 | 237 | 0 | 48502.9 | 485029 |
| 32 | 214 | 297 | 0 | 194 | 297 | 0 | 45254.8 | 452548 |
| 33 | 165 | 237 | 0 | 160 | 237 | 0 | 42224.3 | 422243 |
| 34 | 198 | 257 | 0 | 194 | 257 | 0 | 39396.6 | 393966 |
| 35 | 148 | 192 | 0 | 142 | 192 | 0 | 36758.3 | 367583 |
| 36 | 176 | 229 | 0 | 173 | 229 | 0 | 34296.8 | 342968 |
| 37 | 124 | 179 | 0 | 123 | 179 | 0 | 32000 | 320000 |
| 38 | 161 | 182 | 0 | 154 | 182 | 0 | 29857.1 | 298571 |
| 39 | 121 | 119 | 0 | 119 | 119 | 0 | 27857.6 | 278576 |
| 40 | 145 | 141 | 0 | 145 | 141 | 0 | 25992.1 | 259921 |
| 41 | 108 | 103 | 0 | 107 | 103 | 0 | 24251.5 | 242515 |
| 42 | 127 | 99 | 0 | 125 | 99 | 0 | 22627.4 | 226274 |
| 43 | 103 | 33 | 0 | 103 | 33 | 0 | 21112.1 | 211121 |
| 44 | 131 | 30 | 0 | 131 | 30 | 0 | 19698.3 | 196983 |
| 45 | 83 | 17 | 0 | 83 | 17 | 0 | 18379.2 | 183792 |
| 46 | 119 | 19 | 0 | 119 | 19 | 0 | 17148.4 | 171484 |
| 47 | 96 | 8 | 0 | 96 | 8 | 0 | 16000 | 160000 |
| 48 | 105 | 12 | 0 | 105 | 12 | 0 | 14928.5 | 149285 |
| 49 | 78 | 4 | 0 | 78 | 4 | 0 | 13928.8 | 139288 |
| 50 | 93 | 9 | 0 | 93 | 9 | 0 | 12996 | 129960 |
| 51 | 59 | 0 | 0 | 59 | 0 | 0 | 12125.7 | 121257 |
| 52 | 94 | 0 | 0 | 94 | 0 | 0 | 11313.7 | 113137 |
| 53 | 44 | 0 | 0 | 44 | 0 | 0 | 10556.1 | 105561 |
| 54 | 68 | 0 | 0 | 68 | 0 | 0 | 9849.16 | 98491.6 |
| 55 | 58 | 0 | 0 | 58 | 0 | 0 | 9189.59 | 91895.9 |
| 56 | 57 | 0 | 0 | 57 | 0 | 0 | 8574.19 | 85741.9 |
| 57 | 45 | 0 | 0 | 45 | 0 | 0 | 8000 | 80000 |
| 58 | 43 | 0 | 0 | 43 | 0 | 0 | 7464.26 | 74642.6 |
| 59 | 34 | 0 | 0 | 34 | 0 | 0 | 6964.4 | 69644 |
| 60 | 39 | 0 | 0 | 39 | 0 | 0 | 6498.02 | 64980.2 |

… (17 more rows in the original file)

**Sheet: Sources\_assumptions**

| Where the numbers came from and what was assumed |   |
|---|---|
| Item | Source or assumption |
| Trips, resets, motor starts | HMU24\_event\_log\_2025.csv. Only 2025 was logged, so trip counts are one year. |
| Shop trips | repair\_history\_acct20418.xlsx, 80 records. |
| "No fault found" = cold, low volts | Inference. All 25 were on T4, T5 or T6, all on days with a low of -5.6 C or colder, and the bench supply is a steady 24 V so the shop cannot reproduce it. T4-07 and T6-11 restarted in front of Otis at 15.4 to 15.7 V. |
| Cold resets | 363 resets outside the C12 failures, all on T4, T5, T6, all 3 AM to 10 AM, every one with gallery housing air at or below 9.9 C (heaters stay on until 10 C). |
| C12 capacitor history | Boxes repaired for D7 went back with their old C12. Rev D units built or C12s changed before 03/2025 have RC-085; after that RC-112. Rev C has RC-112. |
| Temperatures | Three loggers, one per position type. 2026 assumed the same as 2025. |
| C12 hours to 11/30/2026 | Box assumed powered around the clock. |
| Wire resistance | NEC Chapter 9 Table 8, stranded uncoated copper, corrected for temperature. Model tuned to Otis's readings with one temperature per case. |
| D2 and D7 limits | SM712 and SMBJ24A published maker data. The -7/+12 V figure also appears for the SP-2 in our data book 7.6. |
| Spare pair on T5 and T6 | Joined at the supply and at J1 of the last box only. Each J1 terminal takes two conductors, and the in-between boxes already use both. |
| GN-40i capacitor | The data book gives C12 data for the GN-40 only. No life estimate made for the GN-40i. |
| Listing limits | Component work only at the Enid shop. BR-1 and PS-5 are ordinary-location equipment and have not been evaluated inside any dust-ignitionproof box. |
| Colors | Blue text on yellow = input you can change. Black = formula or record. |
