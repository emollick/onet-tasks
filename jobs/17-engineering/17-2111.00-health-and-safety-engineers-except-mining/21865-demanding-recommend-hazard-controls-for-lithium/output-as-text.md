# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Battery\_pack\_recommendation\_and\_procedures.docx

[Open the file](output/Battery_pack_recommendation_and_procedures.docx) · Word document, 122 KB

**To:** David Holmes, President  
**From:** Jin Howell, Product Safety Engineer  
**Copy:** Rosemary Murray, Director of Quality and Operations  
**Date:** January 23, 2026

#### Recommendation

The two packs most likely vented for two different reasons, and our inspection could catch neither. MP8-1447 was built entirely from recovered, partly used cells. MP16-0546 was soaked in a part of the oven that reaches about 187 °C. The cells are rated to 165 °C, and lithium melts at about 180 °C.

I checked all 132 packs in the build log. **Seventeen more packs in customers’ hands should come out of use, and 18 of the 36 packs in our cage must never ship.** The procedures in this document are written to stop each cause. I recommend that you approve them for use from Monday, January 26.

##### Your three questions

- **Recovered cells: end the program.** No test supports it. The best test we can run, 1.0 A for 300 seconds, rejects a nearly empty cell but gives the same reading for 7.7 Ah left as for 23.4 Ah.

- **Equipment: buy seven items for \$48,750 before tax.** They are Q4, Q5, Q6, Q7, Q9, Q10 and Q11. Do not buy the X-ray cabinet, cell sorter, new load tester, carbon dioxide extinguisher or leak detector.

- **Deliveries: 50 of the 54 packs can ship on time. SO-4486 for Kirbyville should wait.** It ships 10 of 14 on February 13 and the last four on February 25 or later. This depends on 48 new cells, now on hold, passing the longer load test. If none pass, it ships four and 10 wait.

##### Decisions I need from you

- Sign the procedures, which replace QP-07 Rev D and SP-03 Rev B.

- Approve the equipment list.

- Approve the customer notice on the last page. Please telephone Anahuac first: MP8-1464 had nearly the same heat as the pack that vented on the rack. You may want counsel to read the notice, but that should not delay the calls.

- Send Mr. Lucas the shop procedures (pages 7 to 10) with the notice. Together they answer the three conditions in his letter.

- Name someone to release packs while Ms. Murray is traveling. QP-07 gives that duty to her alone, and 16 packs are due out on January 30.

##### What cannot wait for Monday

**Drum 3 is booked for pickup by a scrap metal dealer on Wednesday, January 28.** It holds five returned packs that read zero volts. We called them discharged. A blown fuse inside the pack gives the same reading with the cells still charged, and I believe that is what happened. The pickup must be canceled. Work on recovered cells should also stop today, and the 18 bad packs should leave the building, starting with MP16-0549, MP8-1469, MP16-0557 and MP8-1482 from the hottest oven positions.

#### What we found

| **Hazard**                        | **What the records show**                                                                                                                                                                                                                     | **Shipped** | **In cage** |
|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|-------------|
| **Used cells mixed into strings** | 53 recovered cells are in 18 packs. In a series string the emptiest cell runs out first, and the others then force it below zero volts. The cell maker warns that this can cause venting. MP8-1447 had eight used cells from three old packs. | 11          | 7           |
| **Oven too hot**                  | Contractors moved the control sensor in November. Since November 17, four of the 12 rack positions peak between 169.6 and 187.5 °C. The survey reported this on December 22, and we kept using them.                                          | 6           | 9           |
| **Backward or dead cell**         | Six strings read 3.7 or 7.3 V low before potting. QP-07 calls that reading “for information.”                                                                                                                                                 | 3           | 3           |
| **Shorted blocking diode**        | Two MP-16 packs read 29.3 V at the connector where 28.7 V is normal. One string can charge the other.                                                                                                                                         | 1           | 1           |
| **Live packs treated as scrap**   | Five returned packs read zero volts after as few as 7 run hours. SP-03 sends them to metal scrap.                                                                                                                                             | 5 in Drum 3 |             |
| **Wrong emergency steps**         | SP-03 tells people to use carbon dioxide, dry chemical and water. All three can react with burning lithium. Water on leaked electrolyte makes toxic gas.                                                                                      |             |             |

Some packs have two faults, so the columns add to more than 19 shipped and 18 in the cage. The shipped columns include the two vented packs.

**Why inspection missed them.** The final test passes any pack at 21.0 V or higher. A sound MP-8 reads about 29.3 V, and one with a backward cell reads 22.0 V and passes. In an MP-16 the good string hides the bad one completely.

**Records that mislead.** The build log shows packs as first built. Two packs, MP16-0539 and MP8-1485, gained a recovered cell at rework. Two more, MP8-1455 and MP8-1477, hold used cells that were never logged. I found those because their serial numbers appear twice. Three packs look bad and are not: MP16-0523, MP8-1471 and MP8-1446. The workbook gives the reason for each.

**The oven can still be used.** Eight of the 12 positions meet both limits at a 160 °C set point: Mr. Lucas’s 150 °C minimum and the cells’ 165 °C maximum. A lower set point is no answer. At 150 °C those eight positions fall below his minimum. One of the eight, S3M, peaks at 163.8 °C, so I have given it to a dummy pack that carries the cutout sensor. That leaves seven positions, or 14 packs a day, which is more than we build.

#### Recovered cells: the test and the limit

In November Mr. Hansen loaded 72 cells and then ran each one down to measure what was left. The result settles the question.

(picture: Scatter chart. Recovered cells holding 7.7 to 23.4 Ah read the same voltage under load as new cells. Only cells below 5 Ah read lower.)

A 300 second test at 3.32 V finds the six nearly empty cells. The other 18 recovered cells read 3.37 to 3.44 V, the same as new cells, though they held anywhere from 7.7 to 23.4 Ah. At 0.8 A the weakest of these is empty in about 10 hours. Run hours do not help, because some customers do not report them and we do not know the current drawn. The only test that shows what is left uses the cell up.

**Use the 300 second test on new cells.** Our 5 second test rejects good cells. Cells that have been in storage dip when first loaded and then recover. In the study, 14 of 24 stored cells read below 3.00 V at 5 seconds, yet all 24 delivered at least 26.3 Ah. The 48 new cells on hold in bin H-01 failed the same way. They get one 300 second test and go back to stock if they pass.

**The saving.** Ending the program gives up the \$112,000 a year. I have not seen how that figure was reached. The logs show 171 cells passed since June but only 53 traced to packs, so the true saving may be smaller.

**Mr. Lucas’s 3.65 V limit.** We should adopt it, because it finds a dead cell. He should know it would not have prevented either event. All 24 recovered cells in the study read above 3.65 V, including one with 1.8 Ah left.

#### Equipment

| **Ref** | **Item**                         | **Price**    | **Decision** | **Reason**                                                                                        |
|---------|----------------------------------|--------------|--------------|---------------------------------------------------------------------------------------------------|
| **Q4**  | String and diode fixture TF-4    | \$6,200      | **Buy**      | Checks each string and diode before potting. That step would have stopped eight of the bad packs. |
| **Q5**  | Oven duct rework and resurvey    | \$9,800      | **Buy**      | Removes the cause of the hot shelf. Do the work after the February orders.                        |
| **Q6**  | Oven over-temperature cutout     | \$2,350      | **Buy**      | OV-2 has nothing to stop it if the controller fails.                                              |
| **Q7**  | Class D extinguishers, set of 4  | \$2,900      | **Buy**      | The right agent for lithium, for trained people only.                                             |
| **Q9**  | Gas detection, two points        | \$7,600      | **Buy**      | Warns people before they walk into the gas.                                                       |
| **Q10** | Outdoor storage locker           | \$16,500     | **Buy**      | Gets bad packs and returns out of the main building.                                              |
| **Q11** | Battery shipping kits, set of 10 | \$3,400      | **Buy**      | Needed to bring packs back by road. The hauler supplies packaging for the rest.                   |
|         | **Total to buy**                 | **\$48,750** |              |                                                                                                   |
| **Q1**  | X-ray cabinet                    | \$148,000    | Do not buy   | Three times the budget. It shows neither charge left nor heat damage.                             |
| **Q2**  | Open-circuit cell sorter         | \$22,500     | Do not buy   | Open-circuit voltage does not show charge left.                                                   |
| **Q3**  | 16 channel load tester           | \$18,400     | Do not buy   | BT-8 can run the new test on 240 cells a day. We weld 64.                                         |
| **Q8**  | Carbon dioxide extinguisher      | \$1,850      | Do not buy   | Carbon dioxide feeds a lithium fire.                                                              |
| **Q12** | Helium leak detector             | \$31,000     | Do not buy   | A leak test finds neither a used cell nor an overheated one.                                      |

I read your \$50,000 as before tax. At 8.25% tax the seven items come to \$52,772. If tax must fit inside the \$50,000, hold Q9 until next quarter. The other six come to \$44,545 with tax.

#### Deliveries

| **Order**   | **Customer**           | **Promised** | **What ships**                                          |
|-------------|------------------------|--------------|---------------------------------------------------------|
| **SO-4471** | Tres Palacios, 12 MP-8 | January 30   | 12 on January 30, all from the cage                     |
| **SO-4474** | Anahuac, 4 MP-16       | January 30   | 4 on January 30, all from the cage                      |
| **SO-4480** | Tres Palacios, 8 MP-16 | February 6   | 8 by February 6. One from the cage, seven new           |
| **SO-4482** | Anahuac, 10 MP-8       | February 6   | 10 on February 6, complete. One from the cage, nine new |
| **SO-4489** | Tres Palacios, 6 MP-16 | February 13  | 6 by February 13, all new. Ready February 6             |
| **SO-4486** | Kirbyville, 14 MP-8    | February 13  | **Waits.** 10 on February 13, 4 on February 25 or later |

The January 19 supply plan counts 36 good packs in the cage and 431 cells. There are 18 good packs. Of the 431 cells, 119 are recovered and cannot be used. We need 392 new cells and have 360 with the held lot, so we are four MP-8 packs short until 400 cells arrive on February 17. Kirbyville’s order is shelf stock, and that customer will take a balance in March. The other customers have rigs, crew changes or complete shipments waiting. The February 17 cells would also cover replacements for all 19 withdrawn and vented packs, if you choose to offer them.

