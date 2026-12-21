# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Mark\_III\_recommendation.docx

[Open the file](output/Mark_III_recommendation.docx) · Word document, 610 KB

For Jeff Rios, Evelyn McCoy and Christine Morris. Build copy to Sean Carpenter. August 21, 2026

#### Recommendation

**Leave the 40-watt panels and the lithium batteries alone.** The winter list says "dead battery" 41 times. Thirteen of those were cameras that locked up on a cold morning with a charged battery. The other 28 did run flat, but 98% of what drained them was the controller and converter sitting idle between shots. The six that go down longest get no winter sun, so no panel helps them.

**Build one swap plate for all 28 stations.** It carries a no-screen controller (C-2), a camera board that cuts the power between shots (T-2), a short heavy camera lead (R-1) and a box vent. That cuts the daily draw from 0.71 to 0.13 amp-hours while shooting four times as often. Four gorge stations also get a bigger battery, 13 get a different lens, and four get a new body.

**Send 22 stations in October and six in April.** Those 22 are every station that has stopped in the last two winters. The six that wait have not. The whole job is **\$11,861 of the \$12,000**: \$9,184 for October and \$2,677 for April. On paper every battery reaches April with at least a third of its usable charge left. The bench time and the money both fit with almost nothing to spare.

##### What I need from each of you

[TABLE]

#### What has been stopping the cameras

(picture: Battery voltage at 010R and 085L, winter 2025-26, with the period each camera was not shooting shaded)

*Daily battery range from the box loggers, winter 2025-26. Both stops are logged as dead battery.*

**Cold lock-ups: 13 stops, 8 stations, 1,244 days.** These are 004L, 010R, 017R, 026R, 031L, 046R, 058R and 069L, all with decent winter sun. 010R took its last frame at 08:00 on January 10, the coldest morning of the winter. An hour earlier its box was at -12 C and its battery at 12.8 V. The battery stayed charged all the way to the April visit. All 13 read 12.7 V or better on the meter when the crew arrived. The new battery "fixed" them because swapping it unplugged the camera.

Sean got the same thing in the freezer. The long thin lead lets the voltage sag when the shutter fires, the camera hangs, and it stays hung until the power is pulled. At -10 C the old lead stopped 6 of 20 triggers. The R-1 kit stopped none.

(picture: Voltage at the camera during a shot at minus 10 C with the Mark II lead and the R-1 kit)

*One trigger at -10 C, from Sean's scope runs T2 and T3.*

**Flat batteries: 28 stops, 14 stations, 2,655 days.** Six gorge stations (085L, 089R, 102L, 109R, 139L, 159L) get next to no sun from November to February and lose about 150 days each winter. Eight part-sun stations (023L, 037L, 052L, 079R, 096L, 126R, 148R, 186L) lose 43 to 67 days around the solstice. All of them restarted themselves when the sun came back.

**Fogging** is ours. Six of the seven boxes we sealed with silicone fogged afterward. Only one of the other 21 is logged as fogging.

#### Why not the bigger panels and lithium

| **Problem**  | **What the numbers say**                                                                                                                                                   |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Permit**   | The 40 W panel is 2.95 sq ft. The limit is 2.0, and Julie says not to plan on a variance.                                                                                  |
| **Gorge**    | Twice the panel on no sun is still no sun. The lithium setup also idles harder than what we have, 33 mA against 29, so all six still go flat.                              |
| **Lock-ups** | Those eight stations already have full batteries. A new battery does nothing for the lead.                                                                                 |
| **Cold**     | The lithium battery cannot be charged below 0 C, and the parts book shows no cold cut-off in it. The box at 010R spent over 1,100 hours below freezing in the year logged. |
| **Cost**     | \$8,232 and 49 bench hours, with every lens and timer problem still there.                                                                                                 |

In fairness, 40 W panels with lithium would carry the eight part-sun stations on paper if the permit allowed them. With the 20 W panel we can have, lithium leaves all 14 going flat. Mark III carries those eight on the panel and battery they have now.

#### What changes and what stays

| **Part**        | **Change**                                                                                                | **Why**                                                                                                                                                                                                                                                 |
|-----------------|-----------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Controller**  | C-1 to C-2                                                                                                | 11.2 mA idle drops to 0.4.                                                                                                                                                                                                                              |
| **Timer**       | Intervalometer to T-2 board                                                                               | Takes idle converter and camera draw to zero, unplugs a hung camera before every frame, keeps its own time, and ends the AAA failures. The T-1 shuts off after 5 seconds, before the card has finished. The T-3 needs a transmitter and a monthly plan. |
| **Camera lead** | R-1 kit                                                                                                   | Stops the cold lock-ups.                                                                                                                                                                                                                                |
| **Camera box**  | Vent plug and desiccant; silicone comes off                                                               | Lets moisture out. A window heater would need about 370 Ah over a winter at 010R.                                                                                                                                                                       |
| **Battery**     | A-35 at 089R, 102L, 139L, 159L                                                                            | Carries 15 minutes through the dark months. At 085L and 109R it would weigh 28.9 lb on brackets rated for 20.                                                                                                                                           |
| **Lens**        | 13 stations                                                                                               | Seven for sharper pixels. Six because their lenses focus by wire and lose focus when the power is switched.                                                                                                                                             |
| **Body**        | 031L, 096L, 139L in October; 148R in April                                                                | They would pass 100,000 before the next trip.                                                                                                                                                                                                           |
| **Stays**       | 20 W panel, B-1 converter, 18 Ah battery at 24 stations, boxes, brackets, aim points, all other T7 bodies | None of these is what failed. No sun shields either: the hottest box, 211R at 60 C, has never stopped.                                                                                                                                                  |

#### Where each station lands

| **Group**           | **Stations**                                   | **Setup**                                                                                           | **Goes** |
|---------------------|------------------------------------------------|-----------------------------------------------------------------------------------------------------|----------|
| **Gorge, ground**   | 089R, 102L, 139L, 159L                         | Plate and A-35. Every 15 min all year.                                                              | Oct      |
| **Gorge, hanging**  | 085L, 109R                                     | Plate, A-18. Every 30 min Nov to Feb, then 15.                                                      | Oct      |
| **Cold lock-up**    | 004L, 010R, 017R, 026R, 031L, 046R, 058R, 069L | Plate, A-18. Every 15 min all year.                                                                 | Oct      |
| **Part sun**        | 023L, 037L, 052L, 079R, 096L, 126R, 148R, 186L | Plate, A-18. Every 15 min all year.                                                                 | Oct      |
| **No winter stops** | 117L, 171R, 197R, 205L, 211R, 223L             | Mark II until April, with the old timer set to 15 min and one large JPEG. They have the sun for it. | Apr      |

Lens changes. "Pixel" is the direction away from the camera, which is always the worse one because the sand is seen at a low angle. Across the picture every station is 1.2 cm or better.

| **Station**    | **From** | **To**       | **Pixel before** | **Pixel after** | **Where from**         |
|----------------|----------|--------------|------------------|-----------------|------------------------|
| **010R**       | 28 USM   | 50 f/1.4 USM | 14.6 cm          | 8.2 cm          | Buy                    |
| **017R**       | 50 STM\* | 50 f/1.4 USM | 8.7              | 8.7             | Shelf                  |
| **026R**       | 35 USM   | 50 f/1.4 USM | 12.8             | 8.9             | Buy                    |
| **037L**       | 28 USM   | 35 f/2 USM   | 18.5             | **14.8**        | Shelf                  |
| **046R**       | 50 USM   | 85 f/1.8 USM | 14.1             | 8.3             | Buy                    |
| **069L**       | 24 STM\* | 24 f/2.8 USM | 8.7              | 8.7             | Buy                    |
| **079R**       | 28 USM   | 35 f/2 USM   | 11.5             | 9.2             | Shelf                  |
| **089R**       | 35 USM   | 85 f/1.8 USM | 19.4             | 8.0             | Buy                    |
| **102L**       | 50 STM\* | 50 f/1.4 USM | 8.5              | 8.5             | Shelf                  |
| **126R**       | 24 STM\* | 50 f/1.4 USM | 16.2             | 7.8             | Buy                    |
| **159L**       | 50 USM   | 100 f/2 USM  | 17.5             | 8.7             | Buy                    |
| **186L**       | 24 STM\* | 28 f/1.8 USM | 16.8             | **14.4**        | Shelf                  |
| **205L (Apr)** | 50 STM\* | 50 f/1.4 USM | 8.5              | 8.5             | Home from 046R or 159L |

\* Focuses by wire. In Sean's test one of these crept in 5 of 40 power-ups. The USM lens did not move. 109R keeps its 50 mm at 14.3 cm; the next lens up cuts off the bar.

#### What Evelyn gets

[TABLE]

**Why no bracket.** The camera drops the bracket setting every time its power is cut. Leaving it powered to keep the bracket runs all 14 low-sun stations flat. It also triples the shutter count, so we would wear out 13 bodies a year instead of 4 or 5, about \$5,350 a year with batteries against a \$2,000 budget. The cost of RAW is noisier shadows than a true +2 frame. We have not shot the two side by side on a half-sun, half-shade scene. We will do that the week of August 24 so Evelyn can judge before she answers.

#### Money and shop time

|                                     | **October** | **April**   | **Total**    |
|-------------------------------------|-------------|-------------|--------------|
| **Swap plates, 22 and 6, at \$190** | \$4,180     | \$1,140     | \$5,320      |
| **A-35 batteries and boxes, 4**     | \$544       |             | \$544        |
| **Lenses, 7 bought**                | \$2,145     |             | \$2,145      |
| **T7 bodies, 3 and 1**              | \$1,167     | \$389       | \$1,556      |
| **256 GB cards, 28 each trip**      | \$1,148     | \$1,148     | \$2,296      |
| **Total**                           | **\$9,184** | **\$2,677** | **\$11,861** |

**The \$139 left is the whole cushion.** If prices hold, it buys one spare T-2 board. There is no spare otherwise. Nothing here has a monthly bill.

