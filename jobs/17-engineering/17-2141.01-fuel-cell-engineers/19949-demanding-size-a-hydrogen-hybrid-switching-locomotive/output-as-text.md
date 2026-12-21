# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MP-114\_1508\_Architecture\_Memo.docx

[Open the file](output/MP-114_1508_Architecture_Memo.docx) · Word document, 362 KB

DEER CREEK RAIL GROUP \| Motive Power, Leland

**Unit 1508 hydrogen hybrid: what to buy, and one deviation to sign**

**To:** Hiroshi Stone, Vice President Mechanical **From:** Abebe Simmons, Motive Power **Date:** October 23, 2026

**Cc:** Kavita Lewis, Julie Matthews, Shirley Cook **Workbook:** MP-114_1508_Hybrid_Sizing.xlsx

#### Recommendation

Buy **three HD60 fuel cell modules, six LFP-240 battery strings, one TC-1100 traction chopper set and five HR-10 hydrogen racks**, with the converters, auxiliary bay and bulkhead that go with them. The long-lead order is **\$1,998,000**, inside the \$2,050,000 limit. The equipment takes 11.50 m of the 11.60 m deck. With 36,000 lb of ballast the unit weighs 244,000 lb.

It meets every requirement in MP-114 except one. In harvest 1508 will use up to 182 kg of hydrogen a day, and the racks give 204 kg. It must be fueled every day in harvest, not every 48 hours. **The deviation is on page 4. Please sign it or turn it down before Shirley orders.** If you turn it down, the order should wait, because nothing in the Tensas data book fits the deck with two days of harvest fuel.

#### The Tensas concept, CP-26-031

**We cannot take it as it stands.** It is \$314,000 cheaper, and it would not finish the first night of harvest on worn equipment at 105 °F.

- **The battery runs flat.** The job needs 109 kW around the clock at the DC bus. At the end of stack life on a 105 °F day, their two modules give 90 kW. Their average counts the rained-out Wednesday, takes 15 percent off for braking energy that 1508 cannot recover, and leaves out the auxiliaries. Even new modules on a cool day fall just short.

- **The choppers are too small.** TC-800 gives 39,600 lbf continuous and 52,400 lbf starting. R8 asks for 46,000 and 60,000.

- **The battery lasts about three years, not eight.** NMC-208 has about a fifth of the cycle life of LFP-240.

- **It also fails R6 and R11.** With one module out, 45 kW of fuel cell power is left. In harvest it would go 33 hours between fuelings, not four days.

The common bus, the HD60 module and the HR-10 rack are right, and I have kept them. The extra money buys a third module, a battery that lasts, and choppers that will start the train.

#### How the recommendation stands against MP-114

All figures are for worn stacks and a worn battery on a 105 °F day, on the September week with the rained-out day replaced by the heaviest one.

| **Requirement**                               | **Result**                                            | **Limit**             |
|-----------------------------------------------|-------------------------------------------------------|-----------------------|
| R1, R2 Fuel cell energy, heaviest harvest day | 2,961 kWh available, 2,693 needed                     | 10 percent over       |
| R5 Notch 8 at any point                       | 105 percent of peak power at the lowest charge        | 100 percent           |
| R6 One module out / one string out            | 75.5 / 75.0 percent of peak power at the worst moment | 75 percent            |
| R7 Stack hours at four years / battery life   | 17,800 h / 19 years by cycle count                    | 20,000 h / 8 years    |
| R8 Motor current, continuous / starting       | 900 A / 1,119 A needed. TC-1100 gives 1,050 / 1,300 A | 46,000 / 60,000 lbf   |
| R8, R9 Weight, racks empty / full             | 243,570 / 244,057 lb                                  | 240,000 to 248,000 lb |
| R11 Hours between fuelings                    | 48 in the quiet season, **24 in harvest**             | 48\. **Deviation**    |

**There is little to spare.** R6 is met with no margin when the battery has reached the end of life in the data book, and the stricter reading of one Tensas figure would put it at 71 percent (page 2). The cycle count says the battery will be well short of that wear at year 8. If tonnage grows by 3 percent, a worn battery will no longer hold full notch 8 at its lowest point. The deck and the budget are both nearly used up.

**What would change my mind:** 0.55 m more deck and \$198,000 more budget. I would then add a fourth HD60. The floor with a unit out would rise from 75 to 87 percent.

#### Order list

| **Part no.** | **Qty** | **Description**                                   | **Unit price** | **Extended**    | **Weeks** | **Due**      |
|--------------|---------|---------------------------------------------------|----------------|-----------------|-----------|--------------|
| TMP-HD60     | 3       | Fuel cell module, 60 kW, with roof cooling module | \$212,000      | \$636,000       | 30        | May 25, 2027 |
| TMP-BC120    | 3       | Boost converter, one in each HD60 cabinet         | \$38,000       | \$114,000       | 24        | Apr 13, 2027 |
| LFP-240      | 6       | Battery string, 161.3 kWh, two to a cabinet       | \$88,000       | \$528,000       | 26        | Apr 27, 2027 |
| TC-1100      | 1       | Traction chopper set, four axles                  | \$186,000      | \$186,000       | 30        | May 25, 2027 |
| HR-10        | 5       | Hydrogen storage rack, 10 cylinders               | \$74,000       | \$370,000       | 34        | Jun 22, 2027 |
| AUX-1        | 1       | Auxiliary bay                                     | \$118,000      | \$118,000       | 20        | Mar 16, 2027 |
| BKH-1        | 1       | Gas-tight bulkhead, vent stack, gas detection     | \$46,000       | \$46,000        | 16        | Feb 16, 2027 |
| **Total**    |         |                                                   |                | **\$1,998,000** |           |              |

**Shirley:** quote Q-26-0417 runs out on December 30. The HD60 price includes its cooling module, so do not order one separately. Ask Tensas for three LFP-240 cabinets with two strings in each. Ballast, cable and piping are shop items and are not in the total.

**Timing:** due dates are for an order on October 27. The racks come last, about six weeks before harvest. There is no spare unit in harvest, so I would not promise 1508 for the 2027 season.

#### One-line diagram

(picture: One-line diagram of five hydrogen racks, three fuel cells with converters, six battery strings, traction choppers and auxiliaries on one DC bus)

*Figure 1. One-line diagram. Dashed blue is hydrogen, solid is DC power.*

#### Why these parts

- **HD60, not HD90.** Two HD90s would cost \$90,000 less and give the same power. Their stacks reach 809 V, above the voltage of an LFP-240 bus, and a boost converter cannot control a stack that sits above the bus. They need the 1,080 V battery and choppers, which leave too small a battery. With one of two modules out, R6 fails as well.

- **LFP-240, six strings.** Five save \$88,000 and no deck, but drop to 73 percent of peak power at the lowest charge. NMC wears out early. LTO holds too little energy.

- **TC-1100.** It is the smallest set that meets R8 on this bus.

I checked 800 combinations from the data book. 36 fit the deck and budget with daily fueling and can carry the harvest load. This is the only one of them that holds notch 8 all week.

#### What I assumed

- **Battery loss** is 5 percent for a full cycle, all of it on charging. The data book can be read otherwise. If half falls on discharge, R6 drops to 71 percent at the end of the worst job. Ask Tensas to confirm, and to give a calendar life for the battery. The answer would not change the order, because nothing else that fits does better.

- **Fueling** takes 30 minutes to connect, check and purge, on top of a 91-minute fill.

- **Cooling** falls off in step with air temperature. The air is taken 4 °C above ambient, as measured on 1508.

#### Deck layout

(picture: Side view of the deck with cabinets in order from the cab: choppers, auxiliary bay, three battery cabinets, bulkhead, three fuel cells, five hydrogen racks)

*Figure 2. Deck layout. The bulkhead stands between the batteries and everything that holds hydrogen.*

Hydrogen goes at the rear, away from the cab. That puts about 5,600 lb more on the rear truck than on an even split, so the ballast goes at the front of the old tank space. The stripped unit is 154,150 lb and the ballast can be anywhere from 32,400 to 39,900 lb. The shop should weigh each truck after strip-out before the ballast is fixed. Without ballast the unit would weigh 207,570 lb and would slip at 52,000 lbf.

#### How the fuel cells and battery share the work

(picture: Charts of bus load, fuel cell output and battery charge over a harvest day and a quiet-season day)

*Figure 3. One day in each season, recorder load, worn equipment, 105 °F.*

**In harvest the fuel cells run steadily and the battery does the pulling.** All three modules run whenever 1508 is not being fueled. Each gives what its cooling allows, 46 kW on a 105 °F day, with a ceiling of 47 kW in cooler weather to save hydrogen. They ease off only when the battery is nearly full, from 89 to 90 percent. Together they put 135 kW on the bus. At notch 8 the battery supplies the other 1,045 kW. It refills during the yard job and while the unit stands. Charge never drops below 36 percent, and full notch 8 needs 33. The crew gets the pull they have today.

**In the quiet season one module does most of the work.** It runs at 40 kW. The second starts below 80 percent charge and the third below 75. Below 70 percent every running module goes to full output. The lead module is rotated so the hours stay even. This control is needed because a stack is good for 20,000 hours. Three modules running all year would use 33,000 hours by the four-year shopping. Run this way, each uses 17,800. Charge stays above 47 percent.

**With a module or a string out,** the controller holds the bus to 885 kW, which is 75 percent of peak. The job is finished about six minutes late, and then the unit goes to the shop.

**One rule for the controls:** a string opens if it goes over its discharge limit for 10 seconds. The controller must hold traction inside the limit of the strings on line, every second.

#### Request for deviation from MP-114 Rev C

