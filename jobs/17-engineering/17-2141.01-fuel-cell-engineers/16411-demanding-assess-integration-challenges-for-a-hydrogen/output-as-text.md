# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 64FC\_Gate2\_memo\_to\_Janice\_Moore.docx

[Open the file](output/64FC_Gate2_memo_to_Janice_Moore.docx) · Word document, 147 KB

**Memo**

**To:** Janice Moore

**From:** Wei Daniels

**Cc:** Carmen Martinez, Doris Lee

**Date:** May 18, 2026

**Subject:** Hydrogen plow trucks (64FC), Gate 2: take forward Layout C with changes

#### Recommendation

Take Layout C forward with changes. I call the changed version **Layout C1**. None of the three layouts can be delivered as drawn: in winter each is 680 to 930 lb over the 20,000 lb front axle rating, and the Bay Path Highway Compact will not consider a waiver of a rating. C1 is calculated to be inside every axle rating with the full ten yards of salt, the plow and the wing. The price is that the truck stops once for about ten minutes of hydrogen during a 12-hour storm shift. The Compact has to agree to that.

On Thursday I ask you to:

1.  **Send Layout C1 to detailed design.** Nathan can start Friday, May 22.

2.  **Order the body without its cab shield and the battery move now, and hold the tower frame and subframe steel until June 11.** By then the Compact will have ruled on refuelling and we will have weighed the truck chassis in our yard. Steel would arrive August 27, nine weeks before training starts. Ordering on May 22 would save three weeks, at the risk of the wrong steel.

3.  **Have Carmen send the change request to Laura Hayes by June 5.** The Compact's committee meets June 10 and not again until September. Delivery is November 13.

(picture)

*Layout C1 from the left. The dimensioned side view is attached.*

#### Why none of the three works as drawn

|                                      | **A: seven cylinders, tall** | **B: seven, one on right rail** | **C: five, extra radiator** | **C1: five, changed** |
|--------------------------------------|------------------------------|---------------------------------|-----------------------------|-----------------------|
| Front axle, winter (limit 20,000 lb) | 20,933                       | 20,851                          | 20,677                      | 19,644                |
| Rear axles, summer (limit 40,000 lb) | 39,168                       | 39,250                          | 38,938                      | 39,686                |
| 12 h storm shift on one fill         | New: yes. Late in life: no   | New: yes. Late in life: no      | No                          | No: one top-up        |
| Room for the wing plow               | Yes                          | No, 4.5 in short                | Yes                         | Yes                   |
| Hydrogen relief vent                 | Under a steel plate          | Under a steel plate             | Under a steel plate         | Open air              |

The axle loads were marked closed on April 29. That calculation put the plow over the front axle, when it hangs five and a half feet ahead of it, and left out the coolant and the hydrogen. A stronger front axle would not help, because the tires are at the same limit.

More hydrogen cylinders are not the way out. Moving weight back relieves the front axle in winter but loads the rear axles in summer. With seven cylinders there is no body position that satisfies both. With six, about 120 lb is left, too little for a truck we have not weighed. With five, about 310 lb is left. Seven cylinders would not last the shift for long either: the fuel cell uses about 11 percent more hydrogen by the end of its rated life, and the specification applies to the end of that life.

#### What has to change

From Layout C to C1:

- **Weight.** Remove the extra radiator, restack the five cylinders three and two, move the battery 31 in back and the body 4.5 in back.

- **Relief vent.** In a fire this vent empties the cylinders. Today it points at the steel cab shield 2 in above it, which would turn a flame back on the cylinders and cab. Leave the shield off and run the vent up into open air.

- **Heat and loading.** Put a light guard over the cylinders, and a heat shield between them and the steel body, which carries asphalt at up to 325 °F.

Four more faults are in every layout, and all were marked closed or low on April 29:

- **Shut-down.** Below 41 °F the fuel cell needs four minutes of power to dry itself after a shift. The truck cuts power after eight seconds, and the operators then open the master disconnect. The stack would freeze wet, and the warranty covers only three of those. We need a timed hold on the power.

- **Cold start.** At 0 °F the truck cannot absorb the power the fuel cell makes while it warms up, so the start would abort. Battery warming mats, with the pump as backup, solve this.

- **Electrical isolation.** Each part passes alone; the whole truck does not (343 against 500 ohms per volt, at worst). Longer coolant hoses and earlier filter changes fix it, if the fuel cell supplier confirms my calculation.

- **Controls.** The truck and fuel cell controllers have the same network address. The supplier must change it before shipping.

One worry can come off the top of the list: the plow blocking the radiator. In winter air the radiator still has 38 kW in hand at the hardest point of the storm log. Packed snow was not tested, so we will watch it in the first storm.

#### What we give up

- **A full shift on one fill.** C1 runs about 8.6 hours between fills when new and 7.7 at the end of its rated life, with 10 percent left.

- **Independence from the depot pump.** Any hydrogen truck needs it at shift change; C1 also needs it mid-shift.

- **Weight to spare.** The margins are 356 lb in front and 314 lb at the rear. About 335 lb of extra asphalt uses up the rear one. Both seasons must be weighed before delivery.

- **The cab shield.** The guard replaces it. Safety should confirm it meets the rule for trucks loaded by loader.

- **Some fuel cell power on the long summer hill, late in life.** The battery makes it up, and the truck still holds 20 mph.

Known option prices per truck are \$1,900 for the battery move and a \$1,400 saving on the body. Dropping the extra radiator saves \$11,800 against Layout C. The guard, heat shield, hoses and mats are not priced yet.

#### What we need from the Compact

| **Item**                                  | **What we ask**                                                                                                      | **What they get, or why**                                                                                                               |
|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Clause 4.2.2, shift endurance             | Allow one hydrogen top-up of about 10 minutes at a mid-shift salt stop                                               | Ten yards, plow and wing within ratings; never below 10 percent hydrogen. Adds about 15 minutes to one of the four mid-shift salt stops |
| Clause 5.1 and rule 14, master disconnect | Allow a small protected circuit to stay live for up to 5 minutes after the switch is opened, then drop out by itself | A truck that starts the next morning. Own warning lamp, and an emergency switch that cuts everything at once                            |
| Hydrogen pump                             | Backup power; full storage before a storm; a delivery on call after 24 hours                                         | Not on the generator today. Two trucks need up to 237 kg in a 36-hour storm; storage holds 140 kg                                       |
| Parking bays                              | Plug the trucks in every winter night, at the existing outlets                                                       | Keeps the battery warm for the morning start                                                                                            |
| Maintenance shop                          | Hydrogen detection tied to the fans and gas heaters before a fuelled truck goes inside                               | The shop detects only carbon monoxide, and its ceiling pockets can trap hydrogen                                                        |

The first two change the specification. The other three are conditions at the depot; Laura has asked us to state these plainly. If the committee refuses the top-up, no layout on this chassis meets the clause for the life of the truck. I would come back to you before any steel is ordered.

#### What could still change this

- **The right front tire.** The wing hangs on the right. My rough estimate is 10,150 lb on a tire rated for 10,000, but we have no side-to-side weights. Bobby should weigh the chassis at each wheel by June 3, before the request goes to the Compact. If the tire is over, we first mount equipment on the left, then drop to four cylinders. That would mean asking for two top-ups.

- **Supplier answers.** They are away this week. The isolation fix, the new battery position and the vent need their confirmation by June 10.

Attached: the integration issues workbook (27 issues with owners, dates and calculations) and the Layout C1 side view.

## 64FC\_integration\_issues\_workbook.xlsx

[Open the file](output/64FC_integration_issues_workbook.xlsx) · Excel workbook, 89 KB

**Sheet: Read\_me**

| 64FC integration issues workbook |   |   |
|---|---|---|
| Gate 2, May 21, 2026. Covers Layouts A, B, C (64FC-GA-004 rev C) and the recommended Layout C1. W. Daniels, May 18, 2026. |   |   |
| What this is | One register of where the fuel cell system, the hydrogen storage and the truck get in each other's way, with the calculations behind it. |   |
| Start here | Register: 27 issues, most serious first. Filter on owner or date. | Layout\_compare: A, B, C and the recommended C1, test by test. |
| To try a change | Change a yellow cell. Inputs holds the common values; layout settings (cylinder count, battery and headboard position) are at the top of Mass. | Results, pass/fail cells and column H of the register follow. The written evidence in the register quotes May 18 values and does not change. |
| Colours | Yellow with blue text: input. White: formula. Green, red, amber: pass, fail, check. |   |
| Coordinates | Inches. x from the front axle, positive to the rear. Heights from the ground. As GA rev C. |   |
| End of life | End of rated life is cell voltage at 90 percent of new (KP-120-IM 3.2). BPHC 4.1 holds section 4 to that point. |   |
| Tab | What it answers | Sources |
| Register | What are the issues, how serious, who, by when |   |
| Layout\_compare | Which layout passes what |   |
| Minutes\_recheck | Which April 29 items should be reopened or closed | Minutes, April 29 |
| Inputs | All common inputs with their source | All supplier documents |
| Mass | Axle loads for seven configurations; why rev 4 was low; tire estimate | Mass rev 4, BBG, upfit data |
| Headboard\_window | Where the body can sit with 4 to 7 cylinders | Mass |
| Hydrogen | Storm shift use, top-up, depot storage | Truck 41 log, KP-120-IM 3 |
| Cooling | Summer hill, plow in front of grille, battery through a paving day | HX-2291, truck 44 log |
| Isolation | Whole-vehicle isolation and hose length | HV\_components, KP-120-IM 4 |
| Start\_stop | Cold start, dry-down, plow strike | KP-120-IM 8, BBG 5 and 6 |
| Clearances | Height, vent, wing, headboard, tank temperature | GA rev C, upfit data, TC-325-AD |
| Network | Address clash and message routing | Message list draft 3 |
| Schedule | Lead times against delivery | Options tab, minutes 1 |
| Assumptions | What I assumed and what to ask the suppliers |   |
| Document short names: BPHC = purchase specification BPHC-2026-03; KP = KP-120 integration manual rev F; BBG = Allagash body builder guide; TC = Tamarack data sheet; GA = 64FC-GA-004 rev C. |   |   |

**Sheet: Register**