**Running it** averages \$1,897 a year: \$1,729 for bodies and \$168 for A-35s changed every second fall. The average hides a lump. 2027-28 needs three bodies, \$1,167. 2028-29 needs eight bodies and the A-35s, \$3,448. That is \$1,448 over the \$2,000. If the \$833 left from the year before can be spent early on two of those bodies, the gap drops to about \$670. A-18s and the fall swap stay in river supplies as they are now.

**October takes 64.5 bench hours of the 66** that Scott and Sean have before the trucks load on October 8. All 28 would take 80.5, which is why six wait. The week-by-week plan is in the workbook.

##### If parts come late or prices move

If nothing lands until August 31, we lose about 8.5 of the first week's 11 hours and come up 7 short. I would give things up in this order:

- Hold the bought lenses for 010R, 026R, 046R, 089R and 159L until April. Saves 2.5 hours. Those pictures stay at 13 to 19 cm for one more winter.

- Hold plates for 186L and 079R. Saves 6 hours with their lenses. They would go flat again for about 45 days, so this comes last.

If it is money, hold just 010R and 026R. In April they can use 50 mm lenses that came home in October, which saves \$265. If the park says no to the A-35, those four stations keep the A-18 and shoot every 30 minutes November through February, which saves \$544.

#### Wiring: one line

(picture: One-line wiring of the Mark III station: panel P-20 to controller C-2, battery through fuse F1, load to camera board T-2, switched output to converter B-1, R-1 lead to the camera)

#### Settings for Sean

| **Where**                 | **Set to**                                                                                                                                                          |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **T-2, 26 stations**      | All year, 07:00 to 17:45, every 15 min (44 frames).                                                                                                                 |
| **T-2, 085L and 109R**    | Mar 1 to Oct 31 as above. Nov 1 to end of February, 07:00 to 17:30, every 30 min (22 frames). End it Feb 29 in 2028.                                                |
| **T-2 power and shutter** | Output on 20 s. Shutter closes 4 s after power-up. The card finished at 13.1 s in run T4.                                                                           |
| **T-2 clock**             | Arizona time, set from a phone. Fresh or copied microSD each visit.                                                                                                 |
| **Camera**                | Av, f/8. ISO auto, limit 6400. RAW only. Bracketing off. Exposure compensation 0. Long exposure noise reduction off. Wi-Fi/NFC off. Auto power-off 30 s. Switch on. |
| **Files**                 | Auto reset numbering. Format the card in the camera. A winter is 8,008 frames and 220 GB.                                                                           |
| **Lens**                  | Switch on MF, stabilizer off, focused at station distance, ring taped.                                                                                              |
| **Power**                 | C-2 load output on all the time. B-1 stays at 7.98 V.                                                                                                               |

The old papers do not say what exposure mode or ISO the Mark II bodies use. Check one before copying mine across.

##### Bench checks before a plate is labeled

- -10 C, overnight soak: 20 triggers, 20 files, at least 7.2 V at the camera when the shutter fires.

- Overnight at 15 minutes: files on the card equal lines in the log.

- Draw between shots 1.1 mA or less.

- Power pulled for an hour and restored: schedule picks up and the clock is right.

At the station: aim so both bar ends show with a tenth of the bar to spare, scrape off old silicone, put the vent in the underside, and watch two frames fire before leaving. The crew list and reasons are on the workbook's Settings sheet.

#### What is not proven yet

- **Colder than -10 C.** The freezer stops there. The 010R box saw -15 C overnight. If a camera does hang, the T-2 unplugs it before the next frame, so we lose a frame and not the winter.

- **Dark 07:00 frames.** In December they are before sunrise. A long exposure could still be writing when the power cuts. Try a 5-second exposure on the bench. If the card light is still on at cut-off, set the on-time to 30 s. Every battery still makes April.

- **The 24, 28, 35, 85 and 100 mm lenses on switched power.** Only 50s were tested. Run 40 power-ups on the first of each. Check that the 85s and the 100 clear the window.

- **Cold battery capacity.** Our own gorge stops show an 18 Ah battery gives about 14 Ah. I took another 15% off for January cold. That part is judgment.

- **The six that wait.** They will take four times the shots on the old lead. 117L is the one I would watch, since it sits in the cold part of the gorge. If the spare bench time survives, send its R-1 lead down early.

- **Log cards.** The microSD for the T-2 is not in the parts book. I assumed one comes with each board.

## Mark\_III\_station\_plan.xlsx

[Open the file](output/Mark_III_station_plan.xlsx) · Excel workbook, 101 KB

**Sheet: Stations**

| Mark III camera stations: what each one gets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are choices you can change; everything else recalculates. Start here. Totals are on Summary, parts and prices on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station |   |   |   | What it gets at conversion |   |   |   |   |   |   |   |   |   | How it is set to shoot |   |
| Station | Reach | What stopped it the last two winters | Goes out | Controller | Timer board | Rail kit | Vent + desiccant | Panel | Battery | Battery box | Lens now | Lens to fit | New body | Every, Nov-Feb (min) | Every, Mar-Oct (min) |
| 004L | Marble Canyon | Cold lock-up | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 28mm f/1.8 USM | EF 28mm f/1.8 USM | - | 15 | 15 |
| 010R | Marble Canyon | Cold lock-up | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 28mm f/1.8 USM | EF 50mm f/1.4 USM | - | 15 | 15 |
| 017R | Marble Canyon | Cold lock-up | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 50mm f/1.8 STM | EF 50mm f/1.4 USM | - | 15 | 15 |
| 023L | Marble Canyon | Flat battery, part sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | - | 15 | 15 |
| 026R | Marble Canyon | Cold lock-up | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 35mm f/2 IS USM | EF 50mm f/1.4 USM | - | 15 | 15 |
| 031L | Marble Canyon | Cold lock-up | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | Oct | 15 | 15 |
| 037L | Marble Canyon | Flat battery, part sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 28mm f/1.8 USM | EF 35mm f/2 IS USM | - | 15 | 15 |
| 046R | Marble Canyon | Cold lock-up | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 50mm f/1.4 USM | EF 85mm f/1.8 USM | - | 15 | 15 |
| 052L | Marble Canyon | Flat battery, part sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 28mm f/1.8 USM | EF 28mm f/1.8 USM | - | 15 | 15 |
| 058R | Marble Canyon | Cold lock-up | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | - | 15 | 15 |
| 069L | Furnace Flats | Cold lock-up | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF-S 24mm f/2.8 STM | EF 24mm f/2.8 IS USM | - | 15 | 15 |
| 079R | Upper Granite Gorge | Flat battery, part sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 28mm f/1.8 USM | EF 35mm f/2 IS USM | - | 15 | 15 |
| 085L | Upper Granite Gorge | Flat battery, no winter sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | - | 30 | 15 |
| 089R | Upper Granite Gorge | Flat battery, no winter sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-35 | BX-35 | EF 35mm f/2 IS USM | EF 85mm f/1.8 USM | - | 15 | 15 |
| 096L | Upper Granite Gorge | Flat battery, part sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | Oct | 15 | 15 |
| 102L | Upper Granite Gorge | Flat battery, no winter sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-35 | BX-35 | EF 50mm f/1.8 STM | EF 50mm f/1.4 USM | - | 15 | 15 |
| 109R | Upper Granite Gorge | Flat battery, no winter sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | - | 30 | 15 |
| 117L | Upper Granite Gorge | None | Apr | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 28mm f/1.8 USM | EF 28mm f/1.8 USM | - | 15 | 15 |
| 126R | Middle / Muav | Flat battery, part sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF-S 24mm f/2.8 STM | EF 50mm f/1.4 USM | - | 15 | 15 |
| 139L | Middle / Muav | Flat battery, no winter sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-35 | BX-35 | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | Oct | 15 | 15 |
| 148R | Middle / Muav | Flat battery, part sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | Apr | 15 | 15 |
| 159L | Middle / Muav | Flat battery, no winter sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-35 | BX-35 | EF 50mm f/1.4 USM | EF 100mm f/2 USM | - | 15 | 15 |
| 171R | Western | None | Apr | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | - | 15 | 15 |
| 186L | Western | Flat battery, part sun | Oct | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF-S 24mm f/2.8 STM | EF 28mm f/1.8 USM | - | 15 | 15 |
| 197R | Western | None | Apr | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | - | 15 | 15 |
| 205L | Western | None | Apr | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 50mm f/1.8 STM | EF 50mm f/1.4 USM | - | 15 | 15 |
| 211R | Western | None | Apr | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 28mm f/1.8 USM | EF 28mm f/1.8 USM | - | 15 | 15 |
| 223L | Western | None | Apr | C-2 | T-2 | R-1 | V-1 + D-1 | P-20 stays | A-18 | stays | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | - | 15 | 15 |
| Bold orange lens = changed from what is there now. Blue-shaded stations wait for April. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pixel, framing and new-body columns are for the Mark III lens and body. Battery, card and shutter columns are for this winter, October to April, however the station is running. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every station also gets a fresh SD-256 card on both trips, and all but the A-35 stations get a fresh A-18 in the fall from river supplies, same as now. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check says "Pixel &gt; 10 cm" where the whole bar and 10 cm cannot both be had; those three need Evelyn's OK. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Summary**