**Where the plan is tight.** There are no spare cells. Three of the MP-16 packs for SO-4480 finish on February 6, the day they are due. If the oven cutout is late, an attended soak (step 6.9) keeps the dates. Mr. Lucas will accept nothing until he has our answers in writing, so his notice and the procedures must reach him before January 30. The workbook has the day-by-day schedule.

#### Packs to take out of use

| **Customer**        | **MP-8**                                                         | **MP-16**                                  | **Left in service** |
|---------------------|------------------------------------------------------------------|--------------------------------------------|---------------------|
| **Tres Palacios**   | 1439, 1455, 1458. Vented: 1447                                   | 0531, 0534, 0539, 0542, 0543. Vented: 0546 | 31                  |
| **Anahuac**         | 1425, 1433, 1443, 1459, **1464 (collect first)**                 | 0536                                       | 24                  |
| **Kirbyville**      | 1462                                                             | 0526, 0541                                 | 18                  |
| **Our cage, scrap** | 1468, 1469, 1472, 1474, 1476, 1477, 1480, 1482, 1483, 1485, 1487 | 0549, 0550, 0552, 0554, 0555, 0557, 0558   |                     |

Mr. Lucas proposes to send his packs by next day air. He must not. Federal rules bar defective lithium batteries from aircraft (49 CFR 173.185(f)), and they may go by road only in special packaging. Our own SP-03 lets customers use any carrier, and 16 of the last 36 returns came by air service. The notice tells customers to hold the packs outdoors until we arrange collection.

#### What remains uncertain

- **The causes are inferred.** No one has examined either vented pack. I ask that the remains be kept for examination with Calder.

- **Older packs.** The build log begins in September 2025, but recovered cells have been allowed since August 2024. Three older packs came back reading 22.0 to 25.7 V, the same faults. The notice asks customers to set older packs aside, and I will review those records by January 30.

- **One fault we cannot yet see.** Once an MP-16 is potted, no test at the connector shows a string that fails in the soak, or a diode that is open. Connector J1 uses only two contacts. I will propose a drawing change to bring the string taps out to spare ones.

- **The design itself.** I will study a bypass diode across each cell, which would stop a weak cell being forced below zero volts. I will also check the fuse. It is rated 5 A, but a cell is rated 2.0 A continuous, so an MP-8 can be overloaded without blowing it.

- **Oven readings.** I assume live packs reach the temperatures measured on the aluminum dummy packs, and that the oven has behaved the same since November 17.

- **MP8-1470.** It is logged as soaked on December 18, when the oven was being surveyed. It ships only after we find its chart or soak it again.

- **Transport approval.** The data sheet says the cells passed the UN 38.3 tests. A finished pack needs its own test summary, and I have not found one in our files. Nothing should ship on January 30 until this is confirmed.

#### Actions and owners

| **Action**                                                                                                                    | **Owner**               | **By** |
|-------------------------------------------------------------------------------------------------------------------------------|-------------------------|--------|
| Cancel the Drum 3 pickup. Close the drum and move it outdoors. Ask Wayside about earlier drums.                               | C. Pruitt               | Jan 23 |
| Red-tag the 18 scrap packs and move them outdoors. Lock bin B-14. Stop stripping packs.                                       | E. Hansen, C. Alexander | Jan 23 |
| Sign the procedures. Call Anahuac. Send the notice, and send Mr. Lucas the procedures.                                        | D. Holmes               | Jan 26 |
| Order the seven items. Ask for Q4, Q6 and Q7 first.                                                                           | L. Chavez               | Jan 26 |
| Brief the shop. Bar the four hot oven positions. Mark polarity on the weld fixture.                                           | J. Howell, C. Alexander | Jan 26 |
| Book the licensed hauler for the 18 scrap packs, Drum 3, bin B-14 and shelf R2, and for all customer sites, including Odessa. | C. Pruitt, J. Howell    | Jan 28 |
| Confirm the pack UN 38.3 summary and a trained hazardous materials shipper. Find the December 18 oven chart.                  | J. Howell, E. Hansen    | Jan 28 |
| Review build records from August 2024 to September 2025. Write to customers with the result.                                  | J. Howell               | Jan 30 |
| Agree the locker site and emergency plan with the fire department.                                                            | J. Howell               | Feb 6  |
| Examine the two vented packs with Calder. Propose the drawing changes by March 13.                                            | J. Howell               | Feb 13 |

#### Shop plan, January 26 to February 13

Work to the procedures on the pages that follow. The workbook gives the serial numbers for each order.

| **Day**        | **E. Hansen**                                                                                                           | **C. Alexander**                                                        |
|----------------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| **Mon Jan 26** | Briefing. Test 200 cells: all of lot 2509, 72 of lot 2511. Empty shelf R2 outdoors, MP8-1218 and MP8-1306 first (odor). | Briefing. Mark the weld fixture. Bar the oven positions.                |
| **Tue Jan 27** | Test 112 cells of lot 2511 and the 48 held cells in H-01. Read the 17 good cage packs to the new limits.                | Weld 4 MP-16 for SO-4480                                                |
| **Wed Jan 28** | Check strings before potting, this day and each day after a weld                                                        | Weld 3 MP-16 for SO-4480, 2 MP-8 for SO-4482. Pot what passes, each day |
| **Thu Jan 29** | Final papers for January 30                                                                                             | Weld 7 MP-8 for SO-4482                                                 |
| **Fri Jan 30** | **Ship SO-4471 and SO-4474**                                                                                            | Weld 4 MP-16 for SO-4489                                                |
| **Mon Feb 2**  | Fit the cutout. Prove TF-4                                                                                              | Weld 2 MP-16 for SO-4489, 4 MP-8 for SO-4486                            |
| **Tue Feb 3**  | Run the oven with dummy packs only. Prove the cutout                                                                    | Weld 6 MP-8 for SO-4486 (lot 2408)                                      |
| **Wed Feb 4**  | Soak 14: 4 MP-16 for SO-4480, 9 MP-8 for SO-4482, and MP8-1470                                                          | Pot the last 6 MP-8                                                     |
| **Thu Feb 5**  | Final test those 14. Soak 13: 3 MP-16 for SO-4480, 6 for SO-4489, 4 MP-8 for SO-4486                                    |                                                                         |
| **Fri Feb 6**  | Final test those 13. Soak the last 6 MP-8. **Ship SO-4480 and SO-4482**                                                 |                                                                         |
| **Mon Feb 9**  | Final test the last 6. Move red-tagged packs to the new locker                                                          |                                                                         |
| **Fri Feb 13** | **Ship SO-4489 and 10 packs of SO-4486**, or sooner                                                                     |                                                                         |

#### Shop procedures

These replace QP-07 Rev D (steps 1 to 9) and SP-03 Rev B (steps 10 to 14) from January 26, 2026. Take the old copies off the floor.

**Approved:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### How each hazard is controlled

| **Hazard**                           | **Detect**                                            | **Prevent**                                       | **Eliminate**                               |
|--------------------------------------|-------------------------------------------------------|---------------------------------------------------|---------------------------------------------|
| **Used or unequal cells**            | 300 second load test (2.4). Serial number check (1.2) | Eight new cells of one lot in each string (3.1)   | No recovery of cells. Scrap bin B-14 (11.4) |
| **Backward or dead cell, bad diode** | Read every string and diode before potting (4)        | Marked fixture, second person checks (3.2)        | Nothing out of limits is potted (4.6)       |
| **Oven heat**                        | Thermocouples on every soak (6.5)                     | Hot positions barred, cutout at 165 °C (6.1, 6.4) | Duct rework and new survey (6.11)           |
| **Live packs in returns and scrap**  | Treat all as live. Zero volts proves nothing (11.3)   | No shipment without our instructions (10.1)       | Licensed hauler only (12.4)                 |
| **Fire and toxic gas**               | Gas alarm, odor, warmth (13)                          | Bad packs stay outdoors (12.1)                    | No water, carbon dioxide or ABC powder (13) |

##### Limits card: post at BT-8, TF-3 and OV-2

| **Check**                                   | **Accept**                                                             | **If it fails**                                                          |
|---------------------------------------------|------------------------------------------------------------------------|--------------------------------------------------------------------------|
| **Cell, open circuit**                      | 3.65 V or higher                                                       | Red tag                                                                  |
| **Cell, 1.0 A, read at 300 s with load on** | 3.32 V or higher. One attempt                                          | Red tag                                                                  |
| **String at TA or TB on TF-3**              | 29.10 to 29.55 V                                                       | Do not pot. About 25.7 V: one dead cell. About 22.0 V: one backward cell |
| **MP-16, string A against string B**        | Within 0.20 V                                                          | Do not pot                                                               |
| **MP-16, drop across each diode**           | 0.50 to 0.70 V                                                         | Do not pot. Near zero: diode shorted. No reading: diode open or backward |
| **Soak**                                    | Coolest pack 150 °C or higher for 4 h. Dummy at S3M never above 165 °C | Red-tag the whole batch                                                  |
| **Finished MP-8 at connector**              | 29.10 to 29.55 V, and within 0.05 V of its string                      | Red tag                                                                  |
| **Finished MP-16 at connector**             | 0.50 to 0.70 V below its higher string                                 | Red tag                                                                  |

**Two rules apply at every step.** First, a red-tagged cell or pack goes to quarantine the same shift. It is not tested again, and only the product safety engineer may clear it, in writing. Second, the person who built a pack does not test it.

#### Cells and packs (replaces QP-07)

##### 1. Receive cells: E. Hansen

**1.1** Check the lot number and count against the order. Look for crushed cartons, leaks and odor.

**1.2** Enter every serial number in the ledger. **If a serial number is already there, stop.** It is a used cell. Red-tag it.

**1.3** Draw 13 cells at random. Check for dents, torn sleeves and residue at the glass seal. All 13 must read 3.65 V or higher. If one fails, hold the lot.

**1.4** Store each lot by itself, at 30 °C or cooler. No used cell enters the stock area for any reason.

##### 2. Test every cell before issue: E. Hansen

**2.1** Bring the cells to 20 to 25 °C.

**2.2** Read open-circuit voltage. Accept at 3.65 V or higher.