| Integration issues register |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ordered by severity. Column H is live from the calculation tabs; the evidence text quotes the values at issue (May 18). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Challenge | Season or stage | Layouts | Severity | Evidence | Calc. tab | Key result, live | Rank | What we should do | Owner | With | Settle by | April 29 minutes |
| 1 | Front axle is over its 20,000 lb rating in winter | Winter | A, B, C | Critical | Rev 4 puts the plow and hitch over the axle. The hitch face is 40 in ahead of it and the plow centre 26 in further (upfit data 1; BBG 2-1). It also leaves out 170 lb of loop coolant, 82 lb of module fill and all hydrogen. Corrected: A 20,933, B 20,851, C 20,677 lb. FA22 (O-1) does not help: the … | Mass | A 20,933, B 20,851, C 20,677; C1 19,644 lb | 1 | Take Layout C1: five cylinders, battery aft to x = 143, no cab shield, no auxiliary radiator, headboard at x = 123.5. Issue mass rev 5 with the corrections. | Nathan Huang | Allagash | 2026-05-21 | 3.1 Closed. Reopen |
| 2 | The summer tandem rating limits how far weight can move back, and so how many cylinders fit | Summer | All | Critical | Each inch the body moves back takes 133 lb off the front axle in winter and adds 151 lb to the tandem in summer. With battery aft, no shield and the C1 allowances: seven cylinders have no legal body position, six have a 1.5 in window with about 120 lb in hand, five have 4.5 in with about 310 lb. … | Headboard\_ window | Best margin: 7 cyl. -107, 6 cyl. 120, 5 cyl. 314 lb | 1 | Hold headboard at x = 123.5 +/- 0.5 in. Track weight weekly. Weigh both axle groups in both seasons before delivery. Ask the Compact to hold loads to the 14-ton ticket. | Nathan Huang | Bobby Hernandez | 2026-06-10 | 3.1 Closed. Reopen |
| 3 | Shut-down cuts off the stack dry-down; the stack freezes wet | Winter, every parked night | All | Critical | At or below 5 °C the module needs HV and 24 V for 240 s after stop (KP 8-1). The chassis opens the contactors 8 s after key-off (BBG 6.2). Operators then pull the master disconnect (rule 14, BPHC 5.1), which drops 24 V. Both stop the dry-down. Warranty covers three wet freezes in stack life, so it … | Start\_stop | HV held 8 s as shipped, 240 s needed; C1 300 s | 1 | Set P-114 to 300 s and have the VCU release on FC\_PurgeState = 2. Feed FCU, contactors and VCU through a fused hold circuit past the disconnect that drops out by itself after 5 min at most. Give it its own lamp. Keep an emergency switch that opens everything at once. Ask for the change to 5.1. | Patrick Howell | Laura Hayes; Allagash; Kestrel Point | 2026-06-05 | 3.7 Closed. Reopen |
| 4 | Pressure relief vent ends under the steel cab shield | Fire or relief, any time | A, B, C | Critical | Outlet at x = 102, 113.5 in high (114 in C). The cab shield covers x = 95 to 119 with its underside at 116 in. A release, about 3 min of hydrogen per full cylinder and likely alight, would hit steel 2 to 2.5 in away and turn onto the cylinders and the cab. | Clearances | Gap to steel above: A 2.5 in; C1: open sky | 1 | Leave off the cab shield (O-5). Take one riser to open air at x = 97, 130 in high, 12 in above the cab roof and 20 in under the height limit, pointing straight up. Run is under the 3 m Tamarack allows. | Nathan Huang | Tamarack | 2026-06-10 | 3.6 Closed. Reopen |
| 5 | Hydrogen does not last a 12-hour storm shift for the life of the module | Winter, over life | All | High | Use is 43.7 to 45.3 kg new (truck 41). At end of rated life cell voltage is 90 % of new, so use rises to 48.5 to 50.3 kg; with 10 % left the truck needs 53.9 to 55.9 kg. Seven cylinders hold 50.4 kg and fall short from roughly 40 % of rated life. Eight cannot be carried. BPHC 4.1 applies 4.2 … | Hydrogen | Needed at end of life 53.9 to 55.9 kg; C1 holds 36.0 kg | 2 | Ask the Compact to change 4.2.2 to allow one hydrogen top-up of about 10 min at a mid-shift salt stop. Offer: never below 10 %, at least 7.5 h between fills at end of life. Show hours of hydrogen left on the dash. | Carmen Martinez | Laura Hayes | 2026-06-05 | 3.4 Closed for A, B. Reopen |
| 6 | The trucks depend on a dispenser with no backup power and limited storage | Winter, long storms | All; more so C1 | High | Dispenser and compressor are not on the depot generator; three outages over 4 h in storms in five winters (BPHC 8). C1 runs about 8.6 h (new) to 7.7 h (end of life) between fills. Two trucks draw 116 to 136 kg in a 24 h storm and 207 to 237 kg in 36 h against 140 kg of storage. One hose, 2 kg/min. … | Hydrogen | 36 h storm: 237 kg against 140 kg | 2 | Ask the Compact for backup power to the dispenser and compressor, storage full before a storm and a delivery on call for storms past 24 h. Stagger fills between the two trucks. Check the compressor load against the 150 kW generator. | Carmen Martinez | Laura Hayes | 2026-06-05 | 3.12 Closed. Reopen |
| 7 | Isolation of the complete vehicle falls below 500 ohms per volt | Over life; worst after standing | All | High | The minutes tested parts one by one. The converter is non-isolated, so stack, coolant and ten other paths are in parallel: 259 kΩ, or 343 ohms per volt, at 5.0 µS/cm. With standard hoses 500 needs 2.4 µS/cm or less, and conductivity can rise 1 to 3 µS/cm after standing (KP 4.1). The isolated … | Isolation | As supplied 343; C1 worst 523 ohms per volt | 2 | Fit 1,500 mm insulating hoses in place of 600 mm. Change the cartridge at 2.5 µS/cm, called by the truck. Flush the radiator before fitting. Measure the complete truck at delivery. Keep O-6 for the option trucks. | Patrick Howell | Kestrel Point | 2026-06-10 | 3.5 Closed. Reopen |
| 8 | Vehicle controller and fuel cell controller share one network address | Build | All | High | VCU and FCU are both at 27 hex in message list draft 3. The FCU cannot move by itself; Kestrel Point loads another address before shipment (KP 9.1). The VCU is fixed (BBG 8.1). The module stops after 250 ms without FC\_PwrReq. The review is planned for June; we do not know the module ship date. | Network | Nodes at address 27: 2 | 2 | Ask Kestrel Point now for a free address before the modules ship. Move the June review up. Send FC\_PurgeState, FC\_CoolCond and FC\_IsoRes to the VCU and cluster. | Patrick Howell | Kestrel Point; Allagash | 2026-05-29 | 3.11 Open, low. Raise |
| 9 | Hot mix in an uninsulated steel body sits next to the cylinders | Summer | All; shielded in C1 | High | Mix at up to 325 °F (163 °C) behind a bare steel headboard, 6 in from the rear column in A and B. Cylinder limit is 85 °C at any point; relief opens at 110 ± 5 °C and cannot be reset. Screening estimate for the facing surface is about 109 °C if it stands long enough. | Clearances | Facing surface about 109 °C bare, 61 °C behind shield | 2 | Fix an insulated heat shield to the tower (x = 113.5 to 115). Headboard at 123.5 leaves 8.5 in of open air. Put temperature sensors on the facing cylinders and relief valves for the first paving loads. | Nathan Huang | Bobby Hernandez; Tamarack | 2026-06-10 | Not raised |
| 10 | Right front tire may be over 10,000 lb even with the axle in rating | Winter | All | High | BPHC 3.1 covers each tire. The wing hangs on the right; the battery on the left offsets part of it, and less once it moves aft. With assumed side positions C1 comes to about 10,150 lb and A to about 10,710 lb. We have no side-to-side weights, so this is an estimate, not a finding. | Mass | Estimate: A 10,710, C1 10,148 lb | 2 | Weigh glider 0007, now in the yard, at each wheel before the request goes to the Compact. Put the HV box, pipework and valve panel on the left. If it still fails, go to four cylinders with the headboard at 125 (about 230 lb less per front tire) and two top-ups. | Bobby Hernandez | Nathan Huang | 2026-06-03 | Not raised |
| 11 | Maintenance shop is not ready for a hydrogen truck | All year | All | High | Building 2 has gas-fired radiant heaters, closed joist pockets under the deck, CO detection only and fans on manual switches (BPHC 8). A leak or a relief opening would collect at the ceiling near the heaters. The minutes left this with the Compact, but Laura has asked us to say plainly what the … |   |   | 2 | Tell the Compact now. Before a truck with hydrogen on board goes inside: hydrogen detection at the ceiling that starts the fans and shuts off the heaters, and vented joist pockets. Until then, work outdoors or with cylinders closed and lines emptied. They should involve the fire department. | Carmen Martinez | Laura Hayes | 2026-06-05 | 3.12 Closed. Reopen |
| 12 | Rail cylinder fouls the wing | Winter | B | High | Cylinder 7 reaches 40.5 in from the centreline over x = 78 to 168, 14 to 34.5 in high. The wing needs everything inside 36 in over x = 70 to 165, 14 to 44 in high. The overlap is 4.5 in. Taking off the wing (O-8) breaks BPHC 3.4 and is the superintendents' second concern. | Clearances | Outer face 40.5 in; 36 in allowed | 2 | Drop Layout B. Nothing goes on the right rail in C1. | Nathan Huang | Bobby Hernandez | 2026-05-21 | 3.9 Open. Now answered |
| 13 | Cold start aborts because the truck cannot take 24 kW | Winter mornings | All | High | Below 5 °C the module gives a fixed 24 kW for up to 4 min; if the bus cannot take it the start aborts, and three in a row need a service reset (KP 8-1). At 0 °F the battery takes about 5 kW and the cabin heater 7.5 kW. "Rated to -25 °C" does not settle this. A truck down after a cold night is the … | Start\_stop | 0 °F: 12.9 kW without ePTO, 27.9 kW with | 2 | Order battery mats (BTM) for both gliders and have the trucks plugged in at the bay. As backup, program cold start to run the ePTO at 15 kW and the heater together. Park with the battery below 70 % charge. | Patrick Howell | Allagash; Laura Hayes | 2026-05-29 | 3.7 Closed. Reopen |
| 14 | Module cannot hold 120 kW on the long hill at end of life | Summer, over life | A, B; not C | Medium | The minutes used outside air at the core. The condenser and LT radiator warm it by 7 °C first, so the core rejects 130 kW, not 157. New, it needs 120 kW; at end of life 150 kW. The pack then holds about 108 kW net. The battery covers the rest: 97 kW for 9 min, 15 kWh of about 50. BPHC 4.3.2 is met, … | Cooling | End of life: module 108 kW plus battery 97 kW; 14.6 kWh a climb | 3 | Limit the module by coolant temperature through FC\_PwrReq so the 78 °C cut-back and its lamp never come on. Keep the battery charged before the hill. Leave out the auxiliary radiator. Keep O-3 (condenser on roof) in reserve. | Patrick Howell | Nathan Huang | 2026-06-30 | 3.3 Closed. Right outcome, wrong numbers |
| 15 | Without the cab shield, the tower is open to the loader and falling load | All year | C1 | Medium | Trucks are loaded by front-end loader and from silos (BPHC 3.5) and 6.2 asks for protection from loader contact. The present shield stops at x = 95, about 29 in short of the cab, so it guards the rear column and not the crew. My recollection is that OSHA 1926.601(b)(6) wants a cab shield or canopy … | Mass | Allowance carried: 150 lb | 3 | Design a vented aluminium guard on the tower, x = 69 to 113, about 114 to 117 in high, with side panels at the cylinder valves. Keep it within 150 lb. Have safety confirm the rule before the drawing is released. | Bobby Hernandez | Nathan Huang | 2026-06-10 | Section 4, cab shield mentioned only for weight |
| 16 | Air intake draws salt in winter and asphalt fumes in summer | Both, over life | All | Medium | The chassis intake is at the right front, 31 in above ground. The shop replaces about one in three intake elbows for salt (upfit data 5.3). At silos and pavers the air carries oil vapor, sulfur compounds and diesel exhaust. The standard filter stops particles only (KP 5.2). |   |   | 3 | Raise the intake to the right cowl, about 95 in, with a water trap. Order the combined filter KP-AF-22. Stay under 3.5 kPa with a dirty filter. Set a change interval from the first summer. | Nathan Huang | Kestrel Point | 2026-06-30 | Not raised |
| 17 | Two insulation monitors on one bus | Build | All | Medium | Both the module and the chassis use active signal injection (KP 7.1; BBG 6.3). On a bus without isolation between them, each can disturb the other's reading and give false or missed alarms. |   |   | 3 | Ask Kestrel Point in writing to switch off the module device at commissioning (KP 7.2). Use the chassis device for the whole bus and the driver lamp. | Patrick Howell | Kestrel Point | 2026-05-29 | Not raised |
| 18 | Hydrogen could collect under the hood and under the tower guard | All year | All | Medium | KP 2.3 asks for ventilation and a sensor at the high point of any enclosure; the module's own sensor does not cover our pipework. BPHC 6.3 wants sensors working in service and while fuelling, and 5.3 wants a lamp for each fault. The trucks stand about 15 min in a timber salt shed at each stop. |   |   | 3 | Place the three HSS sensors at the hood high point, under the tower guard and at the fill panel. Vent the hood at its top. Keep the sensors powered during fuelling. Give separate lamps to hydrogen, HV and fuel cell faults. | Patrick Howell | Nathan Huang | 2026-06-30 | Not raised |
| 19 | LT radiator capacity at 100 °F is not shown anywhere | Summer | All | Medium | The converter and compressor need coolant at 60 °C or less (KP 4.3). The duty is 14 kW and the LT radiator sits behind the condenser. Northfield's report rates only the HT core. |   |   | 3 | Get the LT rating from Northfield. If it is short, use O-3 (condenser on roof). | Nathan Huang | Northfield | 2026-06-10 | Not raised |
| 20 | Battery moved aft fills the space to the drive tires | Build; winter spray | C1 | Medium | At x = 143 it covers x = 118 to 168, exactly up to the line BBG sets for the tires. No clearance in hand for chains or ice, and more spray and stones than before. HV cables get longer. | Clearances | Rear end at x = 168 (limit 168) | 3 | Get Allagash to approve the position and cable set. Check tire clearance at full suspension travel on 0007. Add a splash plate. Moving it 1 in forward costs 7 lb on the front axle. | Nathan Huang | Allagash | 2026-06-10 | O-4 listed only |
| 21 | Coolant loop: salt outside, wrong metals inside | Over life | All | Medium | Wetted parts are limited to 3003 aluminium, 316L, EPDM and PP: no brass, copper, zinc or mild steel (KP 4-1). Stock truck fittings would raise conductivity. Outside, the grille and coolers are the worst places for salt. A core at 90 % of its rating would still let C1 climb the hill with the battery. | Cooling | Core share kept in this run: 100% | 3 | List every wetted part on the cooling drawing. Coat the pack outside. Wash it weekly in winter. Put conductivity and core condition on the service sheet. | Nathan Huang | Kestrel Point; Northfield | 2026-06-30 | Not raised |
| 22 | Contract tests need cold and scales before November | Before delivery | All | Medium | BPHC 4.2.3 asks for a start within 10 min after 10 h at 0 °F. Delivery is November 13 and training starts about October 30, before it is that cold here. 7.1 wants axle weights in both seasons. | Schedule | Tower arrives Aug 27, ready date Oct 30 | 3 | Book a cold chamber for October. Plan both weighings. Test: cold start unplugged, dry-down with the disconnect pulled, isolation of the whole truck, loaded hill. | Doris Lee | Patrick Howell | 2026-06-30 | Not raised |
| 23 | Exhaust puts out water and brief hydrogen purges | Winter | All | Low | Up to 1.1 L/min of water at rated output. Low points freeze and block the pipe. Purges are below 4 % hydrogen but must end in free air, away from intakes and ignition sources (KP 6.2). |   |   | 4 | Run the pipe aft at 3 degrees or more to about x = 60, under the frame on the left side of centre, away from the intake (right cowl) and the tires. | Nathan Huang | Kestrel Point | 2026-06-30 | Not raised |
| 24 | Plow in front of the radiator | Winter | All | Low | The minutes put this first. With the plow raised at 15 mph, K falls to 2.1 kW/K, but at 34 °F the core still rejects 146 kW. The hardest segment in the storm log (95 kW) makes 108 kW of heat at end of life. Cold air makes up for the lost flow. Packed snow was not tested; the truck can lose about a … | Cooling | Margin 38 kW in the hardest case in the log | 4 | Take it off the top of the risk list. Watch coolant temperature in the first storm. No extra radiator. | Nathan Huang |   | 2026-05-21 | 3.2 Open, high. Lower |
| 25 | Plow strike shock at the module | Winter | All | Low | Measured 2.8 g along the truck for about 20 ms (truck 27, 22 mph). The module allows 5 g for 20 ms. | Start\_stop | Uses 56% of the limit | 4 | Close. Repeat the reading on truck 1. | Bobby Hernandez | Kestrel Point | 2026-05-21 | 3.8 Open. Close |
| 26 | Overall height | All year | All | Low | Tallest layout is 133 in; C1 is 130 in at the vent. The limit is 150 in. A five-high column (O-7) would be 154.5 in and is out. | Clearances | C1 highest point 130 in | 4 | Close. Recheck after the guard is drawn. | Nathan Huang |   | 2026-05-21 | 3.10 Closed. Agreed |
| 27 | Tower base starts at the cab, not 3 in behind it | Build | A, B, C | Low | GA rev C draws the base from x = 66, the back of the cab. BBG asks for 3 in clear for cab movement. |   |   | 4 | Start the base at x = 69, as on the C1 side view. | Nathan Huang |   | 2026-06-10 | Not raised |
|   | Severity |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Critical | The truck cannot be legally or safely delivered, or a main component is lost in the first winter. |   |   |   |   |   |   |   |   |   |   |   |
|   | High | A "shall" in the specification is missed, or the truck is out of service, unless we change something. |   |   |   |   |   |   |   |   |   |   |   |
|   | Medium | Affects cost, life or reliability; can be settled in detailed design. |   |   |   |   |   |   |   |   |   |   |   |
|   | Low | Checked and acceptable, or a simple drawing fix. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Layout\_compare**