| Totals and checks |   |   |   |   |
|---|---|---|---|---|
| Everything on this page is a formula. |   |   |   |   |
|   | October | April | Total | Note |
| Stations converted | 22 | 6 | 28 |   |
| Purchase order | 9184 | 2677 | 11861 | Christine's two figures |
| Left from the award |   |   | 139 |   |
| Bench hours needed | 64.5 | 16 | 80.5 |   |
| Bench hours there are | 66 |   |   | April hours have not been set yet |
| Yearly cost after the award, average |   |   | 1896.72 | Bodies plus A-35 batteries. Budget is \$2,000 |
| Worst year coming, 2028-29 |   |   | 3448 | Eight bodies come due together. Over the \$2,000 for that one year |
| Check | Result |   |   | What it means |
| Stations whose battery fails, winter 2026-27 | 0 |   |   | Should be 0 |
| Stations whose battery fails, winter 2027-28 | 0 |   |   | Should be 0 |
| Deepest any battery goes, both winters | 0.6691 |   |   | Share of usable Ah, cold allowance already off |
| Stations that miss 10 cm | 3 |   |   | 037L, 109R and 186L as set. Whole bar wins |
| Stations where the bar is cut off | 0 |   |   | Should be 0 |
| Stations left with a by-wire lens on switched power | 0 |   |   | Should be 0 |
| Hanging boxes over the weight limit | 0 |   |   | Should be 0 |
| Fullest card by the next visit | 0.8602 |   |   | RAW at 15 minutes does not fit a 128 GB card |
| Within the award? | yes |   |   |   |
| Within the bench hours for October? | yes |   |   |   |
| What stopped the cameras, Oct 2024 to Apr 2026 | Stops | Days lost |   |   |
| Cold lock-up | 13 | 1244.3 |   | All logged as dead battery |
| Flat battery | 28 | 2655.3 |   | All logged as dead battery |
| Things to try |   |   |   |   |
| Inputs, T-2 on-time: put in 30. Every battery still makes it. |   |   |   |   |
| Stations, battery at 089R: change A-35 to A-18 at 15 minutes. It fails. Then set Nov-Feb to 30: it passes. That is the fallback if the park says no to the A-35. |   |   |   |   |
| Stations, battery at 085L: change to A-35. Too heavy for the bracket. |   |   |   |   |
| Stations, lens at 109R: change to 85 mm. The pixel is fine and the bar is cut off. |   |   |   |   |
| Stations, move any April station to October: the hours go over. |   |   |   |   |

**Sheet: Inputs**

| Inputs: bench figures, rules and prices |   |   |   |   |
|---|---|---|---|---|
| Yellow cells can be changed. The source of each figure is beside it. |   |   |   |   |
| Power | Value | Unit | Where it comes from |   |
| C-1 controller (Mark II), idle | 11.2 | mA | Bench notes 1 |   |
| B-1 converter plus sleeping body | 18 | mA | Bench notes 1. Zero on Mark III: the T-2 cuts it off |   |
| C-2 controller, idle | 0.4 | mA | Bench notes 1 |   |
| T-2 board, idle | 0.6 | mA | Bench notes 1 |   |
| C-3 controller, idle | 12.3 | mA | Bench notes 1 |   |
| L-20 battery, its own BMS | 3 | mA | Bench notes 1 |   |
| Mark II shot, one large JPEG | 4.38 | A-s | Scope run T1: charge above idle while the body is awake (32 s) |   |
| Bracket shot, body asleep between | 6.9 | A-s | Scope run T3: charge above idle |   |
| Mark III shot, one RAW, 20 s on-time | 8.27 | A-s | Scope run T4: whole powered period, battery side |   |
| Draw while waiting after the card write | 0.28 | A | Scope run T4, 15.5 s to 22 s |   |
| T-2 on-time | 20 | s | Bench tested at 20 s. Try 30 here to see the margin |   |
| Mark III shot at that on-time | 8.27 | A-s | Formula |   |
| P-20 panel: Ah into the battery per peak sun hour | 0.8 | Ah/h | Bench notes 6, dust and losses included |   |
| Frames a day at 15 minutes | 44 |   | 07:00 to 17:45, Evelyn's list |   |
| Frames a day, Mark II hourly | 11 |   | Register, How it's built |   |
| Share of rated Ah an AGM gives before the 11.5 V cut-off | 0.78 |   | Worked back from our own gorge stops, Battery check sheet |   |
| Further allowance for cold and self-discharge | 0.85 |   | Judgment, not measured. The gorge stops were in November, box around 15 C at 085L; January averaged 3 C. Together with the line above this is below the worst of the twelve stops |   |
| A-18 rated | 18 | Ah | Parts book |   |
| A-35 rated | 35 | Ah | Parts book |   |
| A-18 usable for planning | 11.934 | Ah | Formula |   |
| A-35 usable for planning | 23.205 | Ah | Formula |   |
| Picture and card | Value | Unit | Where it comes from |   |
| Sensor width | 22.3 | mm | Register, How it's built |   |
| Pixels across | 6000 |   | Same |   |
| Largest pixel on the sand | 10 | cm | Evelyn 3, both directions |   |
| Spare at each end, share of bar width | 0.1 |   | Evelyn 4 |   |
| RAW file | 27.5 | MB | Bench notes 6 |   |
| Large JPEG | 8.4 | MB | Bench notes 6 |   |
| Card size | 256 | GB | Parts book SD-256 |   |
| Rules | Value | Unit | Where it comes from |   |
| Pull a body at | 100000 | trips | Register, How it's built |   |
| Days between visits | 182 | days | Permit digest 9: 26 weeks |   |
| Equipment award | 12000 | \$ | Christine, Aug 5 |   |
| Regular camera budget after that | 2000 | \$/yr | Christine, Aug 5 |   |
| Most a hanging battery box can weigh | 20 | lb | Register, How it's built |   |
| Most panel face a station can have | 2 | sq ft | Permit 4 |   |
| Most battery box footprint | 1 | sq ft | Permit 3 |   |
| Parts book, Aug 2026 | Each \$ | Weight lb | Notes |   |
| C-1 controller (have) | 0 | 0.5 | Stays only until a station converts |   |
| C-2 controller, no screen | 27 | 0.3 | Lead-acid only, 11.5 V cut-off |   |
| C-3 MPPT controller | 64 | 0.9 | Not used |   |
| P-20 panel (have), 16.7 x 13.8 in | 0 | 3.9 | 1.60 sq ft |   |
| P-40 panel, 26.4 x 16.1 in | 72 | 7.1 | 2.95 sq ft, over the permit. Not used |   |
| A-18 battery | 46 | 12.1 | From river supplies each fall, not the award |   |
| A-35 battery | 84 | 23.4 |   |   |
| A-18 box (have) | 0 | 3.6 |   |   |
| BX-35 box for A-35 | 52 | 5.2 | 13.5 x 9 in, 0.84 sq ft |   |
| L-20 lithium battery | 158 | 5.6 | Charge 0 to 45 C only. Not used |   |
| R-1 rail kit | 19 | 0.2 |   |   |
| T-2 camera controller board | 129 |   |   |   |
| SD-256 card | 41 |   |   |   |
| V-1 vent plug | 9 |   |   |   |
| D-1 desiccant can | 6 |   |   |   |
| EOS Rebel T7 body | 389 |   |   |   |
| Lens | Each \$ | On shelf | Focal length, mm | Focus ring |
| EF 24mm f/2.8 IS USM | 395 | 0 | 24 | geared |
| EF-S 24mm f/2.8 STM | 110 | 1 | 24 | by wire |

… (7 more rows in the original file)

**Sheet: Power 26-27**

| Power: winter 2026-27, the way each station leaves the October visit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ah the battery is down at the end of each month, starting full. Added per day: sun hours x panel yield. Taken per day: idle draw + shots. "Apr" stations are still Mark II this winter, at 15 minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Peak sun hours a day |   |   |   |   |   |   | Draw, Ah a day |   |   |   | Ah down at the end of |   |
| Station | Runs as | Battery | Oct | Nov | Dec | Jan | Feb | Mar | Apr | Idle | One frame, mAh | Mar-Oct | Nov-Feb | Oct | Nov |
| 004L | Mk III | A-18 | 3.42 | 2.18 | 1.63 | 1.89 | 2.42 | 3.51 | 4.45 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 010R | Mk III | A-18 | 2.93 | 2 | 1.43 | 1.71 | 2.26 | 3.27 | 4.06 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 017R | Mk III | A-18 | 2.97 | 2.04 | 1.4 | 1.7 | 2.39 | 3.38 | 4.39 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 023L | Mk III | A-18 | 1.67 | 0.64 | 0.31 | 0.35 | 0.76 | 1.74 | 3.28 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 026R | Mk III | A-18 | 3.12 | 2.07 | 1.51 | 1.81 | 2.46 | 3.42 | 4.34 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 031L | Mk III | A-18 | 3.36 | 2.21 | 1.7 | 2.01 | 2.55 | 3.66 | 4.81 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 037L | Mk III | A-18 | 1.49 | 0.56 | 0.27 | 0.33 | 0.66 | 1.58 | 2.9 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 046R | Mk III | A-18 | 3.59 | 2.36 | 1.74 | 2.04 | 2.85 | 4.01 | 4.95 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 052L | Mk III | A-18 | 1.57 | 0.64 | 0.31 | 0.36 | 0.73 | 1.68 | 3.08 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 058R | Mk III | A-18 | 3.6 | 2.3 | 1.68 | 1.96 | 2.53 | 3.55 | 5.1 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 069L | Mk III | A-18 | 3.49 | 2.42 | 1.65 | 2.03 | 2.71 | 3.8 | 5.08 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 079R | Mk III | A-18 | 1.61 | 0.65 | 0.34 | 0.39 | 0.75 | 1.7 | 3.2 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 085L | Mk III | A-18 | 0.24 | 0.01 | 0.01 | 0.01 | 0.01 | 0.24 | 1.62 | 0.024 | 2.2972 | 0.1251 | 0.0745 | 0 | 1.9962 |
| 089R | Mk III | A-35 | 0.26 | 0.02 | 0 | 0.01 | 0.01 | 0.25 | 1.67 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 3.2723 |
| 096L | Mk III | A-18 | 1.68 | 0.65 | 0.35 | 0.39 | 0.8 | 1.92 | 3.41 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 102L | Mk III | A-35 | 0.21 | 0.02 | 0.01 | 0.02 | 0.02 | 0.2 | 1.29 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 3.2723 |
| 109R | Mk III | A-18 | 0.22 | 0.02 | 0 | 0.01 | 0.03 | 0.2 | 1.38 | 0.024 | 2.2972 | 0.1251 | 0.0745 | 0 | 1.7562 |
| 117L | Mk II | A-18 | 3.56 | 2.53 | 1.9 | 2.11 | 2.95 | 3.87 | 4.97 | 0.7008 | 1.2167 | 0.7543 | 0.7543 | 0 | 0 |
| 126R | Mk III | A-18 | 1.47 | 0.56 | 0.28 | 0.33 | 0.67 | 1.47 | 2.71 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 139L | Mk III | A-35 | 0.23 | 0.03 | 0.01 | 0 | 0.01 | 0.22 | 1.51 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 3.0323 |
| 148R | Mk III | A-18 | 1.38 | 0.54 | 0.28 | 0.31 | 0.65 | 1.44 | 2.83 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 159L | Mk III | A-35 | 0.25 | 0.02 | 0.02 | 0.01 | 0.02 | 0.24 | 1.53 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 3.2723 |
| 171R | Mk II | A-18 | 3.99 | 2.74 | 1.99 | 2.37 | 2.98 | 4.08 | 5.06 | 0.7008 | 1.2167 | 0.7543 | 0.7543 | 0 | 0 |
| 186L | Mk III | A-18 | 1.76 | 0.65 | 0.35 | 0.41 | 0.77 | 1.95 | 3.29 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 197R | Mk II | A-18 | 3.83 | 2.51 | 1.94 | 2.3 | 2.99 | 3.65 | 5.06 | 0.7008 | 1.2167 | 0.7543 | 0.7543 | 0 | 0 |
| 205L | Mk II | A-18 | 3.21 | 2.39 | 1.72 | 2.06 | 2.52 | 3.46 | 4.48 | 0.7008 | 1.2167 | 0.7543 | 0.7543 | 0 | 0 |
| 211R | Mk II | A-18 | 4.33 | 3.11 | 2.16 | 2.63 | 3.14 | 4.49 | 5.88 | 0.7008 | 1.2167 | 0.7543 | 0.7543 | 0 | 0 |
| 223L | Mk II | A-18 | 4.13 | 2.77 | 1.98 | 2.27 | 2.94 | 4.23 | 5.14 | 0.7008 | 1.2167 | 0.7543 | 0.7543 | 0 | 0 |
| Month-end figures catch the low point because sun and draw are steady within each month. Usable Ah already has the 78% we measured and the cold allowance taken off (Inputs). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Power 27-28**