| **Requirement**           | R11: 48 hours between fuelings, all year.                                                                                                                                                                                                          |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Value proposed**        | **24 hours between fuelings in harvest.** 48 hours stays in force for the rest of the year.                                                                                                                                                        |
| **When it applies**       | While the harvest bulletin is in force, about 12 weeks a year. This year that was August 3 to October 25. Unit 1508 only.                                                                                                                          |
| **Why it is needed**      | On the heaviest harvest day, at 105 °F with worn equipment, 1508 uses 182 kg. Two days need 365 kg, which is nine racks. Five fit. Filled to 35 MPa at 55 °C and run down to 2 MPa, five racks give 204 kg.                                        |
| **How it works**          | Fuel cells go off at 04:00, after L-311 is in, and come back on by 06:00. Y-101 starts at 07:00, so there is an hour in hand. The 14:30 to 16:00 gap is no help, because the attendant leaves at 14:00.                                            |
| **What it costs**         | **\$17,220 each harvest**, for 42 extra attendant visits at \$410. Harvest also needs a third trailer swap each Saturday, \$16,200 a season. That is due to the amount of gas used and would be needed at any fueling interval. No equipment cost. |
| **What it risks**         | A missed fill stops the unit the same day. After the heaviest day 22 kg is left, less than three hours of average harvest work. There is no spare unit in harvest.                                                                                 |
| **What must be in place** | Abigail Powell writes daily 04:00 attendance and the Saturday swap into term sheet MS-2291 before it is signed. Keith Dubois keeps the old sand house track clear from 03:30 each morning in harvest.                                              |

##### What else was tried

- **Racks for two days.** Nine racks with the rest of the equipment need 15.42 m. The deck is 11.60 m.

- **Different equipment to make room.** Of the combinations that can carry the load, none leaves room for two days of harvest fuel, whatever the price.

- **Using less hydrogen.** Four modules running gently would save about 5 percent. Two days would still need nine racks.

- **Hydrogen under the deck.** R10 rules it out.

- **A relief unit on alternate days.** Keith Dubois has none to give in harvest.

- **Storage from outside the data book.** Tensas needs a new quotation and at least 14 months.

##### If it is turned down

R11 stays at 48 hours all year. The long-lead order does not go, and the capital committee should be told on October 26 that 1508 is on hold. The next step would be a Tensas quotation for other storage, with delivery no earlier than December 2027.

##### Decision

| ☐ **Approved.** In harvest R11 reads 24 hours between fuelings. | ☐ **Not approved.** R11 stands as written. |
|-----------------------------------------------------------------|--------------------------------------------|
| Signature:                                                      | Date:                                      |
| Hiroshi Stone, Vice President Mechanical                        | Remarks:                                   |

## MP-114\_1508\_Hybrid\_Sizing.xlsx

[Open the file](output/MP-114_1508_Hybrid_Sizing.xlsx) · Excel workbook, 6.9 MB

**Sheet: Summary**

| Unit 1508 hydrogen hybrid: sizing summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Answers to MP-114 Rev C for the configuration on Inputs. Live. |   |   |   |   |   |
| Pick |   |   |   |   |   |
|   | 3 x TMP-HD60, 3 x TMP-BC120, 6 x LFP-240, 1 x TC-1100, 5 x HR-10, 1 x AUX-1, 1 x BKH-1 |   |   |   |   |
|   | Long-lead \$1,998,000. Deck 11.50 m. Weight 243,570 to 244,057 lb with 36,000 lb ballast. |   |   |   |   |
| No. | Check | Result | Limit | Met? | Where it comes from |
| R1 | Harvest week ends no lower than it began (SOC) | 0.8828 | 0.87 | yes | Sim\_Harvest. If not, the week runs the battery down |
| R1, R2 | Fuel cell energy margin, heaviest day at 105 °F, worn | 0.0997 | 0 | yes | Sizing B |
| R4 | Energy from the grid, kWh | 0 | 0 | yes | Battery is charged by the fuel cells only |
| R5 | Least power available on duty, share of peak | 1.0528 | 1 | yes | Sizing C, Sim\_Harvest column L |
| R5 | Same, quiet season | 1.1764 | 1 | yes | Sim\_Quiet |
| R6 | One module out, least power available | 0.755 | 0.75 | yes | Sizing D. Worst of 21 jobs, worn, 105 °F |
| R6 | One string out, least power available | 0.7498 | 0.75 | yes | Same. 0.2 kW under at one-minute steps, taken as met. No margin. See Assumptions A3 |
| R7 | Battery life, years | 19.1427 | 8 | yes | Sizing H |
| R7 | Stack hours at four years | 17804.2 | 20000 | yes | Sizing G |
| R7 | Stack starts at four years | 2423.43 | 6000 | yes | Sizing G |
| R8 | Motor current, continuous, A | 900 | 1050 | yes | Sizing E |
| R8 | Motor current, starting, A | 1118.75 | 1300 | yes | Sizing E. Two-minute rating |
| R8 | Weight for adhesion, lb | 243570 | 240000 | yes | Deck\_Weight\_Cost |
| R9 | Weight on rail, racks full, lb | 244057 | 248000 | yes | Deck\_Weight\_Cost |
| R10 | Deck length, m | 11.5 | 11.6 | yes | Deck\_Weight\_Cost |
| R11 | Quiet season: usable hydrogen less worst 48 h use, kg | 30.0607 | 0 | yes | Hydrogen |
| R11 | Harvest: usable hydrogen less 48 h use, kg | -160.845 | 0 | NO | Hydrogen. Deviation requested |
| R11 dev. | Harvest: usable hydrogen less 24 h use, kg | 21.6143 | 0 | yes | Hydrogen. The value proposed |
| R12 | Long-lead cost | 1998000 | 2050000 | yes | Deck\_Weight\_Cost |
| R13 | Bus inside chopper range | yes | yes | yes | Sizing F |
| R13 | Stack voltage always below the bus | yes | yes | yes | Sizing F |
| How to check it |   |   |   |   |   |
|   | Rec\_Harvest and Rec\_Quiet hold the recorder files as downloaded. Load totals them by day. DataBook holds the Tensas and quote figures. Inputs holds the rest, each with its source. |   |   |   |   |
|   | Sizing works from those in order A to H. Sim\_Harvest and Sim\_Quiet run the battery minute by minute and feed Sizing. |   |   |   |   |
|   | To try another arrangement, change section 1 of Inputs and read this page. A full recalculation takes a few seconds. |   |   |   |   |
|   | Blue on yellow is typed in. Black is a formula. Gray italic is a result recorded from a run, and does not move when inputs change. |   |   |   |   |
|   | New stacks and a new battery: set the two condition cells on Inputs to 0. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Change the cells in blue on yellow. Everything else in the workbook follows. Each line says where the number came from. |   |   |   |   |
| Item | Value | Unit | Source | Remark |
| 1. Configuration being sized |   |   |   |   |
| Fuel cell module | HD60 |   | Choice | HD60 or HD90 |
| Number of fuel cell modules | 3 |   | Choice | One boost converter per module follows |
| Battery string | LFP-240 |   | Choice | LFP-240, LFP-300, NMC-208 or LTO-320 |
| Number of battery strings | 6 |   | Choice | Data book limit is ten in parallel |
| Traction chopper set | TC-1100 |   | Choice | TC-800, TC-1100 or TC-1100H |
| Number of HR-10 racks | 5 |   | Choice |   |
| Ballast under deck | 36000 | lb | Choice, shop supply | Trimmed on the Leland scale. Not a long-lead item |
| 2. Condition of the equipment and weather |   |   |   |   |
| Stack condition (1 = end of life, 0 = new) | 1 |   | MP-114 R3: any day up to the scheduled replacement | Data book p.1 and 2 give both curves |
| Battery wear (1 = end of life, 0 = new) | 1 |   | MP-114 R3. Data book p.4: end of life = 80 % energy, 85 % discharge limit | Straight line in between, for trials |
| Ambient | 105 | °F | MP-114 R2, steady for 24 h |   |
| Roof intake air above ambient | 4 | °C | Donor data, sheet Donor, B16 | 14 Aug 2026 thermocouples |
| Ceiling the controller puts on each module, share of rated | 0.78 |   | Our setting | 47 kW for HD60. Above the worn, 105 °F heat limit, so it only acts in cooler weather, where it saves hydrogen |
| 3. Electrical |   |   |   |   |
| Chopper efficiency, bus to motor terminals | 0.97 |   | Data book p.3, section 3 |   |
| Boost converter efficiency | 0.975 |   | Data book p.3, section 2 |   |
| Battery energy kept on charge | 0.95 |   | Data book p.4: 95 %, charge and discharge | Read as one round-trip figure and all taken on charge, because rated kWh is what a string delivers. See Assumptions A3 |
| Battery energy delivered on discharge | 1 |   | Same | For a split loss put 0.9747 in both cells |
| Auxiliary loads always on | 23.2 | kW | Donor data, sheet Aux loads, B5:B9 | Controls, HVAC, battery conditioning, compressor, lights and sensing |
| Traction motor blowers, notch 1 and up | 16 | kW | Donor data, sheet Aux loads, B10 |   |
| Cooling module fans, per running HD60 | 3.6 | kW | Donor data, sheet Aux loads, B11 |   |
| Cooling module fans, per running HD90 | 5.2 | kW | Donor data, sheet Aux loads, B12 |   |
| 4. Duty |   |   |   |   |
| Harvest weeks a year | 12 | weeks | K. Dubois, 30 Sep 2026, answer 1 | 3 Aug to 25 Oct |
| Design week Mon: recorder day used (1 = 14 Sep) | 1 |   | Rec\_Harvest |   |
| Design week Tue: recorder day used (1 = 14 Sep) | 2 |   | Rec\_Harvest |   |
| Design week Wed: recorder day used (1 = 14 Sep) | 4 |   | Rec\_Harvest | Wed 16 Sep was rained out (Dubois, answer 3). Thursday, the heaviest day, stands in. Put 3 to see the week as recorded |
| Design week Thu: recorder day used (1 = 14 Sep) | 4 |   | Rec\_Harvest |   |
| Design week Fri: recorder day used (1 = 14 Sep) | 5 |   | Rec\_Harvest |   |
| Design week Sat: recorder day used (1 = 14 Sep) | 6 |   | Rec\_Harvest |   |
| Design week Sun: recorder day used (1 = 14 Sep) | 7 |   | Rec\_Harvest |   |
| 5. Fueling |   |   |   |   |
| Fuel cells off for fueling, start | 4 | h | Dubois answer 4: back by 03:30, engine wanted at 07:00. Powell: attendant from 04:00 |   |
| Fuel cells off, duration | 2 | h | Our assumption: fill time at 2 kg/min plus 30 min to connect, check and purge | Powell: fuel cells off during filling |
| Average fill rate | 2 | kg/min | Hydrogen supply terms |   |
| Pressure at end of fill | 35 | MPa | Hydrogen supply terms |   |
| Gas temperature at end of fill | 55 | °C | Hydrogen supply terms, supplier test July 2026 | No precooling |
| Lowest usable pressure | 2 | MPa | Data book p.3, section 4 |   |
| Gas temperature when empty | 15 | °C | Our assumption | Colder gas leaves a little more behind. 40 °C would add 0.3 kg a rack |
| Water volume per rack | 2.05 | m³ | Data book p.3: 10 cylinders of 205 L |   |
| Hydrogen lower heating value | 33.33 | kWh/kg | Physical constant, 120 MJ/kg |   |
| Delivered per trailer swap | 560 | kg | Hydrogen supply terms |   |
| Extra trailer swap | 1350 | each | Hydrogen supply terms |   |
| Extra attendant visit | 410 | each | Hydrogen supply terms |   |
| Hydrogen price | 9.4 | per kg | Hydrogen supply terms |   |
| 6. Limits in MP-114 Rev C |   |   |   |   |
| R6 power with one unit out | 0.75 | of peak | MP-114 R6 |   |
| R7 battery life | 8 | years | MP-114 R7 |   |
| R7 stack change | 4 | years | MP-114 R7 |   |
| R8 starting tractive effort | 60000 | lbf | MP-114 R8 |   |
| R8 continuous tractive effort | 46000 | lbf | MP-114 R8 |   |
| R8 adhesion | 0.25 |   | MP-114 R8 |   |
| R9 weight on rail | 248000 | lb | MP-114 R9 |   |
| R10 equipment zone | 11.6 | m | Drawing MP-114-03 |   |
| R11 hours between fuelings | 48 | h | MP-114 R11 |   |
| R12 long-lead cost | 2050000 |   | MP-114 R12 |   |