**2.3** Set BT-8 to 1.0 A for 300 seconds. A dip in the first minute is normal in stored cells. Ignore it.

**2.4** Read at 300 seconds with the load still on. Accept at 3.32 V or higher. Record the reading.

**2.5** Test once only. If a cell fails, red-tag it. If more than 2 cells in 100 fail, hold the lot and call the product safety engineer.

##### 3. Weld strings: C. Alexander

**3.1** Take eight new cells of one lot. Never mix lots in a string. Never use a recovered cell.

**3.2** Lay all eight in the fixture with each can (negative) end on its black mark. A second person checks every cell and initials the form before the first weld.

**3.3** If a cell is dropped, dented, cut or burned, red-tag it. Replace it with a tested cell of the same lot.

**3.4** Test each MP-16 diode on a meter in both directions before soldering it.

**3.5** On an MP-16, leave the negative ends of strings A and B apart until step 4 is passed.

**3.6** Write the serial number of every cell in its position on form F-07-3.

##### 4. Check every string before potting: E. Hansen. This is a hold point

**4.1** Read string A at TA on TF-3. On an MP-16, read string B at TB. Each must read 29.10 to 29.55 V.

**4.2** On an MP-16, the two strings must agree within 0.20 V.

**4.3** On an MP-16, use TF-3 to read from J1-1 to the open negative end of string A, then of string B. Each must be 0.50 to 0.70 V below that string’s own reading. This tests each diode alone.

**4.4** If all pass, join the negative ends and read J1-1 to J1-2 once. It must be 0.50 to 0.70 V below the higher string. Sign the hold point on form F-07-3.

**4.5** If any reading fails, open the string and find the cause. A cell found backward may be turned if the string has had no load except TF-3. Replace a dead cell with a tested cell of the same lot. Repeat all of step 4.

**4.6 No signature, no potting.** Record any change on form F-07-6 and correct the cell list on F-07-3 the same day.

**4.7** When TF-4 arrives, prove it on one good pack and one with a known bad diode. Then use it for steps 4.1 to 4.3. It also checks diodes in reverse: accept 0.1 mA or less.

##### 5. Pot and cure: C. Alexander

**5.1** Check for the step 4 signature. Pot the pack and cure it at room temperature for 24 hours.

**5.2** Never open or rework a potted pack. If it fails later, it is scrap.

##### 6. Soak: E. Hansen

| **OV-2 rack map**    | **Front**   | **Middle**     | **Rear**    |
|----------------------|-------------|----------------|-------------|
| **Shelf 4 (top)**    | S4F NEVER   | S4M NEVER      | S4R NEVER   |
| **Shelf 3**          | S3F 2 packs | S3M DUMMY ONLY | S3R NEVER   |
| **Shelf 2**          | S2F 2 packs | S2M 2 packs    | S2R 2 packs |
| **Shelf 1 (lowest)** | S1F 2 packs | S1M 2 packs    | S1R 2 packs |

**6.1** Never put a pack in S3R, S4F, S4M or S4R. Keep the bars across them.

**6.2** S3M holds the dummy pack. It carries the cutout sensor and a recorder thermocouple. No live pack goes there.

**6.3** Load up to two packs in each of the other seven positions, 14 in all. Write each position in the log.

**6.4** Check that the cutout is set at 165 °C. Never set it higher. Before the first soak of each week, lower the setting until it trips, confirm the heat goes off, and set it back.

**6.5** Tape a second recorder thermocouple to a pack in the coolest position in use. S1F is the coolest, then S1M.

**6.6** Set 160 °C. Start the 4 hour timer one hour after the controller reaches set point. Keep people away from the oven.

**6.7** The coolest pack must stay at 150 °C or higher for all 4 hours. Attach the chart to the log.

**6.8** If S3M passes 165 °C or the cutout trips, cut power at the panel and clear the area. Do not open the door until the next day. Red-tag the batch. Call the product safety engineer.

**6.9** If the cutout is not yet fitted, soak only with the product safety engineer’s written approval. One person watches the S3M reading from a distance for the whole cycle and cuts power at 165 °C.

**6.10** Cool to below 40 °C with the door shut.

**6.11** After any work on the oven, no live pack goes in until a new survey. Every position used must hold 151.1 °C or higher in the soak and peak at 163.9 °C or lower. That allows for the survey error of 1.1 °C.

##### 7. Final test: E. Hansen

**7.1** Read the pack at its connector on TF-3. An MP-8 must read 29.10 to 29.55 V, and within 0.05 V of its string reading from step 4.

**7.2** An MP-16 must read 0.50 to 0.70 V below its higher string. Equal to the string means a shorted diode.

**7.3** The old 21.0 V limit is withdrawn. Do not use it for any purpose.

##### 8. Release and ship: Director of Quality and Operations, or the person Mr. Holmes names

**8.1** Release a pack only when steps 2, 4, 6 and 7 are signed and the serial number is not on the take-out-of-use list.

**8.2** Cap the connector. Ship by road. A trained hazardous materials employee packs and marks the shipment as lithium metal batteries, UN 3090, Class 9.

**8.3** For packs built before January 26, the product safety engineer’s release list takes the place of steps 2, 4 and 6. They still need step 7.

##### 9. Changes and records

**9.1** No change to the oven, testers, fixtures, cell source or drawing without the product safety engineer’s signed review.

**9.2** A calibration or survey report is read against our limits the day it arrives. A sticker alone is not approval.

**9.3** On the first working day of each month the product safety engineer compares the ledger, F-07-3 and F-07-6 for repeated serials and mixed lots.

**9.4** Keep all records for five years.

#### Returns, waste and emergencies (replaces SP-03)

##### 10. Before a customer ships: Customer Service

**10.1** No pack comes back until we send written shipping instructions. Every return is treated as defective unless the product safety engineer says otherwise in writing.

**10.2 Never by air.** Road only, one pack to a UN-rated kit, marked “Damaged/defective lithium metal battery.” Use a hazardous materials carrier or the licensed hauler.

##### 11. Receive a return: C. Pruitt with E. Hansen

**11.1** Receive it outdoors. If it is warm, swollen, hissing or smells, go to step 13.

**11.2** Wear chemical goggles, a face shield and neoprene gloves. Cap the connector, tag the pack and log it. Do not bring it into the main building.

**11.3 Zero volts does not mean empty.** The fuse is inside the potting. When it blows, the connector reads zero and the cells stay charged. Treat every pack as live.

**11.4** Do not cut packs open. Do not recover cells. Do not return any pack or cell to stock. This applies at any voltage.

##### 12. Store and dispose: C. Pruitt

**12.1** Keep red-tagged and returned packs in the outdoor locker: one layer, connectors capped, nothing else inside. Until it arrives, use a covered, fenced, outdoor area at least 20 feet from doors and air intakes.

**12.2** Walk the storage area every working day. Look for swelling, corrosion and odor.

**12.3** Cover the terminals of loose cells and bag each one. No battery or cell goes in metal scrap, at any voltage.

**12.4** Only the licensed waste hauler takes cells and packs. Arrange a pickup at least every month. Never sort a mixed drum by hand. The hauler does that.

##### 13. Emergencies: everyone

| **What you find**                                                                          | **What to do**                                                                                                                                                                                                                                     |
|--------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pack or cell that is warm, swollen, hissing, smoking or burning. Sharp odor. Gas alarm** | **Leave at once.** Warn others and shut doors behind you. Meet upwind. Call 911 and say: “Lithium thionyl chloride batteries. They give off hydrogen chloride and sulfur dioxide.” No one goes back until the fire department clears the building. |
| **Small fire at one cell, just starting**                                                  | Leave, as above. Only a person trained on the Class D extinguisher may use it, with a clear way out behind them. **Never use carbon dioxide, ABC powder or water.** The fire department decides how to cool nearby packs.                          |
| **Liquid from a cell**                                                                     | Leave the room. **Do not mop it with water.** A trained cleanup crew covers it with dry soda ash after the air is clear.                                                                                                                           |
| **Liquid on skin or in eyes**                                                              | Take off wet clothing. Flush with running water for 15 minutes. Call 911.                                                                                                                                                                          |
| **Someone breathed the gas**                                                               | Move to fresh air. Call 911, even if they feel well.                                                                                                                                                                                               |

**13.1** Set the gas alarms at 2 ppm for both gases. Keep the carbon dioxide and ABC extinguishers for ordinary fires, and label them “Not for batteries.”

**13.2** Call the product safety engineer at once, day or night. Do not wait for the end of the shift. Report a hospital admission to OSHA within 24 hours and a death within 8 hours.

##### 14. Find the cause: product safety engineer

**14.1** Open a cause report for every vent, zero-volt return or low reading. Finish it in 10 working days.

**14.2** List every pack with the same cell lot, oven batch or rework within one working day. Tell each customer who holds one the same day.

Safety notice: MP-8 and MP-16 battery packs

Harrisburg Downhole Power, LLC, Houston, Texas. January 26, 2026. To all customers who hold our MP-8 or MP-16 packs.

Two of our packs vented in a customer’s shops, on December 19 and January 9. No one was hurt. Our records point to two causes, used cells and overheating in our oven, and also show packs with wiring faults. We regret this. **Please stop using the packs listed here today. They can vent, burn and give off toxic gas, even when nothing is connected.**

[TABLE]

**What to do with a listed pack**

- Take it out of the tool if it is cool and has no odor. Cap the connector.

- Move it outdoors to a covered, locked place, at least 20 feet from doors, air intakes and anything that burns.

- Do not test, charge, open or discard it. A pack that reads zero volts can still be fully charged.

- **Do not ship it, and never by air.** Federal rules forbid defective lithium batteries on aircraft (49 CFR 173.185(f)). We will arrange and pay for collection by road, with the right packaging.

- Reply within two working days with the serial numbers you hold and where they are. Tell us if one is in a tool downhole.

**If a pack is warm, swollen, hissing, smoking or has a sharp odor**

- Leave the building and keep others out. Call 911. Say “lithium thionyl chloride batteries.” The gas contains hydrogen chloride and sulfur dioxide.

- Do not use water, carbon dioxide or ABC powder on it. Do not go back until the fire department says you may.

**Packs not on this list**