| Power: winter 2027-28, all stations Mark III |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same sums as the sheet before, with every station converted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Peak sun hours a day |   |   |   |   |   |   | Draw, Ah a day |   |   |   | Ah down at the end of |   |
| Station | Runs as | Battery | Oct | Nov | Dec | Jan | Feb | Mar | Apr | Idle | One frame, mAh | Mar-Oct | Nov-Feb | Oct | Nov |
| 004L | Mk III | A-18 | 3.42 | 2.18 | 1.63 | 1.89 | 2.42 | 3.51 | 4.45 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 010R | Mk III | A-18 | 2.93 | 2 | 1.43 | 1.71 | 2.26 | 3.27 | 4.06 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 017R | Mk III | A-18 | 2.97 | 2.04 | 1.4 | 1.7 | 2.39 | 3.38 | 4.39 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 023L | Mk III | A-18 | 1.67 | 0.64 | 0.31 | 0.35 | 0.76 | 1.74 | 3.28 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 026R | Mk III | A-18 | 3.12 | 2.07 | 1.51 | 1.81 | 2.46 | 3.42 | 4.34 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 031L | Mk III | A-18 | 3.36 | 2.21 | 1.7 | 2.01 | 2.55 | 3.66 | 4.81 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 037L | Mk III | A-18 | 1.49 | 0.56 | 0.27 | 0.33 | 0.66 | 1.58 | 2.9 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 046R | Mk III | A-18 | 3.59 | 2.36 | 1.74 | 2.04 | 2.85 | 4.01 | 4.95 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 052L | Mk III | A-18 | 1.57 | 0.64 | 0.31 | 0.36 | 0.73 | 1.68 | 3.08 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 058R | Mk III | A-18 | 3.6 | 2.3 | 1.68 | 1.96 | 2.53 | 3.55 | 5.1 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 069L | Mk III | A-18 | 3.49 | 2.42 | 1.65 | 2.03 | 2.71 | 3.8 | 5.08 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 079R | Mk III | A-18 | 1.61 | 0.65 | 0.34 | 0.39 | 0.75 | 1.7 | 3.2 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 085L | Mk III | A-18 | 0.24 | 0.01 | 0.01 | 0.01 | 0.01 | 0.24 | 1.62 | 0.024 | 2.2972 | 0.1251 | 0.0745 | 0 | 1.9962 |
| 089R | Mk III | A-35 | 0.26 | 0.02 | 0 | 0.01 | 0.01 | 0.25 | 1.67 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 3.2723 |
| 096L | Mk III | A-18 | 1.68 | 0.65 | 0.35 | 0.39 | 0.8 | 1.92 | 3.41 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 102L | Mk III | A-35 | 0.21 | 0.02 | 0.01 | 0.02 | 0.02 | 0.2 | 1.29 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 3.2723 |
| 109R | Mk III | A-18 | 0.22 | 0.02 | 0 | 0.01 | 0.03 | 0.2 | 1.38 | 0.024 | 2.2972 | 0.1251 | 0.0745 | 0 | 1.7562 |
| 117L | Mk III | A-18 | 3.56 | 2.53 | 1.9 | 2.11 | 2.95 | 3.87 | 4.97 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 126R | Mk III | A-18 | 1.47 | 0.56 | 0.28 | 0.33 | 0.67 | 1.47 | 2.71 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 139L | Mk III | A-35 | 0.23 | 0.03 | 0.01 | 0 | 0.01 | 0.22 | 1.51 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 3.0323 |
| 148R | Mk III | A-18 | 1.38 | 0.54 | 0.28 | 0.31 | 0.65 | 1.44 | 2.83 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 159L | Mk III | A-35 | 0.25 | 0.02 | 0.02 | 0.01 | 0.02 | 0.24 | 1.53 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 3.2723 |
| 171R | Mk III | A-18 | 3.99 | 2.74 | 1.99 | 2.37 | 2.98 | 4.08 | 5.06 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 186L | Mk III | A-18 | 1.76 | 0.65 | 0.35 | 0.41 | 0.77 | 1.95 | 3.29 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 197R | Mk III | A-18 | 3.83 | 2.51 | 1.94 | 2.3 | 2.99 | 3.65 | 5.06 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 205L | Mk III | A-18 | 3.21 | 2.39 | 1.72 | 2.06 | 2.52 | 3.46 | 4.48 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 211R | Mk III | A-18 | 4.33 | 3.11 | 2.16 | 2.63 | 3.14 | 4.49 | 5.88 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |
| 223L | Mk III | A-18 | 4.13 | 2.77 | 1.98 | 2.27 | 2.94 | 4.23 | 5.14 | 0.024 | 2.2972 | 0.1251 | 0.1251 | 0 | 0 |

… (more columns in the original file)

**Sheet: Power options**

| Why not bigger panels and lithium: the options side by side |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nov to Feb shortfall in Ah (sum of the months where the draw beats the sun), against what the battery can give. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Sun hours a day |   |   |   | Mark II as it is, hourly |   | Mark II at 15 min |   | 40 W panel + C-3 + L-20, Mark II camera side, 15 min |   | 20 W panel + C-3 + L-20 (the most the permit allows), 15 min |   | Bracket, body asleep, C-2 + T-2 + R-1, 20 W, A-18 |   | Mark III, 15 min, A-18 |
| Station | Nov | Dec | Jan | Feb | Ah short | Runs? | Ah short | Runs? | Ah short | Runs? | Ah short | Runs? | Ah short | Runs? | Ah short |
| 004L | 2.18 | 1.63 | 1.89 | 2.42 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 010R | 2 | 1.43 | 1.71 | 2.26 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 017R | 2.04 | 1.4 | 1.7 | 2.39 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 023L | 0.64 | 0.31 | 0.35 | 0.76 | 36.95 | no | 41.768 | no | 15.2231 | yes | 46.2632 | no | 17.9827 | no | 0 |
| 026R | 2.07 | 1.51 | 1.81 | 2.46 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 031L | 2.21 | 1.7 | 2.01 | 2.55 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 037L | 0.56 | 0.27 | 0.33 | 0.66 | 42.598 | no | 47.416 | no | 18.6455 | yes | 52.7584 | no | 21.736 | no | 0 |
| 046R | 2.36 | 1.74 | 2.04 | 2.85 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 052L | 0.64 | 0.31 | 0.36 | 0.73 | 37.374 | no | 42.192 | no | 14.6527 | yes | 46.7508 | no | 17.7347 | no | 0 |
| 058R | 2.3 | 1.68 | 1.96 | 2.53 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 069L | 2.42 | 1.65 | 2.03 | 2.71 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 079R | 0.65 | 0.34 | 0.39 | 0.75 | 35.198 | no | 40.016 | no | 11.2303 | yes | 44.2484 | no | 16.0067 | no | 0 |
| 085L | 0.01 | 0.01 | 0.01 | 0.01 | 84.742 | no | 89.56 | no | 100.12 | no | 101.224 | no | 63.88 | no | 14.0493 |
| 089R | 0.02 | 0 | 0.01 | 0.01 | 84.75 | no | 89.568 | no | 100.138 | no | 101.233 | no | 63.888 | no | 14.0573 |
| 096L | 0.65 | 0.35 | 0.39 | 0.8 | 33.83 | no | 38.648 | no | 10.6599 | yes | 42.6752 | no | 15.7587 | no | 0 |
| 102L | 0.02 | 0.01 | 0.02 | 0.02 | 84.03 | no | 88.848 | no | 98.4824 | no | 100.405 | no | 63.168 | no | 13.3373 |
| 109R | 0.02 | 0 | 0.01 | 0.03 | 84.302 | no | 89.12 | no | 99.108 | no | 100.718 | no | 63.44 | no | 13.6093 |
| 117L | 2.53 | 1.9 | 2.11 | 2.95 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 126R | 0.56 | 0.28 | 0.33 | 0.67 | 42.126 | no | 46.944 | no | 18.0751 | yes | 52.2156 | no | 21.264 | no | 0 |
| 139L | 0.03 | 0.01 | 0 | 0.01 | 84.51 | no | 89.328 | no | 99.5864 | no | 100.957 | no | 63.648 | no | 13.8173 |
| 148R | 0.54 | 0.28 | 0.31 | 0.65 | 43.55 | no | 48.368 | no | 19.2159 | yes | 53.8532 | no | 22.688 | no | 0 |
| 159L | 0.02 | 0.02 | 0.01 | 0.02 | 84.03 | no | 88.848 | no | 98.4824 | no | 100.405 | no | 63.168 | no | 13.3373 |
| 171R | 2.74 | 1.99 | 2.37 | 2.98 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 186L | 0.65 | 0.35 | 0.41 | 0.77 | 34.006 | no | 38.824 | no | 9.5191 | yes | 42.8776 | no | 15.2627 | no | 0 |
| 197R | 2.51 | 1.94 | 2.3 | 2.99 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 205L | 2.39 | 1.72 | 2.06 | 2.52 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 211R | 3.11 | 2.16 | 2.63 | 3.14 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| 223L | 2.77 | 1.98 | 2.27 | 2.94 | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 | yes | 0 |
| Figures used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Draw, Ah a day |   |   |   |   | 0.7142 |   | 0.7543 |   | 0.8527 |   | 0.8527 |   | 0.5403 |   | 0.1251 |
| Yield, Ah per sun hour |   |   |   |   | 0.8 |   | 0.8 |   | 1.84 |   | 0.92 |   | 0.8 |   | 0.8 |
| Usable battery, Ah |   |   |   |   | 11.934 |   | 11.934 |   | 20 |   | 20 |   | 11.934 |   | 11.934 |
| Panel face, sq ft |   |   |   |   | 1.6004 |   | 1.6004 |   | 2.9517 |   | 1.6004 |   | 1.6004 |   | 1.6004 |
| Stations that run down |   |   |   |   | 14 |   | 14 |   | 6 |   | 14 |   | 14 |   | 6 |
| The 40 W panel breaks permit condition 4 (2.0 sq ft), so the eight stations it would carry on paper cannot have it. Both lithium columns give the C-3 its maker's 15% in full, gives the lithium battery all 20 Ah, and ignores that it must not be charged below 0 C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Runs?" only asks about power. The eight cold lock-up stations pass the power test as Mark II and still stopped: that fault is in the camera lead, not the battery. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The last column shows why the gorge needs either the A-35 (four ground stations) or 30-minute winters (two hanging ones). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Picture**