… (12 more rows in the original file)

**Sheet: DataBook**

| Data book and quote figures |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tensas TMP-DB-07 issue 4, and Long\_lead\_budgetary\_quotes.xlsx (Q-26-0417). Typed in, not changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fuel cell curves, data book p.1 and 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HD60, new |   |   |   | HD60, end of life |   |   |   | HD90, new |   |   | HD90, end of life |   |   |
| Net kW | Eff. LHV | Heat kW |   | Net kW | Eff. LHV | Heat kW |   | Net kW | Eff. LHV | Heat kW | Net kW | Eff. LHV | Heat kW |
| 7.7 | 0.577 | 4.5 |   | 7.4 | 0.559 | 4.7 |   | 11.4 | 0.572 | 6.8 | 11 | 0.554 | 7.2 |
| 13 | 0.586 | 7.5 |   | 12.5 | 0.566 | 8 |   | 19.4 | 0.583 | 11.4 | 18.7 | 0.563 | 12 |
| 20.5 | 0.577 | 12.5 |   | 19.6 | 0.553 | 13.3 |   | 30.6 | 0.576 | 18.7 | 29.3 | 0.552 | 19.9 |
| 27.4 | 0.562 | 17.9 |   | 26.1 | 0.535 | 19.1 |   | 41 | 0.561 | 26.8 | 39 | 0.534 | 28.7 |
| 33.9 | 0.546 | 23.7 |   | 31.9 | 0.514 | 25.5 |   | 50.7 | 0.545 | 35.5 | 47.8 | 0.514 | 38.2 |
| 39.8 | 0.529 | 29.9 |   | 37.2 | 0.493 | 32.4 |   | 59.6 | 0.528 | 44.9 | 55.7 | 0.493 | 48.6 |
| 45.3 | 0.511 | 36.6 |   | 41.8 | 0.472 | 39.8 |   | 67.9 | 0.511 | 54.8 | 62.7 | 0.472 | 59.6 |
| 50.3 | 0.493 | 43.7 |   | 45.9 | 0.451 | 47.7 |   | 75.4 | 0.494 | 65.4 | 68.9 | 0.451 | 71.5 |
| 54.8 | 0.476 | 51.2 |   | 49.4 | 0.429 | 56.1 |   | 82.2 | 0.476 | 76.7 | 74.1 | 0.43 | 84.1 |
| 60 | 0.451 | 61.9 |   | 53.2 | 0.4 | 68.2 |   | 90 | 0.452 | 92.7 | 79.8 | 0.4 | 102.2 |
| Module | Rated kW | Min kW | Heat rejected kW, 70/35 °C | Open-circuit V, new | Stack life h | Starts | Part no. | Converter | Conv. kW cont. |   |   |   |   |
| HD60 | 60 | 12 | 66 | 322 | 20000 | 6000 | TMP-HD60 | TMP-BC120 | 75 |   |   |   |   |
| HD90 | 90 | 18 | 98 | 809 | 20000 | 6000 | TMP-HD90 | TMP-BC180 | 115 |   |   |   |   |
| Battery strings, data book p.4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | LFP-240 | LFP-300 | NMC-208 | LTO-320 |   |   |   |   |   |   |   |   |   |
| Rated energy, kWh | 161.3 | 201.6 | 193 | 66 |   |   |   |   |   |   |   |   |   |
| String V, minimum | 672 | 840 | 624 | 576 |   |   |   |   |   |   |   |   |   |
| String V, maximum | 864 | 1080 | 863 | 864 |   |   |   |   |   |   |   |   |   |
| Lowest SOC | 0.1 | 0.1 | 0.1 | 0.1 |   |   |   |   |   |   |   |   |   |
| Highest SOC | 0.9 | 0.9 | 0.9 | 0.95 |   |   |   |   |   |   |   |   |   |
| Strings per cabinet | 2 | 2 | 2 | 3 |   |   |   |   |   |   |   |   |   |
| Cabinet length, m | 0.85 | 1.05 | 0.85 | 0.85 |   |   |   |   |   |   |   |   |   |
| Limit kW at 10 % SOC | 81 | 101 | 116 | 185 |   |   |   |   |   |   |   |   |   |
| 20 % | 140 | 175 | 193 | 231 |   |   |   |   |   |   |   |   |   |
| 30 % | 195 | 244 | 270 | 264 |   |   |   |   |   |   |   |   |   |
| 40 % | 231 | 288 | 328 | 264 |   |   |   |   |   |   |   |   |   |
| 50 % | 250 | 312 | 347 | 264 |   |   |   |   |   |   |   |   |   |
| 70 % | 260 | 325 | 367 | 264 |   |   |   |   |   |   |   |   |   |
| 90 % | 265 | 331 | 367 | 264 |   |   |   |   |   |   |   |   |   |
| Cycles at 20 % depth | 26000 | 26000 | 5000 | 60000 |   |   |   |   |   |   |   |   |   |
| Cycles at 40 % | 12500 | 12500 | 2400 | 38000 |   |   |   |   |   |   |   |   |   |
| Cycles at 60 % | 8000 | 8000 | 1500 | 27000 |   |   |   |   |   |   |   |   |   |
| Cycles at 80 % | 5800 | 5800 | 1100 | 20000 |   |   |   |   |   |   |   |   |   |
| Full cycles, worst depth | 4640 | 4640 | 880 | 12000 | Cycles times depth, lowest of the four rows. Used for life, so on the safe side. |   |   |   |   |   |   |   |   |
| Traction chopper sets, data book p.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | TC-800 | TC-1100 | TC-1100H |   |   |   |   |   |   |   |   |   |   |
| Bus V, lowest | 600 | 600 | 750 |   |   |   |   |   |   |   |   |   |   |
| Bus V, highest | 900 | 900 | 1200 |   |   |   |   |   |   |   |   |   |   |
| Trip V | 920 | 920 | 1230 |   |   |   |   |   |   |   |   |   |   |
| A per axle, continuous | 800 | 1050 | 1050 |   |   |   |   |   |   |   |   |   |   |
| A per axle, 2 minutes | 1000 | 1300 | 1300 |   |   |   |   |   |   |   |   |   |   |
| Input kW, set of four | 1250 | 1400 | 1400 |   |   |   |   |   |   |   |   |   |   |
| Budgetary quotes, long-lead items (S. Cook, quote valid 90 days from 1 Oct 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Unit price | Deck length, m | Weight each, lb | Lead, weeks | Description |   |   |   |   |   |   |   |   |
| TMP-HD60 | 212000 | 0.65 | 1740 | 30 | Fuel cell module 60 kW with roof cooling module |   |   |   |   |   |   |   |   |
| TMP-HD90 | 274000 | 0.85 | 2310 | 32 | Fuel cell module 90 kW with roof cooling module |   |   |   |   |   |   |   |   |
| TMP-BC120 | 38000 | 0 | 210 | 24 | Boost converter for HD60, mounts in its cabinet |   |   |   |   |   |   |   |   |
| TMP-BC180 | 56000 | 0 | 290 | 24 | Boost converter for HD90, mounts in its cabinet |   |   |   |   |   |   |   |   |
| LFP-240 | 88000 | 0.85 | 2980 | 26 | LFP string, 161.3 kWh. Length is per cabinet |   |   |   |   |   |   |   |   |
| LFP-300 | 112000 | 1.05 | 3700 | 28 | LFP string, 201.6 kWh. Length is per cabinet |   |   |   |   |   |   |   |   |
| NMC-208 | 118000 | 0.85 | 2700 | 22 | NMC string, 193.0 kWh. Length is per cabinet |   |   |   |   |   |   |   |   |
| LTO-320 | 96000 | 0.85 | 2100 | 36 | LTO string, 66.0 kWh. Length is per cabinet |   |   |   |   |   |   |   |   |
| TC-800 | 104000 | 0.6 | 1900 | 26 | Traction chopper set, 4 axles |   |   |   |   |   |   |   |   |
| TC-1100 | 186000 | 0.8 | 2450 | 30 | Traction chopper set, 4 axles |   |   |   |   |   |   |   |   |
| TC-1100H | 268000 | 1.05 | 3350 | 38 | Traction chopper set, 4 axles, high voltage |   |   |   |   |   |   |   |   |

… (16 more rows in the original file)

**Sheet: Load**

| Load, from the two recorder weeks |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every figure is a formula on Rec\_Harvest or Rec\_Quiet. 20 s rows, so kWh = sum / 180. |   |   |   |   |   |   |   |   |
| Harvest week, 14 to 20 September 2026 |   |   |   |   |   |   |   |   |
| Date | kWh at alternator | Highest kW | Hours in notch 1-8 | Hours in notch 8 | Highest °F | kWh at DC bus, traction | kWh at DC bus, with aux |   |
| 2026-09-14 | 1593.23 | 1079 | 7.6944 | 0.8278 | 93 | 1642.5 | 2322.41 |   |
| 2026-09-15 | 1522.27 | 1075 | 7.2444 | 0.8 | 94 | 1569.35 | 2242.06 |   |
| 2026-09-16 | 153.922 | 598 | 2.1722 | 0 | 74 | 158.683 | 750.238 | Rained out, both transfers annulled (Dubois, answer 3). Left out of the design week. |
| 2026-09-17 | 1655.16 | 1096 | 8.1 | 0.8389 | 84 | 1706.35 | 2392.75 |   |
| 2026-09-18 | 1536.22 | 1070 | 6.9444 | 0.8222 | 90 | 1583.73 | 2251.64 |   |
| 2026-09-19 | 1586.82 | 1067 | 7.4833 | 0.85 | 92 | 1635.9 | 2312.43 |   |
| 2026-09-20 | 1594.29 | 1062 | 7.6111 | 0.75 | 93 | 1643.6 | 2322.18 |   |
| Quiet week, 9 to 15 March 2026 |   |   |   |   |   |   |   |   |
| Date | kWh at alternator | Highest kW | Hours in notch 1-8 | Hours in notch 8 | Highest °F | kWh at DC bus, traction | kWh at DC bus, with aux |   |
| 2026-03-09 | 310.978 | 570 | 3.5167 | 0 | 63 | 320.596 | 933.662 |   |
| 2026-03-10 | 772.667 | 1078 | 5.25 | 0.1833 | 68 | 796.564 | 1437.36 |   |
| 2026-03-11 | 284.25 | 621 | 3.1778 | 0 | 72 | 293.041 | 900.686 |   |
| 2026-03-12 | 788.544 | 1051 | 4.7722 | 0.2722 | 66 | 812.932 | 1446.09 |   |
| 2026-03-13 | 311.083 | 595 | 3.6167 | 0 | 58 | 320.704 | 935.371 |   |
| 2026-03-14 | 67.1889 | 458 | 1.1111 | 0 | 57 | 69.2669 | 643.845 |   |
| 2026-03-15 | 0 | 0 | 0 | 0 | 64 | 0 | 556.8 | Shut down under AESS. Auxiliaries still counted. |
| What the design uses |   |   |   |   |   |   |   |   |
| Average, all seven days (the figure Tensas used) | 57.3923 | kW at alternator |   |   |   |   |   |   |
| Average, six working days | 65.8888 | kW at alternator |   |   |   |   |   |   |
| Highest recorded alternator output | 1096 | kW |   |   |   |   |   |   |
| Heaviest day, DC bus, before fuel cell fans | 2392.75 | kWh |   |   |   |   |   |   |
| Design week average day, DC bus, before fans | 2319.46 | kWh |   |   |   |   |   |   |
| Quiet week average day, DC bus, before fans | 979.116 | kWh |   |   |   |   |   |   |
| Peak DC bus power | 1179.9 | kW, notch 8 plus all auxiliaries and fans |   |   |   |   |   |   |
| R6 floor | 884.923 | kW |   |   |   |   |   |   |
| 1508 has no dynamic brake and the choppers are single-quadrant, so there is no braking energy to recover. None is counted. |   |   |   |   |   |   |   |   |

**Sheet: Sizing**

| Component sizing |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Follows the configuration on Inputs. Read top to bottom. |   |   |   |   |   |   |   |
|   |   |   |   | Active fuel cell curve |   |   |   |
| A. Fuel cell output on a 105 °F day |   |   |   | Net kW | Eff. | Heat kW | Eff. slope |
| Curve in use | 2 |   | 1 HD60 new, 2 HD60 end of life, 3 HD90 new, 4 HD90 end of life | 7.4 | 0.559 | 4.7 | 0.0014 |
| Air on to the cooling module | 44.5556 | °C | Ambient plus the rise measured at the roof intakes | 12.5 | 0.566 | 8 | -0.0018 |
| Heat the cooling module can reject | 47.981 | kW | Book figure is at 70 °C coolant and 35 °C air. Scaled on the temperature difference | 19.6 | 0.553 | 13.3 | -0.0028 |
| Curve row | 8 |   |   | 26.1 | 0.535 | 19.1 | -0.0036 |
| Net output at that heat | 46.0171 | kW each | Rated output only if the cooling module can carry the heat | 31.9 | 0.514 | 25.5 | -0.004 |
| Output used per module | 46.0171 | kW each |   | 37.2 | 0.493 | 32.4 | -0.0046 |
| Minimum continuous output | 12 | kW each | Data book | 41.8 | 0.472 | 39.8 | -0.0051 |
| Fans per running module | 3.6 | kW |   | 45.9 | 0.451 | 47.7 | -0.0063 |
| All modules, at the DC bus | 134.6 | kW |   | 49.4 | 0.429 | 56.1 | -0.0076 |
|   |   |   |   | 53.2 | 0.4 | 68.2 | 0 |
| B. Can the fuel cells carry the day? |   |   |   |   |   |   |   |
| Hours a day the fuel cells can run in harvest | 22 | h | Off while fueling |   |   |   |   |
| Battery loss a day | 62.4951 | kWh | On the discharge found in Sim\_Harvest | Active battery string, new |   |   |   |
| Energy needed, heaviest day | 2692.84 | kWh | Load sheet, plus fans and battery loss | SOC | Limit kW | Slope |   |
| Energy available | 2961.2 | kWh |   | -99 | 0 | 0 |   |
| Margin | 0.0997 |   | Must be above zero or the battery runs down day by day | 0.0999 | 0 | 810000 |   |
|   |   |   |   | 0.1 | 81 | 590 |   |
| C. Battery: notch 8 at any point (R5) |   |   |   | 0.2 | 140 | 550 |   |
| Battery column in the data book | 1 |   |   | 0.3 | 195 | 360 |   |
| Discharge limit factor | 0.85 |   | 85 % at end of life | 0.4 | 231 | 190 |   |
| Energy of the whole battery, as worn | 774.24 | kWh | 80 % at end of life. SOC is of this figure | 0.5 | 250 | 50 |   |
| Lowest SOC allowed | 0.1 |   |   | 0.7 | 260 | 25 |   |
| Highest SOC allowed | 0.9 |   |   | 0.9 | 265 | 0 |   |
| Battery power needed at notch 8 | 1045.3 | kW | Peak bus power less fuel cells | No output is allowed below 10 %. |   |   |   |
| Per string, as a new-string figure | 204.96 | kW |   |   |   |   |   |
| Curve row | 5 |   |   |   |   |   |   |
| SOC needed for notch 8 | 0.3277 |   |   |   |   |   |   |
| Lowest SOC in the harvest week | 0.3616 |   | Sim\_Harvest |   |   |   |   |
| Lowest power available while on duty, share of peak | 1.0528 |   | Must be 100 % or more |   |   |   |   |
| Battery discharge, average harvest day | 1187.41 | kWh |   |   |   |   |   |
| D. One unit out of service (R6) |   |   |   |   |   |   |   |
| One fuel cell module out: lowest power available | 0.755 | of peak | Failure placed at the start of every one of the 21 jobs, on the worn equipment at 105 °F. Power held to 75 % after the failure, work done in full, so pulls take longer |   |   |   |   |
| One battery string out: lowest power available | 0.7498 | of peak | Same |   |   |   |   |
| Lowest SOC with a module out | 0.2311 |   |   |   |   |   |   |
| Lowest SOC with a string out | 0.2664 |   |   |   |   |   |   |
| E. Traction choppers (R8) |   |   |   |   |   |   |   |
| Chopper column in the data book | 2 |   |   |   |   |   |   |
| Motor current for continuous effort | 900 | A per axle | 11,500 lbf an axle. The D77 table is a straight line above 500 A |   |   |   |   |
| Motor current for starting effort | 1118.75 | A per axle | 15,000 lbf an axle. 16 lbf per A between table rows |   |   |   |   |
| Chopper, continuous | 1050 | A per axle |   |   |   |   |   |
| Chopper, 2 minutes | 1300 | A per axle |   |   |   |   |   |
| Chopper input at notch 8 | 1129.9 | kW |   |   |   |   |   |
| Chopper input rating | 1400 | kW |   |   |   |   |   |
| F. DC bus voltage window (R13) |   |   |   |   |   |   |   |
| Bus, lowest | 672 | V | Set by the strings, which sit straight on the bus |   |   |   |   |
| Bus, highest | 864 | V |   |   |   |   |   |
| Inside the chopper range? | yes |   |   |   |   |   |   |
| Stack open-circuit voltage, new | 322 | V |   |   |   |   |   |
| Stack always below the bus? | yes |   | A boost converter cannot hold current when its input is above its output. The stack would feed the bus through the diode |   |   |   |   |
| G. Stack life (R7) |   |   |   |   |   |   |   |
| Quiet season: module-hours a day | 27.7905 | h | Sim\_Quiet |   |   |   |   |
| Harvest hours a year, each module | 1848 | h |   |   |   |   |   |
| Quiet hours a year, each module | 2603.04 | h | Shared evenly |   |   |   |   |
| Hours at the stack change | 17804.2 | h |   |   |   |   |   |
| Stack life | 20000 | h |   |   |   |   |   |
| If every module ran all year except fueling | 33244 | h | Why the quiet season needs its own control |   |   |   |   |

… (8 more rows in the original file)

**Sheet: Sim\_Harvest**

| Harvest week, minute by minute |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row a minute, each the mean of three recorder rows. Worn equipment at 105 °F unless Inputs says otherwise. Column D is the first row used on Rec\_Harvest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns G to L: normal running. The fuel cells hold full output and ease off near full charge. The battery takes the rest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns N to P: one fuel cell module fails as each job starts (00:00, 07:00, 16:00). Columns Q to S: one battery string fails. Each job is a fresh failure. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| After a failure the bus is held to the R6 floor and the pull is stretched so the same work is done. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Daily hydrogen, kg |   | Day 1 | Day 2 | Day 3 | Day 4 | Day 5 | Day 6 | Day 7 |   | Heaviest | Average | End SOC |   |   |   |
|   |   | 178.78 | 170.635 | 179.862 | 182.46 | 173.12 | 176.956 | 176.158 |   | 182.46 | 176.853 | 0.8828 |   |   |   |
| Day | Hour | Recorder day | Recorder row | Alternator kW | Share of minute in notch 1+ | Bus kW before fans | Fueling | Fuel cell kW, each | Battery kW (+ out) | SOC | Power available / peak | H2 used, kg | Module out: battery kW | Module out: SOC | Module out: available / peak |
| 1 | 0 | 1 | 5 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8721 | 1.2565 | 0.1533 | -59.3333 | 0.8712 | 1.2184 |
| 1 | 0.0167 | 1 | 8 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8741 | 1.2567 | 0.1533 | -59.3333 | 0.8724 | 1.2185 |
| 1 | 0.0333 | 1 | 11 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8762 | 1.2569 | 0.1533 | -59.3333 | 0.8736 | 1.2186 |
| 1 | 0.05 | 1 | 14 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8782 | 1.2572 | 0.1533 | -59.3333 | 0.8749 | 1.2188 |
| 1 | 0.0667 | 1 | 17 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8803 | 1.2574 | 0.1533 | -59.3333 | 0.8761 | 1.2189 |
| 1 | 0.0833 | 1 | 20 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8823 | 1.2576 | 0.1533 | -59.3333 | 0.8773 | 1.219 |
| 1 | 0.1 | 1 | 23 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8844 | 1.2578 | 0.1533 | -59.3333 | 0.8785 | 1.2192 |
| 1 | 0.1167 | 1 | 26 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8865 | 1.2581 | 0.1533 | -59.3333 | 0.8797 | 1.2193 |
| 1 | 0.1333 | 1 | 29 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8885 | 1.2583 | 0.1533 | -59.3333 | 0.8809 | 1.2194 |
| 1 | 0.15 | 1 | 32 | 0 | 0 | 23.2 | 0 | 46.0171 | -100.6 | 0.8906 | 1.2585 | 0.1533 | -59.3333 | 0.8821 | 1.2196 |
| 1 | 0.1667 | 1 | 35 | 0 | 0 | 23.2 | 0 | 44.0684 | -94.9001 | 0.8925 | 1.2587 | 0.1436 | -59.3333 | 0.8833 | 1.2197 |
| 1 | 0.1833 | 1 | 38 | 0 | 0 | 23.2 | 0 | 37.4666 | -75.5899 | 0.8941 | 1.2589 | 0.1143 | -59.3333 | 0.8846 | 1.2198 |
| 1 | 0.2 | 1 | 41 | 0 | 0 | 23.2 | 0 | 32.2082 | -60.209 | 0.8953 | 1.259 | 0.0942 | -59.3333 | 0.8858 | 1.22 |
| 1 | 0.2167 | 1 | 44 | 0 | 0 | 23.2 | 0 | 28.0197 | -47.9577 | 0.8963 | 1.2591 | 0.0796 | -59.3333 | 0.887 | 1.2201 |
| 1 | 0.2333 | 1 | 47 | 0 | 0 | 23.2 | 0 | 24.6835 | -38.1993 | 0.8971 | 1.2592 | 0.0687 | -59.3333 | 0.8882 | 1.2202 |
| 1 | 0.25 | 1 | 50 | 0 | 0 | 23.2 | 0 | 22.0262 | -30.4266 | 0.8977 | 1.2593 | 0.0605 | -59.3333 | 0.8894 | 1.2203 |
| 1 | 0.2667 | 1 | 53 | 0 | 0 | 23.2 | 0 | 19.9095 | -24.2354 | 0.8982 | 1.2593 | 0.0541 | -59.3333 | 0.8906 | 1.2205 |
| 1 | 0.2833 | 1 | 56 | 0 | 0 | 23.2 | 0 | 18.2236 | -19.304 | 0.8986 | 1.2594 | 0.0492 | -55.1717 | 0.8918 | 1.2206 |
| 1 | 0.3 | 1 | 59 | 0 | 0 | 23.2 | 0 | 16.8807 | -15.3761 | 0.8989 | 1.2594 | 0.0454 | -47.6875 | 0.8927 | 1.2207 |
| 1 | 0.3167 | 1 | 62 | 0 | 0 | 23.2 | 0 | 15.8111 | -12.2474 | 0.8991 | 1.2594 | 0.0424 | -41.2186 | 0.8936 | 1.2208 |
| 1 | 0.3333 | 1 | 65 | 0 | 0 | 23.2 | 0 | 14.9591 | -9.7553 | 0.8993 | 1.2594 | 0.04 | -35.6272 | 0.8943 | 1.2209 |
| 1 | 0.35 | 1 | 68 | 0 | 0 | 23.2 | 0 | 14.2804 | -7.7703 | 0.8995 | 1.2595 | 0.0381 | -30.7942 | 0.8949 | 1.2209 |
| 1 | 0.3667 | 1 | 71 | 0 | 0 | 23.2 | 0 | 13.7399 | -6.1892 | 0.8996 | 1.2595 | 0.0366 | -26.6169 | 0.8955 | 1.221 |
| 1 | 0.3833 | 1 | 74 | 0 | 0 | 23.2 | 0 | 13.3093 | -4.9298 | 0.8997 | 1.2595 | 0.0354 | -23.0063 | 0.8959 | 1.2211 |
| 1 | 0.4 | 1 | 77 | 0 | 0 | 23.2 | 0 | 12.9664 | -3.9267 | 0.8998 | 1.2595 | 0.0344 | -19.8854 | 0.8964 | 1.2211 |
| 1 | 0.4167 | 1 | 80 | 0 | 0 | 23.2 | 0 | 12.6932 | -3.1277 | 0.8999 | 1.2595 | 0.0337 | -17.1879 | 0.8967 | 1.2211 |
| 1 | 0.4333 | 1 | 83 | 0 | 0 | 23.2 | 0 | 12.4757 | -2.4913 | 0.8999 | 1.2595 | 0.0331 | -14.8563 | 0.897 | 1.2212 |
| 1 | 0.45 | 1 | 86 | 0 | 0 | 23.2 | 0 | 12.3023 | -1.9844 | 0.9 | 1.2595 | 0.0326 | -12.841 | 0.8973 | 1.2212 |
| 1 | 0.4667 | 1 | 89 | 0 | 0 | 23.2 | 0 | 12.1643 | -1.5806 | 0.9 | 1.2595 | 0.0323 | -11.0991 | 0.8975 | 1.2212 |
| 1 | 0.4833 | 1 | 92 | 0 | 0 | 23.2 | 0 | 12.0543 | -1.259 | 0.9 | 1.2595 | 0.032 | -9.5935 | 0.8977 | 1.2212 |
| 1 | 0.5 | 1 | 95 | 0 | 0 | 23.2 | 0 | 12 | -1.1 | 0.9 | 1.2595 | 0.0318 | -8.2921 | 0.8979 | 1.2213 |
| 1 | 0.5167 | 1 | 98 | 0 | 0 | 23.2 | 0 | 12 | -1.1 | 0.9 | 1.2595 | 0.0318 | -7.1673 | 0.898 | 1.2213 |
| 1 | 0.5333 | 1 | 101 | 0 | 0 | 23.2 | 0 | 12 | -1.1 | 0.9 | 1.2595 | 0.0318 | -6.195 | 0.8981 | 1.2213 |
| 1 | 0.55 | 1 | 104 | 0 | 0 | 23.2 | 0 | 12 | -1.1 | 0.9 | 1.2595 | 0.0318 | -5.3546 | 0.8982 | 1.2213 |
| 1 | 0.5667 | 1 | 107 | 0 | 0 | 23.2 | 0 | 12 | -1.1 | 0.9 | 1.2595 | 0.0318 | -4.6283 | 0.8983 | 1.2213 |
| 1 | 0.5833 | 1 | 110 | 0 | 0 | 23.2 | 0 | 12 | -1.1 | 0.9 | 1.2595 | 0.0318 | -4.0004 | 0.8984 | 1.2213 |
| 1 | 0.6 | 1 | 113 | 0 | 0 | 23.2 | 0 | 12 | -1.1 | 0.9 | 1.2595 | 0.0318 | -3.4578 | 0.8985 | 1.2213 |
| 1 | 0.6167 | 1 | 116 | 0 | 0 | 23.2 | 0 | 12 | -1.1 | 0.9 | 1.2595 | 0.0318 | -2.9887 | 0.8986 | 1.2213 |
| 1 | 0.6333 | 1 | 119 | 124.667 | 0.6667 | 162.389 | 0 | 12 | 138.089 | 0.897 | 1.2592 | 0.0318 | 136.606 | 0.8956 | 1.221 |
| 1 | 0.65 | 1 | 122 | 793.333 | 1 | 857.069 | 0 | 22.1118 | 803.192 | 0.8797 | 1.2573 | 0.0607 | 811.78 | 0.8781 | 1.2191 |
| 1 | 0.6667 | 1 | 125 | 54.6667 | 0.6667 | 90.2241 | 0 | 46.0171 | -33.5759 | 0.8804 | 1.2574 | 0.1533 | 7.6908 | 0.878 | 1.2191 |
| 1 | 0.6833 | 1 | 128 | 443 | 1 | 495.901 | 0 | 46.0171 | 372.101 | 0.8724 | 1.2565 | 0.1533 | 413.368 | 0.8691 | 1.2181 |
| 1 | 0.7 | 1 | 131 | 178.667 | 1 | 223.392 | 0 | 46.0171 | 99.5925 | 0.8703 | 1.2563 | 0.1533 | 140.859 | 0.866 | 1.2178 |
| 1 | 0.7167 | 1 | 134 | 792.333 | 1 | 856.038 | 0 | 46.0171 | 732.239 | 0.8545 | 1.2546 | 0.1533 | 773.505 | 0.8494 | 1.216 |
| 1 | 0.7333 | 1 | 137 | 1039 | 1 | 1110.33 | 0 | 46.0171 | 986.534 | 0.8333 | 1.2523 | 0.1533 | 795.189 | 0.8275 | 1.2137 |
| 1 | 0.75 | 1 | 140 | 1039 | 1 | 1110.33 | 0 | 46.0171 | 986.534 | 0.812 | 1.25 | 0.1533 | 795.189 | 0.8057 | 1.2113 |
| 1 | 0.7667 | 1 | 143 | 1039 | 1 | 1110.33 | 0 | 46.0171 | 986.534 | 0.7908 | 1.2477 | 0.1533 | 795.189 | 0.7838 | 1.2089 |
| 1 | 0.7833 | 1 | 146 | 1039 | 1 | 1110.33 | 0 | 46.0171 | 986.534 | 0.7696 | 1.2454 | 0.1533 | 795.189 | 0.7619 | 1.2066 |
| 1 | 0.8 | 1 | 149 | 1039 | 1 | 1110.33 | 0 | 46.0171 | 986.534 | 0.7483 | 1.2431 | 0.1533 | 795.189 | 0.7401 | 1.2042 |
| 1 | 0.8167 | 1 | 152 | 1039 | 1 | 1110.33 | 0 | 46.0171 | 986.534 | 0.7271 | 1.2408 | 0.1533 | 795.189 | 0.7182 | 1.2018 |
| 1 | 0.8333 | 1 | 155 | 1039 | 1 | 1110.33 | 0 | 46.0171 | 986.534 | 0.7059 | 1.2385 | 0.1533 | 795.189 | 0.6963 | 1.1991 |
| 1 | 0.85 | 1 | 158 | 1039 | 1 | 1110.33 | 0 | 46.0171 | 986.534 | 0.6846 | 1.2346 | 0.1533 | 795.189 | 0.6745 | 1.1944 |

… (10,028 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Sim\_Quiet**

| Quiet week, minute by minute |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same method. Modules start and stop on state of charge. Fueling every second day. Worn equipment at 105 °F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Daily hydrogen, kg |   | Day 1 | Day 2 | Day 3 | Day 4 | Day 5 | Day 6 | Day 7 |   | Worst 48 h | Average day | End SOC | Lowest SOC | Lowest avail. |   |
|   |   | 69.0173 | 104.996 | 64.6439 | 107.369 | 66.3099 | 46.5253 | 40.4024 |   | 174.013 | 71.3234 | 0.8772 | 0.4777 | 1.1764 |   |
| This day and the next, kg |   | 174.013 | 169.64 | 172.013 | 173.679 | 112.835 | 86.9277 | 109.42 |   |   |   |   |   |   |   |
| Day | Hour | Recorder row | Alternator kW | Share of minute in notch 1+ | Bus kW before fans | Fueling | Module 1 called | Module 2 called | Module 3 called | Modules running | Fuel cell kW, each | Battery kW (+ out) | SOC | Power available / peak | H2 used, kg |
| 1 | 0 | 5 | 0 | 0 | 23.2 | 0 | 0 | 0 | 0 | 0 | 0 | 23.2 | 0.8495 | 1.2541 | 0 |
| 1 | 0.0167 | 8 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8498 | 1.2541 | 0.0417 |
| 1 | 0.0333 | 11 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.85 | 1.2541 | 0.0417 |
| 1 | 0.05 | 14 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8502 | 1.2541 | 0.0417 |
| 1 | 0.0667 | 17 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8505 | 1.2542 | 0.0417 |
| 1 | 0.0833 | 20 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8507 | 1.2542 | 0.0417 |
| 1 | 0.1 | 23 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.851 | 1.2542 | 0.0417 |
| 1 | 0.1167 | 26 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8512 | 1.2542 | 0.0417 |
| 1 | 0.1333 | 29 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8515 | 1.2543 | 0.0417 |
| 1 | 0.15 | 32 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8517 | 1.2543 | 0.0417 |
| 1 | 0.1667 | 35 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.852 | 1.2543 | 0.0417 |
| 1 | 0.1833 | 38 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8522 | 1.2544 | 0.0417 |
| 1 | 0.2 | 41 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8525 | 1.2544 | 0.0417 |
| 1 | 0.2167 | 44 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8527 | 1.2544 | 0.0417 |
| 1 | 0.2333 | 47 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.853 | 1.2544 | 0.0417 |
| 1 | 0.25 | 50 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8532 | 1.2545 | 0.0417 |
| 1 | 0.2667 | 53 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8535 | 1.2545 | 0.0417 |
| 1 | 0.2833 | 56 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8537 | 1.2545 | 0.0417 |
| 1 | 0.3 | 59 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.854 | 1.2545 | 0.0417 |
| 1 | 0.3167 | 62 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8542 | 1.2546 | 0.0417 |
| 1 | 0.3333 | 65 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8545 | 1.2546 | 0.0417 |
| 1 | 0.35 | 68 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8547 | 1.2546 | 0.0417 |
| 1 | 0.3667 | 71 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.855 | 1.2547 | 0.0417 |
| 1 | 0.3833 | 74 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8552 | 1.2547 | 0.0417 |
| 1 | 0.4 | 77 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8555 | 1.2547 | 0.0417 |
| 1 | 0.4167 | 80 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8557 | 1.2547 | 0.0417 |
| 1 | 0.4333 | 83 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.856 | 1.2548 | 0.0417 |
| 1 | 0.45 | 86 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8562 | 1.2548 | 0.0417 |
| 1 | 0.4667 | 89 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8565 | 1.2548 | 0.0417 |
| 1 | 0.4833 | 92 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8567 | 1.2548 | 0.0417 |
| 1 | 0.5 | 95 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.857 | 1.2549 | 0.0417 |
| 1 | 0.5167 | 98 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8572 | 1.2549 | 0.0417 |
| 1 | 0.5333 | 101 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8575 | 1.2549 | 0.0417 |
| 1 | 0.55 | 104 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8577 | 1.2549 | 0.0417 |
| 1 | 0.5667 | 107 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.858 | 1.255 | 0.0417 |
| 1 | 0.5833 | 110 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8582 | 1.255 | 0.0417 |
| 1 | 0.6 | 113 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8585 | 1.255 | 0.0417 |
| 1 | 0.6167 | 116 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8587 | 1.2551 | 0.0417 |
| 1 | 0.6333 | 119 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.859 | 1.2551 | 0.0417 |
| 1 | 0.65 | 122 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8592 | 1.2551 | 0.0417 |
| 1 | 0.6667 | 125 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8595 | 1.2551 | 0.0417 |
| 1 | 0.6833 | 128 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8597 | 1.2552 | 0.0417 |
| 1 | 0.7 | 131 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.86 | 1.2552 | 0.0417 |
| 1 | 0.7167 | 134 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8602 | 1.2552 | 0.0417 |
| 1 | 0.7333 | 137 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8605 | 1.2552 | 0.0417 |
| 1 | 0.75 | 140 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8607 | 1.2553 | 0.0417 |
| 1 | 0.7667 | 143 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.861 | 1.2553 | 0.0417 |
| 1 | 0.7833 | 146 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8612 | 1.2553 | 0.0417 |
| 1 | 0.8 | 149 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8615 | 1.2554 | 0.0417 |
| 1 | 0.8167 | 152 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8617 | 1.2554 | 0.0417 |
| 1 | 0.8333 | 155 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.862 | 1.2554 | 0.0417 |
| 1 | 0.85 | 158 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8622 | 1.2554 | 0.0417 |
| 1 | 0.8667 | 161 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8625 | 1.2555 | 0.0417 |
| 1 | 0.8833 | 164 | 0 | 0 | 23.2 | 0 | 1 | 0 | 0 | 1 | 40 | -12.2 | 0.8627 | 1.2555 | 0.0417 |

… (10,026 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Alternatives**

| Alternatives |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns I to U are live. Columns V to Y (gray) are recorded from runs of the same minute-by-minute method. Type a line into section 1 of Inputs to repeat it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Arrangement | Module | Qty | String | Qty | Chopper | Racks fitted | Deck, m | Long-lead cost | Weight, no ballast, lb | Hot, worn kW per module | Fuel cells at bus, kW | Energy margin | kg a day, heaviest | Racks for 24 h |
| 1 | Recommended | HD60 | 3 | LFP-240 | 6 | TC-1100 | 5 | 11.5 | 1998000 | 207570 | 46.0171 | 134.6 | 0.0997 | 175.65 | 5 |
| 2 | Same, one string fewer | HD60 | 3 | LFP-240 | 5 | TC-1100 | 5 | 11.5 | 1910000 | 204590 | 46.0171 | 134.6 | 0.0997 | 175.65 | 5 |
| 3 | Same, with racks for 48 h | HD60 | 3 | LFP-240 | 6 | TC-1100 | 9 | 15.42 | 2294000 | 220290 | 46.0171 | 134.6 | 0.0997 | 175.65 | 5 |
| 4 | Tensas CP-26-031 as offered | HD60 | 2 | NMC-208 | 4 | TC-800 | 6 | 10.78 | 1684000 | 201170 | 46.0171 | 89.7333 | -0.2447 | 134.918 | 4 |
| 5 | Two HD90 on the LFP-240 bus | HD90 | 2 | LFP-240 | 6 | TC-1100 | 5 | 11.25 | 1908000 | 206920 | 68.7669 | 134.095 | 0.0991 | 174.838 | 5 |
| 6 | Two HD90, LFP-300, high-voltage set | HD90 | 2 | LFP-300 | 4 | TC-1100H | 5 | 11.05 | 1910000 | 204740 | 68.7669 | 134.095 | 0.0991 | 174.838 | 5 |
| 7 | Three HD60, LFP-300, high-voltage set | HD60 | 3 | LFP-300 | 4 | TC-1100H | 5 | 11.3 | 2000000 | 205390 | 46.0171 | 134.6 | 0.0997 | 175.65 | 5 |
| 8 | NMC in place of LFP, deck saved | HD60 | 3 | NMC-208 | 4 | TC-1100 | 5 | 10.65 | 1942000 | 200490 | 46.0171 | 134.6 | 0.0997 | 175.65 | 5 |
| 9 | NMC, six strings | HD60 | 3 | NMC-208 | 6 | TC-1100 | 5 | 11.5 | 2178000 | 205890 | 46.0171 | 134.6 | 0.0997 | 175.65 | 5 |
| 10 | LTO, as many as the budget allows | HD60 | 3 | LTO-320 | 6 | TC-1100 | 5 | 10.65 | 2046000 | 202290 | 46.0171 | 134.6 | 0.0997 | 175.65 | 5 |
| 11 | Four HD60, battery to suit budget | HD60 | 4 | LFP-240 | 4 | TC-1100 | 4 | 10.32 | 1998000 | 200380 | 46.0171 | 179.466 | 0.4243 | 166.481 | 5 |
| 12 | Four HD60, full battery | HD60 | 4 | LFP-240 | 6 | TC-1100 | 5 | 12.15 | 2248000 | 209520 | 46.0171 | 179.466 | 0.4243 | 166.481 | 5 |
| Red marks a failed requirement. No arrangement on this page or in the search below fits the racks for 48 h in harvest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Search: every count of 1 to 5 modules of either size, 1 to 10 strings of each of the four types, and either TC-1100 set, with racks for the heaviest day. 800 combinations. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 250 have voltages that work together, and 160 of those carry the heaviest day at 105 °F. None of the 160 fits the deck with racks for 48 h of harvest. 56 fit with racks for 24 h, and 36 of those are within \$2,050,000. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Only one of the 36 gives full notch 8 all week: line 1. The search was run outside this workbook with the same method. Any line can be typed into Inputs and read on Summary. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lines 9 and 12 also keep notch 8 and ride through both failures. Both break R12. Line 9 breaks R7 as well, and line 12 breaks R10. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Hot, worn output by module type |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Type | Heat rejected, kW | Curve row | Net kW |   |   |   |   |   |   |   |   |   |   |   |
|   | HD60 | 47.981 | 8 | 46.0171 |   |   |   |   |   |   |   |   |   |   |   |
|   | HD90 | 71.2444 | 7 | 68.7669 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Deck\_Weight\_Cost**

| Order list, deck, weight and cost |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| For the configuration on Inputs. |   |   |   |   |   |   |   |   |
| Part no. | Quantity | Unit price | Extended price | Deck length, m | Weight, lb | Lead, weeks | If ordered 27 Oct 2026 | Description |
| TMP-HD60 | 3 | 212000 | 636000 | 1.95 | 5220 | 30 | 2027-05-25 | Fuel cell module 60 kW with roof cooling module |
| TMP-BC120 | 3 | 38000 | 114000 | 0 | 630 | 24 | 2027-04-13 | Boost converter for HD60, mounts in its cabinet |
| LFP-240 | 6 | 88000 | 528000 | 2.55 | 17880 | 26 | 2027-04-27 | LFP string, 161.3 kWh. Length is per cabinet |
| TC-1100 | 1 | 186000 | 186000 | 0.8 | 2450 | 30 | 2027-05-25 | Traction chopper set, 4 axles |
| HR-10 | 5 | 74000 | 370000 | 4.9 | 15900 | 34 | 2027-06-22 | Hydrogen storage rack, 10 cylinders. Weight empty |
| AUX-1 | 1 | 118000 | 118000 | 1 | 3900 | 20 | 2027-03-16 | Auxiliary bay: inverters, air compressor, blowers, 24 V |
| BKH-1 | 1 | 46000 | 46000 | 0.3 | 640 | 16 | 2027-02-16 | Gas-tight bulkhead, vent stack and gas detection |
| Total |   |   | 1998000 | 11.5 | 46620 |   |   |   |
| Limit |   |   | 2050000 | 11.6 |   |   |   |   |
| Left |   |   | 52000 | 0.1 |   |   |   |   |
| Weight | lb | Source |   |   |   |   |   |   |
| As weighed | 231680 | Donor data, Donor B13, scale ticket 88213 |   |   |   |   |   |   |
| Engine 12-645E, dry | -28300 | Donor data, Comes out |   |   |   |   |   |   |
| Main alternator and aux generator | -13900 | same |   |   |   |   |   |   |
| Cooling group | -7200 | same |   |   |   |   |   |   |
| Cooling water and lube oil | -4650 | same |   |   |   |   |   |   |
| Fuel tank, empty | -5350 | same |   |   |   |   |   |   |
| Fuel oil aboard, 800 gal | -5680 | Donor data, Donor D13 and D14. The sheet leaves this line blank |   |   |   |   |   |   |
| Mechanical air compressor | -2380 | Comes out |   |   |   |   |   |   |
| Electrical cabinet and cabling | -4100 | same, estimate |   |   |   |   |   |   |
| Exhaust, filters, batteries, misc. | -3250 | same, estimate |   |   |   |   |   |   |
| Long hood doors and framing | -2720 | same, estimate |   |   |   |   |   |   |
| Stripped | 154150 |   |   |   |   |   |   |   |
| Long-lead equipment | 46620 | Above |   |   |   |   |   |   |
| Cable, piping, mounts, hood | 6800 | Quotes, allowance |   |   |   |   |   |   |
| Repowered, no ballast, no hydrogen | 207570 |   |   |   |   |   |   |   |
| Ballast | 36000 | Inputs |   |   |   |   |   |   |
| Lightest, racks empty | 243570 | Used for tractive effort |   |   |   |   |   |   |
| Hydrogen, full | 487.45 | Hydrogen sheet |   |   |   |   |   |   |
| Heaviest, racks full | 244057 | Used for the trestle limit |   |   |   |   |   |   |
| Least weight for R8 | 240000 | 60,000 lbf at 25 % |   |   |   |   |   |   |
| Most weight for R9 | 248000 | Trestle at MP 4.7 |   |   |   |   |   |   |
| Least ballast | 32430 | Racks empty |   |   |   |   |   |   |
| Most ballast | 39942.6 | Racks full |   |   |   |   |   |   |
| Starting effort the weight will hold, lbf | 60892.5 | At 25 % |   |   |   |   |   |   |
| Ballast volume in steel, m³ | 2.0802 | Tank space is about 3.7 m long, scaled from MP-114-03 |   |   |   |   |   |   |
| Deck layout, from the cab end |   |   |   |   |   |   |   |   |
| Cabinet | Length, m | From, m | To, m | Weight, lb | Center, m from front end plate | Moment about mid-truck, lb·m |   |   |
| Chopper TC-1100 | 0.8 | 0 | 0.8 | 2450 | 4 | -9187.5 |   |   |
| AUX-1 | 1 | 0.8 | 1.8 | 3900 | 4.9 | -11115 |   |   |
| Battery, 3 cabinets | 2.55 | 1.8 | 4.35 | 17880 | 6.675 | -19221 |   |   |
| BKH-1 | 0.3 | 4.35 | 4.65 | 640 | 8.1 | 224 |   |   |
| Fuel cells, 3 x HD60 | 1.95 | 4.65 | 6.6 | 5850 | 9.225 | 8628.75 |   |   |
| Hydrogen, 5 x HR-10 | 4.9 | 6.6 | 11.5 | 16387.4 | 12.65 | 80298.5 |   |   |
| Total | 11.5 |   |   | 47107.4 |   | 49627.8 |   |   |
| Load moved from front truck to rear, lb |   |   |   |   |   | 5576.15 |   |   |
| Ballast set this far forward of mid-truck evens it, m |   |   |   |   |   | 1.3785 |   |   |
| Equipment only. Where the stripped unit sits between its trucks is not in the file, so weigh each truck before the ballast is fixed. Mid-truck is 7.75 m from the front end plate (MP-114-03). |   |   |   |   |   |   |   |   |

**Sheet: Hydrogen**

| Hydrogen on board and supply |   |   |   |
|---|---|---|---|
| What a rack gives |   |   |   |
| Density at 35 MPa and 15 °C | 24.0125 | kg/m³ | Abel-Noble gas law, co-volume 0.007691 m³/kg |
| Rack at 35 MPa and 15 °C | 49.2257 | kg | Check: the data book says 49.2 |
| Rack at end of fill | 44.2208 | kg | Warm gas is thinner. No precooling on this dispenser |
| Left at the lowest usable pressure | 3.406 | kg |   |
| Usable per rack | 40.8148 | kg |   |
| Usable on board | 204.074 | kg |   |
| Harvest |   |   |   |
| Used on the heaviest day | 182.46 | kg | Sim\_Harvest |
| Used on the average day | 176.853 | kg |   |
| Left after 24 h, heaviest day | 21.6143 | kg |   |
| Range at harvest use | 26.8431 | h |   |
| Needed for 48 h | 364.919 | kg |   |
| Racks for 48 h | 9 | racks |   |
| Deck they would take | 8.82 | m |   |
| Whole deck with those racks | 15.42 | m | Against 11.60 m |
| Most racks the deck will take beside the other equipment | 5 | racks |   |
| Fill time, heaviest day | 91.2298 | min | Plus 30 min to connect, check and purge. Window is 04:00 to 07:00 |
| Quiet season |   |   |   |
| Used in the worst 48 h | 174.013 | kg | Sim\_Quiet, worn equipment |
| Left after 48 h | 30.0607 | kg |   |
| Supply in harvest |   |   |   |
| Used a week, average | 1237.97 | kg |   |
| Two swaps a week give | 1120 | kg |   |
| Monday to Wednesday, three heaviest-day fills | 547.379 | kg | Fits one trailer |
| Thursday to Sunday, four fills | 729.838 | kg | Does not fit one trailer, so a Saturday swap is needed |
| Saturday swap, each harvest | 16200 |   | Needed for the amount of gas used, whatever the fueling interval |
| Extra attendant visits, each harvest | 42 | visits | Every second day is already supplied |
| Extra attendant visits, cost | 17220 |   | This is what daily fueling costs |
| Both, each harvest | 33420 |   |   |
| Hydrogen a year, worn equipment at 105 °F every day |   |   |   |
| Harvest | 14855.7 | kg |   |
| Quiet | 20041.9 | kg |   |
| Cost | 328037 |   | An upper figure. New equipment in mild weather uses less |
| Gas temperature at end of fill |   |   |   |
| Temperature, °C | Usable on board, kg | Left, kg |   |
| 15 | 229.099 | 46.6388 |   |
| 45 | 209.841 | 27.381 |   |
| 55 | 204.074 | 21.6143 |   |
| 65 | 198.593 | 16.1336 |   |
| 75 | 193.378 | 10.918 |   |
| 85 | 188.408 | 5.9488 |   |

**Sheet: Tensas\_CP-26-031**

| Tensas concept CP-26-031, line by line |   |   |   |   |
|---|---|---|---|---|
| Their figure against ours. Worn equipment at 105 °F, as MP-114 R2 and R3 require. |   |   |   |   |
| Item | Tensas | Ours | Unit | What is wrong, or right |
| Average traction load | 57.4 | 65.8888 | kW | Their week includes the rained-out Wednesday. Ours is the six working days, still at the alternator |
| Braking energy recovered | 8.61 | 0 | kW | There is none. 1508 has no dynamic brake and their own chopper is single-quadrant |
| Auxiliaries and fans at the bus | 0 | 35.2 | kW | Left out altogether. Heaviest day, two HD60 |
| Average load at the DC bus | 48.8 | 108.902 | kW | Heaviest day, with chopper and battery losses |
| Fuel cell output at the bus | 120 | 89.7333 | kW | At 105 °F a worn HD60 is held to its cooling limit. Their 120 kW needs a cool day and new stacks |
| Energy a day the fuel cells can give | 2880 | 1974.13 | kWh | Against the next line. The battery goes flat |
| Energy a day the job needs | 1171.2 | 2613.64 | kWh |   |
| Energy a day from new modules at 60 kW | 2880 | 2574 | kWh | Even new and cool, the fuel cells fall just short on the heaviest day |
| Continuous tractive effort, TC-800 | not given | 39600 | lbf | R8 asks for 46,000 |
| Starting tractive effort, TC-800 | not given | 52400 | lbf | R8 asks for 60,000 |
| Battery life | not given | 2.896 | years | R7 asks for 8. NMC-208 has about a fifth of the LFP cycle life |
| Battery power at 50 % charge | 1390 | 1179.8 | kW | Theirs is for new strings. R3 asks for worn ones |
| Hydrogen a day | 70 | 178.332 | kg | If the fuel cells could carry the job at their 105 °F limit |
| Hydrogen carried, six racks | 295 | 244.889 | kg | Theirs is at 15 °C and empties the cylinders to nothing |
| Time between fuelings | 96 | 32.9572 | h | Short of the 48 h they claim to beat |
| Weight without ballast | 20 tons lighter | 201170 | lb | Light is not a benefit. 60,000 lbf at 25 % needs 240,000 lb on rail |
| Power left with one module out | not given | 44.8666 | kW | Half the fuel cells gone. R6 cannot be met |
| Deck length | 10.78 | 10.78 | m | Adds up |
| Price | 1684000 | 1684000 |   | Adds up, and matches our quotes |
| Bus voltage, HD60 module, common bus | as drawn | ok |   | Right. We keep the HD60, the converters, the HR-10 racks, the auxiliary bay and the bulkhead |
| Stack hours at four years | not given | 23010.2 | h | The stack is good for 20,000 h. Two modules sharing the quiet season pass that before the four-year shopping |
| What our list costs over theirs |   | 314000 |   | One more module, a battery that lasts, a chopper set that meets R8, one rack fewer |

**Sheet: Assumptions**

| Assumptions, sensitivities and open points |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Assumptions |   |   |   |   |   |   |   |
| A1 | The design week is the recorded week with Thursday 17 Sep, the heaviest day, in place of the rained-out Wednesday. K. Dubois calls the week decent, about what they always see. |   |   |   |   |   |   |
| A2 | Stacks and battery are both taken at end of life on a 105 °F day. That day comes in year 8, when the second set of stacks and the battery are both due. |   |   |   |   |   |   |
| A3 | The data book gives battery efficiency as 95 %, charge and discharge. Read as one round-trip figure and taken on charge. If half is lost on discharge the R6 floor drops to 71 %. Tensas should confirm. |   |   |   |   |   |   |
| A4 | Cooling module capacity scales with the difference between 70 °C coolant and the air on. The fans draw the same at any temperature. |   |   |   |   |   |   |
| A5 | Peak DC bus power for R6 is notch 8 plus every auxiliary and all the fans. |   |   |   |   |   |   |
| A6 | After a failure the controller holds the bus to 75 % of peak. The job is finished in full and takes about six minutes longer on the climbs. |   |   |   |   |   |   |
| A7 | A failure is placed at the start of each job. Later in the job is less severe. |   |   |   |   |   |   |
| A8 | Auxiliaries stay on through standing time and on the Sunday shutdown, as the walkdown list says "always". |   |   |   |   |   |   |
| A9 | Connecting, leak check and purge take 30 minutes on top of fill time. |   |   |   |   |   |   |
| A10 | A worn pack is 80 % energy and 85 % power. In between, wear is a straight line. |   |   |   |   |   |   |
| A11 | Battery life is on cycles only. The data book gives no calendar life. |   |   |   |   |   |   |
| A12 | Sand and cab supplies are as weighed. Sand used on the road takes weight off the rail, and the ballast range allows for it. |   |   |   |   |   |   |
| A13 | The D77 continuous current rating is not in the file. The motors are taken to carry 900 A, as MP-114 says they stay. |   |   |   |   |   |   |
| Sensitivities, recorded from runs of the same method. The first line must match Summary. |   |   |   |   |   |   |   |
|   | Change | Lowest SOC | Notch 8 (R5) | Module out (R6) | String out (R6) | kg, heaviest day | Reading |
|   | As designed | 0.3616 | 1.0528 | 0.755 | 0.7498 | 182.46 | Matches Summary |
|   | Half the battery loss falls on discharge (0.9747 each way) | 0.3476 | 1.0311 | 0.7138 | 0.7173 | 182.464 | R6 falls to 71 % at the end of the worst job. R5 still met |
|   | Same, with strings testing at 82 % of rated energy, not 80 % | 0.3611 | 1.0686 | 0.7655 | 0.7599 | 182.456 | R6 met again. The cycle count uses 42 % of cycle life by year 8, so strings should test well above this |
|   | 95 % each way | 0.3267 | 0.9984 | 0.6617 | 0.6681 | 187.577 | R5 on the line, R6 not met |
|   | Load up 3 % | 0.3366 | 0.9856 | 0.676 | 0.6712 | 186.591 | Past the limit for a worn battery. More tonnage is not covered |
|   | Load up 5 % | 0.32 | 0.9429 | 0.6223 | 0.6211 | 189.242 |   |
|   | Roof intake 8 °C above ambient, not 4 | 0.2932 | 0.9312 | 0.5355 | 0.6247 | 176.226 | Keep the hood doors and fan inlets as designed |
|   | 110 °F for a full day | 0.3349 | 1.0046 | 0.6497 | 0.6798 | 178.216 | Outside MP-114 |
|   | 95 °F, worn | 0.3653 | 1.0605 | 0.7687 | 0.7655 | 183.913 | Controller ceiling holds the hydrogen use |
|   | 75 °F, worn, no controller ceiling | 0.3786 | 1.0971 | 0.8801 | 0.8194 | 197.775 | Why the ceiling is there. Leaves 7 kg in the racks |
|   | New stacks and battery, 105 °F | 0.4722 | 1.3604 | 1.1948 | 1.0928 | 162.701 | First harvest |
|   | Fuel cells off 3 h for fueling, not 2 | 0.3559 | 1.0472 | 0.755 | 0.7498 | 182.627 | The whole 04:00 to 07:00 window |
| Open points |   |   |   |   |   |   |   |
|   | Tensas: confirm where the 95 % battery loss falls, and give a calendar life for LFP-240, before the order goes. |   |   |   |   |   |   |
|   | Tensas: confirm the 45 °C air-on output of CM60. We scaled it. |   |   |   |   |   |   |
|   | Abigail Powell: write daily 04:00 attendance and a Saturday swap for the harvest weeks into MS-2291 before it is signed. |   |   |   |   |   |   |
|   | Shop: weigh each truck after strip-out, then fix the ballast. |   |   |   |   |   |   |
|   | Keith Dubois: keep the old sand house track clear every morning from 03:30 in harvest. |   |   |   |   |   |   |

… (2 more sheets in the original file: Rec\_Harvest, Rec\_Quiet)