| Layouts side by side |   |   |   |   |   |
|---|---|---|---|---|---|
| Live. Every cell draws on the calculation tabs. |   |   |   |   |   |
| Test | A | B | C | C1 | Where it comes from |
| Cylinders | 7 | 7 | 5 | 5 | Mass |
| Usable hydrogen, kg | 50.4 | 50.4 | 36 | 36 |   |
| Front axle, winter, lb (20,000) | 20933 | 20851.4 | 20677.4 | 19643.5 | Mass |
| within rating | FAIL | FAIL | FAIL | OK |   |
| Tandem, summer, lb (40,000) | 39168.4 | 39250.1 | 38937.7 | 39685.9 | Mass |
| within rating | OK | OK | OK | OK |   |
| 12 h storm shift without refuelling, new module | OK | OK | FAIL | FAIL | Hydrogen, best case. All layouts miss it at end of life |
| 12 h storm shift without refuelling, end of life | FAIL | FAIL | FAIL | FAIL |   |
| 12 h shift with top-ups: minutes at the dispenser, end of life | 2.472 | 2.472 | 8.952 | 8.952 | Hydrogen, worst case |
| Right rail clear for the wing | OK | FAIL | OK | OK | Clearances |
| Relief vent in free air | FAIL | FAIL | FAIL | OK | Clearances |
| Headboard to cylinders, in | 6 | 6 | 6 | 10.5 | Clearances. C1 also has a heat shield in the gap |
| Overall height | OK | OK | OK | OK | Clearances |
| 20 mph on the 6 percent hill at 100 °F, end of life, with battery | OK | OK | OK | OK | Cooling |
| Isolation, complete vehicle, worst case, ohms per volt (500) | 342.586 | 342.586 | 342.586 | 523.294 | Isolation. A, B, C as supplied at 5.0 µS/cm; the same fix fits any layout |
| at or above 500 | FAIL | FAIL | FAIL | OK |   |
| Dry-down completes after a winter shift | FAIL | FAIL | FAIL | OK | Start\_stop. The same fix fits any layout |
| C1 is Layout C with the auxiliary radiator and cab shield off, its five cylinders restacked three and two, the battery moved aft and the headboard at x = 123.5. C1 weights include 270 lb of allowances for new parts; A, B and C do not, so they are shown at their best. C1 does not meet clause 4.2.2 … |   |   |   |   |   |

**Sheet: Minutes\_recheck**