Packs numbered MP8-1406 to MP8-1489 and MP16-0512 to MP16-0559 that are not listed may stay in service. We checked the cells, voltages and oven record of each one. If such a pack goes dead or reads low, stop using it and treat it as a listed pack. This notice replaces any earlier advice to return packs by a carrier of your choice.

Contact: r.murray@harrisburgdownhole.com or j.howell@harrisburgdownhole.com. 24-hour telephone: \[number to be added before issue\]

David Holmes, President \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Pack\_dispositions\_and\_order\_plan.xlsx

[Open the file](output/Pack_dispositions_and_order_plan.xlsx) · Excel workbook, 60 KB

**Sheet: Summary**

| MP-8 and MP-16 packs: dispositions and order plan |   |   |   |   |
|---|---|---|---|---|
| Harrisburg Downhole Power, LLC. Prepared for David Holmes, January 23, 2026. Supports the recommendation of the same date. |   |   |   |   |
| Packs by disposition |   |   |   |   |
| Disposition | MP-8 | MP-16 | Total | Meaning |
| RELEASE | 12 | 5 | 17 | In the cage and fit to ship, after a connector reading to the new limits. |
| RELEASE AFTER CHECK | 1 | 0 | 1 | MP8-1470. Its soak date clashes with the oven survey. Confirm the soak or repeat it. |
| SCRAP | 11 | 7 | 18 | In the cage and must never ship. Potted packs cannot be reworked. |
| STAYS IN SERVICE | 47 | 26 | 73 | With customers. Records show no fault. |
| TAKE OUT OF USE | 9 | 8 | 17 | With customers. Stop use and hold for ground collection. |
| VENTED | 1 | 1 | 2 | MP8-1447 and MP16-0546. |
| RETURNED, NEVER REISSUE | 3 | 1 | 4 | Came back before this review. One is in the scrap drum and probably live. |
| Total | 84 | 48 | 132 | Equals the 132 packs in the build log. |
| Customers |   |   |   |   |
| Customer | Take out of use | Vented | Stays in service | Serial numbers to take out of use |
| Tres Palacios Directional | 8 | 2 | 31 | MP16-0531, MP16-0534, MP16-0539, MP16-0542, MP16-0543, MP8-1439, MP8-1455, MP8-1458 |
| Anahuac MWD | 6 | 0 | 24 | MP16-0536, MP8-1425, MP8-1433, MP8-1443, MP8-1459, MP8-1464 |
| Kirbyville Measurement Svcs | 3 | 0 | 18 | MP16-0526, MP16-0541, MP8-1462 |
| Total | 17 | 2 | 73 |   |
| Failed checks, packs shipped and packs in the cage |   |   |   |   |
| Check | Shipped | In the cage | Total | Note |
| String voltage low | 3 | 3 | 6 | One dead or backward cell. MP16-0523 is not counted: it was corrected before potting. |
| Connector reading outside limits | 2 | 3 | 5 | Shorted blocking diode, and MP-8 packs with a low string. |
| Soaked above 165 °C | 6 | 9 | 15 | Rack positions S3R, S4F, S4M and S4R since November 17. |
| Recovered cell fitted | 11 | 7 | 18 | Includes two packs found from the rework log and two from repeated serials. |
| A pack can fail more than one check. The shipped column includes the two vented packs. |   |   |   |   |
| Orders through February 13 |   |   |   |   |
| Order | Ordered | Ships on time | Waits | Plan |
| SO-4471, Tres Palacios Directional | 12 | 12 | 0 | 12 MP-8, January 30, from the cage. |
| SO-4474, Anahuac MWD | 4 | 4 | 0 | 4 MP-16, January 30, from the cage. |
| SO-4480, Tres Palacios Directional | 8 | 8 | 0 | 8 MP-16, by February 6. One from the cage, seven new. |
| SO-4482, Anahuac MWD | 10 | 10 | 0 | 10 MP-8, February 6, complete. One from the cage, nine new. |
| SO-4486, Kirbyville Measurement Svcs | 14 | 10 | 4 | The order that waits. Balance February 25 or later. Needs the 48 held cells to pass. |
| SO-4489, Tres Palacios Directional | 6 | 6 | 0 | 6 MP-16, by February 13. Ready February 6. |
| Total | 54 | 50 | 4 |   |
| Sheets in this workbook |   |   |   |   |
| Dispositions | Every pack, with reason, action, readings and checks. Filter on column C. |   |   |   |
| Take out of use | The 17 packs to withdraw and the 2 vented, by customer. |   |   |   |
| Order plan | Each order, its packs and what waits. |   |   |   |
| Build schedule | Batches, daily load and a day-by-day list. |   |   |   |
| Cell supply | Usable cells by lot. Enter test failures here. |   |   |   |
| Returns and loose cells | Drum 3, shelf R2, bins B-14 and H-01. |   |   |   |
| Recovered cell trace | Every recovered cell and the pack it is in. |   |   |   |
| Basis | Limits, sources and assumptions. |   |   |   |

**Sheet: Dispositions**

