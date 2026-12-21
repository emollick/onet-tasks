# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SR20\_RevC\_review\_memo.docx

[Open the file](output/SR20_RevC_review_memo.docx) · Word document, 101 KB

**To:** Change Board, for the meeting on Tuesday, April 28, 2026  
**From:** Solar systems engineer \[name to be added\]  
**Copy:** Denise Dominguez  
**Date:** April 23, 2026  
**With this memo:** SR20_RevC_review_workbook.xlsx (wording for Rev D, settings, calculations, cost)

#### Recommendation

Do not build Rev C. It would hold water on the roof in winter and could freeze, it would never fill the arrays at any of the three buildings, and at Irvington its pump cannot reach the roof at all. The changes below fix this and meet seven of the eight design objectives, once one small cutout switch is priced and added (last section). The objective that gives is our own cost allowance: the changes come to **\$14,782, which is \$782 over the \$14,000**.

**I ask the Board to:**

1.  Approve the Rev D changes in the workbook, for all three buildings.

2.  Approve \$14,782, which is \$782 over the allowance.

3.  Keep plain water in the loop. Turn down the antifreeze conversion.

4.  Release all orders on Wednesday, April 29. Fishers has only two days to spare.

#### What each building gets

|                                                      | **Fishers**         | **Irvington**            | **Greenwood**       |
|------------------------------------------------------|---------------------|--------------------------|---------------------|
| Collectors                                           | 20 Tamarack TS-410H | 18 Calder Ridge CR-40S   | 20 Tamarack TS-410H |
| Reservoir                                            | On the skid         | In room 612, sixth floor | On the skid         |
| Share of hot water energy from solar (contract: 50%) | 51.0%               | 52.4%                    | 51.0%               |
| Pump electricity, share of solar (limit 1.5%)        | 1.23%               | 1.15%                    | 1.39%               |
| Truck out                                            | June 10             | July 15                  | June 10             |
| Date needed                                          | June 12             | July 24                  | June 26             |

The skid is the same at all three, with one part number: a pump without a flow check, a bigger heat exchanger (DW-50) and a sealed 100-gallon stainless reservoir (RS-100S). Field pipe is 1-1/2 inch everywhere instead of 2 inch. At Irvington the reservoir ships loose.

#### Why these changes

**The collector in Rev C does not drain.** The NX-380M is one long tube laid in 16 level passes, and level tube holds water. Our own rig test shows it. The report passed the last three runs, but the logger shows 3 gallons stayed in the eight collectors after every run. That is exactly what their tubes hold. Runs 5 and 6 read 100% only because 3 gallons had been added to make up for it. On January 20, after a week down to −2 °F, flow was low for 20 minutes and then recovered, which looks like ice melting. The maker’s Danish systems that have had no freeze claims all run antifreeze. Both new collectors have straight vertical tubes that empty by gravity.

**Two check valves hold the supply pipe full.** One is drawn on the skid (CV-1). The other is inside the stock EC-46 pump. Both go. The roof air vent goes too, because it can freeze or leak air. Roof pipe and collectors will slope 1/4 inch per foot, not 1/8.

(picture)

*Figure 1. Water that stayed outdoors after each rig run (TR-0317), worked out from the logger and the tube and pipe volumes.*

**Rev C would not get water over the roof and keep it there.** It runs the pump at full speed for 90 seconds and then drops to 45%. The loop is about half full at best by then, and at 45% the pump can lift water 9 feet. The arrays are 23 to 64 feet up. The new setting is five minutes at full speed, then 80% (85% at Greenwood).

**The reservoir has to be sealed.** Water falling back down the return pipe helps the pump, but only while that pipe stays full. With the open vent in Rev C, the column breaks once the water gets hot: above about 100 °F at Fishers. Sealing the reservoir keeps it whole up to the 180 °F tank limit. The relief valve drops from 30 to 15 psi to match the new reservoir and moves to the top of it.

**Irvington needs its reservoir upstairs.** From the skid, the lift is 64 feet and the pump stops at 46. A bigger pump would cost \$8,260, need its own skid and use more than twice the electricity limit. A reservoir in room 612 cuts the lift to 15 feet. The elevator machine room has more space, but the elevator code keeps other equipment out of it. A tank there would also sit higher than the roof pipe, so the pipe would not drain. The stair head has the same problem and is not heated.

**The solar figures in Rev C were about six points too high.** The worksheet applied the collector’s rating to the wrong area. The 60.5 / 58.5 / 60.5% in the spec should read about 54 / 52 / 54%. If Larkfield has seen the old figures, we should correct them before handover, because they check our worksheet. Irvington’s roof takes only 20 collectors. Twenty TS-410H would give 49.3% there, just short, so Irvington needs the better CR-40S.

**Sitting in full sun.** Dry collectors reach 360 to 400 °F. The rubber hose couplings are good for 275 °F, so they become metal unions. A new control lockout stops cold water going onto hot plates after a power cut.

#### Cost against the allowance

| **Change, three systems**                                            | **Cost**     |
|----------------------------------------------------------------------|--------------|
| Collectors: TS-410H at Fishers and Greenwood, 18 CR-40S at Irvington | \$6,392      |
| Heat exchanger DW-50                                                 | \$1,785      |
| Sealed stainless reservoir and 15 psi relief valve                   | \$2,241      |
| Metal couplings                                                      | \$493        |
| Irvington remote reservoir kit, including \$2,100 one-time           | \$3,340      |
| Controller firmware, one-time                                        | \$900        |
| Saved: pump without flow check, CV-1 and air vent deleted            | −\$369       |
| **Total**                                                            | **\$14,782** |
| Allowance                                                            | \$14,000     |
| **Over**                                                             | **\$782**    |

**Why cost is the one to give.** It is our own number and the Board can change it. The others are promises to Larkfield or protect the building. I tried these ways to get under \$14,000:

- **Cheaper collectors at Irvington** save \$1,635, but miss 50%. Larkfield would keep \$7,140.

- **A smaller heat exchanger** (DW-30) saves \$1,080, but Fishers and Greenwood both land just under 50%. Larkfield would keep \$13,820.

- **No firmware** saves \$900, but a restart on a hot day could damage collectors, and a failed sensor could freeze the roof pipe.

- **The cheapest build that could meet the rest** costs \$14,656. It is still over, and Fishers and Greenwood would clear 50% by only 0.2 to 0.3 points.

#### Edward’s question: should we use antifreeze?

**No. Edward is right that something in the pipe design froze those two buildings, but it was the pump, not the water.**

Kokomo and Muncie each ran four winters on water without trouble. Each then got a new pump off the supply-house shelf in fall 2024, and each froze that January. The repairs cost us \$14,650. The stock EC-46 has a spring flow check inside, and the pumps we ship do not. The check holds the supply pipe full after every stop. Both splits were in the supply pipe where it crosses the roof. The other 29 systems have the same water and our original pumps, and none has frozen. The rig shows the same thing: its check valve held 4.4 gallons, the full contents of the supply pipe. Reading the labels on those two pumps will confirm it.

Antifreeze would bring its own trouble. At 30 to 40% it turns to slush well above −22 °F. It breaks down in collectors this hot, so it needs yearly checks, and the heat dump that protects it needs power. Our objectives rule out both. It would cost \$7,530 and make Fishers late.

**What Edward should do now:** read the pump label on all 31 SR-12s, starting with Kokomo and Muncie. Change any stock EC-46 to an EC-46-NC before next winter, and clear stock pumps from the vans. Rev C would have repeated the mistake, because it names the stock pump and the service parts list is copied from it. Rev D puts “EC-46-NC only” on the pump, the nameplate and the parts list.

#### What should stay

Plain water, 20 gallons a minute, the EC-46 pump in cast iron, the double-wall exchanger, the 180 °F tank limit and the mixing valve all stay. I do not recommend the ASME-stamped reservoir, the stainless pump, the galvanized frame or, for the pilot, the gauge glass guard.

#### What could still go wrong

- **Fishers is tight.** The reservoir takes five weeks and leaves two days. Each late week costs \$1,850. Charles should place that order first.

- **Fishers and Greenwood clear 50% by one point.** The result comes from fixed worksheet inputs, so it should hold if we build what is drawn. A 21st collector at either would add about 1.5 points for about \$830. I do not think it is needed.

- **One freeze gap is left.** If a controller output sticks on, the pump would run through a cold night. A warm tank covers one night at −22 °F, not two. A separate 40 °F cutout switch closes the gap. It is not on the price list or in the total, so Charles needs to price it before Rev D is released.

- **Larkfield must agree to room 612**: 3 by 3 feet of floor, the drain, and their engineer’s word on the slab. Our load is about 94 lb per square foot against a limit of 125.

- **The contractor must hear about the pipe size** before buying. Two-inch pipe at Greenwood holds more water than the reservoir has room for.

## SR20\_RevC\_review\_workbook.xlsx

[Open the file](output/SR20_RevC_review_workbook.xlsx) · Excel workbook, 134 KB