| Picture: pixel size and framing at the middle of the bar |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Across = distance x pixel pitch / focal length. Away from camera = across x distance / camera height, because the sand is seen at a low angle. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station and lens |   |   |   |   |   | With the lens there now |   |   |   | With the Mark III lens |   |   |   |   |   |
| Station | To mid-bar, m | Height, m | Bar, m | Lens now | Lens to fit | Focal, mm | Pixel across, cm | Pixel away, cm | Width / bar | Pixel across, cm | Pixel away, cm | Width / bar | Whole bar + 10% each end? | 10 cm both ways? | Focus ring |
| 004L | 78 | 9 | 46 | EF 28mm f/1.8 USM | EF 28mm f/1.8 USM | 28 | 1.0354 | 8.9731 | 1.3505 | 1.0354 | 8.9731 | 1.3505 | yes | yes | geared |
| 010R | 124 | 14 | 41 | EF 28mm f/1.8 USM | EF 50mm f/1.4 USM | 28 | 1.646 | 14.5784 | 2.4087 | 0.9217 | 8.1639 | 1.3489 | yes | yes | geared |
| 017R | 141 | 17 | 44 | EF 50mm f/1.8 STM | EF 50mm f/1.4 USM | 50 | 1.0481 | 8.6931 | 1.4292 | 1.0481 | 8.6931 | 1.4292 | yes | yes | geared |
| 023L | 96 | 11 | 45 | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | 35 | 1.0194 | 8.8968 | 1.3592 | 1.0194 | 8.8968 | 1.3592 | yes | yes | geared |
| 026R | 132 | 14.5 | 45 | EF 35mm f/2 IS USM | EF 50mm f/1.4 USM | 35 | 1.4017 | 12.7604 | 1.869 | 0.9812 | 8.9323 | 1.3083 | yes | yes | geared |
| 031L | 118 | 12 | 38 | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | 50 | 0.8771 | 8.6251 | 1.3849 | 0.8771 | 8.6251 | 1.3849 | yes | yes | geared |
| 037L | 112 | 9 | 53 | EF 28mm f/1.8 USM | EF 35mm f/2 IS USM | 28 | 1.4867 | 18.5007 | 1.683 | 1.1893 | 14.8006 | 1.3464 | yes | NO | geared |
| 046R | 187 | 18.5 | 38 | EF 50mm f/1.4 USM | EF 85mm f/1.8 USM | 50 | 1.39 | 14.0506 | 2.1948 | 0.8177 | 8.2651 | 1.2911 | yes | yes | geared |
| 052L | 71 | 7.5 | 43 | EF 28mm f/1.8 USM | EF 28mm f/1.8 USM | 28 | 0.9424 | 8.9218 | 1.315 | 0.9424 | 8.9218 | 1.315 | yes | yes | geared |
| 058R | 88 | 9.5 | 42 | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | 35 | 0.9345 | 8.6562 | 1.335 | 0.9345 | 8.6562 | 1.335 | yes | yes | geared |
| 069L | 58 | 6 | 41 | EF-S 24mm f/2.8 STM | EF 24mm f/2.8 IS USM | 24 | 0.8982 | 8.6825 | 1.3144 | 0.8982 | 8.6825 | 1.3144 | yes | yes | geared |
| 079R | 93 | 10 | 43 | EF 28mm f/1.8 USM | EF 35mm f/2 IS USM | 28 | 1.2345 | 11.4805 | 1.7225 | 0.9876 | 9.1844 | 1.378 | yes | yes | geared |
| 085L | 136 | 15.5 | 44 | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | 50 | 1.0109 | 8.8701 | 1.3785 | 1.0109 | 8.8701 | 1.3785 | yes | yes | geared |
| 089R | 171 | 16 | 34 | EF 35mm f/2 IS USM | EF 85mm f/1.8 USM | 35 | 1.8159 | 19.407 | 3.2045 | 0.7477 | 7.9911 | 1.3195 | yes | yes | geared |
| 096L | 101 | 11.5 | 46 | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | 35 | 1.0725 | 9.4196 | 1.3989 | 1.0725 | 9.4196 | 1.3989 | yes | yes | geared |
| 102L | 129 | 14.5 | 44 | EF 50mm f/1.8 STM | EF 50mm f/1.4 USM | 50 | 0.9589 | 8.5309 | 1.3076 | 0.9589 | 8.5309 | 1.3076 | yes | yes | geared |
| 109R | 152 | 12 | 49 | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | 50 | 1.1299 | 14.3116 | 1.3835 | 1.1299 | 14.3116 | 1.3835 | yes | NO | geared |
| 117L | 74 | 8 | 42 | EF 28mm f/1.8 USM | EF 28mm f/1.8 USM | 28 | 0.9823 | 9.0859 | 1.4032 | 0.9823 | 9.0859 | 1.4032 | yes | yes | geared |
| 126R | 119 | 13.5 | 42 | EF-S 24mm f/2.8 STM | EF 50mm f/1.4 USM | 24 | 1.8428 | 16.2444 | 2.6326 | 0.8846 | 7.7973 | 1.2637 | yes | yes | geared |
| 139L | 90 | 10 | 45 | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | 35 | 0.9557 | 8.6014 | 1.2743 | 0.9557 | 8.6014 | 1.2743 | yes | yes | geared |
| 148R | 138 | 16.5 | 41 | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | 50 | 1.0258 | 8.5794 | 1.5012 | 1.0258 | 8.5794 | 1.5012 | yes | yes | geared |
| 159L | 214 | 19.5 | 37 | EF 50mm f/1.4 USM | EF 100mm f/2 USM | 50 | 1.5907 | 17.4573 | 2.5796 | 0.7954 | 8.7286 | 1.2898 | yes | yes | geared |
| 171R | 127 | 13.5 | 39 | EF 50mm f/1.4 USM | EF 50mm f/1.4 USM | 50 | 0.944 | 8.8809 | 1.4524 | 0.944 | 8.8809 | 1.4524 | yes | yes | geared |
| 186L | 84 | 6.5 | 50 | EF-S 24mm f/2.8 STM | EF 28mm f/1.8 USM | 24 | 1.3008 | 16.8108 | 1.561 | 1.115 | 14.4092 | 1.338 | yes | NO | geared |
| 197R | 92 | 10.5 | 45 | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | 35 | 0.977 | 8.56 | 1.3026 | 0.977 | 8.56 | 1.3026 | yes | yes | geared |
| 205L | 133 | 15.5 | 45 | EF 50mm f/1.8 STM | EF 50mm f/1.4 USM | 50 | 0.9886 | 8.4831 | 1.3182 | 0.9886 | 8.4831 | 1.3182 | yes | yes | geared |
| 211R | 69 | 7.5 | 40 | EF 28mm f/1.8 USM | EF 28mm f/1.8 USM | 28 | 0.9159 | 8.4262 | 1.3738 | 0.9159 | 8.4262 | 1.3738 | yes | yes | geared |
| 223L | 99 | 11.5 | 47 | EF 35mm f/2 IS USM | EF 35mm f/2 IS USM | 35 | 1.0513 | 9.0502 | 1.3421 | 1.0513 | 9.0502 | 1.3421 | yes | yes | geared |
| Green cells in the right-hand block are focal lengths that meet both of Evelyn's rules. A row with none is a station where the whole bar wins. 40 mm is left out: the only one in the book focuses by wire. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Cost**