| April 29 pre-review items, rechecked |   |   |   |   |
|---|---|---|---|---|
| What the minutes say and where each item stands after this assessment. |   |   |   |   |
| Item | Minutes said | What I found | Status now | Register no. |
| 3.1 Axle loads | All three under rating. Closed. | All three 677 to 933 lb over on the front axle in winter once plow, hitch, fluids and hydrogen are placed correctly. | Reopen | 1, 2 |
| 3.2 Plow blocking the radiator | Everyone's main worry. Open, high. | Checked against wind tunnel points 7 to 9. Margin 38 kW in the hardest case in the log at end of life. | Lower to low | 24 |
| 3.3 Summer cooling | 157 kW available, 120 needed. Closed. | 130 kW available after condenser and LT radiator; 150 needed at end of life. Battery covers the gap. | Keep closed on new basis | 14 |
| 3.4 Hydrogen for the storm shift | 48.5 kg needed, 50.4 carried. Closed for A, B. | True for a new module only. 53.9 to 55.9 kg at end of life. | Reopen | 5, 6 |
| 3.5 High voltage isolation | Lowest part 556 ohms per volt. Closed. | Parts are in parallel: 343 ohms per volt for the truck. | Reopen | 7, 17 |
| 3.6 Pressure relief vent | Standard stack on the centreline. Closed. | Ends 2 to 2.5 in under the steel cab shield. | Reopen | 4 |
| 3.7 Start and stop | -25 °C start rating; standard key-off; disconnect as on diesels. Closed. | Start needs 24 kW of load. Key-off at 8 s and the disconnect both stop the 240 s dry-down. | Reopen | 3, 13 |
| 3.8 Plow strike shock | Open. | 2.8 g measured, 5 g allowed. | Close | 25 |
| 3.9 Wing and rail cylinder | Layout B. Open. | 4.5 in overlap. | Close: B is out | 12 |
| 3.10 Height | 11 ft 1 in. Closed. | Agreed. C1 is 10 ft 10 in at the vent. | Closed | 26 |
| 3.11 Network | Open, low. Review in June. | VCU and FCU share address 27 hex. Must be set before the module ships. | Raise to high | 8 |
| 3.12 Customer depot | Nothing for QVW. Closed. | The trucks depend on dispenser backup, bay power, shop detection and rule 14. Laura asked to be told. | Reopen | 3, 6, 11, 13 |
| 4 FA22 axle | Nathan to look. | No gain: tires and certified rating stay at 20,000 lb; 20 weeks. | Drop | 1 |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Change the yellow cells. Every calculation tab reads from here by name (Formulas &gt; Name Manager). |   |   |   |   |
| Input | Value | Unit | Source | Name used in formulas |
| Rated limits |   |   |   |   |
| Front axle rating, lb | 20000 | lb | BPHC 3.1; BBG Table 3-1 | lim\_front |
| Tandem rating, lb | 40000 | lb | BPHC 3.1; BBG Table 3-1 | lim\_tandem |
| GVWR | 60000 | lb | BPHC 3.1 | lim\_gvw |
| Front tire rating, each, single | 10000 | lb | BBG Table 3-1, 315/80R22.5 load range L | lim\_tire |
| Overall height limit, body down | 150 | in | BPHC 3.2 (12 ft 6 in) | lim\_height |
| Geometry (x from front axle, positive to rear; heights from ground) |   |   |   |   |
| Wheelbase | 215 | in | BBG Table 2-1 | WB |
| Plow hitch mounting face x | -40 | in | BBG Table 2-1 | x\_hitch |
| Plow centre of gravity ahead of hitch face | 26 | in | Upfit data 1 | d\_plow |
| Back of cab x | 66 | in | BBG Table 2-1 | x\_cab |
| Clear space behind cab | 3 | in | BBG Table 2-1 | clr\_cab |
| Front edge of forward drive tires x | 168 | in | BBG Table 2-1 | x\_tire |
| Body hinge, rearmost x | 277 | in | BBG Table 2-1 | x\_hingemax |
| Hinge behind headboard | 150 | in | Upfit data 3 | d\_hinge |
| Front cylinder column x | 80 | in | GA rev C | x\_col1 |
| Rear cylinder column x | 102 | in | GA rev C | x\_col2 |
| Cylinder column half depth | 11 | in | GA rev C (22 in per column) | col\_half |
| Base of cylinders above ground | 47 | in | GA rev C | z\_base |
| Cylinder pitch | 21.5 | in | TC-325-AD 2.1 | cyl\_pitch |
| Right rail cylinder centre from vehicle centreline | 30.25 | in | TC-325-AD 2.3 | y\_rail |
| Cylinder outside diameter | 20.5 | in | TC-325-AD 1 | cyl\_od |
| Clearance needed in front of headboard | 4 | in | Upfit data 3; TC-325-AD 2.4 | clr\_head |
| Weights |   |   |   |   |
| Glider, front scale | 8500 | lb | BBG Table 3-1, unit 0007 | w\_glf |
| Glider, tandem scale | 6880 | lb | BBG Table 3-1, unit 0007 | w\_glr |
| Traction battery and mounting | 1540 | lb | BBG Table 5-1 | w\_bat |
| FC module, filled | 349 | kg | KP-120-IM Table 1-1 (rev 4 used 312 kg dry) | m\_fc |
| FC pipework, intake, exhaust, mounts | 390 | lb | Mass rev 4, estimate | w\_pipe |
| Front cooling pack, dry | 505 | lb | Mass rev 4 | w\_cool |
| HT and LT loop volume | 72 | L | Subsystem data, Cooling\_pack note | v\_loop |
| Coolant density | 1.07 | kg/L | Subsystem data, Cooling\_pack note | rho\_cool |
| HV junction box, cables, controls | 260 | lb | Mass rev 4, estimate | w\_hv |
| Plow | 2610 | lb | Upfit data 1 | w\_plow |
| Hitch and lift frame | 880 | lb | Upfit data 1 | w\_hitch |
| Wing complete | 1960 | lb | Upfit data 2 | w\_wing |
| Wing posts only | 540 | lb | Upfit data 2 | w\_posts |
| Crew, two | 400 | lb | Mass rev 4 | w\_crew |
| Cylinder with straps and tower share, empty | 391 | lb | TC-325-AD 1 and 2.1 (331 + 60) | w\_cyl |
| Hydrogen per full cylinder | 7.8 | kg | TC-325-AD 1 | m\_h2full |
| Tower base frame | 310 | lb | TC-325-AD 2.1 | w\_base |
| Dump body, hoist and cab shield | 4850 | lb | Upfit data 3 | w\_body |
| Cab shield alone | 310 | lb | Upfit data 3 | w\_shield |
| Auxiliary radiator, wet | 330 | lb | Option O-2 | w\_aux |
| Tailgate spreader | 1040 | lb | Upfit data 4 | w\_spr |
| Brine, full, with tanks | 1330 | lb | Upfit data 4 | w\_brine |
| Salt load | 21600 | lb | BPHC 4.2.1 | w\_salt |
| Hot mix or gravel load | 28000 | lb | BPHC 4.3.1 | w\_mix |
| Pounds per kilogram | 2.2046 |   |   | lbkg |
| Weight allowances for parts Layout C1 adds (my estimates, to be replaced by detailed design) |   |   |   |   |
| Tower guard, vented aluminium, over both columns | 150 | lb | Assumption A1: 44 x 90 in, about 5.5 lb/sq ft with posts | al\_guard |
| Insulated heat shield, tower to headboard | 60 | lb | Assumption A1 | al\_shield |
| Longer coolant hoses and their coolant | 15 | lb | Assumption A1 | al\_hose |
| Vent riser | 10 | lb | Assumption A1 | al\_vent |
| Raised air intake and adsorbent filter | 15 | lb | Assumption A1 | al\_air |
| Battery thermal mats (BTM) | 20 | lb | Assumption A1 | al\_btm |
| Hydrogen |   |   |   |   |

… (63 more rows in the original file)

**Sheet: Mass**