**Sheet: Read me**

| SunReturn 20 pilot: Rev C review workbook |   |   |
|---|---|---|
| Goes with the memo to the Change Board, 23 April 2026. For Fishers, Irvington and Greenwood. |   |   |
| Sheet | What is on it | Mostly for |
| Scorecard | Rev C and Rev D against the eight objectives | Board |
| Change list | Each paragraph to change: new wording and reason | Denise, Maxine |
| P&amp;ID changes | What to redraw on P-0412-01 | Charles, Maxine |
| Keep as is | What was questioned and should stay, and why | Board, Edward |
| Build &amp; settings | Collectors, equipment, pipe, speeds, control settings and fill for each building | Hiroshi, Donald |
| Cost | Roll-up, options tested, items turned down | Board, Charles |
| Ship dates | Parts, truck dates, days in hand | Charles |
| Rev D App A-B | New appendix tables to paste | Maxine |
| Assumptions &amp; open | What I assumed, what is still open, who closes it | All |
| Inputs | Every number the calculations use, with its source | Hiroshi, Denise |
| f-chart | Solar fraction, month by month | Hiroshi, Denise |
| Collector options | Solar fraction for each collector and exchanger tried | Hiroshi, Denise |
| Reservoir | Volume, fill level, pipe size, floor load | Hiroshi, Denise |
| Head &amp; pump | Head, speed, pump electricity, fill time, Rev C check | Hiroshi, Denise |
| Siphon &amp; pressure | Why the reservoir is sealed; relief valve and pressure | Hiroshi, Denise |
| Controls | Start, stop, lockout and low limit worked out | Hiroshi |
| TR-0317 re-read | Where the water went in the rig test | Hiroshi, Edward |
| TR-0317 log | Logger data behind it | Hiroshi |
| Yellow cell | An input. Change it on Inputs and everything follows, except text in the Change list and memo. |   |
| Green cell | A result or setting carried into the build, or wording to paste. |   |
| Units | US units. The f-chart runs in SI inside, as ES-0412-F does. |   |

**Sheet: Scorecard**

| Rev C and Rev D against the eight objectives |   |   |   |   |
|---|---|---|---|---|
| Figures are linked to the calculation sheets. |   |   |   |   |
| Objective | Rev C as written | Rev C | Rev D as proposed | Rev D |
| DO-1 Survive freezing | Fails. NX-380M keeps about 1.4 L in every collector. CV-1 and the flow check in the stock pump each hold the supply line full across the roof. | Fail | Everything in unheated space drains by gravity through open pipe. No valve in the way that can fail. A failed sensor is caught by the T3 limit. One gap: a controller output stuck on for more than a night at -22 °F. A hard-wired cutout closes it and needs a price. | Met\* |
| DO-2 Solar fraction 50% | Claimed 60.5 / 58.5 / 60.5%. On the right basis 54.3% / 52.4% / 54.2%, and only if 20 gpm ran, which it would not. | Not shown | Fishers 51.0%, Irvington 52.4%, Greenwood 51.0% | Met |
| DO-3 Pumps 1.5% of solar | Not worth scoring: the pump setting does not give the flow. | n/a | Fishers 1.23%, Irvington 1.15%, Greenwood 1.39% | Met |
| DO-4 20 gpm at every start | Fails at all three. 90 s does not fill the loop, 45% speed cannot lift to any array, Irvington is out of reach at any speed. With an open vent the return breaks on a hot tank. | Fail | Sealed reservoir keeps the return full up to a 180 °F tank. 5 min at 100%, then 80 / 80 / 85%. Flow builds to 20 gpm once the loop is full, in about 3 min. | Met |
| DO-5 One skid | One skid, but it cannot serve Irvington. | Fail | One part number. Irvington reservoir ships loose. | Met |
| DO-6 \$14,000 | Nothing spent. | n/a | \$14,782. Over by \$782. | NOT MET |
| DO-7 Ship dates | Parts would make the dates. | Met | Fishers 10 Jun (2 days in hand), Greenwood 10 Jun (16), Irvington 15 Jul (9). | Met |
| DO-8 Sit in full sun, restart | Fails. EPDM hose is good for 275 °F; a dry NX-380M reaches 394 °F. A restart puts water on hot plates. | Fail | Metal couplings, mineral fiber near the array, no start above 220 °F, 15 psig relief on the reservoir. | Met |
| \* See Controls (last block) and Assumptions &amp; open, item 1. |   |   |   |   |

**Sheet: Change list**