| Cost by trip |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Quantities are counted off the Stations sheet. Lenses use the shelf first; lenses that come home in October are used in April. |   |   |   |   |   |   |   |   |
| Part | Each \$ | Qty Oct | Qty Apr | Qty total | October \$ | April \$ | Total \$ | How the quantity is counted |
| C-2 controller, no screen | 27 | 22 | 6 | 28 | 594 | 162 | 756 | One per station, on the trip it converts |
| T-2 camera controller board | 129 | 22 | 6 | 28 | 2838 | 774 | 3612 | One per station, on the trip it converts |
| R-1 rail kit | 19 | 22 | 6 | 28 | 418 | 114 | 532 | One per station, on the trip it converts |
| V-1 vent plug | 9 | 22 | 6 | 28 | 198 | 54 | 252 | One per station, on the trip it converts |
| D-1 desiccant can | 6 | 22 | 6 | 28 | 132 | 36 | 168 | One per station, on the trip it converts |
| A-35 battery | 84 | 4 | 0 | 4 | 336 | 0 | 336 | Ground stations in the gorge |
| BX-35 box | 52 | 4 | 0 | 4 | 208 | 0 | 208 | Ground stations in the gorge |
| SD-256 card | 41 | 28 | 28 | 56 | 1148 | 1148 | 2296 | Two sets of 28: one in the cameras, one coming home to be copied |
| T7 body | 389 | 3 | 1 | 4 | 1167 | 389 | 1556 | From the Bodies sheet |
| EF 24mm f/2.8 IS USM | 395 | 1 | 0 | 1 | 395 | 0 | 395 | To buy, after the shelf and lenses freed in October |
| EF 28mm f/1.8 USM | 340 | 0 | 0 | 0 | 0 | 0 | 0 | To buy, after the shelf and lenses freed in October |
| EF 35mm f/2 IS USM | 385 | 0 | 0 | 0 | 0 | 0 | 0 | To buy, after the shelf and lenses freed in October |
| EF 50mm f/1.4 USM | 265 | 3 | 0 | 3 | 795 | 0 | 795 | To buy, after the shelf and lenses freed in October |
| EF 85mm f/1.8 USM | 310 | 2 | 0 | 2 | 620 | 0 | 620 | To buy, after the shelf and lenses freed in October |
| EF 100mm f/2 USM | 335 | 1 | 0 | 1 | 335 | 0 | 335 | To buy, after the shelf and lenses freed in October |
| Total |   |   |   |   | 9184 | 2677 | 11861 |   |
| Award |   |   |   |   |   |   | 12000 |   |
| Left over |   |   |   |   |   |   | 139 |   |
| For comparison: 40 W panels and lithium at all 28 |   |   |   |   |   |   |   |   |
| Part | Each \$ | Qty |   |   |   |   | Total \$ |   |
| P-40 panel | 72 | 28 |   |   |   |   | 2016 |   |
| C-3 controller (the L-20 needs it) | 64 | 28 |   |   |   |   | 1792 |   |
| L-20 battery | 158 | 28 |   |   |   |   | 4424 |   |
| Total, and not one lock-up or picture fault fixed |   |   |   |   |   |   | 8232 | Plus 49 bench hours (1.0 + 0.75 each) |
| Not priced because it is not in the parts book: a microSD for each T-2. Assumed: one comes with the board; a second set would let the crew swap instead of copying the log on the river. |   |   |   |   |   |   |   |   |

**Sheet: Hours**

| Shop hours |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job times and bench hours are from the parts book, Shop time tab. |   |   |   |   |   |   |   |
| Job | Hours each | Number Oct | Number Apr | Hours Oct | Hours Apr |   |   |
| Build one swap plate (controller, timer, rail kit, vent, harness), overnight cold run | 2.5 | 22 | 6 | 55 | 15 |   |   |
| Mount a lens, focus at station distance, tape | 0.5 | 12 | 1 | 6 | 0.5 |   |   |
| Change a body and set it up | 0.5 | 3 | 1 | 1.5 | 0.5 |   |   |
| Fit out an A-35 box | 0.5 | 4 | 0 | 2 | 0 |   |   |
| Total |   |   |   | 64.5 | 16 |   |   |
| Bench hours before the trucks load Oct 8 |   |   |   | 66 |   |   |   |
| Spare |   |   |   | 1.5 |   |   |   |
| All 28 in October would take |   |   |   | 80.5 | hours |   |   |
| Week by week |   |   |   |   |   |   |   |
| Week of | Scott has | Sean has | Both | Scott planned | Sean planned | Spare | Running spare |
| Aug 24 | 8 | 3 | 11 | 7 | 3 | 1 | 1 |
| Aug 31 | 8 | 3 | 11 | 8 | 3 | 0 | 1 |
| Sep 8 | 7 | 3 | 10 | 7 | 3 | 0 | 1 |
| Sep 14 | 9 | 3 | 12 | 9 | 3 | 0 | 1 |
| Sep 21 | 8 | 3 | 11 | 7.5 | 3 | 0.5 | 1.5 |
| Sep 28 | 8 | 3 | 11 | 8 | 3 | 0 | 1.5 |
| Total | 48 | 18 | 66 | 46.5 | 18 | 1.5 |   |
| Build order: gorge first, then the lock-ups, then the part-sun stations with the shortest stops last |   |   |   |   |   |   |   |
| Week of | Who | Station | Plate | Lens | Body | A-35 box | Hours |
| Aug 24 | Scott | 102L | 2.5 | 0.5 | 0 | 0.5 | 3.5 |
| Aug 24 | Scott | 139L | 2.5 | 0 | 0.5 | 0.5 | 3.5 |
| Aug 24 | Sean | 017R | 2.5 | 0.5 | 0 | 0 | 3 |
| Aug 31 | Scott | 085L | 2.5 | 0 | 0 | 0 | 2.5 |
| Aug 31 | Scott | 109R | 2.5 | 0 | 0 | 0 | 2.5 |
| Aug 31 | Scott | 069L | 2.5 | 0.5 | 0 | 0 | 3 |
| Aug 31 | Sean | 010R | 2.5 | 0.5 | 0 | 0 | 3 |
| Sep 8 | Scott | 089R | 2.5 | 0.5 | 0 | 0.5 | 3.5 |
| Sep 8 | Scott | 159L | 2.5 | 0.5 | 0 | 0.5 | 3.5 |
| Sep 8 | Sean | 026R | 2.5 | 0.5 | 0 | 0 | 3 |
| Sep 14 | Scott | 046R | 2.5 | 0.5 | 0 | 0 | 3 |
| Sep 14 | Scott | 031L | 2.5 | 0 | 0.5 | 0 | 3 |
| Sep 14 | Scott | 126R | 2.5 | 0.5 | 0 | 0 | 3 |
| Sep 14 | Sean | 037L | 2.5 | 0.5 | 0 | 0 | 3 |
| Sep 21 | Scott | 004L | 2.5 | 0 | 0 | 0 | 2.5 |
| Sep 21 | Scott | 058R | 2.5 | 0 | 0 | 0 | 2.5 |
| Sep 21 | Scott | 148R | 2.5 | 0 | 0 | 0 | 2.5 |
| Sep 21 | Sean | 096L | 2.5 | 0 | 0.5 | 0 | 3 |
| Sep 28 | Scott | 023L | 2.5 | 0 | 0 | 0 | 2.5 |
| Sep 28 | Scott | 052L | 2.5 | 0 | 0 | 0 | 2.5 |
| Sep 28 | Scott | 186L | 2.5 | 0.5 | 0 | 0 | 3 |
| Sep 28 | Sean | 079R | 2.5 | 0.5 | 0 | 0 | 3 |
| Total |   |   |   |   |   |   | 64.5 |
| Matches the job total above? |   |   |   |   |   |   | yes |
| If a station is moved between October and April on the Stations sheet, add or drop its row here so the weeks still tell the truth. |   |   |   |   |   |   |   |
| April hours fall outside the weeks in the parts book. They need bench time between January and the end of March 2027. |   |   |   |   |   |   |   |

**Sheet: Bodies**