| Axle loads, corrected |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same method as mass rev 4 (moments about the front axle), with the weights and positions rev 4 left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Layout settings |   |   | A as drawn |   | B as drawn |   | C as drawn |   | 7 cyl., all weight moves made |   | 6 cyl., all weight moves made |   | C1 RECOMMENDED, 5 cyl. |   | Fallback, 4 cyl. |
| Cylinders, front column |   |   | 4 |   | 3 |   | 4 |   | 4 |   | 3 |   | 3 |   | 2 |
| Cylinders, rear column |   |   | 3 |   | 3 |   | 1 |   | 3 |   | 3 |   | 2 |   | 2 |
| Cylinders, right rail |   |   | 0 |   | 1 |   | 0 |   | 0 |   | 0 |   | 0 |   | 0 |
| Battery centre x, in |   |   | 112 |   | 112 |   | 112 |   | 143 |   | 143 |   | 143 |   | 143 |
| Headboard front face x, in |   |   | 119 |   | 119 |   | 119 |   | 124 |   | 123.5 |   | 123.5 |   | 123.5 |
| Cab shield fitted (1/0) |   |   | 1 |   | 1 |   | 1 |   | 0 |   | 0 |   | 0 |   | 0 |
| Auxiliary radiator (1/0) |   |   | 0 |   | 0 |   | 1 |   | 0 |   | 0 |   | 0 |   | 0 |
| C1 allowances included (1/0) |   |   | 0 |   | 0 |   | 0 |   | 1 |   | 1 |   | 1 |   | 1 |
| Item | Winter | Summer | lb | x, in | lb | x, in | lb | x, in | lb | x, in | lb | x, in | lb | x, in | lb |
| Glider, front scale | 1 | 1 | 8500 | 0 | 8500 | 0 | 8500 | 0 | 8500 | 0 | 8500 | 0 | 8500 | 0 | 8500 |
| Glider, tandem scale | 1 | 1 | 6880 | 215 | 6880 | 215 | 6880 | 215 | 6880 | 215 | 6880 | 215 | 6880 | 215 | 6880 |
| Traction battery | 1 | 1 | 1540 | 112 | 1540 | 112 | 1540 | 112 | 1540 | 143 | 1540 | 143 | 1540 | 143 | 1540 |
| FC module, filled (corrected) | 1 | 1 | 769.412 | 6 | 769.412 | 6 | 769.412 | 6 | 769.412 | 6 | 769.412 | 6 | 769.412 | 6 | 769.412 |
| FC pipework, intake, exhaust, mounts | 1 | 1 | 390 | 18 | 390 | 18 | 390 | 18 | 390 | 18 | 390 | 18 | 390 | 18 | 390 |
| Front cooling pack, dry | 1 | 1 | 505 | -24 | 505 | -24 | 505 | -24 | 505 | -24 | 505 | -24 | 505 | -24 | 505 |
| Coolant in HT and LT loops (missing in rev 4) | 1 | 1 | 169.844 | -16 | 169.844 | -16 | 169.844 | -16 | 169.844 | -16 | 169.844 | -16 | 169.844 | -16 | 169.844 |
| HV junction box, cables, controls | 1 | 1 | 260 | 60 | 260 | 60 | 260 | 60 | 260 | 60 | 260 | 60 | 260 | 60 | 260 |
| Plow (position corrected) | 1 | 0 | 2610 | -66 | 2610 | -66 | 2610 | -66 | 2610 | -66 | 2610 | -66 | 2610 | -66 | 2610 |
| Hitch frame (position corrected) | 1 | 1 | 880 | -40 | 880 | -40 | 880 | -40 | 880 | -40 | 880 | -40 | 880 | -40 | 880 |
| Wing complete | 1 | 0 | 1960 | 104 | 1960 | 104 | 1960 | 104 | 1960 | 104 | 1960 | 104 | 1960 | 104 | 1960 |
| Wing posts only | 0 | 1 | 540 | 96 | 540 | 96 | 540 | 96 | 540 | 96 | 540 | 96 | 540 | 96 | 540 |
| Crew, two | 1 | 1 | 400 | 36 | 400 | 36 | 400 | 36 | 400 | 36 | 400 | 36 | 400 | 36 | 400 |
| Cylinders, front column, empty | 1 | 1 | 1564 | 80 | 1173 | 80 | 1564 | 80 | 1564 | 80 | 1173 | 80 | 1173 | 80 | 782 |
| Cylinders, rear column, empty | 1 | 1 | 1173 | 102 | 1173 | 102 | 391 | 102 | 1173 | 102 | 1173 | 102 | 782 | 102 | 782 |
| Cylinder, right rail, empty | 1 | 1 | 0 | 123 | 391 | 123 | 0 | 123 | 0 | 123 | 0 | 123 | 0 | 123 | 0 |
| Hydrogen, front column (missing in rev 4) | 1 | 1 | 68.7841 | 80 | 51.5881 | 80 | 68.7841 | 80 | 68.7841 | 80 | 51.5881 | 80 | 51.5881 | 80 | 34.3921 |
| Hydrogen, rear column and rail (missing in rev 4) | 1 | 1 | 51.5881 | 102 | 68.7841 | 107.25 | 17.196 | 102 | 51.5881 | 102 | 51.5881 | 102 | 34.3921 | 102 | 34.3921 |
| Tower base frame | 1 | 1 | 310 | 91 | 310 | 91 | 310 | 91 | 310 | 91 | 310 | 91 | 310 | 91 | 310 |
| Auxiliary radiator | 1 | 1 | 0 | 102 | 0 | 102 | 330 | 102 | 0 | 102 | 0 | 102 | 0 | 102 | 0 |
| Dump body, hoist and cab shield | 1 | 1 | 4850 | 191 | 4850 | 191 | 4850 | 191 | 4850 | 196 | 4850 | 195.5 | 4850 | 195.5 | 4850 |
| Cab shield taken off | 1 | 1 | 0 | 107 | 0 | 107 | 0 | 107 | -310 | 112 | -310 | 111.5 | -310 | 111.5 | -310 |
| Tailgate spreader | 1 | 0 | 1040 | 285 | 1040 | 285 | 1040 | 285 | 1040 | 290 | 1040 | 289.5 | 1040 | 289.5 | 1040 |
| Brine, full, with tanks | 1 | 0 | 1330 | 215 | 1330 | 215 | 1330 | 215 | 1330 | 220 | 1330 | 219.5 | 1330 | 219.5 | 1330 |
| Salt, 10 cu yd | 1 | 0 | 21600 | 197 | 21600 | 197 | 21600 | 197 | 21600 | 202 | 21600 | 201.5 | 21600 | 201.5 | 21600 |
| Hot mix asphalt or gravel | 0 | 1 | 28000 | 197 | 28000 | 197 | 28000 | 197 | 28000 | 202 | 28000 | 201.5 | 28000 | 201.5 | 28000 |
| Allowance: tower guard | 1 | 1 | 0 | 91 | 0 | 91 | 0 | 91 | 150 | 91 | 150 | 91 | 150 | 91 | 150 |
| Allowance: heat shield | 1 | 1 | 0 | 114 | 0 | 114 | 0 | 114 | 60 | 114 | 60 | 114 | 60 | 114 | 60 |
| Allowance: longer hoses | 1 | 1 | 0 | -5 | 0 | -5 | 0 | -5 | 15 | -5 | 15 | -5 | 15 | -5 | 15 |
| Allowance: vent riser | 1 | 1 | 0 | 97 | 0 | 97 | 0 | 97 | 10 | 97 | 10 | 97 | 10 | 97 | 10 |
| Allowance: intake and filter | 1 | 1 | 0 | 20 | 0 | 20 | 0 | 20 | 15 | 20 | 15 | 20 | 15 | 20 | 15 |
| Allowance: battery mats | 1 | 1 | 0 | 112 | 0 | 112 | 0 | 112 | 20 | 143 | 20 | 143 | 20 | 143 | 20 |
| Result |   |   | lb | margin | lb | margin | lb | margin | lb | margin | lb | margin | lb | margin | lb |
| Winter total |   |   | 56851.6 | 3148.37 | 56851.6 | 3148.37 | 56365.2 | 3634.76 | 56811.6 | 3188.37 | 56403.4 | 3596.57 | 55995.2 | 4004.76 | 55587 |
| Winter tandem |   |   | 35918.6 | 4081.4 | 36000.2 | 3999.76 | 35687.8 | 4312.15 | 36763.6 | 3236.44 | 36545.4 | 3454.63 | 36351.7 | 3648.29 | 36199.8 |
| Winter front |   |   | 20933 | -933.025 | 20851.4 | -851.386 | 20677.4 | -677.387 | 20048.1 | -48.0719 | 19858.1 | 141.935 | 19643.5 | 356.475 | 19387.2 |
| Summer total |   |   | 56851.6 | 3148.37 | 56851.6 | 3148.37 | 56365.2 | 3634.76 | 56811.6 | 3188.37 | 56403.4 | 3596.57 | 55995.2 | 4004.76 | 55587 |
| Summer tandem |   |   | 39168.4 | 831.583 | 39250.1 | 749.944 | 38937.7 | 1062.34 | 40107.1 | -107.092 | 39879.5 | 120.47 | 39685.9 | 314.125 | 39534 |
| Summer front |   |   | 17683.2 | 2316.79 | 17601.6 | 2398.43 | 17427.6 | 2572.43 | 16704.5 | 3295.46 | 16523.9 | 3476.1 | 16309.4 | 3690.64 | 16053.1 |
| Why rev 4 was low: Layout A front axle, winter, step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step |   |   | lb on front axle |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev 4 result, Layout A |   |   | 19636.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Plow: centre is 26 in ahead of the hitch face, not over the axle |   |   | 801.209 |   |   |   |   |   |   |   |   |   |   |   |   |
| Hitch frame: at the hitch face, not over the axle |   |   | 163.721 |   |   |   |   |   |   |   |   |   |   |   |   |
| Module weighed filled, not dry |   |   | 79.1404 |   |   |   |   |   |   |   |   |   |   |   |   |
| Coolant in the external loops |   |   | 182.483 |   |   |   |   |   |   |   |   |   |   |   |   |
| Hydrogen, full cylinders |   |   | 70.3038 |   |   |   |   |   |   |   |   |   |   |   |   |
| Corrected Layout A |   |   | 20933 |   |   |   |   |   |   |   |   |   |   |   |   |

… (25 more rows and more columns in the original file)

**Sheet: Headboard\_window**

| Where the body can sit |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All weight moves made: battery aft to x = 143, no cab shield, C1 allowances. Margin left to each rating, lb. Negative = over the rating. |   |   |   |   |   |   |   |   |   |   |   |   |
| Headboard x, in | 7 cyl. front winter | 7 cyl. tandem summer | 7 cyl. smaller margin | 6 cyl. front winter | 6 cyl. tandem summer | 6 cyl. smaller margin | 5 cyl. (C1) front winter | 5 cyl. (C1) tandem summer | 5 cyl. (C1) smaller margin | 4 cyl. front winter | 4 cyl. tandem summer | 4 cyl. smaller margin |
| 119 | -711.095 | 649.653 | -711.095 | -454.786 | 801.539 | -454.786 | -240.246 | 995.195 | -240.246 | 16.0634 | 1147.08 | 16.0634 |
| 119.5 | -644.793 | 573.978 | -644.793 | -388.484 | 725.865 | -388.484 | -173.943 | 919.521 | -173.943 | 82.3657 | 1071.41 | 82.3657 |
| 120 | -578.49 | 498.304 | -578.49 | -322.181 | 650.191 | -322.181 | -107.641 | 843.846 | -107.641 | 148.668 | 995.733 | 148.668 |
| 120.5 | -512.188 | 422.629 | -512.188 | -255.879 | 574.516 | -255.879 | -41.3388 | 768.172 | -41.3388 | 214.97 | 920.059 | 214.97 |
| 121 | -445.886 | 346.955 | -445.886 | -189.577 | 498.842 | -189.577 | 24.9636 | 692.498 | 24.9636 | 281.273 | 844.385 | 281.273 |
| 121.5 | -379.584 | 271.281 | -379.584 | -123.274 | 423.167 | -123.274 | 91.2659 | 616.823 | 91.2659 | 347.575 | 768.71 | 347.575 |
| 122 | -313.281 | 195.606 | -313.281 | -56.972 | 347.493 | -56.972 | 157.568 | 541.149 | 157.568 | 413.877 | 693.036 | 413.877 |
| 122.5 | -246.979 | 119.932 | -246.979 | 9.3303 | 271.819 | 9.3303 | 223.87 | 465.474 | 223.87 | 480.18 | 617.361 | 480.18 |
| 123 | -180.677 | 44.2573 | -180.677 | 75.6326 | 196.144 | 75.6326 | 290.173 | 389.8 | 290.173 | 546.482 | 541.687 | 541.687 |
| 123.5 | -114.374 | -31.4172 | -114.374 | 141.935 | 120.47 | 120.47 | 356.475 | 314.125 | 314.125 | 612.784 | 466.012 | 466.012 |
| 124 | -48.0719 | -107.092 | -107.092 | 208.237 | 44.7953 | 44.7953 | 422.777 | 238.451 | 238.451 | 679.087 | 390.338 | 390.338 |
| 124.5 | 18.2305 | -182.766 | -182.766 | 274.54 | -30.8791 | -30.8791 | 489.08 | 162.777 | 162.777 | 745.389 | 314.664 | 314.664 |
| 125 | 84.5328 | -258.44 | -258.44 | 340.842 | -106.553 | -106.553 | 555.382 | 87.1023 | 87.1023 | 811.691 | 238.989 | 238.989 |
| 125.5 | 150.835 | -334.115 | -334.115 | 407.144 | -182.228 | -182.228 | 621.684 | 11.4279 | 11.4279 | 877.994 | 163.315 | 163.315 |
| 126 | 217.137 | -409.789 | -409.789 | 473.447 | -257.902 | -257.902 | 687.987 | -64.2466 | -64.2466 | 944.296 | 87.6403 | 87.6403 |
| 126.5 | 283.44 | -485.464 | -485.464 | 539.749 | -333.577 | -333.577 | 754.289 | -139.921 | -139.921 | 1010.6 | 11.9659 | 11.9659 |
| 127 | 349.742 | -561.138 | -561.138 | 606.051 | -409.251 | -409.251 | 820.591 | -215.595 | -215.595 | 1076.9 | -63.7085 | -63.7085 |
| Best margin |   |   | -107.092 |   |   | 120.47 |   |   | 314.125 |   |   | 541.687 |
| Window, in |   |   | 0 |   |   | 1.5 |   |   | 4.5 |   |   | 7.5 |
| Limits on the headboard: hinge at headboard + 150 must not pass x = 277, so the headboard cannot pass x = 127. With two cylinder columns it cannot come ahead of x = 117. Moving the body back takes weight off the front axle in winter but loads the tandem in summer; the window is what lies between. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Hydrogen**