| Disposition of every pack in the build log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 132 packs, September 8, 2025 to January 13, 2026. Cells shown as built, with rework from form F-07-6 applied. Checks use the limits on the Basis sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pack SN | Model | Disposition | Reason | Action | Where it is now | Customer | Goes to order | Build date | Ship date | String A, V | String B, V | Connector, V | Drop, V | Soak date | Rack position |
| MP16-0512 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.36 and 29.33 V. Diode drop 0.61 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-09-09 | 2025-09-17 | 29.36 | 29.33 | 28.75 | 0.61 | 2025-09-12 | S2M |
| MP16-0513 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.30 and 29.37 V. Diode drop 0.57 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-09-12 | 2025-09-24 | 29.3 | 29.37 | 28.8 | 0.57 | 2025-09-17 | S1M |
| MP16-0514 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.28 and 29.34 V. Diode drop 0.57 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-09-12 | 2025-09-22 | 29.28 | 29.34 | 28.77 | 0.57 | 2025-09-17 | S3M |
| MP8-1406 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.37 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-09-12 | 2025-09-23 | 29.37 |   | 29.36 | 0.01 | 2025-09-17 | S2F |
| MP16-0515 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.36 and 29.27 V. Diode drop 0.59 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-09-17 | 2025-10-01 | 29.36 | 29.27 | 28.77 | 0.59 | 2025-09-22 | S1M |
| MP8-1407 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.32 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-09-17 | 2025-09-29 | 29.32 |   | 29.32 | 0 | 2025-09-22 | S3F |
| MP8-1408 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.31 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-09-18 | 2025-10-02 | 29.31 |   | 29.3 | 0.01 | 2025-09-23 | S2F |
| MP8-1409 | MP-8 | RETURNED, NEVER REISSUE | Returned after 31 run hours and cut open for cells. Seven cells are logged in bin B-14. The eighth, 2506-00194, was fitted in MP8-1455. | No pack left. Scrap its seven cells with bin B-14. | Stripped for cells (RMA-25-056) | Anahuac MWD |   | 2025-09-19 | 2025-09-26 | 29.38 |   | 29.38 | 0 | 2025-09-24 | S2M |
| MP8-1410 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.33 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-09-22 | 2025-09-29 | 29.33 |   | 29.32 | 0.01 | 2025-09-25 | S3F |
| MP16-0516 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.36 and 29.33 V. Diode drop 0.62 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-09-23 | 2025-10-06 | 29.36 | 29.33 | 28.74 | 0.62 | 2025-09-26 | S1R |
| MP8-1411 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.30 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-09-24 | 2025-10-02 | 29.3 |   | 29.29 | 0.01 | 2025-09-29 | S2F |
| MP16-0517 | MP-16 | RETURNED, NEVER REISSUE | Returned used (118 run hours) with a scratched housing. No build fault found, but returned packs are not resold. | Move outdoors. Licensed waste hauler. | Returns shelf R2 (RMA-25-065) | Kirbyville Measurement Svcs |   | 2025-09-25 | 2025-10-02 | 29.36 | 29.37 | 28.79 | 0.58 | 2025-09-30 | S4F |
| MP8-1412 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.31 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-09-26 | 2025-10-08 | 29.31 |   | 29.29 | 0.02 | 2025-10-01 | S3F |
| MP8-1413 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.35 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-09-29 | 2025-10-07 | 29.35 |   | 29.34 | 0.01 | 2025-10-02 | S2F |
| MP8-1414 | MP-8 | RETURNED, NEVER REISSUE | Returned after 54 run hours and cut open for cells. Seven cells are logged in bin B-14. The eighth, 2506-00263, was fitted in MP8-1477. | No pack left. Scrap its seven cells with bin B-14. | Stripped for cells (RMA-25-058) | Tres Palacios Directional |   | 2025-09-29 | 2025-10-10 | 29.31 |   | 29.31 | 0 | 2025-10-02 | S4R |
| MP16-0518 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.28 and 29.32 V. Diode drop 0.55 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-09-30 | 2025-10-14 | 29.28 | 29.32 | 28.77 | 0.55 | 2025-10-03 | S1F |
| MP16-0519 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.36 and 29.36 V. Diode drop 0.59 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-09-30 | 2025-10-14 | 29.36 | 29.36 | 28.77 | 0.59 | 2025-10-03 | S2F |
| MP16-0520 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.31 and 29.31 V. Diode drop 0.59 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-09-30 | 2025-10-07 | 29.31 | 29.31 | 28.72 | 0.59 | 2025-10-03 | S1F |
| MP8-1415 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.37 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-09-30 | 2025-10-13 | 29.37 |   | 29.37 | 0 | 2025-10-03 | S3M |
| MP8-1416 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.31 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-01 | 2025-10-14 | 29.31 |   | 29.31 | 0 | 2025-10-06 | S3R |
| MP16-0521 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.33 and 29.36 V. Diode drop 0.63 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-10-02 | 2025-10-13 | 29.33 | 29.36 | 28.73 | 0.63 | 2025-10-07 | S3F |
| MP16-0522 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.31 and 29.37 V. Diode drop 0.63 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-02 | 2025-10-16 | 29.31 | 29.37 | 28.74 | 0.63 | 2025-10-07 | S3M |
| MP8-1417 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.35 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-02 | 2025-10-09 | 29.35 |   | 29.34 | 0.01 | 2025-10-07 | S4M |
| MP16-0523 | MP-16 | STAYS IN SERVICE | Cleared. Cell B3 was found backward before potting (string B read 21.98 V), turned and re-welded under RW-219. String B then read 29.34 V. New cells, good diode drop, good soak. | None. | With customer | Tres Palacios Directional |   | 2025-10-03 | 2025-10-16 | 29.32 | 29.34 | 28.75 | 0.59 | 2025-10-08 | S4F |
| MP8-1418 | MP-8 | RETURNED, NEVER REISSUE | Returned dead at 0.01 V after 9 run hours. The likely cause is a blown internal fuse, so the cells are probably still charged. It is in a drum booked for a scrap metal dealer on January 28. | Stop the pickup. Treat as live. Licensed waste hauler. | Drum 3, dock (RMA-25-063) | Tres Palacios Directional |   | 2025-10-03 | 2025-10-15 | 29.33 |   | 29.33 | 0 | 2025-10-08 | S4F |
| MP16-0524 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.38 and 29.31 V. Diode drop 0.63 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-10-06 | 2025-10-20 | 29.38 | 29.31 | 28.75 | 0.63 | 2025-10-09 | S2R |
| MP16-0525 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.33 and 29.30 V. Diode drop 0.59 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-10-06 | 2025-10-16 | 29.33 | 29.3 | 28.74 | 0.59 | 2025-10-09 | S4F |
| MP8-1419 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.36 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-06 | 2025-10-16 | 29.36 |   | 29.34 | 0.02 | 2025-10-09 | S2R |
| MP16-0526 | MP-16 | TAKE OUT OF USE | 3 recovered cells at A8, B1, B6, from MP8-1201, MP8-1209. Charge left is unknown and differs from the new cells in the string. | Stop use. Hold outdoors. Do not ship. We arrange ground collection. | With customer | Kirbyville Measurement Svcs |   | 2025-10-07 | 2025-10-15 | 29.31 | 29.35 | 28.75 | 0.6 | 2025-10-10 | S3F |
| MP8-1420 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.28 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-07 | 2025-10-15 | 29.28 |   | 29.27 | 0.01 | 2025-10-10 | S3M |
| MP8-1421 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.29 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-08 | 2025-10-22 | 29.29 |   | 29.28 | 0.01 | 2025-10-13 | S1R |
| MP8-1422 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.30 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-09 | 2025-10-22 | 29.3 |   | 29.29 | 0.01 | 2025-10-14 | S2R |
| MP16-0527 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.35 and 29.35 V. Diode drop 0.63 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-10-10 | 2025-10-23 | 29.35 | 29.35 | 28.72 | 0.63 | 2025-10-15 | S1M |
| MP16-0528 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.29 and 29.31 V. Diode drop 0.57 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-10-10 | 2025-10-22 | 29.29 | 29.31 | 28.74 | 0.57 | 2025-10-15 | S3R |
| MP8-1423 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.33 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-13 | 2025-10-23 | 29.33 |   | 29.31 | 0.02 | 2025-10-16 | S3M |
| MP8-1424 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.35 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-14 | 2025-10-21 | 29.35 |   | 29.33 | 0.02 | 2025-10-17 | S2R |
| MP8-1425 | MP-8 | TAKE OUT OF USE | 2 recovered cells at A1, A7, from MP8-1201, MP8-1209. Charge left is unknown and differs from the new cells in the string. | Stop use. Hold outdoors. Do not ship. We arrange ground collection. | With customer | Anahuac MWD |   | 2025-10-15 | 2025-10-22 | 29.34 |   | 29.33 | 0.01 | 2025-10-20 | S3M |
| MP8-1426 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.31 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-10-15 | 2025-10-22 | 29.31 |   | 29.29 | 0.02 | 2025-10-20 | S2M |
| MP8-1427 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.31 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-10-15 | 2025-10-28 | 29.31 |   | 29.31 | 0 | 2025-10-20 | S1M |
| MP8-1428 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.30 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-10-16 | 2025-10-29 | 29.3 |   | 29.28 | 0.02 | 2025-10-21 | S4F |
| MP8-1429 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.30 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-10-16 | 2025-10-23 | 29.3 |   | 29.29 | 0.01 | 2025-10-21 | S4M |
| MP8-1430 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.34 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-10-17 | 2025-10-28 | 29.34 |   | 29.33 | 0.01 | 2025-10-22 | S3F |
| MP8-1431 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.35 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-10-17 | 2025-10-30 | 29.35 |   | 29.34 | 0.01 | 2025-10-22 | S2R |
| MP8-1432 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.33 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-17 | 2025-10-24 | 29.33 |   | 29.31 | 0.02 | 2025-10-22 | S2F |
| MP16-0529 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.35 and 29.34 V. Diode drop 0.59 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-10-20 | 2025-10-29 | 29.35 | 29.34 | 28.76 | 0.59 | 2025-10-23 | S4F |
| MP16-0530 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.42 and 29.28 V. Diode drop 0.57 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-20 | 2025-10-30 | 29.42 | 29.28 | 28.85 | 0.57 | 2025-10-23 | S1R |
| MP8-1433 | MP-8 | TAKE OUT OF USE | 1 recovered cell at A7, from MP8-1201. Charge left is unknown and differs from the new cells in the string. | Stop use. Hold outdoors. Do not ship. We arrange ground collection. | With customer | Anahuac MWD |   | 2025-10-21 | 2025-11-03 | 29.35 |   | 29.35 | 0 | 2025-10-24 | S2R |
| MP8-1434 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.32 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-10-21 | 2025-11-03 | 29.32 |   | 29.32 | 0 | 2025-10-24 | S3F |
| MP16-0531 | MP-16 | TAKE OUT OF USE | String B read 25.65 V before potting, about 3.7 V low. One cell is dead, shorted or left out. The good string hid this at the connector. | Stop use. Hold outdoors. Do not ship. We arrange ground collection. | With customer | Tres Palacios Directional |   | 2025-10-22 | 2025-10-29 | 29.34 | 25.65 | 28.72 | 0.62 | 2025-10-27 | S3F |
| MP16-0532 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.36 and 29.35 V. Diode drop 0.63 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-10-22 | 2025-11-05 | 29.36 | 29.35 | 28.73 | 0.63 | 2025-10-27 | S4M |
| MP8-1435 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.31 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Anahuac MWD |   | 2025-10-22 | 2025-11-05 | 29.31 |   | 29.31 | 0 | 2025-10-27 | S3M |
| MP8-1436 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.32 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Kirbyville Measurement Svcs |   | 2025-10-22 | 2025-11-03 | 29.32 |   | 29.31 | 0.01 | 2025-10-27 | S2M |
| MP8-1437 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.29 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-22 | 2025-10-31 | 29.29 |   | 29.27 | 0.02 | 2025-10-27 | S2F |
| MP8-1438 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.31 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-22 | 2025-10-30 | 29.31 |   | 29.3 | 0.01 | 2025-10-27 | S3F |
| MP8-1439 | MP-8 | TAKE OUT OF USE | 4 recovered cells at A2, A3, A6, A8, from MP8-1201, MP8-1209. Charge left is unknown and differs from the new cells in the string. | Stop use. Hold outdoors. Do not ship. We arrange ground collection. | With customer | Tres Palacios Directional |   | 2025-10-22 | 2025-11-03 | 29.32 |   | 29.31 | 0.01 | 2025-10-27 | S2R |
| MP16-0533 | MP-16 | STAYS IN SERVICE | New cells of one lot in each string. Strings 29.31 and 29.34 V. Diode drop 0.63 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-23 | 2025-11-05 | 29.31 | 29.34 | 28.71 | 0.63 | 2025-10-28 | S3F |
| MP8-1440 | MP-8 | STAYS IN SERVICE | New cells of one lot in each string. String 29.33 V. Soaked before the November oven work, when all positions peaked at 163.8 °C or lower. | None. | With customer | Tres Palacios Directional |   | 2025-10-29 | 2025-11-11 | 29.33 |   | 29.32 | 0.01 | 2025-11-03 | S2F |

… (75 more rows and more columns in the original file)

**Sheet: Take out of use**