| Camera bodies: shutter count and what they cost to keep running |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A body comes out on the trip where it would not make the next trip under the limit. 182 days between visits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Oct 2026 |   |   | Apr 2027 |   |   | Oct 2027 |   |   | Apr 2028 |   |   | Oct 2028 |   |
| Station | Counter, Apr 2026 | On arrival | New body? | Trips to next visit | On arrival | New body? | Trips to next visit | On arrival | New body? | Trips to next visit | On arrival | New body? | Trips to next visit | On arrival | New body? |
| 004L | 41230 | 43232 |   | 8008 | 51240 |   | 8008 | 59248 |   | 8008 | 67256 |   | 8008 | 75264 |   |
| 010R | 52870 | 54872 |   | 8008 | 62880 |   | 8008 | 70888 |   | 8008 | 78896 |   | 8008 | 86904 |   |
| 017R | 36410 | 38412 |   | 8008 | 46420 |   | 8008 | 54428 |   | 8008 | 62436 |   | 8008 | 70444 |   |
| 023L | 81200 | 83202 |   | 8008 | 91210 |   | 8008 | 99218 | yes | 8008 | 8008 |   | 8008 | 16016 |   |
| 026R | 47090 | 49092 |   | 8008 | 57100 |   | 8008 | 65108 |   | 8008 | 73116 |   | 8008 | 81124 |   |
| 031L | 97480 | 99482 | yes | 8008 | 8008 |   | 8008 | 16016 |   | 8008 | 24024 |   | 8008 | 32032 |   |
| 037L | 60150 | 62152 |   | 8008 | 70160 |   | 8008 | 78168 |   | 8008 | 86176 |   | 8008 | 94184 | yes |
| 046R | 33760 | 35762 |   | 8008 | 43770 |   | 8008 | 51778 |   | 8008 | 59786 |   | 8008 | 67794 |   |
| 052L | 58320 | 60322 |   | 8008 | 68330 |   | 8008 | 76338 |   | 8008 | 84346 |   | 8008 | 92354 | yes |
| 058R | 78640 | 80642 |   | 8008 | 88650 |   | 8008 | 96658 | yes | 8008 | 8008 |   | 8008 | 16016 |   |
| 069L | 44980 | 46982 |   | 8008 | 54990 |   | 8008 | 62998 |   | 8008 | 71006 |   | 8008 | 79014 |   |
| 079R | 39540 | 41542 |   | 8008 | 49550 |   | 8008 | 57558 |   | 8008 | 65566 |   | 8008 | 73574 |   |
| 085L | 76300 | 78302 |   | 5368 | 83670 |   | 8008 | 91678 |   | 5368 | 97046 | yes | 8008 | 8008 |   |
| 089R | 28810 | 30812 |   | 8008 | 38820 |   | 8008 | 46828 |   | 8008 | 54836 |   | 8008 | 62844 |   |
| 096L | 92900 | 94902 | yes | 8008 | 8008 |   | 8008 | 16016 |   | 8008 | 24024 |   | 8008 | 32032 |   |
| 102L | 50660 | 52662 |   | 8008 | 60670 |   | 8008 | 68678 |   | 8008 | 76686 |   | 8008 | 84694 |   |
| 109R | 66940 | 68942 |   | 5368 | 74310 |   | 8008 | 82318 |   | 5368 | 87686 |   | 8008 | 95694 | yes |
| 117L | 31820 | 33822 |   | 8008 | 41830 |   | 8008 | 49838 |   | 8008 | 57846 |   | 8008 | 65854 |   |
| 126R | 47330 | 49332 |   | 8008 | 57340 |   | 8008 | 65348 |   | 8008 | 73356 |   | 8008 | 81364 |   |
| 139L | 90310 | 92312 | yes | 8008 | 8008 |   | 8008 | 16016 |   | 8008 | 24024 |   | 8008 | 32032 |   |
| 148R | 88950 | 90952 |   | 8008 | 98960 | yes | 8008 | 8008 |   | 8008 | 16016 |   | 8008 | 24024 |   |
| 159L | 55480 | 57482 |   | 8008 | 65490 |   | 8008 | 73498 |   | 8008 | 81506 |   | 8008 | 89514 |   |
| 171R | 43170 | 45172 |   | 8008 | 53180 |   | 8008 | 61188 |   | 8008 | 69196 |   | 8008 | 77204 |   |
| 186L | 62020 | 64022 |   | 8008 | 72030 |   | 8008 | 80038 |   | 8008 | 88046 |   | 8008 | 96054 | yes |
| 197R | 49400 | 51402 |   | 8008 | 59410 |   | 8008 | 67418 |   | 8008 | 75426 |   | 8008 | 83434 |   |
| 205L | 38260 | 40262 |   | 8008 | 48270 |   | 8008 | 56278 |   | 8008 | 64286 |   | 8008 | 72294 |   |
| 211R | 56710 | 58712 |   | 8008 | 66720 |   | 8008 | 74728 |   | 8008 | 82736 |   | 8008 | 90744 |   |
| 223L | 34890 | 36892 |   | 8008 | 44900 |   | 8008 | 52908 |   | 8008 | 60916 |   | 8008 | 68924 |   |
| Bodies |   |   | 3 | 1167 |   | 1 | 389 |   | 2 | 778 |   | 1 | 389 |   | 4 |
| What it costs to keep running after the award |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each year, on average |   |   |   |   |   | One RAW |   | Three-frame bracket |   |   |   |   |   |   |   |
| Shutter trips a year, all stations |   |   |   |   |   | 444400 |   | 1333200 |   |   |   |   |   |   |   |
| Bodies a year at the pull limit |   |   |   |   |   | 4.444 |   | 13.332 |   |   |   |   |   |   |   |
| Bodies, \$ a year |   |   |   |   |   | 1728.72 |   | 5186.15 |   |   |   |   |   |   |   |
| A-35 batteries, changed every second fall, \$ a year |   |   |   |   |   | 168 |   | 168 |   |   |   |   |   |   |   |
| Total, \$ a year |   |   |   |   |   | 1896.72 |   | 5354.15 |   |   |   |   |   |   |   |
| Regular camera budget, \$ a year |   |   |   |   |   | 2000 |   | 2000 |   |   |   |   |   |   |   |
| Left over (short) |   |   |   |   |   | 103.284 |   | -3354.15 |   |   |   |   |   |   |   |
| The average hides lumps: read the Bodies row above for which trip needs how many. A-18 batteries and AAA cells stay in river supplies as now. If A-35s are changed every fall, the line doubles. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year by year, one RAW |   |   |   |   |   | 2027-28 |   | 2028-29 |   |   |   |   |   |   |   |
| Bodies due (fall trip + spring trip) |   |   |   |   |   | 3 |   | 8 |   |   |   |   |   |   |   |
| Bodies, \$ |   |   |   |   |   | 1167 |   | 3112 |   |   |   |   |   |   |   |
| A-35 change in fall 2028, \$ |   |   |   |   |   | 0 |   | 336 |   |   |   |   |   |   |   |
| Total, \$ |   |   |   |   |   | 1167 |   | 3448 |   |   |   |   |   |   |   |
| Against the regular budget |   |   |   |   |   | 833 |   | -1448 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gaps**