| Hydrogen for the storm shift |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truck 41 log, the assigned route (BPHC 4.2.2). Two ways of running the module bracket the answer. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Result |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Case |   |   | New | End of life | Unit |   |   |   |   |   |   |
|   | Shift average HV bus power |   |   | 61.9999 |   | kW |   |   |   |   |   |   |
|   | Used in 12 h, battery levels the load (as in the minutes, best case) |   |   | 43.6559 | 48.5065 | kg |   |   |   |   |   |   |
|   | Used in 12 h, module follows the load (worst case) |   |   | 45.2736 | 50.3039 | kg |   |   |   |   |   |   |
|   | On board needed, best case, with 10 % left |   |   | 48.5065 | 53.8962 | kg |   |   |   |   |   |   |
|   | On board needed, worst case, with 10 % left |   |   | 50.3039 | 55.8933 | kg |   |   |   |   |   |   |
|   | Cylinders needed, best case |   |   | 7 | 8 |   |   |   |   |   |   |   |
| B. By number of cylinders |   |   |   |   |   |   |   |   |   |   |   |   |
| Cyl. | Usable, kg | Less 10 %, kg | Clause 4.2.2 without refuelling, best case | New | End of life | Hours to 10 % left, new | Hours to 10 % left, end of life | Top-up needed, end of life, kg | Minutes at dispenser | Module voltage at which it stops meeting 4.2.2, share of new |   |   |
| 7 | 50.4 | 45.36 |   | OK | FAIL | 12.0229 | 10.8206 | 4.9439 | 2.472 | 0.9624 |   |   |
| 6 | 43.2 | 38.88 |   | FAIL | FAIL | 10.3054 | 9.2748 | 11.4239 | 5.712 | never met |   |   |
| 5 | 36 | 32.4 |   | FAIL | FAIL | 8.5878 | 7.729 | 17.9039 | 8.952 | never met |   |   |
| 4 | 28.8 | 25.92 |   | FAIL | FAIL | 6.8702 | 6.1832 | 24.3839 | 12.192 | never met |   |   |
| Hours and top-up use the worst case (module follows the load). If cell voltage falls evenly with hours, seven cylinders stop meeting the clause after about (1 - K15)/(1 - 0.90) of the 20,000 h rated life: see F20. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Share of rated life at which 7 cylinders stop meeting 4.2.2 |   | 0.3757 |   |   |   |   |   |   |   |
| C. Hydrogen at Depot 1 in a long storm, two C1 trucks on the assigned route |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Storm length |   |   | New, kg | End of life, kg | Against full storage |   |   |   |   |   |   |
|   | 2 | shifts | Dispensed after both trucks start full | 116.294 | 136.416 | OK, 4 kg spare |   |   |   |   |   |   |
|   | 3 | shifts | Dispensed after both trucks start full | 206.841 | 237.024 | FAIL, 97 kg short |   |   |   |   |   |   |
| D. C1 tank level through the truck 41 shift, module at end of life, module follows the load |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Cylinders | 5 |   |   |   |   |   |   |   |   |
|   |   |   | Lowest level before reserve, share of usable | 0.1582 |   |   |   |   |   |   |   |   |
|   |   |   | Level at end of shift, kg | 5.6961 |   |   |   |   |   |   |   |   |
|   |   |   | Clause 4.2.2 reserve kept throughout | OK |   |   |   |   |   |   |   |   |
|   |   |   | Total minutes at the dispenser | 10 |   |   |   |   |   |   |   |   |
| Put top-up minutes in the yellow cells of column J at any salt stop. Default: one 10-minute top-up at the 23:08 salt stop. Try 0 there and 10 at 01:27 to see the later stop. |   |   |   |   |   |   |   |   |   |   |   |   |
| Seg | Start | Minutes | Activity | HV bus, kW | Module net, kW | kg/h, new | kg used, new | kg used, end of life | Top-up, min | kg added | Tank at end, kg | Share of usable |
| 1 | 01/25 18:00 | 12 | Pre-trip, warm-up | 9 | 12 | 0.66 | 0.132 | 0.1467 | 0 | 0 | 35.8533 | 0.9959 |
| 2 | 01/25 18:12 | 15 | Load salt, shed | 7 | 12 | 0.66 | 0.165 | 0.1833 | 0 | 0 | 35.67 | 0.9908 |
| 3 | 01/25 18:27 | 10 | Travel to route, plow raised | 95.2 | 95.2 | 6.02 | 1.0033 | 1.1148 | 0 | 0 | 34.5552 | 0.9599 |
| 4 | 01/25 18:37 | 24 | Plow and spread, lane 1 | 77.4 | 77.4 | 4.7006 | 1.8802 | 2.0892 | 0 | 0 | 32.466 | 0.9018 |
| 5 | 01/25 19:01 | 32 | Plow and spread, lane 2 | 76.3 | 76.3 | 4.6247 | 2.4665 | 2.7406 | 0 | 0 | 29.7255 | 0.8257 |
| 6 | 01/25 19:33 | 6 | Standing, traffic or crew break | 11.3 | 12 | 0.66 | 0.066 | 0.0733 | 0 | 0 | 29.6521 | 0.8237 |
| 7 | 01/25 19:39 | 22 | Plow and spread, lane 2 | 71.7 | 71.7 | 4.3073 | 1.5793 | 1.7548 | 0 | 0 | 27.8973 | 0.7749 |
| 8 | 01/25 20:01 | 22 | Plow and spread, lane 1 | 81.9 | 81.9 | 5.0225 | 1.8416 | 2.0462 | 0 | 0 | 25.8511 | 0.7181 |
| 9 | 01/25 20:23 | 7 | Travel to depot, plow raised | 52.8 | 52.8 | 3.0572 | 0.3567 | 0.3963 | 0 | 0 | 25.4548 | 0.7071 |
| 10 | 01/25 20:30 | 16 | Load salt, shed | 6.4 | 12 | 0.66 | 0.176 | 0.1956 | 0 | 0 | 25.2592 | 0.7016 |
| 11 | 01/25 20:46 | 10 | Travel to route, plow raised | 90.3 | 90.3 | 5.6525 | 0.9421 | 1.0468 | 0 | 0 | 24.2125 | 0.6726 |
| 12 | 01/25 20:56 | 29 | Plow and spread, lane 2 | 73.2 | 73.2 | 4.4108 | 2.1319 | 2.3688 | 0 | 0 | 21.8437 | 0.6068 |
| 13 | 01/25 21:25 | 32 | Plow, wing out, shoulder | 66.2 | 66.2 | 3.9278 | 2.0948 | 2.3276 | 0 | 0 | 19.5161 | 0.5421 |
| 14 | 01/25 21:57 | 9 | Standing, traffic or crew break | 11.7 | 12 | 0.66 | 0.099 | 0.11 | 0 | 0 | 19.4061 | 0.5391 |
| 15 | 01/25 22:06 | 24 | Plow and spread, lane 1 | 66.9 | 66.9 | 3.9761 | 1.5904 | 1.7672 | 0 | 0 | 17.639 | 0.49 |
| 16 | 01/25 22:30 | 31 | Plow and spread, lane 1 | 76.7 | 76.7 | 4.6523 | 2.4037 | 2.6708 | 0 | 0 | 14.9682 | 0.4158 |
| 17 | 01/25 23:01 | 7 | Travel to depot, plow raised | 57.6 | 57.6 | 3.3524 | 0.3911 | 0.4346 | 0 | 0 | 14.5336 | 0.4037 |
| 18 | 01/25 23:08 | 14 | Load salt, shed | 7.8 | 12 | 0.66 | 0.154 | 0.1711 | 10 | 20 | 34.3625 | 0.9545 |
| 19 | 01/25 23:22 | 8 | Travel to route, plow raised | 88 | 88 | 5.48 | 0.7307 | 0.8119 | 0 | 0 | 33.5507 | 0.932 |
| 20 | 01/25 23:30 | 27 | Plow, wing out, shoulder | 68.8 | 68.8 | 4.1072 | 1.8482 | 2.0536 | 0 | 0 | 31.4971 | 0.8749 |
| 21 | 01/25 23:57 | 23 | Plow, wing out, shoulder | 80 | 80 | 4.88 | 1.8707 | 2.0785 | 0 | 0 | 29.4186 | 0.8172 |
| 22 | 01/26 00:20 | 14 | Standing, traffic or crew break | 11.1 | 12 | 0.66 | 0.154 | 0.1711 | 0 | 0 | 29.2475 | 0.8124 |
| 23 | 01/26 00:34 | 21 | Plow, wing out, shoulder | 64.7 | 64.7 | 3.8243 | 1.3385 | 1.4872 | 0 | 0 | 27.7602 | 0.7711 |
| 24 | 01/26 00:55 | 23 | Plow and spread, lane 1 | 82.9 | 82.9 | 5.0975 | 1.954 | 2.1712 | 0 | 0 | 25.5891 | 0.7108 |
| 25 | 01/26 01:18 | 9 | Travel to depot, plow raised | 58 | 58 | 3.377 | 0.5065 | 0.5628 | 0 | 0 | 25.0262 | 0.6952 |
| 26 | 01/26 01:27 | 17 | Load salt, shed | 6.1 | 12 | 0.66 | 0.187 | 0.2078 | 0 | 0 | 24.8185 | 0.6894 |
| 27 | 01/26 01:44 | 7 | Travel to route, plow raised | 94 | 94 | 5.93 | 0.6918 | 0.7687 | 0 | 0 | 24.0498 | 0.668 |
| 28 | 01/26 01:51 | 33 | Plow and spread, lane 2 | 64.7 | 64.7 | 3.8243 | 2.1034 | 2.3371 | 0 | 0 | 21.7127 | 0.6031 |
| 29 | 01/26 02:24 | 25 | Plow, wing out, shoulder | 65.1 | 65.1 | 3.8519 | 1.605 | 1.7833 | 0 | 0 | 19.9294 | 0.5536 |
| 30 | 01/26 02:49 | 27 | Plow and spread, ramps | 69.3 | 69.3 | 4.1417 | 1.8638 | 2.0709 | 0 | 0 | 17.8585 | 0.4961 |