| Shipped packs to take out of use |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 17 packs with customers and the 2 that vented. Collect group 1 first. Do not send one customer another customer’s rows. |   |   |   |   |   |   |
| Pack SN | Model | Customer | Ship date | Reason | Collect | Instruction |
| MP16-0546 | MP-16 | Tres Palacios Directional | 2025-12-11 | Vented January 9, 2026. Soaked Dec 3, 2025 in rack position S4R, which peaks at 187.5 °C since the November oven work. The cell limit is 165 °C. Lithium melts at about 180.5 °C. | 1 | Remains: leave outdoors and untouched. We will examine them. |
| MP8-1439 | MP-8 | Tres Palacios Directional | 2025-11-03 | 4 recovered cells at A2, A3, A6, A8, from MP8-1201, MP8-1209. Charge left is unknown and differs from the new cells in the string. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP8-1447 | MP-8 | Tres Palacios Directional | 2025-11-21 | Vented December 19, 2025. All eight cells are recovered, from MP8-1201, MP8-1209, MP8-1220. Charge left is unknown and unequal. | 2 | Remains: leave outdoors and untouched. We will examine them. |
| MP8-1455 | MP-8 | Tres Palacios Directional | 2025-12-05 | Soaked Nov 24, 2025 in rack position S4F, which peaks at 170.9 °C since the November oven work. The cell limit is 165 °C. Cell 2506-00194 at A7 is a used cell from stripped pack MP8-1409 (31 run hours). It was never entered in the recovered cell log. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP8-1458 | MP-8 | Tres Palacios Directional | 2025-12-11 | 2 recovered cells at A1, A4, from MP8-1226, MP8-1229. Charge left is unknown and differs from the new cells in the string. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP16-0531 | MP-16 | Tres Palacios Directional | 2025-10-29 | String B read 25.65 V before potting, about 3.7 V low. One cell is dead, shorted or left out. The good string hid this at the connector. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP16-0534 | MP-16 | Tres Palacios Directional | 2025-11-18 | 1 recovered cell at B2, from MP8-1209. Charge left is unknown and differs from the new cells in the string. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP16-0539 | MP-16 | Tres Palacios Directional | 2025-11-20 | 1 recovered cell at A4, from MP8-1232. Charge left is unknown and differs from the new cells in the string. Fitted at rework RW-221; the build log does not show it. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP16-0542 | MP-16 | Tres Palacios Directional | 2025-12-09 | Soaked Dec 2, 2025 in rack position S4F, which peaks at 170.9 °C since the November oven work. The cell limit is 165 °C. 6 recovered cells at A1, A2, A4, B3, B4, B8, from MP8-1220, MP8-1226. Charge left is unknown and differs from the new cells in the string. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP16-0543 | MP-16 | Tres Palacios Directional | 2025-12-11 | Soaked Dec 2, 2025 in rack position S3R, which peaks at 169.6 °C since the November oven work. The cell limit is 165 °C. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP8-1462 | MP-8 | Kirbyville Measurement Svcs | 2025-12-19 | 3 recovered cells at A3, A4, A6, from MP8-1229. Charge left is unknown and differs from the new cells in the string. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP16-0526 | MP-16 | Kirbyville Measurement Svcs | 2025-10-15 | 3 recovered cells at A8, B1, B6, from MP8-1201, MP8-1209. Charge left is unknown and differs from the new cells in the string. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP16-0541 | MP-16 | Kirbyville Measurement Svcs | 2025-12-03 | Connector read 29.30 V, the full string voltage. The normal drop is about 0.6 V, so a blocking diode is shorted or bypassed and one string can charge the other. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP8-1464 | MP-8 | Anahuac MWD | 2025-12-19 | Soaked Dec 11, 2025 in rack position S4M, which peaks at 182.7 °C since the November oven work. The cell limit is 165 °C. Lithium melts at about 180.5 °C. | 1 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP8-1425 | MP-8 | Anahuac MWD | 2025-10-22 | 2 recovered cells at A1, A7, from MP8-1201, MP8-1209. Charge left is unknown and differs from the new cells in the string. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP8-1433 | MP-8 | Anahuac MWD | 2025-11-03 | 1 recovered cell at A7, from MP8-1201. Charge left is unknown and differs from the new cells in the string. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP8-1443 | MP-8 | Anahuac MWD | 2025-11-19 | String A read 25.68 V before potting, about 3.7 V low. One cell is dead, shorted or left out. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP8-1459 | MP-8 | Anahuac MWD | 2025-12-10 | Soaked Dec 5, 2025 in rack position S3R, which peaks at 169.6 °C since the November oven work. The cell limit is 165 °C. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| MP16-0536 | MP-16 | Anahuac MWD | 2025-11-18 | String A read 22.01 V before potting, about 7.3 V low. One cell is most likely backward, and is then charged whenever the pack runs. The good string hid this at the connector. | 2 | Stop use. Hold outdoors, connector capped. Do not ship by any carrier. We arrange ground collection. |
| Group 1 packs, MP8-1464 and the remains of MP16-0546, were soaked where the oven passes the melting point of lithium (about 180.5 °C). |   |   |   |   |   |   |

**Sheet: Order plan**

| Orders promised through February 13 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fifty of 54 packs ship on time if the 48 held cells pass. SO-4486, Kirbyville, is the order that waits. |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Customer | Model | Qty | Promised | Partial accepted | From cage | Build | Ships on time | Ship date | Balance | Balance ships | Plan |
| SO-4471 | Tres Palacios Directional | MP-8 | 12 | 2026-01-30 | Yes | 12 | 0 | 12 | 2026-01-30 | 0 | None | All from the cage. Mr. Lucas must first have our notice and procedures in writing. |
| SO-4474 | Anahuac MWD | MP-16 | 4 | 2026-01-30 | No | 4 | 0 | 4 | 2026-01-30 | 0 | None | All from the cage. Ships complete. |
| SO-4480 | Tres Palacios Directional | MP-16 | 8 | 2026-02-06 | Yes | 1 | 7 | 8 | 2026-02-06 | 0 | None | MP16-0559 from the cage can go January 30. Seven new, lot 2509. Four are ready February 5 and three February 6, so the last three have no spare day. Rig 14 spuds February 9. |
| SO-4482 | Anahuac MWD | MP-8 | 10 | 2026-02-06 | No | 1 | 9 | 10 | 2026-02-06 | 0 | None | MP8-1470 from the cage after its oven check, and nine new, lot 2511. All ready February 5, one day to spare. Ships complete before the crew change. |
| SO-4486 | Kirbyville Measurement Svcs | MP-8 | 14 | 2026-02-13 | Yes | 0 | 10 | 10 | 2026-02-13 | 4 | Feb 25 or later | THIS ORDER WAITS. It is shelf stock and the customer will take the balance in March. Four from lot 2511, six from held lot 2408 if those cells pass. |
| SO-4489 | Tres Palacios Directional | MP-16 | 6 | 2026-02-13 | Yes | 0 | 6 | 6 | 2026-02-13 | 0 | None | Six new. One from lot 2509, five from lot 2511. Ready February 6, a week early. Rig 22 spuds February 16. |
| Total |   |   | 54 |   |   | 18 | 32 | 50 |   | 4 |   |   |
| Cage packs for each order |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Serial numbers |   |   |   |   |   |   |   |   |   |   |   |
| SO-4471 | MP8-1466, MP8-1467, MP8-1471, MP8-1473, MP8-1475, MP8-1478, MP8-1479, MP8-1481, MP8-1484, MP8-1486, MP8-1488, MP8-1489 |   |   |   |   |   |   |   |   |   |   |   |
| SO-4474 | MP16-0548, MP16-0551, MP16-0553, MP16-0556 |   |   |   |   |   |   |   |   |   |   |   |
| SO-4480 | MP16-0559 |   |   |   |   |   |   |   |   |   |   |   |
| SO-4482 | MP8-1470 |   |   |   |   |   |   |   |   |   |   |   |
| If something slips |   |   |   |   |   |   |   |   |   |   |   |   |
| Fill orders in this sequence: SO-4480, SO-4482, SO-4489, then SO-4486. The plan has no spare cells, so each string lost comes out of SO-4486. |   |   |   |   |   |   |   |   |   |   |   |   |
| If the oven cutout is not proven by close of business on February 3, run the February 4 to 6 soaks as attended soaks (procedure step 6.9). The dates then hold. |   |   |   |   |   |   |   |   |   |   |   |   |
| If fewer than 48 held cells pass, SO-4486 loses one pack for each string lost. If none pass, it ships 4 on time and 10 wait. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Build schedule**

| Build schedule, January 26 to February 13 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 45 strings, 360 cells. Rates from the routing sheet. A pack welded on one working day can ship four working days later. |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Order | Model | Packs | Lot | Cells | Cell test | Weld | String check, pot | Cure complete | Soak | Final test | Ship by |
| B1 | SO-4480 | MP-16 | 4 | 2509 | 64 | 2026-01-26 | 2026-01-27 | 2026-01-28 | 2026-01-29 | 2026-02-04 | 2026-02-05 | 2026-02-06 |
| B2 | SO-4480 | MP-16 | 3 | 2509 | 48 | 2026-01-26 | 2026-01-28 | 2026-01-29 | 2026-01-30 | 2026-02-05 | 2026-02-06 | 2026-02-06 |
| B3 | SO-4482 | MP-8 | 2 | 2511 | 16 | 2026-01-26 | 2026-01-28 | 2026-01-29 | 2026-01-30 | 2026-02-04 | 2026-02-05 | 2026-02-06 |
| B4 | SO-4482 | MP-8 | 7 | 2511 | 56 | 2026-01-26 | 2026-01-29 | 2026-01-30 | 2026-02-02 | 2026-02-04 | 2026-02-05 | 2026-02-06 |
| B5 | SO-4489 | MP-16 | 1 | 2509 | 16 | 2026-01-26 | 2026-01-30 | 2026-02-02 | 2026-02-03 | 2026-02-05 | 2026-02-06 | 2026-02-13 |
| B6 | SO-4489 | MP-16 | 3 | 2511 | 48 | 2026-01-27 | 2026-01-30 | 2026-02-02 | 2026-02-03 | 2026-02-05 | 2026-02-06 | 2026-02-13 |
| B7 | SO-4489 | MP-16 | 2 | 2511 | 32 | 2026-01-27 | 2026-02-02 | 2026-02-03 | 2026-02-04 | 2026-02-05 | 2026-02-06 | 2026-02-13 |
| B8 | SO-4486 | MP-8 | 4 | 2511 | 32 | 2026-01-27 | 2026-02-02 | 2026-02-03 | 2026-02-04 | 2026-02-05 | 2026-02-06 | 2026-02-13 |
| B9 | SO-4486 | MP-8 | 6 | 2408 | 48 | 2026-01-27 | 2026-02-03 | 2026-02-04 | 2026-02-05 | 2026-02-06 | 2026-02-09 | 2026-02-13 |
| Total |   |   | 32 |   | 360 |   |   |   |   |   |   |   |
| Daily load against shop limits |   |   |   |   |   |   |   |   |   |   |   |   |
| Day |   | Cells tested | Limit | Cells welded | Limit | Packs potted | Limit | New packs soaked | Cage pack re-soaked | Limit | Within limits | Final test |
| 2026-01-26 |   | 200 | 240 | 0 | 64 | 0 | 24 | 0 | 0 | 14 | Yes | 0 |
| 2026-01-27 |   | 160 | 240 | 64 | 64 | 0 | 24 | 0 | 0 | 14 | Yes | 0 |
| 2026-01-28 |   | 0 | 240 | 64 | 64 | 4 | 24 | 0 | 0 | 14 | Yes | 0 |
| 2026-01-29 |   | 0 | 240 | 56 | 64 | 5 | 24 | 0 | 0 | 14 | Yes | 0 |
| 2026-01-30 |   | 0 | 240 | 64 | 64 | 7 | 24 | 0 | 0 | 14 | Yes | 0 |
| 2026-02-02 |   | 0 | 240 | 64 | 64 | 4 | 24 | 0 | 0 | 14 | Yes | 0 |
| 2026-02-03 |   | 0 | 240 | 48 | 64 | 6 | 24 | 0 | 0 | 14 | Yes | 0 |
| 2026-02-04 |   | 0 | 240 | 0 | 64 | 6 | 24 | 13 | 1 | 14 | Yes | 0 |
| 2026-02-05 |   | 0 | 240 | 0 | 64 | 0 | 24 | 13 | 0 | 14 | Yes | 13 |
| 2026-02-06 |   | 0 | 240 | 0 | 64 | 0 | 24 | 6 | 0 | 14 | Yes | 13 |
| 2026-02-09 |   | 0 | 240 | 0 | 64 | 0 | 24 | 0 | 0 | 14 | Yes | 6 |
| Total |   | 360 |   | 360 |   | 32 |   | 32 | 1 |   |   | 32 |
| Day by day |   |   |   |   |   |   |   |   |   |   |   |   |
| Day |   | What happens |   |   |   |   |   |   |   |   |   |   |
| 2026-01-23 |   | Cancel the January 28 scrap pickup of Drum 3. Red-tag the 18 scrap packs. Stop the strip-for-cells work and all issue from B-14. |   |   |   |   |   |   |   |   |   |   |
| 2026-01-26 |   | Brief the shop. Place equipment orders. Notice goes to the three customers. Test 200 cells: all 128 of lot 2509, then 72 of lot 2511. |   |   |   |   |   |   |   |   |   |   |
| 2026-01-27 |   | Test the other 112 of lot 2511 and the 48 held cells of lot 2408. Weld B1. Read the 17 releasable cage packs to the new limits. |   |   |   |   |   |   |   |   |   |   |
| 2026-01-28 |   | Weld B2 and B3. Check and pot B1. |   |   |   |   |   |   |   |   |   |   |
| 2026-01-29 |   | Weld B4. Check and pot B2 and B3. Pack and paper the January 30 orders. |   |   |   |   |   |   |   |   |   |   |
| 2026-01-30 |   | SHIP SO-4471 (12 MP-8) and SO-4474 (4 MP-16). MP16-0559 may go with them. Weld B5 and B6. Check and pot B4. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-02 |   | Oven cutout fitted and fixture TF-4 due. Weld B7 and B8. Check and pot B5 and B6. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-03 |   | Prove the cutout with dummy packs only. Weld B9. Check and pot B7 and B8. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-04 |   | Soak 14: B1, B3, B4 and MP8-1470. Check and pot B9. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-05 |   | Soak 13: B2, B5, B6, B7, B8. Final test B1, B3, B4 and MP8-1470. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-06 |   | SHIP SO-4480 (last 7 MP-16) and SO-4482 (10 MP-8). Final test B2, B5 to B8. Soak 6: B9. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-09 |   | Final test B9. Storage locker due this day. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-13 |   | SHIP SO-4489 (6 MP-16) and SO-4486 (10 of 14 MP-8). Both can go earlier. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-17 |   | PO 7803 due, 400 cells. Receive and inspect. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-18 |   | Test cells for the SO-4486 balance. Weld February 19, pot February 20, soak February 24. |   |   |   |   |   |   |   |   |   |   |
| 2026-02-25 |   | Earliest ship date for the last 4 MP-8 of SO-4486. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cell supply**