| What stopped the cameras: James's gap list sorted by real cause |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to F are the list as received. Cause is read from the logger, the arrival voltage, and whether the camera restarted by itself. |   |   |   |   |   |   |   |   |   |   |
| Gap | Station | Last good frame | Next good frame | Days lost | Cause as logged | What it was | Battery at next visit, V | Shooting at next visit? | Restarted by itself? | Other |
| G001 | 004L | 2025-11-03 07:00 | 2025-12-19 07:00 |   | fogged glass mornings, first 3-4 frames no good (19 days), not a full stop | Fogged, still shooting |   |   |   | Box siliconed on an earlier visit |
| G002 | 004L | 2026-01-08 07:00 | 2026-04-11 15:00 | 93.3 | dead batt | Cold lock-up | 12.8 | N | no, until unplugged |   |
| G003 | 010R | 2025-01-02 07:00 | 2025-04-13 11:00 | 101.2 | battery dead | Cold lock-up | 12.9 | N | no, until unplugged |   |
| G004 | 010R | 2026-01-10 08:00 | 2026-04-12 10:00 | 92.1 | dead battery | Cold lock-up | 13 | N | no, until unplugged | Logger: 12.78 V and -12 C at 07:00 |
| G005 | 017R | 2025-01-02 08:00 | 2025-04-13 13:00 | 101.2 | battery dead | Cold lock-up | 13.1 | N | no, until unplugged |   |
| G006 | 017R | 2026-01-09 07:00 | 2026-04-12 13:00 | 93.2 | Dead battery | Cold lock-up | 13 | N | no, until unplugged |   |
| G007 | 023L | 2024-12-22 16:00 | 2025-02-12 14:00 | 51.9 | Dead battery | Flat battery | 13.2 | Y | yes, no one there |   |
| G008 | 023L | 2025-08-14 15:00 | 2025-10-13 09:00 | 59.8 | card error | Other |   |   |   |   |
| G009 | 023L | 2025-12-21 13:00 | 2026-02-13 14:00 | 54 | dead batt | Flat battery | 12.7 | Y | yes, no one there |   |
| G010 | 026R | 2025-01-06 07:00 | 2025-04-14 12:00 | 98.2 | dead battery | Cold lock-up | 12.9 | N | no, until unplugged |   |
| G011 | 026R | 2025-10-29 07:00 | 2025-12-22 07:00 |   | fogged glass mornings, first 3-4 frames no good (30 days), not a full stop | Fogged, still shooting |   |   |   | Box siliconed on an earlier visit |
| G012 | 026R | 2026-01-09 07:00 | 2026-04-13 12:00 | 94.2 | battery dead | Cold lock-up | 12.9 | N | no, until unplugged |   |
| G013 | 031L | 2025-01-02 08:00 | 2025-04-14 13:00 | 102.2 | dead battery | Cold lock-up | 13 | N | no, until unplugged |   |
| G014 | 031L | 2026-01-09 07:00 | 2026-04-13 13:00 | 94.2 | dead battery | Cold lock-up | 12.9 | N | no, until unplugged |   |
| G015 | 037L | 2024-12-16 16:00 | 2025-02-20 12:00 | 65.8 | dead battery | Flat battery | 12.9 | Y | yes, no one there |   |
| G016 | 037L | 2025-06-03 11:00 | 2025-06-05 07:00 | 1.8 | hat or towel over window (river trip) | Other |   |   |   |   |
| G017 | 037L | 2025-12-19 13:00 | 2026-02-21 11:00 | 63.9 | Dead battery | Flat battery | 12.8 | Y | yes, no one there |   |
| G018 | 046R | 2024-11-06 07:00 | 2024-12-20 07:00 |   | fogged glass mornings, first 3-4 frames no good (16 days), not a full stop | Fogged, still shooting |   |   |   | Box siliconed on an earlier visit |
| G019 | 046R | 2025-01-15 07:00 | 2025-04-15 10:00 | 90.1 | Dead battery | Cold lock-up | 12.7 | N | no, until unplugged |   |
| G020 | 046R | 2025-11-09 07:00 | 2026-02-17 07:00 |   | fogged glass mornings, first 3-4 frames no good (51 days), not a full stop | Fogged, still shooting |   |   |   | Box siliconed on an earlier visit |
| G021 | 052L | 2024-12-22 10:00 | 2025-02-11 13:00 | 51.1 | dead battery | Flat battery | 12.9 | Y | yes, no one there |   |
| G022 | 052L | 2025-07-08 17:00 | 2025-10-14 13:00 | 97.8 | ringtail chewed shutter cable | Other |   |   |   |   |
| G023 | 052L | 2025-12-23 17:00 | 2026-02-14 12:00 | 52.8 | dead battery | Flat battery | 12.9 | Y | yes, no one there |   |
| G024 | 058R | 2025-01-15 08:00 | 2025-04-16 12:00 | 91.2 | dead battery | Cold lock-up | 12.8 | N | no, until unplugged |   |
| G025 | 058R | 2026-01-09 07:00 | 2026-04-15 09:00 | 96.1 | dead battery | Cold lock-up | 12.8 | N | no, until unplugged |   |
| G026 | 069L | 2024-10-30 07:00 | 2025-02-03 07:00 |   | fogged glass mornings, first 3-4 frames no good (54 days), not a full stop | Fogged, still shooting |   |   |   | Box siliconed on an earlier visit |
| G027 | 069L | 2025-05-21 16:00 | 2025-10-16 09:00 | 147.7 | timer AAAs dead | Other |   |   |   |   |
| G028 | 069L | 2026-01-09 07:00 | 2026-04-16 09:00 | 97.1 | dead battery | Cold lock-up | 13.1 | N | no, until unplugged |   |
| G029 | 079R | 2024-12-24 17:00 | 2025-02-10 14:00 | 47.9 | battery dead | Flat battery | 12.9 | Y | yes, no one there |   |
| G030 | 079R | 2025-12-25 17:00 | 2026-02-06 14:00 | 42.9 | dead battery | Flat battery | 12.8 | Y | yes, no one there |   |
| G031 | 085L | 2024-11-09 08:00 | 2025-04-09 13:00 | 151.2 | dead batt | Flat battery | 13.1 | Y | yes, no one there |   |
| G032 | 085L | 2025-11-10 16:00 | 2026-04-07 11:00 | 147.8 | dead batt | Flat battery | 12.6 | Y | yes, no one there | Logger: at the 11.5 V cut-off Nov 8 to 9, 10.5 V by December |
| G033 | 089R | 2024-11-10 13:00 | 2025-04-07 13:00 | 148 | dead battery | Flat battery | 13.1 | Y | yes, no one there |   |
| G034 | 089R | 2025-06-19 13:00 | 2025-10-17 12:00 | 120 | card error | Other |   |   |   |   |
| G035 | 089R | 2025-11-10 11:00 | 2026-04-07 13:00 | 148.1 | dead battery | Flat battery | 13.2 | Y | yes, no one there |   |
| G036 | 096L | 2024-12-24 17:00 | 2025-02-08 12:00 | 45.8 | Dead battery | Flat battery | 13 | Y | yes, no one there |   |
| G037 | 096L | 2025-09-02 12:00 | 2025-10-17 15:00 | 45.1 | timer AAAs dead | Other |   |   |   |   |
| G038 | 096L | 2025-12-25 08:00 | 2026-02-08 13:00 | 45.2 | dead battery | Flat battery | 12.8 | Y | yes, no one there |   |
| G039 | 102L | 2024-10-24 07:00 | 2024-11-08 07:00 |   | fogged glass mornings, first 3-4 frames no good (6 days), not a full stop | Fogged, still shooting |   |   |   | Box siliconed on an earlier visit |
| G040 | 102L | 2024-11-11 16:00 | 2025-04-14 13:00 | 153.9 | battery dead | Flat battery | 12.9 | Y | yes, no one there |   |
| G041 | 102L | 2025-11-11 13:00 | 2026-04-11 12:00 | 151 | dead battery | Flat battery | 12.7 | Y | yes, no one there |   |
| G042 | 109R | 2024-11-11 15:00 | 2025-04-11 13:00 | 150.9 | battery dead | Flat battery | 12.6 | Y | yes, no one there |   |
| G043 | 109R | 2025-11-11 10:00 | 2026-04-10 13:00 | 150.1 | dead batt | Flat battery | 13.2 | Y | yes, no one there |   |
| G044 | 126R | 2024-12-17 15:00 | 2025-02-19 13:00 | 63.9 | battery dead | Flat battery | 12.7 | Y | yes, no one there |   |
| G045 | 126R | 2025-07-28 16:00 | 2025-10-19 15:00 | 83 | box knocked over, rockfall | Other |   |   |   |   |
| G046 | 126R | 2025-12-17 17:00 | 2026-02-20 12:00 | 64.8 | dead battery | Flat battery | 12.8 | Y | yes, no one there |   |
| G047 | 139L | 2024-11-13 16:00 | 2025-04-09 11:00 | 146.8 | dead battery | Flat battery | 12.7 | Y | yes, no one there |   |
| G048 | 139L | 2025-10-27 07:00 | 2025-11-10 07:00 |   | fogged glass mornings, first 3-4 frames no good (8 days), not a full stop | Fogged, still shooting |   |   |   | No record of this one being siliconed |
| G049 | 139L | 2025-11-12 15:00 | 2026-04-08 11:00 | 146.8 | dead batt | Flat battery | 13 | Y | yes, no one there |   |
| G050 | 148R | 2024-12-17 16:00 | 2025-02-22 11:00 | 66.8 | Dead battery | Flat battery | 13.1 | Y | yes, no one there |   |
| G051 | 148R | 2025-08-30 09:00 | 2025-10-21 11:00 | 52.1 | timer AAAs dead | Other |   |   |   |   |
| G052 | 148R | 2025-10-30 07:00 | 2025-12-12 07:00 |   | fogged glass mornings, first 3-4 frames no good (24 days), not a full stop | Fogged, still shooting |   |   |   | Box siliconed on an earlier visit |
| G053 | 148R | 2025-12-17 15:00 | 2026-02-21 14:00 | 66 | dead batt | Flat battery | 12.9 | Y | yes, no one there |   |
| G054 | 159L | 2024-11-14 17:00 | 2025-04-08 13:00 | 144.8 | dead batt | Flat battery | 12.8 | Y | yes, no one there |   |
| G055 | 159L | 2025-11-14 11:00 | 2026-04-07 13:00 | 144.1 | dead batt | Flat battery | 13.1 | Y | yes, no one there |   |
| G056 | 186L | 2024-12-24 16:00 | 2025-02-07 12:00 | 44.8 | dead battery | Flat battery | 13.2 | Y | yes, no one there |   |
| G057 | 186L | 2025-09-11 10:00 | 2025-09-12 08:00 | 0.9 | spider web, unusable | Other |   |   |   |   |

… (6 more rows in the original file)

**Sheet: Battery check**

| How much an 18 Ah battery really gives us |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Twelve stops at the six gorge stations, where there is next to no sun. Draw up to the stop = what the battery gave. |   |   |   |   |   |   |   |   |   |   |
| Gap | Station | Fresh battery | Stopped | Days in Oct | Days in Nov | Draw, Ah a day | Sun in, Oct | Sun in, Nov | Ah taken out | Share of 18 Ah |
| G031 | 085L | 2024-10-18 08:30 | 2024-11-09 08:00 | 13.6458 | 8.3333 | 0.7142 | 0.192 | 0.008 | 13.0105 | 0.7228 |
| G032 | 085L | 2025-10-17 09:10 | 2025-11-10 16:00 | 14.6181 | 9.6667 | 0.7142 | 0.192 | 0.008 | 14.4597 | 0.8033 |
| G033 | 089R | 2024-10-18 11:50 | 2024-11-10 13:00 | 13.5069 | 9.5417 | 0.7142 | 0.208 | 0.016 | 13.4988 | 0.7499 |
| G035 | 089R | 2025-10-17 11:40 | 2025-11-10 11:00 | 14.5139 | 9.4583 | 0.7142 | 0.208 | 0.016 | 13.9503 | 0.775 |
| G040 | 102L | 2024-10-19 10:55 | 2024-11-11 16:00 | 12.5451 | 10.6667 | 0.7142 | 0.168 | 0.016 | 14.2992 | 0.7944 |
| G041 | 102L | 2025-10-18 10:25 | 2025-11-11 13:00 | 13.566 | 10.5417 | 0.7142 | 0.168 | 0.016 | 14.7695 | 0.8205 |
| G042 | 109R | 2024-10-19 12:50 | 2024-11-11 15:00 | 12.4653 | 10.625 | 0.7142 | 0.176 | 0.016 | 14.1268 | 0.7848 |
| G043 | 109R | 2025-10-18 12:45 | 2025-11-11 10:00 | 13.4688 | 10.4167 | 0.7142 | 0.176 | 0.016 | 14.5214 | 0.8067 |
| G047 | 139L | 2024-10-21 12:20 | 2024-11-13 16:00 | 10.4861 | 12.6667 | 0.7142 | 0.184 | 0.024 | 14.3019 | 0.7945 |
| G049 | 139L | 2025-10-20 08:45 | 2025-11-12 15:00 | 11.6354 | 11.625 | 0.7142 | 0.184 | 0.024 | 14.1923 | 0.7885 |
| G054 | 159L | 2024-10-23 09:00 | 2024-11-14 17:00 | 8.625 | 13.7083 | 0.7142 | 0.2 | 0.016 | 14.0058 | 0.7781 |
| G055 | 159L | 2025-10-22 08:15 | 2025-11-14 11:00 | 9.6562 | 13.4583 | 0.7142 | 0.2 | 0.016 | 14.3615 | 0.7979 |
| Average |   |   |   |   |   |   |   |   | 14.1248 | 0.7847 |
| Lowest of the twelve |   |   |   |   |   |   |   |   | 13.0105 | 0.7228 |
| Used for planning |   |   |   |   |   |   |   |   |   | 0.78 |
| All twelve land close together across six stations and two winters, so the draw figures from the bench and the sun table hold up in the canyon. |   |   |   |   |   |   |   |   |   |   |
| It also shows what drained them: of the Mark II draw each day, this share is just sitting there between shots: |   |   |   |   |   |   |   |   |   | 0.9813 |

… (3 more sheets in the original file: Station facts, Sun hours, Settings)