| Changes to ES-0412 Rev C, ready for Rev D |   |   |   |   |   |
|---|---|---|---|---|---|
| One row per paragraph. Column C is the full new paragraph to paste in. Paragraphs not listed here stay as they are; the ones people have asked about are on Keep as is. |   |   |   |   |   |
| Para. | Rev C says | Rev D wording | Reason | Objective | Price item |
| Rev table | Rev C is the last row. | D \| \[date of issue\] \| \[by\] \| Collectors changed to vertical-riser types, by site. Sealed reservoir with 15 psig relief. P-1 without flow check. CV-1 and AV-1 deleted. DW-50. Field pipe 1-1/2 in. Irvington reservoir in room 612. Start, stop and speed settings revised. Lockouts added. | Record of change. |   |   |
| 1.2 | The skid carries the reservoir, pumps, HX-1, controls, strainer, flow meter and valves. | The skid carries the reservoir, collector loop pump P-1, heat exchanger HX-1, storage pump P-2, controls, strainer, flow meter and valves. See drawing P-0412-01. At Irvington the reservoir ships loose and the skid position is closed with the blanking spool. The skid part number does not change. | Lets Irvington use the same skid. | DO-4, DO-5 | C-15 |
| 1.3 | When P-1 stops, water leaves the collectors and outdoor pipe by gravity. | The system is a drainback system. When P-1 stops, all water leaves the collectors and all pipe in unheated space by gravity, through open pipe, and collects in the reservoir. No check valve, flow check, automatic valve or air vent may be fitted anywhere in the collector loop, at build or in service. | States the one rule the SR-12 failures and TR-0317 both point to. | DO-1 |   |
| 2.5 | Loop fluid: potable water, no additives. No expansion tank. | Loop fluid: potable water, no additives. Do not add antifreeze. No expansion tank is fitted. The sealed air space in the reservoir takes up expansion. | Water stays. The wording now says the reservoir is sealed and tells Service not to add antifreeze. | DO-1, DO-8 |   |
| 3.1 | Nordhavn NX-380M. Quantity: 20. | Collector, by site. Fishers: 20 Tamarack TS-410H. Irvington: 18 Calder Ridge CR-40S. Greenwood: 20 Tamarack TS-410H. Do not substitute a collector with a serpentine or horizontal absorber tube. | NX-380M is one tube in 16 level passes and does not drain (TR-0317 run 4: 3.0 gal left in 8 collectors). Both replacements have vertical risers. Irvington has too little roof for TS-410H to reach 50%. | DO-1, DO-2 | C-01, C-02, C-03 |
| 3.2 | 4 banks of 5. | Banks: equal size, parallel piped, reverse return. Fishers and Greenwood: 4 banks of 5. Irvington: 3 banks of 6. | 18 collectors in banks inside the CR-40S limit of 4 to 6. | DO-2 |   |
| 3.3 | EPDM hose coupling, 1 in, two clamps. | Collector to collector: 1 in brass union with metal seat. No rubber or plastic in any joint within 10 ft of a collector. | EPDM is good for 275 °F short term. Dry collectors reach 362 °F (TS-410H) and 401 °F (CR-40S). The union is good to 500 °F. | DO-8 | C-13 |
| 3.4 | No less than 1/8 in per ft. | Pitch each bank and its headers no less than 1/4 in per ft, down to the supply connection, and all outdoor headers no less than 1/4 in per ft toward the skid. Shim level mounts to suit. Supply enters each bank at its low bottom corner. Return leaves at the opposite top corner. | 1/4 in per ft is what the rig and the SR-12s drained on. 1/8 in leaves no room for settlement or a sagging hanger. | DO-1 |   |
| 3.5 | Fit automatic air vent AV-1 with isolation cock at the highest point. | Fit a plug at the highest point of the return header. Do not fit an air vent. | Air comes and goes through the reservoir. A vent on the roof holds water that can freeze, and lets the sealed air out or outside air in, which breaks the return column. | DO-1, DO-4 | C-12 |
| 3.6 | T1 in a well at the outlet of the last collector in bank 1. | Collector sensor T1: in a well at the outlet of the last collector in bank 1. Sensor, lead and connector within 1 ft of the collector to be rated 425 °F or more. | Place is right. T1 now also drives the lockout, so it has to survive a dry collector (401 °F). | DO-8 |   |
| 4.1 | RS-80V, 80 gal, carbon steel, open vent. | Reservoir R-1: RS-100S, 100 gal, 304 stainless, sealed. Maximum working pressure 15 psig. No open vent. One vent plug at the top, opened only to fill or drain. | An open vent breaks the return column on a hot tank (see Siphon &amp; pressure), boils off water and feeds air to bare steel. Greenwood also needs more than 80 gal. | DO-4, DO-1 | C-06 |
| 4.2 | Reservoir size is worked out in Appendix B. | Reservoir size is worked out for each site in Appendix B. Do not change collector count, pipe size or pipe length without working it again. | Rev C took all sites as similar to Fishers. Greenwood is not. | DO-4 |   |
| 4.3 | Fill level = running minimum plus drained volume. | Fill at the gauge glass with the system stopped and drained and the water between 50 and 80 °F. Fill level = running minimum plus drained volume. Fishers 59 gal. Irvington 44 gal. Greenwood 71 gal. Mark the level on the glass. Then close the vent plug. | Method is right. The figures now fit each site. | DO-4 |   |
| 4.5 (new) | Not in Rev C. | Irvington: stand the reservoir in room 612, sixth floor, on its 30 x 30 in stand over a 36 x 36 in bearing plate. Connect the return to the top, into the air space. Run the 1-1/2 in down leg from the outlet to the skid suction. Keep all pipe from the array above the reservoir water level until it … | From the skid the lift is 64 ft and EC-46 stops at 46 ft. From room 612 it is 15 ft. EMR-1 is an elevator machine room: the elevator code keeps other equipment and pipe out, and a tank on that floor sits above the roof pipe, so the pipe would not drain. ST-2 has the same level problem and is … | DO-1, DO-4, DO-5 | C-15 |
| 5.1 | P-1: Halvorsen EC-46, stock order code. | P-1: Halvorsen EC-46-NC, factory built without flow check. The -NC is part of the order code. Do not fit stock EC-46, at build or as a service part. | Stock EC-46 has a spring flow check in the discharge port. It holds the supply line full after every stop. This is what split the two SR-12s. | DO-1 | C-09 |
| 5.2 | 100% for 90 s, then 45%. | P-1 runs at 100% speed for 300 seconds at each start, then drops to low speed until it stops. Low speed: Fishers 80%, Irvington 80%, Greenwood 85%. At commissioning, with the loop full and warm, trim low speed until FM reads 20 to 21 gpm. | Fill takes up to 3 min, and 90 s does not do it. At 45% the pump can lift 9 ft against 15 to 32 ft, and would pass about 11 gpm on a full loop. 45% came from a rig with 8 collectors. | DO-3, DO-4 |   |
| 5.3 | 18 ft at 20 gpm. Static lift is left out because the return balances it. | Head for the full, running loop at 20 gpm with 1-1/2 in pipe, DW-50 and 60 °F water: Fishers 15 ft, Irvington 16 ft, Greenwood 21 ft. Static lift is left out only while the return runs full. That needs the sealed reservoir (4.1) and the 1-1/2 in return (8.1). Filling head, including lift (Fishers … | The Rev C statement holds only for a cool tank. With an open vent and 2 in pipe it fails at Fishers once the water passes about 100 °F. | DO-4 |   |
| 5.4 | Fit swing check valve CV-1 in the pump discharge. | Not used. Fit a plain spool. Do not fit a check valve. | CV-1 held 4.4 gal in the rig supply line. It guards against warm water rising at night, but at night there is no water in the pipe to rise. | DO-1 | C-11 |
| 6.1 | Brightwater DW-20, double wall, vented. | HX-1: Brightwater DW-50, double wall, vented. | 0.75 effectiveness against 0.45. Without it Fishers and Greenwood fall under 50%. It also drops 6 ft less head. | DO-2, DO-3 | C-05 |
| 7.1 | DT-4. T1 collector, T2 tank bottom, T3 reservoir. | Controller TC-1: Ostrom DT-4 with the SR-20 firmware release. Sensors T1 collector, T2 tank bottom, T3 reservoir. T3 drives the low limit in 7.7. | T3 is fitted in Rev C but controls nothing. | DO-1, DO-8 | C-16 |
| 7.2 | Start when T1 is 10 °F above T2. | Start P-1 and P-2 when T1 is above T2 by 22 °F (Fishers, Greenwood) or 30 °F (Irvington), and 7.4, 7.6 and 7.7 allow it. | With 10 on and 5 off, starting cools T1 below the stop point and the loop short cycles. See Controls. | DO-4 |   |
| 7.3 | Stop when T1 is 5 °F above T2. Minimum run time: 0. | Stop both when T1 is 2 °F above T2. Minimum run time: 10 minutes. The low limit in 7.7 overrides it. | A 5 °F stop gives up about 11 kW that is still coming in. 10 min covers the fill and lets T1 settle. | DO-2, DO-4 |   |
| 7.4 | High limit 180 °F. Restart at 175 °F when 7.2 is met. | Tank high limit: stop both when T2 reaches 180 °F. Allow restart when T2 falls to 175 °F and 7.2 and 7.6 are met. | Limit stays. After a high-limit stop the collectors are dry and hot, so the restart has to wait for the lockout. | DO-8 | C-16 |
| 7.5 | Loss of power stops both pumps. Controls restart by themselves. | Loss of power stops both pumps and the array drains. Controls restart by themselves once 7.2, 7.6 and 7.7 allow it. | Same reason as 7.4. | DO-8 |   |
| 7.6 (new) | Not in Rev C. | High-temperature lockout: do not start P-1 while T1 is above 220 °F. Release at 210 °F. | Stops water going onto plates at up to 401 °F after an outage or a high-limit stop. Set above the hottest normal start (210 °F). | DO-8 | C-16 |
| 7.7 (new) | Not in Rev C. | Low limit: stop both pumps and hold them off when T3 falls to 40 °F. Manual reset. | If T1 or T2 fails and P-1 runs on a winter night, the loop drains before the water can freeze. | DO-1 | C-16 |
| 7.8 (new) | Not in Rev C. | Flow recovery: on low speed, if T1 is more than 35 °F above T2 for 3 minutes, run P-1 at 100% for 300 seconds, then return to low speed. | If the return column ever breaks, low speed cannot refill the loop. This puts it back with no service call. | DO-4, DO-8 | C-16 |
| 8.1 | 2 in type L copper, all sites. | Supply and return: 1-1/2 in type L copper, all sites. | 2 in holds too much water at Greenwood (needs 103 gal, tank is 100). At Fishers a 2 in return would lose its column when cold. Contractor has not bought pipe yet. Tell them now. | DO-4 | Contractor |
| 8.2 | 95/5 solder. No lead solder. | Solder: 95/5 tin-antimony. No lead solder. Braze all joints within 10 ft of a collector connection. | 95/5 melts at about 450 °F and is rated for far less under pressure. It is fine elsewhere. | DO-8 | Contractor |
| 8.3 | Pitch as 3.4. Support at 8 ft or closer. | Pitch all supply and return pipe in unheated space no less than 1/4 in per ft toward the reservoir, with no sags or traps. Support at 6 ft or closer. Use eccentric reducers, flat side down. Check pitch with a level after insulating. | Attic and roof runs have the height: Fishers needs 11 in of 30, Greenwood 14.5 in of 20. Smaller pipe needs closer hangers. | DO-1 | Contractor |
| 8.4 | 1 in foam up to the collector connections. Aluminum jacket outdoors. | Insulation: 1 in mineral fiber on bank headers and on supply and return within 10 ft of any collector connection. 1 in elastomeric foam elsewhere. Aluminum jacket outdoors. | Foam is good for 220 °F. Pipe next to a dry collector gets hotter. | DO-8 | Contractor |
| 8.5 | No manual valve between reservoir and array may be left closed. Remove handles. | V-1 and V-2 are the only valves allowed between the reservoir and the array. Both full port. Lock them open and remove the handles after commissioning. Before closing either one, stop P-1 and check the gauge glass is back at the fill mark. P-1 must not be run with either one closed. | Either valve, shut with water above it, traps that water. The gauge glass proves the roof is empty first. | DO-1 |   |
| 9.1 | 30 psig, ASME rated, on the P-1 suction header. | PRV-1: 15 psig, ASME rated, 3/4 in, on the top of the reservoir in the air space, with no valve between. Pipe the outlet full size to a floor drain. At Irvington use the drain in room 612. | Reservoir is rated 15 psig. On the suction header the valve can be cut off by V-1 or a blocked strainer, dumps loop water if it sticks open, and at Irvington would sit under about 50 ft of water (21 psi) and never close. | DO-8, DO-4 | C-14 |
| 10.2 | Pressure test skid pipe, less the reservoir, at 125 psig. | Pressure test skid pipe, less the reservoir and PRV-1, at 125 psig for 30 minutes. | Keeps the 15 psig parts out of the test. |   |   |
| 10.3 | Fill reservoir to the top and hold 2 h. | Fill the reservoir to the top and hold for 2 hours. No leaks. Then drain to half, close the vent plug, put 10 psig of air on it, shut off the supply and hold for 30 minutes. No fall in pressure and no bubbles at any fitting above the water line. Never exceed 15 psig. | The reservoir is now sealed. An air leak at the top would undo it and a water test would not show it. | DO-4 |   |
| 10.4 | Run each pump at each speed. Record flow and amps. | Run each pump at each set speed. Record flow and amps on the traveler. Record the P-1 order code from its label: it must read EC-46-NC. With P-1 off, pour 5 gal into the supply connection. It must run back to the reservoir. | Proves at the factory that nothing in the skid blocks the drain path. | DO-1 |   |
| 10.5 | Nameplate: model, serial, fluid, max temperature, max pressure, rating. | Nameplate: model, serial number, electrical rating. Fluid: WATER ONLY, NO ANTIFREEZE. Reservoir maximum 15 psig, 210 °F. P-1: REPLACE ONLY WITH EC-46-NC. Put the same pump label on P-1. | The two SR-12 failures began with a pump bought off the shelf. | DO-1 |   |
| 10.6 | Service parts list is taken from this specification. | Service parts list is taken from this specification, with full order codes, and packed with the skid. Mark P-1 "EC-46-NC only. Stock EC-46 will freeze the roof pipe." | As Rev C stands, the list would send Service to buy the pump that caused the failures. | DO-1 |   |
| 10.7 (new) | Not in Rev C. | Site drain test, before insulating. Start with the loop dry and the reservoir at the fill mark. Run 30 minutes and stop. Within 10 minutes the level must be back within 1 gal of the mark, read with the water at the fill temperature or corrected for it. Do not top up before reading. If it is short, … | TR-0317 allowed 10% to stay behind and topped up between runs. That hid 3 gal. | DO-1 |   |
| App. A | 60.5 / 58.5 / 60.5%. | Replace the table with the one on sheet Rev D App A-B. Reissue worksheet ES-0412-F with these inputs, rows 5 to 8 and 12. Fishers and Greenwood: 20, 3.755, 0.712, 4.900, 0.75. Irvington: 18, 3.760, 0.742, 3.748, 0.75. | Rev C used aperture-area figures on gross area, which overstated the result by about 6 points. Larkfield checks this worksheet at handover. | DO-2 |   |
| App. B | Worked for Fishers. Others taken as similar. | Replace the table with the one on sheet Rev D App A-B. | Worked for each site. | DO-4 |   |

**Sheet: P&amp;ID changes**

| Changes to drawing P-0412-01 Rev C |   |   |   |   |
|---|---|---|---|---|
| Reissue as Rev D together with the specification. |   |   |   |   |
| No. | Where | Change | Reason | Para. |
| 1 | R-1 | Change RS-80V 80 gal carbon steel to RS-100S 100 gal 304 stainless, sealed, 15 psig. Delete VENT. Show one vent plug. | Sealed reservoir | 4.1 |
| 2 | PRV-1 | Delete from the P-1 suction header. Show on top of R-1, in the air space, 15 psig, no valve between, outlet to floor drain. Plug the old tee or remove it. | Protects R-1 and cannot be cut off | 9.1 |
| 3 | P-1 | Change tag to EC-46-NC. Add "no flow check". | Stock pump holds the supply line full | 5.1 |
| 4 | CV-1 | Delete. Show a plain spool. | Same | 5.4 |
| 5 | AV-1 | Delete. Show a plug at the high point. | Freezes; lets air in or out | 3.5 |
| 6 | HX-1 | Change DW-20 to DW-50. Ports and flow directions stay: counterflow is drawn correctly. | Solar fraction | 6.1 |
| 7 | V-1, V-2 | Add "full port, locked open, handle removed". No other valve between R-1 and the array. | Drain path | 8.5 |
| 8 | TC-1, T3 | Add a signal line from T3 to TC-1 and note "low limit 40 °F". | T3 is now used | 7.7 |
| 9 | Roof block | Title by site: "Fishers, Greenwood: 4 banks of 5 TS-410H. Irvington: 3 banks of 6 CR-40S." Change the collector tags. Show supply into the low bottom corner, return from the opposite top corner. | Collectors by site | 3.1, 3.2 |
| 10 | Roof note | Change to "all banks and pipe pitched 1/4 in per ft to skid". | Drain | 3.4 |
| 11 | Supply, Return labels | Change 2 in to 1-1/2 in, both. | Pipe size | 8.1 |
| 12 | Return into R-1 | Keep as drawn: enters at the top, above the water line. Add note "must end in air space". | Air has to get up the return for the loop to drain | 1.3 |
| 13 | New detail, Irvington | Add: R-1 in room 612 at EL 50, water line EL 53, PRV-1 on it. Array return to R-1 (34 ft). Down leg R-1 to skid suction (56 ft). Blanking spool in the skid reservoir position. LG-1 and T3 move with R-1; T3 wire runs to the skid. | Remote reservoir | 4.5 |
| 14 | Note 1 | Change to "Loop fluid: water only, no antifreeze. No expansion tank; sealed air space is in R-1." |   | 2.5 |
| 15 | Note 2 | Change to "T1 collector, T2 tank bottom, T3 reservoir low limit." |   | 7.1 |
| 16 | Note 3 | Change to "All valves full port. Skid and field pipe 1-1/2 in." |   | 8.1 |
| 17 | Note 4 | Change to "PRV-1 on top of R-1, 15 psig, discharge to floor drain, no valve between." |   | 9.1 |
| 18 | New note 5 | "No check valve, flow check, automatic valve or air vent in the collector loop. P-1 is EC-46-NC only." |   | 1.3 |
| 19 | Title block | Rev D, with date and initials. |   |   |

**Sheet: Keep as is**

| Keep as they are |   |   |
|---|---|---|
| Points in Rev C that someone has questioned, or that look open to question, and should not change. |   |   |
| Para. | What stays | Why |
| 2.5 | Plain water in the loop. No antifreeze. (Edward asked for 30 to 40% propylene glycol.) | Water did not split the two SR-12s. Their replacement pumps did: both were stock EC-46 with a built-in flow check, and both split in the supply line, which is the pipe that check holds full. The other 29 run the same water with factory pumps (EC-46-NC) and none has frozen.<br>Antifreeze would also … |
| 2.3, 6.2 | 20 gpm on both sides of HX-1. P-2 unchanged at 85 W. | Right for these arrays. DW-50 has less drop than DW-20, so P-2 has head to spare. |
| 3.6 | T1 at the outlet of the last collector in bank 1. | The rig sensor followed the sun well with the array empty. Only its temperature rating is added. |
| 4.3 | Fill level = running minimum + drained volume. | The method is right. Only the figures change. |
| 5.1 | EC-46 as the pump family, in cast iron. | It does the job at all three sites once the Irvington reservoir moves up. The loop is sealed, so there is no fresh air to rust the body. Stainless (C-10, \$795) is not needed. HM-98 (C-08) is too big, needs 208 V and breaks DO-3 and DO-5. |
| 5.5 | Skid pipe 1-1/2 in. | Now the same as the field pipe. |
| 6.1 | Double wall, vented exchanger. | It keeps loop water away from drinking water. Only the size changes. |
| 6.3 | Counterflow. | Correct in the text and on the P&amp;ID. |
| 7.4 | 180 °F tank high limit, 175 °F reset. | Pressure in the sealed reservoir stays under 15 psig at this limit. Do not raise it. |
| 9.2 | Mixing valve at the building outlet, ASSE 1017. | Tanks can reach 180 °F. It has to stay. |
| 10.1 | Powder-coated frame. | The skid is indoors. Galvanizing (C-20, \$1,230) buys nothing. |
| Not in spec | No ASME-stamped reservoir (C-07). | A 15 psig vessel with a 15 psig relief valve is enough for this loop. RS-120P takes 14 weeks, would be about two months late at Fishers, and is too heavy for room 612. |

**Sheet: Build &amp; settings**

| Build and settings for each building |   |   |   |   |
|---|---|---|---|---|
| One skid part number at all three. What differs is the collector kit, the loose-shipped kit and the field settings. |   |   |   |   |
| Collector kit | Fishers | Irvington | Greenwood | Note |
| Collector | TS-410H | CR-40S | TS-410H | 3.1 |
| Quantity | 20 | 18 | 20 | 3.1 |
| Banks, in parallel, reverse return | 4 banks of 5 | 3 banks of 6 | 4 banks of 5 | 3.2 |
| Flow per bank, gpm | 5 | 6.6667 | 5 | 20 gpm total |
| Tilt, from survey | 30 deg, flush | 40 deg, racks | 35 deg, racks |   |
| Couplings | Brass union, metal seat | Brass union, metal seat | Brass union, metal seat | 3.3 |
| High point of return header | Plug. No air vent. | Plug. No air vent. | Plug. No air vent. | 3.5 |
| T1 | Outlet well, last collector in bank 1 | Outlet well, last collector in bank 1 | Outlet well, last collector in bank 1 | 3.6 |
| Pitch, banks and all pipe in unheated space | 1/4 in per ft toward the skid | 1/4 in per ft toward the skid | 1/4 in per ft toward the skid | 3.4, 8.3 |
| Fall that needs, in | 11 | 8 | 14.5 | Room found: Fishers 30 in, Greenwood 20 in. At Irvington the rack bottoms are about 18 in above the deck, worked from the 40 deg racks. A bank of 5 also needs 5 in end to end, a bank of 6 needs 6 in. |
| Equipment | Fishers | Irvington | Greenwood | Note |
| Skid part number | SR-20, same number | SR-20, same number | SR-20, same number | DO-5 |
| Reservoir R-1 | RS-100S on the skid | RS-100S loose, on stand in room 612 | RS-100S on the skid | 4.1, 4.5 |
| P-1 | EC-46-NC (no flow check) | EC-46-NC (no flow check) | EC-46-NC (no flow check) | 5.1. Read the order code on the pump label. |
| Check valve CV-1 | None, plain spool | None, plain spool | None, plain spool | 5.4 |
| P-2 | 20 gpm at 14 ft, 85 W | 20 gpm at 14 ft, 85 W | 20 gpm at 14 ft, 85 W | 6.2, no change |
| HX-1 | DW-50 | DW-50 | DW-50 | 6.1 |
| PRV-1 | 15 psig, on top of R-1 | 15 psig, on top of R-1 | 15 psig, on top of R-1 | 9.1. Ships loose with R-1 at Irvington. |
| Controller | DT-4 with the SR-20 release | DT-4 with the SR-20 release | DT-4 with the SR-20 release | 7.1, C-16 |
| Loose kit | None | Remote reservoir kit C-15, 36 x 36 in bearing plate, blanking spool on the skid | None | 4.5 |
| Power to skid | 120 V from 120/240 single-phase | 120 V from 120/208 three-phase | 120 V from 120/240 single-phase | EC-46 is 115 V single-phase |
| Field pipe | Fishers | Irvington | Greenwood | Note |
| Supply pipe | 1-1/2 in type L | 1-1/2 in type L | 1-1/2 in type L | 8.1 |
| Return pipe | 1-1/2 in type L | 1-1/2 in type L | 1-1/2 in type L | 8.1 |
| Supply length, ft | 92 | 118 | 150 | Survey |
| Return length, ft | 98 | 34 to room 612, then 56 down to skid | 168 | Survey |
| Insulation | Foam; mineral fiber with jacket near the array | Foam; mineral fiber with jacket near the array | Foam; mineral fiber with jacket near the array | 8.4 |
| Lift, water level to top of array, ft | 32 | 15 | 23 |   |
| Pump and control settings | Fishers | Irvington | Greenwood | Note |
| P-1 high speed at each start | 100% for 300 s | 100% for 300 s | 100% for 300 s | 5.2 |
| P-1 low speed | 0.8 | 0.8 | 0.85 | Starting value. With the loop full and warm, trim until FM reads 20 to 21 gpm. Keep Greenwood below 89% (DO-3). |
| Start: T1 above T2 by, F | 22 | 30 | 22 | 7.2 |
| Stop: T1 above T2 by, F | 2 | 2 | 2 | 7.3 |
| Minimum run time, min | 10 | 10 | 10 | 7.3 |
| Tank high limit | 180 °F, reset 175 °F | 180 °F, reset 175 °F | 180 °F, reset 175 °F | 7.4 |
| High-temperature start lockout | No start with T1 above 220 °F; release 210 °F | No start with T1 above 220 °F; release 210 °F | No start with T1 above 220 °F; release 210 °F | 7.6 |
| Low limit on T3 | Both pumps off at 40 °F; manual reset | Both pumps off at 40 °F; manual reset | Both pumps off at 40 °F; manual reset | 7.7 |
| Flow recovery | T1 - T2 above 35 °F for 3 min: 100% for 300 s | T1 - T2 above 35 °F for 3 min: 100% for 300 s | T1 - T2 above 35 °F for 3 min: 100% for 300 s | 7.8 |
| Reservoir fill | Fishers | Irvington | Greenwood | Note |
| Fill at gauge glass, drained, gal | 59 | 44 | 71 | Mark the glass. Fill cold, 50 to 80 °F, then close the vent plug. Do not top up before the drain test (10.7). |
| Running level, gal, about | 18 | 18 | 18 | Outlet stays covered |
| Drained volume, gal | 40.8495 | 25.3689 | 52.4935 | Reservoir sheet |
| Spare volume in reservoir, gal | 29.1505 | 44.6311 | 17.5065 |   |
| Floor load, lb/ft2 |   | 93.8715 |   | Slab limit 125 |
| Expected result | Fishers | Irvington | Greenwood | Note |
| Solar fraction | 0.5104 | 0.5239 | 0.5099 | DO-2: 50% or more |
| Solar energy, kWh/yr | 48960 | 52265.1 | 48905.1 |   |
| Pump share of solar energy | 0.0123 | 0.0115 | 0.0139 | DO-3: 1.5% or less |
| Truck out | 2026-06-10 | 2026-07-15 | 2026-06-10 | DO-7 |

**Sheet: Cost**

| Cost roll-up against the \$14,000 allowance (DO-6) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Prices from SR20\_change\_prices\_2026-04-10. Changes to factory cost against Rev C. One-time costs fall on the order, not on one building. |   |   |   |   |   |   |   |   |   |   |
| Item | Change adopted | Each, \$ | Fishers qty | Irvington qty | Greenwood qty | Fishers, \$ | Irvington, \$ | Greenwood, \$ | One-time, \$ | Total, \$ |
| C-01 | TS-410H in place of NX-380M | 79 | 20 | 0 | 20 | 1580 | 0 | 1580 | 0 | 3160 |
| C-02 | CR-40S in place of NX-380M | 262 | 0 | 18 | 0 | 0 | 4716 | 0 | 0 | 4716 |
| C-03 | NX-380M, delete two (Irvington needs 18, not 20) | -742 | 0 | 2 | 0 | 0 | -1484 | 0 | 0 | -1484 |
| C-05 | DW-50 in place of DW-20 | 595 | 1 | 1 | 1 | 595 | 595 | 595 | 0 | 1785 |
| C-06 | RS-100S in place of RS-80V | 735 | 1 | 1 | 1 | 735 | 735 | 735 | 0 | 2205 |
| C-09 | EC-46-NC in place of EC-46 | -18 | 1 | 1 | 1 | -18 | -18 | -18 | 0 | -54 |
| C-11 | Delete CV-1, plain spool | -61 | 1 | 1 | 1 | -61 | -61 | -61 | 0 | -183 |
| C-12 | Delete AV-1 and cock, plug | -44 | 1 | 1 | 1 | -44 | -44 | -44 | 0 | -132 |
| C-13 | Brass unions in place of EPDM hose, per collector | 8.5 | 20 | 18 | 20 | 170 | 153 | 170 | 0 | 493 |
| C-14 | 15 psig relief valve | 12 | 1 | 1 | 1 | 12 | 12 | 12 | 0 | 36 |
| C-15 | Remote reservoir kit | 1240 | 0 | 1 | 0 | 0 | 1240 | 0 | 2100 | 3340 |
| C-16 | Firmware: lockout, low limit, flow recovery | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 900 | 900 |
|   | Total change to factory cost |   |   |   |   | 2969 | 5844 | 2969 | 3000 | 14782 |
|   | DO-6 allowance |   |   |   |   |   |   |   |   | 14000 |
|   | OVER THE ALLOWANCE |   |   |   |   |   |   |   |   | 782 |
|   | Rev C factory cost, three units |   |   |   |   |   |   |   |   | 68805 |
|   | Rev D factory cost, three units |   |   |   |   |   |   |   |   | 83587 |
| Can the allowance be met some other way? Cheapest options tested |   |   |   |   |   |   |   |   |   |   |
| Option | What changes | Order cost, \$ | Against \$14,000 | Fishers solar | Irvington solar | Greenwood solar | 10% held back, \$ | Late charges, \$ | Order cost + losses, \$ | What fails |
| A | RECOMMENDED: 20 TS-410H / 18 CR-40S / 20 TS-410H, DW-50 | 14782 | 782 | 0.5104 | 0.5239 | 0.5099 | 0 | 0 | 14782 | DO-6 only |
| B | A, but 20 TS-410H at Irvington | 13147 | -853 | 0.5104 | 0.4928 | 0.5099 | 7140 | 0 | 20287 | DO-2 at Irvington |
| C | A, but DW-30 in place of DW-50 | 13702 | -298 | 0.4973 | 0.5138 | 0.4966 | 13820 | 0 | 27522 | DO-2 at Fishers, Greenwood |
| D | A, but no firmware | 13882 | -118 | 0.5104 | 0.5239 | 0.5099 | 0 | 0 | 13882 | DO-8; part of DO-1 |
| E | DW-20 kept, 21 TS-410H at Fishers and Greenwood | 14656 | 656 | 0.503 | 0.5079 | 0.5024 | 0 | 0 | 14656 | DO-6; DO-2 margin almost nil |
| F | CR-40S at all three, 16 / 18 / 16 | 14002 | 2 | 0.5026 | 0.5239 | 0.5017 | 0 | 14800 | 28802 | DO-6, DO-7 |
| Reading. No build on the price list meets the other seven objectives for \$14,000. The cheapest that can meet them (E) is still over and saves only \$126. It leaves Fishers and Greenwood 0.2 to 0.3 points above 50%, where a small change in the worksheet could cost \$6,900 each, and it needs 2 in … |   |   |   |   |   |   |   |   |   |   |
| D costs no money on paper. It leaves a summer restart sending water onto plates at 360 to 400 °F, and leaves P-1 running on a winter night if a sensor fails. The saving is \$900. |   |   |   |   |   |   |   |   |   |   |
| Priced items not adopted |   |   |   |   |   |   |   |   |   |   |
| Item | Change | Order cost, \$ | Decision |   |   |   |   |   |   |   |
| C-04 | DW-30 exchanger | 705 | No. Leaves Fishers and Greenwood just under 50%. |   |   |   |   |   |   |   |
| C-07 | RS-120P ASME reservoir | 7140 | No. 14 weeks means nine weeks of late charges at Fishers and seven at Greenwood (\$29,600). Too heavy for room 612. Not needed: 15 psig with a 15 psig relief valve is enough. |   |   |   |   |   |   |   |
| C-08 | HM-98 pump, Irvington only | 8260 | No. Needs 208 V, so it is a second skid (DO-5), and uses over twice the DO-3 pump power. |   |   |   |   |   |   |   |
| C-10 | Stainless EC-46 | 795 | No. The sealed loop does not take in fresh air, so cast iron is fine. It would be needed with an open vent. |   |   |   |   |   |   |   |
| C-17 | Antifreeze conversion | 1830 | No. See the memo and Keep as is, paragraph 2.5. |   |   |   |   |   |   |   |
| C-18 | Heat dump fan coil | 5700 | No. Only needed with antifreeze, needs power to work, and at 6 weeks would miss Fishers. |   |   |   |   |   |   |   |
| C-19 | Gauge glass guard | 108 | Not in the pilot. Harmless and cheap, but no objective needs it and we are over the allowance. The Board can add it for \$108. |   |   |   |   |   |   |   |
| C-20 | Galvanized frame | 1230 | No. The skid stands indoors. |   |   |   |   |   |   |   |

**Sheet: Ship dates**

| Ship dates (DO-7) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Orders out Wednesday 29 April 2026. Truck leaves one week after the last part is in. |   |   |   |   |   |   |   |
| Order date |   | 2026-04-29 |   |   |   |   |   |
| Part | Lead, weeks | Arrives | Fishers | Irvington | Greenwood |   | Note |
| TS-410H collectors (C-01) | 3 | 2026-05-20 | 2026-05-20 |   | 2026-05-20 |   |   |
| CR-40S collectors (C-02) | 10 | 2026-07-08 |   | 2026-07-08 |   |   |   |
| DW-50 (C-05) | 4 | 2026-05-27 | 2026-05-27 | 2026-05-27 | 2026-05-27 |   |   |
| RS-100S (C-06) | 5 | 2026-06-03 | 2026-06-03 | 2026-06-03 | 2026-06-03 |   |   |
| EC-46-NC, unions, PRV-1 (C-09, C-13, C-14) | 2 | 2026-05-13 | 2026-05-13 | 2026-05-13 | 2026-05-13 |   |   |
| Remote reservoir kit (C-15) | 4 | 2026-05-27 |   | 2026-05-27 |   |   |   |
| Firmware (C-16) | 3 | 2026-05-20 | 2026-05-20 | 2026-05-20 | 2026-05-20 |   |   |
| Last part in |   |   | 2026-06-03 | 2026-07-08 | 2026-06-03 |   |   |
| Truck out |   |   | 2026-06-10 | 2026-07-15 | 2026-06-10 |   |   |
| DO-7 date |   |   | 2026-06-12 | 2026-07-24 | 2026-06-26 |   |   |
| Days in hand |   |   | 2 | 9 | 16 |   |   |
| If a part came late (\$1,850 per week or part week) | Lead, weeks | Truck out | Due | Days late | Weeks charged | Charge, \$ | Reading |
| CR-40S at Fishers | 10 | 2026-07-15 | 2026-06-12 | 33 | 5 | 9250 | Why Fishers stays with TS-410H |
| CR-40S at Greenwood | 10 | 2026-07-15 | 2026-06-26 | 19 | 3 | 5550 | Same for Greenwood |
| RS-120P at Fishers (C-07) | 14 | 2026-08-12 | 2026-06-12 | 61 | 9 | 16650 | C-07 rejected |
| RS-120P at Greenwood (C-07) | 14 | 2026-08-12 | 2026-06-26 | 47 | 7 | 12950 |   |
| Antifreeze heat dump at Fishers (C-18) | 6 | 2026-06-17 | 2026-06-12 | 5 | 1 | 1850 | Antifreeze misses the Fishers crane |
| Fishers has two days in hand, and the RS-100S sets the date. Place that order first on 29 April and ask the maker for a firm date. If only one RS-100S comes early, it goes to Fishers. |   |   |   |   |   |   |   |

**Sheet: Rev D App A-B**

| Appendix A and Appendix B for Rev D |   |   |   |
|---|---|---|---|
| Ready to paste. Figures are linked to the calculation sheets. |   |   |   |
| Appendix A Performance |   |   |   |
| From worksheet ES-0412-F, f-chart method, with collector figures on gross area and inlet temperature. |   |   |   |
| Site | Collectors | Solar energy, kWh/yr | Annual solar fraction |
| Larkfield at Fishers | 20 TS-410H | 48960 | 0.5104 |
| Larkfield Irvington | 18 CR-40S | 52270 | 0.5239 |
| Larkfield Greenwood | 20 TS-410H | 48910 | 0.5099 |
| Appendix B Reservoir volume |   |   |   |
| Worked for each site. Gallons. 1-1/2 in type L at 0.0924 gal/ft, length above the running water level. |   |   |   |
| Item | Fishers | Irvington (room 612) | Greenwood |
| Collectors | 20 at 1.22 gal | 18 at 1.05 gal | 20 at 1.22 gal |
| Collectors, gal | 24.4 | 18.9 | 24.4 |
| Supply and return pipe | 16.4495 | 6.4689 | 28.0935 |
| Drained volume | 40.8495 | 25.3689 | 52.4935 |
| Running minimum | 18 | 18 | 18 |
| Fill level, stopped and drained | 58.8495 | 43.3689 | 70.4935 |
| Air space, RS-100S data | 12 | 12 | 12 |
| Needed | 70.8495 | 55.3689 | 82.4935 |
| Fitted, RS-100S | 100 | 100 | 100 |

**Sheet: Assumptions &amp; open**

| Assumptions, open items and who closes them |   |   |   |
|---|---|---|---|
| None of these changes the recommendation. Item 1 should be closed before Rev D is released. |   |   |   |
| No. | Open item | What to do | Who |
| 1 | A controller output that sticks ON would keep P-1 running. At -22 °F a warm tank protects the loop for one night, not for two. Firmware cannot stop a welded relay. | Wire a 40 °F cutout thermostat on the reservoir outlet in series with P-1 power. It is not on the price list, so it is not in the \$14,782. Price it and add it to Rev D as 7.9. | Charles, Hiroshi |
| 2 | RS-100S: can the shell take about 2 psi of vacuum when cold? Is its gauge glass rated 15 psig? | Ask the maker before the order goes out. | Charles |
| 3 | T1 sensor and lead rating (425 °F needed). The data pack does not give one. | Check with Ostrom. If it is lower, order a high-temperature sensor. | Hiroshi |
| 4 | HX-1, strainer and FM pressure ratings. At Irvington they sit under about 50 ft of water plus up to 15 psig. | About 40 psig static, 50 running. Confirm from vendor sheets. The 125 psig test covers the skid. | Charles |
| 5 | Room 612: 3 x 3 ft space, slab load, bearing plate, drain for PRV-1 and core holes. | Written agreement from Larkfield. Have their structural engineer confirm the 125 lb/ft2. Our load is about 94. | Donald, Michelle Jacobs |
| 6 | Pipe size has changed and the contractor has not bought yet. | Tell the contractor the day the Board approves. | Donald |
| 7 | SR-12 field units. The two repaired ones may still have stock EC-46 pumps. | Read the pump code on all 31. Change any stock EC-46 to EC-46-NC before next winter. Check van stock and the parts list. No antifreeze. | Edward |
| 8 | Rev C figures of about 60% may have gone to Larkfield. | If so, send the corrected worksheet before handover. | Maxine |
| 9 | TR-0317 conclusion that NX-380M suits drainback is not supported. | Add a correction note to the report. | Ethan Ward |
|   | Assumption | Effect if wrong | Source |
|   | Prices and lead times hold as on the 10 April list. Orders go out Wednesday 29 April. | Each day lost comes off the two days in hand at Fishers. | Change price list |
|   | Survey "outdoor" lengths include the roof headers between banks. | If not, each extra 10 ft of 1-1/2 in header adds 0.9 gal. There is 18 gal spare at Greenwood. | Surveys |
|   | Straight-line pump watts between vendor points. Pump curve fitted to the vendor table. | Checked at commissioning on FM and amps. | Data pack |
|   | Exchanger and collector drops taken as given, not corrected for cold water. | Speed is trimmed on FM. Each 1 ft is about 2% speed. | Data sheets |
|   | At Fishers the cold margin after PRV-1 has lifted is only 1.9 ft. It holds if PRV-1 closes again at 12.4 psig or higher. | If it closes lower, flow at a cold start is weak until the loop warms, and flow recovery (7.8) repeats high speed. Order a valve with a small closing difference. | Siphon &amp; pressure |
|   | Three starts a day. 6 gal in skid pipe and HX-1. Stand weighs 60 lb. PRV-1 closes again at 13.5 psig. | Small. | Judgment |
|   | Run time 2,350 h/yr, as 2.4. | Pump share scales with it. | SR-12 field meters |
|   | 30 K above air used to turn the NX-380M a1 and a2 into one loss figure. | Only affects the Rev C comparison. | Judgment |
|   | The SR-12s shipped with EC-46-NC. The price list says it is the "same code we buy for the SR-12". | If some did not, they need the same check. | C-09 note |
|   | The replacement pumps at Kokomo and Muncie were stock EC-46, so had the flow check. | Edward says "EC-46, picked up off the shelf", and the data pack says distributor stock has the check. Read the labels to prove it. | Edward's email, data pack |

**Sheet: Inputs**

| Inputs used by every calculation sheet |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yellow cells are values copied from the source files or chosen here. Change them and the calculation sheets follow. |   |   |   |   |   |   |   |   |
| Site data | Unit | Fishers | Irvington | Greenwood | Source |   |   |   |
| Site elevation | ft | 820 | 830 | 805 | Surveys |   |   |   |
| Top of array | ft EL | 36 | 68 | 27 | Survey drawings |   |   |   |
| Running water level in reservoir | ft EL | 4 | 53 | 4 | Surveys. Irvington: room 612 floor EL 50 + 3 ft. On the skid it would be EL 4. |   |   |   |
| Supply pipe, total | ft | 92 | 118 | 150 | Surveys, straight pipe |   |   |   |
| Supply pipe above reservoir water level | ft | 86 | 36 | 144 | Surveys. Irvington: room 612 to array. |   |   |   |
| Return pipe, array to reservoir | ft | 98 | 34 | 168 | Surveys. Irvington: array to room 612. |   |   |   |
| Return pipe above reservoir water level | ft | 92 | 34 | 160 | Surveys |   |   |   |
| Extra leg, reservoir down to skid | ft | 0 | 56 | 0 | Survey, Irvington only. Indoors, always full. |   |   |   |
| Pipe in unheated space, each way | ft | 44 | 32 | 58 | Surveys |   |   |   |
| Height there is for pitching | in | 30 |   | 20 | Surveys. None given for Irvington: pipe falls to the roof penetration at EL 60. |   |   |   |
| Hot water use | gal/day | 1500 | 1560 | 1500 | ES-0412-F |   |   |   |
| Roof limit on collectors | ea | 24 | 20 | 24 | Surveys |   |   |   |
| Contract price | \$ | 68900 | 71400 | 69300 | Design objectives, notes |   |   |   |
| DO-7 ship date |   | 2026-06-12 | 2026-07-24 | 2026-06-26 | Design objectives |   |   |   |
| Build chosen for Rev D | Unit | Fishers | Irvington | Greenwood | Why |   |   |   |
| Collector |   | TS-410H | CR-40S | TS-410H | See Collector options |   |   |   |
| Number of collectors | ea | 20 | 18 | 20 | See Collector options |   |   |   |
| Banks | ea | 4 | 3 | 4 | Equal banks inside the maker limits (TS 4 to 8, CR 4 to 6) |   |   |   |
| Gross area each | m2 | 3.755 | 3.76 | 3.755 | Collector sheets |   |   |   |
| FR(ta)n, gross area, inlet temperature | - | 0.712 | 0.742 | 0.712 | Collector sheets |   |   |   |
| FR UL, gross area, inlet temperature | Btu/h-ft2-F | 0.863 | 0.66 | 0.863 | Collector sheets |   |   |   |
| Water content each | gal | 1.22 | 1.05 | 1.22 | Collector sheets |   |   |   |
| Pressure drop through a bank | ft | 1.6 | 1.7 | 1.6 | Collector sheets: 5 at 5 gpm, and 6 at 6.7 gpm. Same as our bank flows. |   |   |   |
| Dry stagnation temperature | F | 362 | 401 | 362 | Collector sheets, 317 Btu/h-ft2 and 86 °F air |   |   |   |
| P-1 running (low) speed | - | 0.8 | 0.8 | 0.85 | See Head &amp; pump |   |   |   |
| Supply pipe inside diameter | in | 1.505 | 1.505 | 1.505 | 1-1/2 in type L. 2 in type L is 1.985 in. |   |   |   |
| Return pipe inside diameter | in | 1.505 | 1.505 | 1.505 | 1-1/2 in type L |   |   |   |
| Common values | Unit | Value |   |   | Source |   |   |   |
| Loop flow, both sides of HX-1 | gpm | 20 |   |   | ES-0412 2.3 and 6.2, unchanged |   |   |   |
| DW-20 effectiveness at 20 gpm | - | 0.45 |   |   | Data pack 3 |   |   |   |
| DW-30 effectiveness at 20 gpm | - | 0.53 |   |   | Data pack 3 |   |   |   |
| DW-50 effectiveness at 20 gpm | - | 0.75 |   |   | Data pack 3 |   |   |   |
| DW-50 drop at 20 gpm | ft | 2.9 |   |   | Data pack 3 |   |   |   |
| Skid pipe, strainer and flow meter at 20 gpm | ft | 2 |   |   | Data pack 5 |   |   |   |
| Fittings allowance on pipe length | - | 0.25 |   |   | Surveys |   |   |   |
| Storage volume | gal | 1200 |   |   | ES-0412 2.2 |   |   |   |
| Delivery temperature | F | 130 |   |   | ES-0412 2.2 |   |   |   |
| Incidence factor | - | 0.96 |   |   | ES-0412-F |   |   |   |
| Water specific heat | J/kg-K | 4186 |   |   | ES-0412-F |   |   |   |
| Water density in loop | kg/L | 0.983 |   |   | ES-0412-F |   |   |   |
| Water density in load | kg/L | 0.988 |   |   | ES-0412-F, monthly sheets |   |   |   |
| Pump run time | h/yr | 2350 |   |   | ES-0412 2.4 |   |   |   |
| P-2 input | W | 85 |   |   | ES-0412 6.2 |   |   |   |
| RS-100S total volume | gal | 100 |   |   | Data pack 4 |   |   |   |
| Running minimum | gal | 18 |   |   | Data pack 4 |   |   |   |
| RS-100S air space above full, drained level | gal | 12 |   |   | Data pack 4 |   |   |   |
| RS-100S empty weight | lb | 165 |   |   | Data pack 4 |   |   |   |
| Stand weight | lb | 60 |   |   | ASSUMED, not in the files |   |   |   |
| Room 612 slab limit | lb/ft2 | 125 |   |   | Survey |   |   |   |
| Tank high limit | F | 180 |   |   | ES-0412 7.4 |   |   |   |
| PRV-1 setting | psig | 15 |   |   | RS-100S maximum working pressure |   |   |   |
| Btu/h-ft2-F to W/m2-K | - | 5.6783 |   |   | Unit conversion |   |   |   |
| High-speed time at each start | s | 300 |   |   | See Controls |   |   |   |
| Starts per day | - | 3 |   |   | ASSUMED |   |   |   |
| Volume per ft, 1-1/2 in type L | gal/ft | 0.0924 |   |   | From 1.505 in inside diameter |   |   |   |
| Volume per ft, 2 in type L | gal/ft | 0.161 |   |   | ES-0412 App. B |   |   |   |
| P-1 input at 20 gpm, EC-46 | Speed | W | Head at 20 gpm, ft |   | Source |   |   |   |

… (18 more rows in the original file)

**Sheet: f-chart**

| Solar fraction of the Rev D build, month by month (DO-2) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Same method and formulas as worksheet ES-0412-F. Only the inputs in ES-0412-F rows 5 to 12 change. Collector figures are on gross area and inlet temperature, as f-chart needs. |   |   |   |   |   |   |   |   |   |   |
| Fishers |   |   |   |   |   |   |   |   |   |   |
| Collector area, m2 |   |   |   | 75.1 |   |   |   |   |   |   |
| FR UL, W/m2-K |   |   |   | 4.9003 |   |   |   |   |   |   |
| Loop capacity rate C, W/K |   |   |   | 5192.12 |   |   |   |   |   |   |
| Exchanger factor FR'/FR |   |   |   | 0.9769 |   |   |   |   |   |   |
| Storage, L/m2 |   |   |   | 60.4859 |   |   |   |   |   |   |
| Month | Days | Ta, C | Mains, C | Load, J | X basic | X corrected | Y | f | Load, kWh | Solar, kWh |
| Jan | 31 | -1.9444 | 7.7778 | 33,972,619,283.11 | 2.8896 | 3.3014 | 0.4777 | 0.243 | 9436.84 | 2293.51 |
| Feb | 28 | 0.2778 | 7.2222 | 31,050,243,430.80 | 2.7933 | 3.0468 | 0.6023 | 0.3543 | 8625.07 | 3055.76 |
| Mar | 31 | 5.7778 | 8.8889 | 33,163,747,395.41 | 2.7358 | 2.9645 | 0.7425 | 0.4609 | 9212.15 | 4245.88 |
| Apr | 30 | 12 | 11.6667 | 30,137,000,976.95 | 2.7211 | 3.0358 | 0.9525 | 0.5957 | 8371.39 | 4986.55 |
| May | 31 | 17.5556 | 15 | 28,714,952,013.10 | 2.7647 | 3.2915 | 1.1694 | 0.7082 | 7976.38 | 5648.87 |
| Jun | 30 | 22.5 | 18.3333 | 25,440,325,500.02 | 2.8388 | 3.6493 | 1.3412 | 0.778 | 7066.76 | 5498.06 |
| Jul | 31 | 24.3333 | 20.5556 | 24,670,592,574.64 | 2.9534 | 4.0667 | 1.4518 | 0.8087 | 6852.94 | 5542.26 |
| Aug | 31 | 23.7222 | 21.1111 | 24,266,156,630.79 | 3.0269 | 4.2837 | 1.4068 | 0.7772 | 6740.6 | 5238.71 |
| Sep | 30 | 19.8889 | 20 | 24,266,156,630.79 | 3.0765 | 4.3321 | 1.2052 | 0.6741 | 6740.6 | 4544.03 |
| Oct | 31 | 13.0556 | 16.6667 | 27,501,644,181.56 | 3.0443 | 4.0602 | 0.9157 | 0.5191 | 7639.35 | 3965.66 |
| Nov | 30 | 6.2778 | 12.7778 | 29,354,221,730.79 | 2.9753 | 3.7051 | 0.5535 | 0.282 | 8153.95 | 2299.59 |
| Dec | 31 | 0.7222 | 9.4444 | 32,759,311,451.57 | 2.9182 | 3.4314 | 0.41 | 0.1803 | 9099.81 | 1641.12 |
| Year | 365 |   |   |   |   |   |   | 0.5104 | 95915.8 | 48960 |
| Irvington |   |   |   |   |   |   |   |   |   |   |
| Collector area, m2 |   |   |   | 67.68 |   |   |   |   |   |   |
| FR UL, W/m2-K |   |   |   | 3.7477 |   |   |   |   |   |   |
| Loop capacity rate C, W/K |   |   |   | 5192.12 |   |   |   |   |   |   |
| Exchanger factor FR'/FR |   |   |   | 0.984 |   |   |   |   |   |   |
| Storage, L/m2 |   |   |   | 67.1172 |   |   |   |   |   |   |
| Month | Days | Ta, C | Mains, C | Load, J | X basic | X corrected | Y | f | Load, kWh | Solar, kWh |
| Jan | 31 | -1.9444 | 7.7778 | 35,331,524,054.43 | 1.9288 | 2.1471 | 0.4645 | 0.296 | 9814.31 | 2905.02 |
| Feb | 28 | 0.2778 | 7.2222 | 32,292,253,168.03 | 1.8645 | 1.9815 | 0.5775 | 0.3949 | 8970.07 | 3542.67 |
| Mar | 31 | 5.7778 | 8.8889 | 34,490,297,291.23 | 1.8262 | 1.928 | 0.6754 | 0.4712 | 9580.64 | 4514.4 |
| Apr | 30 | 12 | 11.6667 | 31,342,481,016.03 | 1.8163 | 1.9743 | 0.8336 | 0.5787 | 8706.24 | 5038.26 |
| May | 31 | 17.5556 | 15 | 29,863,550,093.63 | 1.8454 | 2.1407 | 0.9927 | 0.6702 | 8295.43 | 5559.66 |
| Jun | 30 | 22.5 | 18.3333 | 26,457,938,520.02 | 1.8949 | 2.3734 | 1.1231 | 0.733 | 7349.43 | 5386.86 |
| Jul | 31 | 24.3333 | 20.5556 | 25,657,416,277.62 | 1.9714 | 2.6448 | 1.2174 | 0.7691 | 7127.06 | 5481.09 |
| Aug | 31 | 23.7222 | 21.1111 | 25,236,802,896.02 | 2.0204 | 2.7859 | 1.2167 | 0.7609 | 7010.22 | 5334.07 |
| Sep | 30 | 19.8889 | 20 | 25,236,802,896.02 | 2.0535 | 2.8174 | 1.0962 | 0.6931 | 7010.22 | 4858.66 |
| Oct | 31 | 13.0556 | 16.6667 | 28,601,709,948.82 | 2.032 | 2.6406 | 0.8699 | 0.5648 | 7944.92 | 4487.47 |
| Nov | 30 | 6.2778 | 12.7778 | 30,528,390,600.03 | 1.986 | 2.4097 | 0.537 | 0.3391 | 8480.11 | 2875.53 |
| Dec | 31 | 0.7222 | 9.4444 | 34,069,683,909.63 | 1.9479 | 2.2316 | 0.404 | 0.2411 | 9463.8 | 2281.36 |
| Year | 365 |   |   |   |   |   |   | 0.5239 | 99752.5 | 52265.1 |
| Greenwood |   |   |   |   |   |   |   |   |   |   |
| Collector area, m2 |   |   |   | 75.1 |   |   |   |   |   |   |
| FR UL, W/m2-K |   |   |   | 4.9003 |   |   |   |   |   |   |
| Loop capacity rate C, W/K |   |   |   | 5192.12 |   |   |   |   |   |   |
| Exchanger factor FR'/FR |   |   |   | 0.9769 |   |   |   |   |   |   |
| Storage, L/m2 |   |   |   | 60.4859 |   |   |   |   |   |   |
| Month | Days | Ta, C | Mains, C | Load, J | X basic | X corrected | Y | f | Load, kWh | Solar, kWh |
| Jan | 31 | -1.9444 | 7.7778 | 33,972,619,283.11 | 2.8896 | 3.3014 | 0.4942 | 0.2563 | 9436.84 | 2418.83 |
| Feb | 28 | 0.2778 | 7.2222 | 31,050,243,430.80 | 2.7933 | 3.0468 | 0.6186 | 0.3666 | 8625.07 | 3161.62 |
| Mar | 31 | 5.7778 | 8.8889 | 33,163,747,395.41 | 2.7358 | 2.9645 | 0.7425 | 0.4609 | 9212.15 | 4245.88 |
| Apr | 30 | 12 | 11.6667 | 30,137,000,976.95 | 2.7211 | 3.0358 | 0.9345 | 0.5844 | 8371.39 | 4892.66 |
| May | 31 | 17.5556 | 15 | 28,714,952,013.10 | 2.7647 | 3.2915 | 1.1304 | 0.6867 | 7976.38 | 5477.6 |
| Jun | 30 | 22.5 | 18.3333 | 25,440,325,500.02 | 2.8388 | 3.6493 | 1.2986 | 0.757 | 7066.76 | 5349.23 |
| Jul | 31 | 24.3333 | 20.5556 | 24,670,592,574.64 | 2.9534 | 4.0667 | 1.4065 | 0.7879 | 6852.94 | 5399.1 |
| Aug | 31 | 23.7222 | 21.1111 | 24,266,156,630.79 | 3.0269 | 4.2837 | 1.3838 | 0.7663 | 6740.6 | 5165.51 |
| Sep | 30 | 19.8889 | 20 | 24,266,156,630.79 | 3.0765 | 4.3321 | 1.2052 | 0.6741 | 6740.6 | 4544.03 |
| Oct | 31 | 13.0556 | 16.6667 | 27,501,644,181.56 | 3.0443 | 4.0602 | 0.9361 | 0.5319 | 7639.35 | 4063.69 |
| Nov | 30 | 6.2778 | 12.7778 | 29,354,221,730.79 | 2.9753 | 3.7051 | 0.572 | 0.2963 | 8153.95 | 2415.98 |

… (2 more rows in the original file)

… (7 more sheets in the original file: Collector options, Reservoir, Head &amp; pump, Siphon &amp; pressure, Controls, TR-0317 re-read, TR-0317 log)