… (9 more rows in the original file)

**Sheet: Cooling**

| Heat rejection and the long hill |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The HT core sits third in the stack, so its air is already warmed by the A/C condenser and the LT radiator. |   |   |   |   |   |   |   |   |
| A. Module heat, new and at end of rated life |   |   |   |   |   |   |   |   |
| Net output, kW | H2 new, kg/h | H2 end of life, kg/h | Heat new, kW | Heat end of life, kW |   |   |   |   |
| 20 | 1.12 | 1.2444 | 13 | 17.1477 |   |   |   |   |
| 40 | 2.27 | 2.5222 | 28 | 36.4066 |   |   |   |   |
| 60 | 3.5 | 3.8889 | 45 | 57.9617 |   |   |   |   |
| 80 | 4.88 | 5.4222 | 67 | 85.0723 |   |   |   |   |
| 100 | 6.38 | 7.0889 | 92 | 115.627 |   |   |   |   |
| 120 | 8.02 | 8.9111 | 120 | 149.701 |   |   |   |   |
| Gross power at a given net output is taken as unchanged (KP-120-IM 3.2), so the extra hydrogen all turns to heat. All of it is put into the HT coolant (assumption A4, on the safe side). |   |   |   |   |   |   |   |   |
| B. Summer hill: 20 mph, open grille, fans full, A/C on (BPHC 4.3.2) |   |   |   |   |   |   |   |   |
| Quantity | As in minutes | Corrected, front stack as drawn | Condenser on roof (O-3) | With aux radiator (O-2) |   |   |   |   |
| Air temperature, °C | 37.7778 | 37.7778 | 37.7778 | 37.7778 |   |   |   |   |
| Heat put into the air ahead of the HT core, kW | 0 | 25 | 14 | 25 |   |   |   |   |
| Air at the HT core face, °C | 37.7778 | 44.6808 | 41.6435 | 44.6808 |   |   |   |   |
| Heat the core can reject at 78 °C, kW | 156.867 | 129.945 | 141.791 | 190.278 |   |   |   |   |
| Heat to reject at 120 kW, new, kW | 120 | 120 | 120 | 120 |   |   |   |   |
| Heat to reject at 120 kW, end of life, kW | 149.701 | 149.701 | 149.701 | 149.701 |   |   |   |   |
| 120 kW held, new | OK | OK | OK | OK |   |   |   |   |
| 120 kW held, end of life | OK | FAIL | FAIL | OK |   |   |   |   |
| Module net output the cooling can hold, end of life, kW | 120 | 108.404 | 115.357 | 120 |   |   |   |   |
| Rest of the climb from the battery, kW | 85.6 | 97.196 | 90.2431 | 85.6 |   |   |   |   |
| Battery energy for one climb, kWh | 12.84 | 14.5794 | 13.5365 | 12.84 |   |   |   |   |
| Share of usable battery energy at end of life | 0.2589 | 0.2939 | 0.2729 | 0.2589 |   |   |   |   |
| Reading: at end of life the cooling pack alone does not hold 120 kW, and it does not need to. The climb lasts 9 minutes and needs about 205 kW, which no layout gets from the module alone. Holding the module to the value in C24 and taking the rest from the battery keeps 20 mph. The auxiliary … |   |   |   |   |   |   |   |   |
| C. Winter: plow in front of the grille (minutes item 3.2) |   |   |   |   |   |   |   |   |
| Case | Air, °F | Core K, kW/K | Air flow, kg/s | Core can reject, kW | Module net output | Heat at end of life, kW | Margin, kW | Result |
| 15 mph, plow raised, 34 °F, highest power in log | 34 | 2.1 | 1.9 | 146.085 | 95.2 | 108.294 | 37.7912 | OK |
| 30 mph, plow raised, 34 °F, highest power in log | 34 | 2.4 | 2.2 | 169.352 | 95.2 | 108.294 | 61.0576 | OK |
| 15 mph, plow in float, 34 °F, highest power in log | 34 | 2.55 | 2.3 | 180.637 | 95.2 | 108.294 | 72.3434 | OK |
| 15 mph, plow raised, 20 °F, rated output | 20 | 2.1 | 1.9 | 162.419 | 120 | 149.701 | 12.7179 | OK |
| 15 mph, plow raised, 34 °F, rated output | 34 | 2.1 | 1.9 | 146.085 | 120 | 149.701 | -3.6155 | FAIL |
| Share of the tested core rating needed, first case |   |   |   | 0.7413 |   |   |   |   |
| A/C condenser is off below 40 °F. The last case never occurs in the storm log (highest segment 95 kW, 10 minutes); the battery would cover it. The duct test used a clean blade: packed snow on the grille is not in the data, and the share above shows how much blockage the truck can stand. |   |   |   |   |   |   |   |   |
| D. Battery through a full paving day at 100 °F, module at end of life (truck 44 log) |   |   |   |   |   |   |   |   |
| Module limit when moving at 20 mph or more, kW | 108.404 |   |   |   |   |   |   |   |
| Module limit when standing or slower, kW | 91.651 |   |   |   |   |   |   |   |
| Battery energy held ready, kWh (of usable) | 44.64 |   |   |   |   |   |   |   |
| Lowest battery energy in the day, kWh of usable | 29.4765 |   |   |   |   |   |   |   |
| Highest battery discharge, kW (180 kW continuous allowed) | 97.196 |   |   |   |   |   |   |   |
| Result | OK |   |   |   |   |   |   |   |
| Activity | Start | Minutes | Average mph | HV bus, kW | Module net, kW | Battery, kW (+ = out) | Battery energy at end, kWh |   |
| Load at asphalt plant silo, queue | 08/12 06:30 | 12 | 0 | 14 | 14 | 0 | 44.64 |   |
| Loaded, level and rolling | 08/12 06:42 | 14 | 35.6 | 98.2 | 98.2 | 0 | 44.64 |   |
| Loaded, long hill, 6 percent | 08/12 06:56 | 9 | 20 | 204.9 | 108.404 | 96.496 | 30.1656 |   |
| Loaded, descent and town streets | 08/12 07:05 | 6 | 26 | 35.4 | 108.404 | -73.004 | 37.466 |   |
| Unload to paver | 08/12 07:11 | 13 | 2 | 20.5 | 53.6108 | -33.1108 | 44.64 |   |
| Empty return | 08/12 07:24 | 23 | 37.6 | 51.7 | 51.7 | 0 | 44.64 |   |
| Load at asphalt plant silo, queue | 08/12 07:47 | 14 | 0 | 14 | 14 | 0 | 44.64 |   |
| Loaded, level and rolling | 08/12 08:01 | 13 | 34.2 | 111.1 | 108.404 | 2.696 | 44.0559 |   |
| Loaded, long hill, 6 percent | 08/12 08:14 | 9 | 20 | 205.6 | 108.404 | 97.196 | 29.4765 |   |
| Loaded, descent and town streets | 08/12 08:23 | 9 | 24.9 | 31.8 | 108.404 | -76.604 | 40.967 |   |
| Unload to paver | 08/12 08:32 | 9 | 2 | 20.8 | 45.2864 | -24.4864 | 44.64 |   |
| Empty return | 08/12 08:41 | 23 | 32.4 | 51.6 | 51.6 | 0 | 44.64 |   |
| Load at asphalt plant silo, queue | 08/12 09:04 | 15 | 0 | 14 | 14 | 0 | 44.64 |   |
| Loaded, level and rolling | 08/12 09:19 | 10 | 39.4 | 99.3 | 99.3 | 0 | 44.64 |   |
| Loaded, long hill, 6 percent | 08/12 09:29 | 9 | 20 | 199.8 | 108.404 | 91.396 | 30.9306 |   |
| Loaded, descent and town streets | 08/12 09:38 | 9 | 29.3 | 40.4 | 108.404 | -68.004 | 41.1312 |   |
| Unload to paver | 08/12 09:47 | 10 | 2 | 22.4 | 43.4529 | -21.0529 | 44.64 |   |

… (31 more rows in the original file)

**Sheet: Isolation**

| High voltage isolation of the complete vehicle |   |   |   |   |
|---|---|---|---|---|
| The bus sees every component in parallel. The minutes compared each one with 500 ohms per volt on its own. |   |   |   |   |
| Component | Insulation to chassis, kΩ | Ohms per volt alone | 1 / R, per MΩ |   |
| Traction battery, all strings | 7500 | 9920.63 | 0.1333 |   |
| Traction inverter and motor, forward drive axle | 6000 | 7936.51 | 0.1667 |   |
| Traction inverter and motor, rear drive axle | 6000 | 7936.51 | 0.1667 |   |
| ePTO inverter and motor | 5000 | 6613.76 | 0.2 |   |
| Cabin PTC heater | 4000 | 5291.01 | 0.25 |   |
| A/C compressor | 6800 | 8994.71 | 0.1471 |   |
| Brake air compressor | 8200 | 10846.6 | 0.122 |   |
| HV to 24 V converter | 10000 | 13227.5 | 0.1 |   |
| HV junction box, cables, connectors | 12000 | 15873 | 0.0833 |   |
| FC module air compressor and converter electronics | 9000 | 11904.8 | 0.1111 |   |
| All components except the stack, in parallel | 675.62 | 893.678 |   |   |
| Complete vehicle | Standard hoses, cartridge at 5.0 | Standard hoses, at C1 limit | C1 hoses, running at C1 limit | C1 hoses, after long standing |
| Coolant conductivity, µS/cm | 5 | 2.5 | 2.5 | 5.5 |
| Insulating hose length, each, mm | 600 | 600 | 1500 | 1500 |
| Stack to chassis through coolant, kΩ | 420 | 840 | 2100 | 954.545 |
| Stack path alone, ohms per volt | 555.556 | 1111.11 | 2777.78 | 1262.63 |
| Complete vehicle, kΩ | 258.995 | 374.448 | 511.166 | 395.61 |
| Complete vehicle, ohms per volt | 342.586 | 495.302 | 676.145 | 523.294 |
| Against 500 ohms per volt (BPHC 5.2) | FAIL | FAIL | OK | OK |
| Stack path needed for 500 ohms per volt, kΩ | 858.088 |   |   |   |
| Highest conductivity that passes with standard hoses, µS/cm | 2.4473 |   |   |   |
| Highest conductivity that passes with C1 hoses, µS/cm | 6.1183 |   |   |   |
| Shortest hose that passes at C1 limit plus standing rise, mm | 1348.42 |   |   |   |
| KP-120-IM 4.2 gives the resistance "for the standard 600 mm insulating hose lengths". I have scaled it with length, which is how a column of liquid behaves; Kestrel Point has to confirm it. Component values are the suppliers' end-of-life minimums. |   |   |   |   |
| The isolated converter (O-6) removes the stack path altogether but takes 26 weeks (after the November 13 delivery), adds 190 lb near the front and costs \$14,500 per truck. Keep it in mind for the fourteen option trucks. |   |   |   |   |