| Usable cells and what they will build |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells are inputs. Change them as test results come in, and the order plan follows. |   |   |   |   |   |
| Stock | Lot | Cells on hand | Cells that fail the test | Strings of 8 | Remarks |
| Bin A-03, new | 2509 | 128 | 0 | 16 | New cells. Test every cell at 1.0 A for 300 s before issue. |
| Bin A-05, new | 2511 | 184 | 0 | 23 | New cells. Same test. |
| Bin H-01, new, on hold | 2408 | 48 | 0 | 6 | Held for a low reading at 5 seconds. That is voltage delay from storage, not lost charge. Use only those that pass at 300 s. If none pass, enter 48. |
| Bin B-14, recovered | mixed | 119 | 119 | 0 | Not usable. Counted as stock in the January 19 supply plan. Scrap all. |
| Total |   | 479 | 119 | 45 | Every string is eight cells of one lot, so lots are not combined. |
| Strings against orders |   |   |   |   |   |
| Item | Strings | Remarks |   |   |   |
| Needed for SO-4480, MP-16 (7 to build) | 14 | Two strings a pack. One pack comes from the cage. |   |   |   |
| Needed for SO-4482, MP-8 (9 to build) | 9 | One string a pack. One pack comes from the cage. |   |   |   |
| Needed for SO-4489, MP-16 (6 to build) | 12 | Two strings a pack. |   |   |   |
| Left for SO-4486, MP-8 | 10 | Kirbyville takes what is left. |   |   |   |
| SO-4486 packs shipped by February 13 | 10 | Feeds the order plan. With no H-01 cells this falls to 4. |   |   |   |
| SO-4486 packs that wait for PO 7803 | 4 | Delivery due February 17. |   |   |   |
| Packs that wait if no H-01 cell passes | 10 | The worst case for the held cells. |   |   |   |
| Why this differs from the supply plan of January 19 |   |   |   |   |   |
| Item | Jan 19 plan | This plan | Difference |   | Reason |
| MP-8 in the cage, fit to ship | 24 | 13 | -11 |   | 11 packs are scrap. |
| MP-16 in the cage, fit to ship | 12 | 5 | -7 |   | 7 packs are scrap. |
| MP-8 to build | 12 | 23 | 11 |   |   |
| MP-16 to build | 6 | 13 | 7 |   |   |
| Cells needed | 192 | 392 | 200 |   | Eight cells an MP-8, sixteen an MP-16. |
| Cells usable | 431 | 360 | -71 |   | Recovered cells removed. Held lot 2408 cells added. |
| Cells left, or short if negative | 239 | -32 | -271 |   | Short by 32 cells, or four MP-8 packs. |
| After the February 17 delivery (PO 7803, 400 cells) |   |   |   |   |   |
| Use | Packs MP-8 | Packs MP-16 | Cells |   | Remarks |
| Balance of SO-4486 | 4 | 0 | 32 |   | Earliest ship date February 25. The customer will take it in March. |
| Replace withdrawn and vented packs, if you choose to | 10 | 9 | 224 |   | Not promised to anyone yet. Shown to prove the delivery covers it. |
| Cells left from 400 |   |   | 144 |   |   |

**Sheet: Returns and loose cells**

| Returned packs and loose cells still on site |   |   |   |   |
|---|---|---|---|---|
| These are not finished packs, but each one can still vent. |   |   |   |   |
| Item | Where | Cells | What the records show | Disposition |
| MP8-1204 (RMA-25-033) | Drum 3 | 8 | Reads 0.02 V. Reason given: dead. Run hours: 7. | Treat as live. A blown internal fuse gives 0 V with the cells still charged. Keep from the scrap dealer. Licensed waste hauler. |
| MP8-1206 (RMA-25-035) | Drum 3 | 8 | Reads 0.00 V. Reason given: dead, no output. Run hours: not reported. | Treat as live. A blown internal fuse gives 0 V with the cells still charged. Keep from the scrap dealer. Licensed waste hauler. |
| MP16-0441 (RMA-25-036) | Drum 3 | 16 | Reads 0.01 V. Reason given: went dead during tool make-up. Run hours: 22. | Treat as live. A blown internal fuse gives 0 V with the cells still charged. Keep from the scrap dealer. Licensed waste hauler. |
| MP8-1237 (RMA-25-045) | Drum 3 | 8 | Reads 0.01 V. Reason given: went dead during tool make-up. Run hours: 41. | Treat as live. A blown internal fuse gives 0 V with the cells still charged. Keep from the scrap dealer. Licensed waste hauler. |
| MP8-1418 (RMA-25-063) | Drum 3 | 8 | Reads 0.01 V. Reason given: dead, no output. Run hours: 9. | Treat as live. A blown internal fuse gives 0 V with the cells still charged. Keep from the scrap dealer. Licensed waste hauler. |
| 3 recovered cells that failed (2411-01845, 2411-01850, 2502-00543) | Drum 3 | 3 | SP-03 sends failed cells to Drum 3. | Treat as live. Licensed waste hauler. |
| 8 cells marked SCRAP: 2403-01617, 2506-00163, 2506-00322, 2507-00458, 2507-00640, 2509-00266, 2509-00365, 2509-00571 | Not recorded | 8 | Removed at rework. Some have dented cans or burned tabs. The ledger gives no location. | Find them, Drum 3 first. Treat as live. Licensed waste hauler. |
| MP8-1218 (RMA-25-038) | Shelf R2 | 8 | Reads 25.66 V. One cell is dead, shorted or left out. Slight odor at connector. | Move outdoors now, odor packs first. Licensed waste hauler. Do not open. |
| MP8-1276 (RMA-25-054) | Shelf R2 | 8 | Reads 25.66 V. One cell is dead, shorted or left out. Housing looked sound. | Move outdoors now, odor packs first. Licensed waste hauler. Do not open. |
| MP8-1306 (RMA-25-062) | Shelf R2 | 8 | Reads 22.04 V. One cell is most likely backward. Slight odor at connector. | Move outdoors now, odor packs first. Licensed waste hauler. Do not open. |
| MP16-0517 (RMA-25-065) | Shelf R2 | 16 | Reads 28.69 V. No electrical fault seen. Housing scratched. | Move outdoors now, odor packs first. Licensed waste hauler. Do not open. |
| Recovered cells | Bin B-14 | 119 | Passed at 5 seconds. Charge left is unknown. 14 of them carry lot 2506 serials, so they look new by lot number. | Scrap all. Cap terminals. Licensed waste hauler. |
| Lot 2408 cells on hold | Bin H-01 | 48 | Read below 3.00 V at 5 seconds after 16 months in storage. In the November study 14 of 24 cells from this lot did the same, and all 24 then delivered 26.3 Ah or more. | Test once at 1.0 A for 300 s. Pass at 3.32 V: return to stock as new. Fail: scrap. |
| Total |   | 266 |   |   |

**Sheet: Recovered cell trace**