**Sheet: Start\_stop**

| Cold start and shut-down |   |   |   |
|---|---|---|---|
| Nights at 0 °F outdoors, operators pulling the master disconnect (BPHC 5.1, rule 14). |   |   |   |
| A. Cold start: can the truck take the 24 kW the module insists on? |   |   |   |
| Quantity | 0 °F soak | -10 °F soak | 0 °F, mats plugged in |
| Cell temperature, °C | -17.7778 | -23.3333 | 10 |
| Battery will accept, kW (at 70 % charge) | 5.4444 | 2 | 90 |
| Cabin heater, kW | 7.5 | 7.5 | 7.5 |
| Battery plus heater, kW | 12.9444 | 9.5 | 97.5 |
| Takes 24 kW without further action | FAIL | FAIL | OK |
| ePTO circulating oil, kW | 15 | 15 | 15 |
| With ePTO, kW | 27.9444 | 24.5 | 112.5 |
| Takes 24 kW with ePTO commanded on | OK, 3.9 kW spare | OK, 0.5 kW spare | OK, 88.5 kW spare |
| If the bus cannot take 24 kW the start is aborted; three aborts in a row need a service reset. Battery acceptance falls further above 70 percent charge, so the truck should also park below that. Mats hold the cells at 10 °C only if plugged in for the whole soak. |   |   |   |
| B. Shut-down: does the dry-down finish? |   |   |   |
| Quantity | As shipped | C1 proposal |   |
| HV stays on after key-off, s | 8 | 300 |   |
| Dry-down needs at or below 5 °C, s | 240 | 240 |   |
| Dry-down completes (winter) | FAIL | OK |   |
| Normal stop completes above 5 °C (needs 30 s) | FAIL | OK |   |
| 24 V after the operator opens the disconnect | FAIL: lost at once | OK: held until dry-down ends, 5 min at most |   |
| Battery energy for one dry-down, kWh | 0.4 | 0.4 |   |
| The warranty covers three wet freezes in the life of the stack. As shipped, with the disconnect pulled every night, the trucks could use these up in the first three freezing nights. FC\_PurgeState is sent only to the service tool today, so nobody would see it happen. |   |   |   |
| C. Plow strike |   |   |   |
| Measured peak / module limit, longitudinal | 0.56 | OK |   |

**Sheet: Clearances**

| Space, height, vent and tank temperature |   |   |   |   |   |
|---|---|---|---|---|---|
| Layouts as drawn at rev C and Layout C1. |   |   |   |   |   |
| Check | A | B | C | C1 | Note |
| Top of cylinders above ground, in | 133 | 111.5 | 133 | 111.5 |   |
| Vent outlet height, in | 113.5 | 113.5 | 114 | 130 | GA rev C; C1 proposed |
| Highest point of the upfit, in | 133 | 119 | 133 | 130 | Cab roof 118, cab shield 119 |
| Height limit 150 in | OK | OK | OK | OK |   |
| Vent outlet x, in | 102 | 102 | 102 | 97 |   |
| Cab shield covers x from | 95 | 95 | 95 | none | to the headboard; underside at 116 in |
| Steel above the vent outlet, gap in | 2.5 | 2.5 | 2 | open sky |   |
| Vent outlet is in free air | FAIL | FAIL | FAIL | OK |   |
| Headboard to cylinder column, in | 6 | 6 | 6 | 10.5 | 4 in is the moving-part minimum only |
| 4 in clearance | OK | OK | OK | OK |   |
| Hinge x, in (277 at most) | 269 | 269 | 269 | 273.5 |   |
| Hinge within limit | OK | OK | OK | OK |   |
| Rear end of battery x, in (168 at most) | 137 | 137 | 137 | 168 | C1 uses all of the space: no clearance in hand |
| Battery ahead of the tire line | OK | OK | OK | OK |   |
| Right rail cylinder, outer face from centreline, in | none | 40.5 | none | none | Wing needs 36 in or less, x 70 to 165, 14 to 44 in above ground |
| Wing cycle space clear | OK | FAIL | OK | OK | Layout B: cylinder is 4.5 in too far out, over x 78 to 165 |
| Cylinder surface facing a steel headboard full of 325 °F mix (screening estimate, steady state) |   |   |   |   |   |
| Headboard outer face, °C (assumption A5; mix is 163 °C) | 140 |   |   |   |   |
| Air in the gap, °C (assumption A5) | 50 |   |   |   |   |
| Still-air film coefficient, W/m²K (assumption A5) | 6 |   |   |   |   |
| Emissivity times view factor (assumption A5) | 0.8 |   |   |   |   |
| Heat shield: mineral wool thickness, mm | 25 |   |   |   |   |
| Mineral wool conductivity, W/mK | 0.045 |   |   |   |   |
| Facing surface with no shield, °C: trial 1 | 90 |   |   |   |   |
| trial 2 | 109.927 |   |   |   |   |
| trial 3 | 109.015 |   |   |   |   |
| trial 4 | 109.013 |   |   |   |   |
| trial 5 | 109.013 |   |   |   |   |
| trial 6 | 109.013 |   |   |   |   |
| trial 7 | 109.013 |   |   |   |   |
| Facing cylinder surface, no shield, °C | 109.013 | FAIL |   |   |   |
| Cylinder side of heat shield, °C | 60.9459 | OK |   |   |   |
| Cylinder limit is 85 °C at any point, even briefly; the relief device opens at 110 ± 5 °C and empties the tank. The no-shield figure is a long-standing limit, not a forecast for a 40-minute haul. It is close enough to both limits to design it out and then measure it. |   |   |   |   |   |

… (3 more sheets in the original file: Network, Schedule, Assumptions)

## 64FC\_Layout\_C1\_side\_view.pdf

[Open the file](output/64FC_Layout_C1_side_view.pdf) · PDF, 57 KB

```
COOLING PACK
(no change)
KP-120 MODULE
46.9 x 28.3 side view
keep 60 mm clear above
PLOW (RAISED)
CG
WING CYCLE
SPACE, RH SIDE,
14 to 44 high
TRACTION BATTERY, LH RAIL
CL x 143 (was 112)
1
2
3
4
5
DUMP BODY DB-13S WITHOUT CAB SHIELD (O-5)
load centre x 201.5
F
215 WHEELBASE
TANDEM CL
66 BACK OF CAB
69 TOWER FRONT
80
118 BATTERY FRONT
123.5 HEADBOARD FRONT FACE (+/- 0.5)
22
50
150
54
156 BODY
40
26
168 TIRE LINE, NOTHING AFT
HINGE x 273.5, 52 high
(x limit 277)
22
10.5 CYL. ENVELOPE TO HEADBOARD
8.5 OPEN AIR
97 VENT
118 CAB
130 VENT OUTLET = OVERALL HEIGHT
43 FRAME TOP
57 FLOOR
105
64.5
150 HEIGHT LIMIT (BPHC 3.2); SHED DOORS 154
48
47
TPRD VENT RISER, ONE OUTLET, STRAIGHT UP, VEHICLE CL. Open sky above.
VENTED GUARD, x 69 to 113, z 114 to 117, fixed to tower (150 lb max)
INSULATED HEAT SHIELD x 113.5 to 115, z 47 to 112, fixed to tower
RAISED AIR INTAKE, RH COWL,
FILTER KP-AF-22 (position by N. Huang)
DISCONNECT
WITH TIMED
HOLD, LH
FUEL RECEPTACLE (F) AND VALVE PANEL, LH
EXHAUST, 3 deg fall
LAYOUT C1   SIDE VIEW FROM LEFT
Recommended for Gate 2. Five TC-325 cylinders (36.0 kg usable), three and two. Red: new parts. Changes against Layout C are listed below.
CHANGES FROM LAYOUT C, 64FC-GA-004 REV C
Item
Rev C
C1
Cylinders, front / rear column
4 / 1
3 / 2
Top of cylinders
133
111.5
Auxiliary radiator (O-2)
behind tower
removed
Cab shield (O-5)
x 95 to 119
removed; guard on tower
Headboard x
119
123.5
Hinge x
269
273.5
Battery CL x (O-4)
112
143
Tower base front x
66
69 (3 in clear of cab)
Vent outlet x / height
102 / 114
97 / 130
Headboard heat shield
none
x 113.5 to 115
Coolant insulating hoses
600 mm
1,500 mm
CALCULATED AXLE LOADS, lb (Mass tab)
Condition
Front
Tandem
Winter, full salt, plow raised
19,644
36,352
Summer, 28,000 lb hot mix
16,309
39,686
Rating
20,000
40,000
Smallest margin
356
314
Includes 270 lb for guard, heat shield, hoses, vent, intake
and battery mats. These are estimates; hold them.
Loads are calculated, not weighed. Each inch the headboard
moves aft: front axle -133 (winter), tandem +151 (summer).
NOTES
1. Inches. x from front axle CL, positive to rear; heights from ground at rated load.
2. Cylinders lie across the frame, 90 long, centred. Centres 57.75, 79.25 and 100.75 high.
3. Nothing on the right rail from x 70 to 165, 14 to 44 high: wing space.
4. Battery 18 to 42 high, 17 to 44 left of CL. No clearance in hand to the tire line:
    check it on glider 0007.
5. Guard, intake, exhaust, disconnect and receptacle positions are proposals.
6. Hydrogen sensors (triangles): hood high point, under guard, valve panel.
7. Keep 4 in clear ahead of the headboard, body down.
8. To confirm: cylinder stack and vent (Tamarack), battery position (Allagash).
9. Release no tower or subframe steel until the Compact rules on June 10
    and glider 0007 has been weighed at each wheel.
64FC PILOT TRUCK
Layout C1 side view
For: Gate 2, May 21, 2026
Date: May 18, 2026
Base drawing: 64FC-GA-004 rev C
Drawn: W. Daniels   Checked: ______
SCALE 1:30 ON 17 x 11 SHEET
PRELIMINARY. For layout start only,
not for manufacture.
0
30
60
in
```