| Where every recovered cell went |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Recovered cells found in packs, as built. Two are not in the recovered cell log and were found by their repeated serial numbers. |   |   |   |   |   |   |   |
| Pack SN | Disposition | Position | Cell SN | Came from pack | Run hours | Batch | How found |
| MP16-0526 | TAKE OUT OF USE | A8 | 2408-01537 | MP8-1209 | 108 | RC-102 | Recovered cell log |
| MP16-0526 | TAKE OUT OF USE | B1 | 2408-01779 | MP8-1201 | 95 | RC-101 | Recovered cell log |
| MP16-0526 | TAKE OUT OF USE | B6 | 2408-01534 | MP8-1209 | 108 | RC-102 | Recovered cell log |
| MP8-1425 | TAKE OUT OF USE | A1 | 2408-01784 | MP8-1201 | 95 | RC-101 | Recovered cell log |
| MP8-1425 | TAKE OUT OF USE | A7 | 2408-01539 | MP8-1209 | 108 | RC-102 | Recovered cell log |
| MP8-1433 | TAKE OUT OF USE | A7 | 2408-01782 | MP8-1201 | 95 | RC-101 | Recovered cell log |
| MP8-1439 | TAKE OUT OF USE | A2 | 2408-01783 | MP8-1201 | 95 | RC-101 | Recovered cell log |
| MP8-1439 | TAKE OUT OF USE | A3 | 2408-01541 | MP8-1209 | 108 | RC-102 | Recovered cell log |
| MP8-1439 | TAKE OUT OF USE | A6 | 2408-01538 | MP8-1209 | 108 | RC-102 | Recovered cell log |
| MP8-1439 | TAKE OUT OF USE | A8 | 2408-01778 | MP8-1201 | 95 | RC-101 | Recovered cell log |
| MP16-0534 | TAKE OUT OF USE | B2 | 2408-01540 | MP8-1209 | 108 | RC-102 | Recovered cell log |
| MP16-0539 | TAKE OUT OF USE | A4 | 2411-01846 | MP8-1232 | 77 | RC-107 | Rework log only. Not on the build log |
| MP8-1447 | VENTED | A1 | 2408-01777 | MP8-1201 | 95 | RC-101 | Recovered cell log |
| MP8-1447 | VENTED | A2 | 2408-01780 | MP8-1201 | 95 | RC-101 | Recovered cell log |
| MP8-1447 | VENTED | A3 | 2408-01781 | MP8-1201 | 95 | RC-101 | Recovered cell log |
| MP8-1447 | VENTED | A4 | 2408-01535 | MP8-1209 | 108 | RC-102 | Recovered cell log |
| MP8-1447 | VENTED | A5 | 2408-01536 | MP8-1209 | 108 | RC-102 | Recovered cell log |
| MP8-1447 | VENTED | A6 | 2502-01779 | MP8-1220 | 90 | RC-103 | Recovered cell log |
| MP8-1447 | VENTED | A7 | 2502-01780 | MP8-1220 | 90 | RC-103 | Recovered cell log |
| MP8-1447 | VENTED | A8 | 2502-01781 | MP8-1220 | 90 | RC-103 | Recovered cell log |
| MP8-1455 | TAKE OUT OF USE | A7 | 2506-00194 | MP8-1409 | 31 | Not logged | Serial also used in MP8-1409 |
| MP16-0542 | TAKE OUT OF USE | A1 | 2405-01505 | MP8-1226 | not reported | RC-104 | Recovered cell log |
| MP16-0542 | TAKE OUT OF USE | A2 | 2405-01503 | MP8-1226 | not reported | RC-104 | Recovered cell log |
| MP16-0542 | TAKE OUT OF USE | A4 | 2502-01782 | MP8-1220 | 90 | RC-103 | Recovered cell log |
| MP16-0542 | TAKE OUT OF USE | B3 | 2405-01506 | MP8-1226 | not reported | RC-104 | Recovered cell log |
| MP16-0542 | TAKE OUT OF USE | B4 | 2405-01504 | MP8-1226 | not reported | RC-104 | Recovered cell log |
| MP16-0542 | TAKE OUT OF USE | B8 | 2502-01783 | MP8-1220 | 90 | RC-103 | Recovered cell log |
| MP8-1458 | TAKE OUT OF USE | A1 | 2405-01501 | MP8-1226 | not reported | RC-104 | Recovered cell log |
| MP8-1458 | TAKE OUT OF USE | A4 | 2403-01614 | MP8-1229 | 120 | RC-105 | Recovered cell log |
| MP8-1462 | TAKE OUT OF USE | A3 | 2403-01611 | MP8-1229 | 120 | RC-105 | Recovered cell log |
| MP8-1462 | TAKE OUT OF USE | A4 | 2403-01612 | MP8-1229 | 120 | RC-105 | Recovered cell log |
| MP8-1462 | TAKE OUT OF USE | A6 | 2403-01616 | MP8-1229 | 120 | RC-105 | Recovered cell log |
| MP8-1468 | SCRAP | A5 | 2405-01502 | MP8-1226 | not reported | RC-104 | Recovered cell log |
| MP8-1468 | SCRAP | A6 | 2405-01508 | MP8-1226 | not reported | RC-104 | Recovered cell log |
| MP8-1468 | SCRAP | A8 | 2405-01507 | MP8-1226 | not reported | RC-104 | Recovered cell log |
| MP16-0550 | SCRAP | A2 | 2504-00246 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP16-0550 | SCRAP | A7 | 2403-01610 | MP8-1229 | 120 | RC-105 | Recovered cell log |
| MP8-1474 | SCRAP | A2 | 2504-00250 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP8-1477 | SCRAP | A7 | 2506-00263 | MP8-1414 | 54 | Not logged | Serial also used in MP8-1414 |
| MP16-0555 | SCRAP | A1 | 2504-00258 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP16-0555 | SCRAP | A5 | 2504-00257 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP16-0555 | SCRAP | A8 | 2504-00252 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP16-0555 | SCRAP | B3 | 2504-00253 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP16-0555 | SCRAP | B4 | 2504-00259 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP8-1480 | SCRAP | A1 | 2502-01784 | MP8-1220 | 90 | RC-103 | Recovered cell log |
| MP8-1480 | SCRAP | A2 | 2502-01785 | MP8-1220 | 90 | RC-103 | Recovered cell log |
| MP8-1480 | SCRAP | A3 | 2502-01786 | MP8-1220 | 90 | RC-103 | Recovered cell log |
| MP8-1480 | SCRAP | A4 | 2403-01613 | MP8-1229 | 120 | RC-105 | Recovered cell log |
| MP8-1480 | SCRAP | A5 | 2403-01615 | MP8-1229 | 120 | RC-105 | Recovered cell log |
| MP8-1480 | SCRAP | A6 | 2504-00244 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP8-1480 | SCRAP | A7 | 2504-00245 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP8-1480 | SCRAP | A8 | 2504-00247 | MP16-0451 | 89 | RC-106 | Recovered cell log |
| MP8-1485 | SCRAP | A7 | 2411-01847 | MP8-1232 | 77 | RC-107 | Rework log only. Not on the build log |

**Sheet: Basis**

| Limits, sources and assumptions |   |   |
|---|---|---|
| The check columns on the Dispositions sheet read these limits. |   |   |
| Limit | Value | Where it comes from |
| String, lowest reading at 30 mA, V | 29.1 | 173 sound strings in the log read 29.23 to 29.42 V. One dead cell gives about 25.7 V and one backward cell about 22.0 V. |
| String, highest reading at 30 mA, V | 29.55 | Same data. The mean is 29.33 V. |
| MP-8, most the connector may read below the string, V | 0.05 | The log shows 0.00 to 0.02 V. |
| MP-16, least diode drop at the connector, V | 0.5 | DWG-2210 gives 0.6 V typical at 30 mA. 46 of 48 packs read 0.55 to 0.63 V. The other two read 0.00 and 0.02 V. |
| MP-16, most diode drop at the connector, V | 0.7 | Same data. |
| Cell temperature, highest, °C | 165 | Calder data sheet 4120, which counts short excursions. Positions up to 163.8 °C stay below this with the survey uncertainty of 1.1 °C added. |
| New cell, 1.0 A load at 300 s, lowest, V | 3.32 | November study. 48 new cells read 3.37 V or higher. The six nearly empty cells (4.7 Ah or less) read 3.26 V or lower. |
| New cell, open circuit, lowest, V | 3.65 | Mr. Lucas’s figure. The ledger shows new cells at 3.663 V or higher. This finds a dead cell. It does not find a used one. |
| Assumptions and data notes |   |   |
| 1. Packs soaked on or before November 11, 2025 are judged by survey 25-0511 (all positions 151.2 to 163.8 °C). Later packs are judged by survey 25-1218. The oven was rebuilt November 12 to 14. |   |   |
| 2. Survey temperatures were taken on aluminum dummy packs. I assume live packs reached the same temperatures, and that the oven behaved the same on every run since November 17. |   |   |
| 3. Serials shown for a pack are those fitted after rework. MP16-0539 and MP8-1485 gained a recovered cell at rework. MP8-1471 lost one. |   |   |
| 4. Two serial numbers appear in two packs each: 2506-00194 (MP8-1409, then MP8-1455) and 2506-00263 (MP8-1414, then MP8-1477). The first pack of each pair was stripped, and the log shows only seven of its eight cells recovered. I treat the eighth as reused. |   |   |
| 5. MP8-1470 is logged as soaked on December 18, a survey day. OV-2 normally runs one batch a day. |   |   |
| 6. The final voltage cannot show an open diode in an MP-16, or a string that failed during the soak. The string taps are covered by potting. The packs left in service are cleared on cell source, string voltage before potting, diode drop and oven position. |   |   |
| 7. Neither vented pack has been examined. The causes given are the best fit to the records. |   |   |
| 8. The build log starts September 8, 2025. Recovered cells have been allowed since August 2024, so earlier packs need their own review. The customer notice asks for them to be set aside. |   |   |
| 9. Tres Palacios says it holds 25 MP-8 and 16 MP-16 from this period, with the two vented packs. The log agrees once MP8-1414 and MP8-1418, which came back, are taken off. |   |   |
| 10. The plan assumes every cell passes its test. There are no spare cells. Working days are Monday to Friday, and the January 26 start is the first day of the new procedures. |   |   |
| 11. The tester runs 6 hours a day. A set of 8 takes 5 minutes under load and 7 to handle, so 30 sets or 240 cells a day. |   |   |
| 12. The oven limit is 14 packs a batch: seven rack positions, two packs each. Position S3M also meets both limits (158.2 °C minimum, 163.8 °C peak), but it is given to the dummy pack that carries the cutout sensor. |   |   |
