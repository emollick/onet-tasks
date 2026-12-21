# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AV\_repair\_workbook\_2026-03-19.xlsx

[Open the file](output/AV_repair_workbook_2026-03-19.xlsx) · Excel workbook, 49 KB

**Sheet: Start here**

| AV repairs, walk-round of March 13: what is behind the notice |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Position as of Thursday morning, March 19, 2026. Arena, Theater and Concourse first, the rest of James's list after. |   |   |   |   |   |   |   |
| No capital request. Three items are major repairs: the LED wall hoist (W3, not W2), the Theater lectern (marked OK on the sheet) and Theater projector P1 (one part, not two projectors). The first two could hurt somebody and come out of use today. |   |   |   |   |   |   |   |
| # | Item | James's sheet | What it really is | Major under ET-07? | Why, in one line | James's quote | Outside cost |
| 1 | Arena: LED wall hoist | Overhaul W2 | W3's brake is slipping. W2 is carrying what W3 lets go | YES, safety | W3 has lost about 690 lb and W2, W1 and W4 have moved in exactly the pattern you get when W3 sinks. W2 is over its 2,000 lb rating. | 4385 | 5425 |
| 2 | Arena: PA left | Replace all 8 HF drivers | One bad connector and one dead driver | No | One circuit shows 2.9 ohms of extra plain resistance (a bad contact). The other shows one driver of four missing. | 6591 | 434.5 |
| 3 | Arena: PA right | OK | One dead driver, boxes 5-8 | No | Same 1.3 times impedance signature as PA left. AMP-R flagged it on Feb 18. | 0 | 434.5 |
| 4 | Arena: wireless | Replace 4 receivers | A bad coax joint to antenna A | No | Antenna A lost about 23 dB on all eight channels the day after its coax was moved. B did not change. | 9640 | 0 |
| 5 | Arena: camera 2 tally | LED on order | Same | No | Light only. The camera works. | 0 | 0 |
| 6 | Arena: control room UPS | Batteries | Same | No | Five-year-old batteries. | 310 | 310 |
| 7 | Theater: projectors P1, P2 | Replace both | One of P1's four laser banks is off. P2 is healthy | YES, cost and dark room | P1 lost a quarter of its light overnight on Feb 24, and bank 3 went cold the same day. | 146800 | 5480 |
| 8 | Theater: lectern and TR-2 | OK | Safety ground removed in December. Two people have felt it since | YES, safety | An adapter on the rack plug cut the ground to a steel lectern. A lip shock on Feb 26 and a buzzing edge on Mar 10. | 0 | 0 |
| 9 | Theater: aisle monitor | Leave it | Same | No | One pixel. | 0 | 0 |
| 10 | Concourse: Zone 2 paging | Re-pull the line | Amp overloaded by 12 new speakers | No | 392 W of speakers on a 300 W amp. The line itself is sound. | 6840 | 0 |
| 11 | Lobby: display 3 | Live with it | Same | No | Faint ghosting. | 0 | 0 |
| 12 | Classroom 4: HDMI plate | Have a spare | Same | No | Cracked but works. | 0 | 0 |
| Total (James's own total of \$174,256 is the majors only. The \$310 is the UPS.) |   |   |   |   |   | 174566 | 12084 |
| Questions you are likely to get |   |   |   |   |   |   |   |
| James said W2. Why are we replacing W3? |   |   | W2 is the one in alarm because it is picking up W3's load. The wall total has not moved (5,526 lb in February, 5,535 lb this morning), so nothing got heavier and no cell is lying. If W2 were the one moving, W1 would have lost more and W4 gained less than they did. W3 is also where the bottom edge … |   |   |   |   |
| Are the other hoists safe? |   |   | W1 and W4 only show W3's effect. W2 has been over its rating since Tuesday 8 AM, so Prairie load-tests it (\$385) before the wall goes back up. The PA and lighting hoists show steady loads, but a single-point hoist would keep showing the same load even if it crept, so we check trim height by eye. If … |   |   |   |   |
| Why is the bill so much smaller? |   |   | The projectors are \$141,320 of the difference: one \$5,480 part instead of two \$73,400 units. The rest is paging and wireless that we fix ourselves, and two PA drivers instead of eight. |   |   |   |   |
| Why not rent a projector for Dealer Days to be safe? |   |   | \$3,900, and it would have to be hung the week of April 13, when the rooms already belong to the show. Matching the two projectors costs nothing and removes the line. The pencil is free until noon Thu 4/2, so keep it and let Bonnie decide after she has seen the picture. |   |   |   |   |
| When do the projectors need replacing? |   |   | P2 can hold its present 70% for roughly another 3,500 hours, about a year and a half at the rate we use them. That is a 2027 budget item, not a repair. See "Projectors". |   |   |   |   |
| What if Prairie loses the Friday 3/27 opening? |   |   | Tue 3/31 is booked, so the next usable day is Mon 4/6. Sales training (3/31-4/2) would lose the LED wall. With the wall on the apron the PA has nowhere to land, so the two drivers would probably wait until after the show. Dealer Days would still have its wall, with no spare day. That is why the … |   |   |   |   |
| Why did nobody see the alarm? |   |   | The load monitor only shows on its own screen in the arena control room. No text or email alerts are set up. From 3/27 somebody reads it every morning, and we should ask Tensora what alerts would take. |   |   |   |   |
| Tabs: Findings (each item in full) · Costs and orders (who signs, by when, what to order) · Day plan (3/19 to 4/17) · Hoist, PA, Projectors, Wireless, Zone 2, Lectern (the evidence) · Assumptions. Blue figures are typed in from the logs and quotes. Black figures are calculated. |   |   |   |   |   |   |   |

**Sheet: Findings**

| Findings, item by item |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| In the order of James's sheet. ET-07 makes a repair major if somebody could be hurt, a booked event loses the system or a room closes for the work, or outside cost is over \$2,500. |   |   |   |   |   |   |   |
| # | Item, tag, serial | James wrote | What I found | The numbers | ET-07 result | What happens, who, when | Finished when |
| 1 | Arena LED wall, hoist W3<br>PH2K-21-40391<br>(James listed W2, PH2K-21-40422) | LC-02 in pre-alarm, about 1,880 lb. W2 or its cell is on the way out. Overhaul W2. | W3's brake is slipping and W3 is slowly letting its part of the wall down. The truss is one bolted run, so W2 and W4 pick up the load. The wall was trimmed level on March 3 and W3 started slipping again within a day, faster than before. | Since Feb 9-15: W3 1,511 to 819 lb. W2 1,504 to 2,114 lb (106% of rating). W1 down 171, W4 up 263. Total unchanged at about 5,525 lb. In alarm since Tue 3/17 8 AM. If W3 let go completely, W2 would see about 2,830 lb. | MAJOR. Somebody could be hurt. Also over \$2,500. | Today: apron closed, C. Kowalski lands the wall on its carts with the Arena empty. Fri 3/27: Prairie fits a certified exchange hoist at W3, load-tests W2, re-flies and levels. Their quote as written is for W2 and a 12-day shop overhaul. Do not order it that way. | Wall level, W1-W4 reading close to 1,262 / 1,504 / 1,511 / 1,248 lb, certificate in hand, and no point moves more than 25 lb over the weekend. |
| 2 | Arena PA left, PA-L<br>CA-0871 to 0878 | Dull up top. HFA 8.0 ohms, HFB 6.7, both were 5.1. Half the HF drivers gone, do all 8. | Two separate faults. HFA (boxes 1-4, the ones that reach the upper bleachers): all four drivers are there, but there is a bad contact in series. The NL8 connector at the grid was soaked in the Jan 22 wash, cut in and out on Feb 3 and had green pins. HFB (boxes 5-8): one driver open. | HFA: 2.9 ohms added at every frequency with no phase part, which is contact resistance and not a driver. Costs about 5.6 dB at 4 kHz. HFB: 1.31 times baseline throughout; one open driver of four predicts 1.30. LF circuits unchanged within about 3%. | Not major. \$869 for both sides, own crew, empty Arena. | Mon 3/23: C. Gibson replaces the NL8 line connectors at the PA-L grid from the lift (6 on the shelf) and re-sweeps. Mon 3/30: land PA-L and PA-R together, one new driver each side. | Fresh sweep matches the 2021 baseline (5.1 ohms at 1 kHz on both HF circuits). |
| 3 | Arena PA right, PA-R<br>CA-0879 to 0886 | Sounds like it always has. OK. | One HF driver open in boxes 5-8. Too small a loss to hear on pink noise. J. Okafor cleared a LOAD HI light on AMP-R ch 6, the same circuit, on Feb 18. | R-HFB: 1.30 times baseline throughout (6.70 against 5.13 ohms at 1 kHz). R-HFA unchanged. | Not major. With item 2. | Mon 3/30 with PA left. The sweep cannot say which of boxes 5-8, so each is metered once it is on the ground. | R-HFB back to 5.1 ohms at 1 kHz. |
| 4 | Arena wireless, RX1-RX8<br>UR2-5501 to 5504 | Dropouts since about the 6th. Receivers are 9 years old, replace the lot. | Receivers are fine. On March 5 antenna A's coax was moved to the new tray and lengthened with a barrel and a jumper from the drawer. From then on antenna A is nearly deaf on all eight, so every receiver relies on B and drops out when B dips. | Antenna A average -55 dBm before, -79 dBm after. B unchanged at about -58. Dropouts: 8 in 256 readings before, 522 in 200 after. | Not major. No outside cost. | Fri 3/20 after FFA: C. Gibson pulls one unbroken 75 ft low-loss coax from Cage A (2 on the shelf) and removes the barrel and jumper. Wired mic stays at the desk until it is proven. | Antenna A back near -55 dBm and no dropouts in a 30-minute walk test on all eight. |
| 5 | Arena camera 2<br>(in CAM1-3, Z30-1120 to 1122) | Tally out. LED module on order. | Nothing to add. WO-4412 is still open. | None. | Not major. | C. Gibson fits the module when it arrives, if that is before 4/7. The camera works either way. | Tally lights. Close WO-4412. |
| 6 | Arena control room UPS<br>VR-88102 | Chirps. Battery set, about \$310. | Agree. Batteries are the 2021 originals and the chirp was silenced on Feb 11 (WO-4366, still open). | James's price. There is no quote in the folder. | Not major. | Dennis orders by Fri 3/27. Fit Mon 4/6 while the Arena is dark. | Self-test passes. Close WO-4366. |
| 7 | Theater projector P1<br>LX200-03316<br>(P2: LX200-03321) | P1 at 58% at 100% drive, P2 at 90% drive. Both at 9,100 hours. Replace as a pair. | One of P1's four laser banks (bank 3) has stopped. It happened between Feb 23 and 24, not gradually. The other three banks and all of P2 are ageing normally and are less than halfway through their rated life. | P1 output 70.0 to 58.2% overnight. Bank 3 dropped from 47.7 to 25.5 C while the others stayed near 49. Three banks of four predicts 57.9%. Lux meter agrees: left image is 82% as bright as right. | MAJOR. \$5,480 is over \$2,500 and the room goes dark half a day. | Fri 3/20: set both projectors to 56% so the two halves match. Order Lakeland's option C, one bank with driver board. It takes 25 business days, so it is fitted the week of April 27. | Interim: nine-point lux readings match within 5%, no line visible. Repair: P1 holds 70% at about 91% drive, W214 gone. |
| 8 | Theater lectern LECT-1, SL4-2207<br>and stage rack TR-2 | Hum fixed in December, still quiet. OK. | The hum "fix" (WO-4277, Dec 9) was a gray 3-to-2 adapter on the TR-2 plug. That plug's green wire is the only safety ground for the steel lectern. Since then there has been a shock to the lip from the mic (WO-4413, Feb 26) and a buzzing edge (WO-4448, Mar 10). | Not measured yet. The frame should be at ground. The complaints say it is not. | MAJOR. Somebody could be hurt. | Today before 4 PM: unplug and tag LECT-1. Wood lectern and wireless handheld instead. A. Mills removes the adapter, tests the outlet and the lectern. We fit an audio isolation transformer from Drawer 6, which is the right cure for the hum. | Mills signs off ground continuity and leakage with every lectern device on and the height motor running. Laptop plugged in, no hum. |
| 9 | Theater aisle monitor | One stuck pixel. Leave it. | Agree (WO-4213). | None. | Not major. | No action. | n/a |
| 10 | Concourse Zone 2, AMP-C2<br>PA3-6140 | Amp keeps going into protect. 1.2 ohms on the DMM. Dead short, re-pull the line. | No short. A DMM reads the DC resistance of the speaker transformers, which is always low (1.9 ohms when new). In February the electrical contractor added 12 speakers left on the 16 W tap. That overloads the amp. It first tripped two days later. | 40 x 5 W + 12 x 16 W = 392 W on a 300 W amp. The impedance meter agrees: 12.6 ohms = 397 W. Both legs read over 20 megohms to ground, so the cable is sound. | Not major. No outside cost. | Fri 3/20 or Mon 3/23: C. Kowalski moves the 12 new speakers to the 5 W tap (switch behind the grille), then puts back the 6 dB taken out on Mar 2. If it still trips, drop those 12 to 2.5 W. | Line reads about 19 ohms at 1 kHz (260 W) and C2 stays out of protect for a week. Drawing AV-301 marked up. |
| 11 | Lobby display 3<br>(in 65C-331 to 333) | Faint ghosting. Live with it or swap. | Agree (WO-4150). | None. | Not major. | Leave it. Move it to the Studio hallway if Marketing complains. | n/a |
| 12 | Classroom 4 HDMI plate | Cracked, still works. Have a spare. | Agree. 2 plates in Drawer 1. | None. | Not major. | C. Gibson fits a spare Wed 3/25, when Classroom 4 is empty. | Plate passes a picture and sound. |

**Sheet: Costs and orders**

| Costs, signatures and orders |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All prices come from the vendor quotes dated March 13-16, tax and freight included unless shown. They are rates off those quotes, not the quote totals, so have each vendor confirm the total when you order. |   |   |   |   |   |   |   |   |   |
| Goes on one order | What to buy | Qty | Each | Needed for Dealer Days? | Amount | Order total | Who signs (ET-07 s.3) | Sign and order by | Put this on the order |
| A. Prairie States | Exchange: certified rebuilt PH-2K, ours out as the core | 1 | 2640 | Yes | 2640 | 5425 | B. Peters | Today, Thu 3/19, noon. Last workable: noon Mon 3/23. | Quote PSH-26-0188, exchange rate. Tag W3, s/n PH2K-21-40391. NOT the W2 overhaul as quoted. |
| A. Prairie States | Field crew, one day: change hoist, re-fly, level, proof | 1 | 2400 | Yes | 2400 |   |   | Same order | Fri 3/27, 7 AM. Wall already landed on its carts. |
| A. Prairie States | Field inspection and load test, W2 | 1 | 385 | Yes | 385 |   |   | Same order | Tag W2, s/n PH2K-21-40422. Has run above 2,000 lb since 3/17. |
| B. Midwest Pro Audio | HF driver assembly, CA-210 | 2 | 412 | Yes | 824 | 869 | D. West | Noon Fri 3/20 (arrives Fri 3/27) | Quote 24471, 2 drivers from the 3 on their shelf, 5 business days. PA-L (CA-0871 to 0878) and PA-R (CA-0879 to 0886). No on-site labor. |
| B. Midwest Pro Audio | Freight, 1 to 3 drivers | 1 | 45 | Yes | 45 |   |   | Same order | Quote 24471. |
| C. UPS batteries | Battery set for Voltura 2200R | 1 | 310 | Yes | 310 | 310 | D. West | Fri 3/27 | Tag UPS-A, s/n VR-88102. James's estimate, no quote. Vendor to be picked. |
| D. Lakeland | One laser bank with driver board, installed and calibrated | 1 | 5480 | No, after | 5480 | 5480 | B. Peters | Noon Mon 3/23 (ready Tue 4/28) | Quote LPD-3092-B, option C only. Tag P1, s/n LX200-03316, bank 3 (LB3). Fit week of 4/27, half a day dark. |
| Total |   |   |   |   | 12084 |   |   |   |   |
| of which before Dealer Days |   |   |   |   | 6604 |   |   |   |   |
| of which can wait until after |   |   |   |   | 5480 |   |   |   |   |
| Largest single order (a capital request starts above \$25,000) |   |   |   |   | 5480 |   |   |   |   |
| Only if needed. Not in the total. |   |   |   |   |   |   |   |   |   |
| Order | What | Qty | Each | Needed? | Amount | Order total | Who signs | Decide by | When you would use it |
| Prairie on-call crew | Emergency make-safe: land the wall and tag it | 1 | 1150 | Only if | 1150 | 1150 | D. West, same day (make-safe, up to \$5,000). Tell Bonnie. | 3 PM today. They arrive by 1 PM Fri 3/20. | If our crew has not landed the wall by 1:30, or C. Kowalski is not happy with how W3 is holding. |
| Lakeland rental | Rental LX-200, week of 4/13, option D | 1 | 3900 | Only if | 3900 | 3900 | B. Peters | Noon Thu 4/2, confirm or release | If Bonnie does not like the matched picture, or P1 loses another bank. Ask then how it can be hung without breaking the 4/7 room freeze. |
| Worst case if both are used |   |   |   |   | 17134 |   |   |   |   |
| A third HF driver as a shelf spare would add \$412 on order B. Not included, because the October reorder (WO-4188) is on hold for budget. Midwest has 3 now and no more until about April 24, so if you want a spare for the show season, this is the moment. |   |   |   |   |   |   |   |   |   |
| Delivery dates. Orders in by noon count from that day. Good Friday 4/3 is not counted. |   |   |   |   |   |   |   |   |   |
| Order | Case | Days | Ordered | Ready | Holiday | What that means |   |   |   |
| Exchange hoist W3 | Signed today | 3 | 2026-03-19 | 2026-03-24 | 2026-04-03 | In hand 3 days before the crew |   |   |   |
| Exchange hoist W3 | Signed Monday | 3 | 2026-03-23 | 2026-03-26 | 2026-04-03 | One day to spare before Fri 3/27 |   |   |   |
| HF drivers | Ordered Friday | 5 | 2026-03-20 | 2026-03-27 | 2026-04-03 | In hand for Mon 3/30 |   |   |   |
| HF drivers | Ordered Monday | 5 | 2026-03-23 | 2026-03-30 | 2026-04-03 | Arrives on the work day. Too tight |   |   |   |
| P1 laser bank | Signed today | 25 | 2026-03-19 | 2026-04-24 | 2026-04-03 | After Dealer Days whatever we do |   |   |   |
| P1 laser bank | Signed Monday | 25 | 2026-03-23 | 2026-04-28 | 2026-04-03 | Theater has no bookings 4/27-4/30 |   |   |   |
| W3 shop overhaul instead | Collected Fri 3/27 | 12 | 2026-03-27 | 2026-04-15 | 2026-04-03 | Misses sales training and lands on day 2 of Dealer Days |   |   |   |
| Receivers (not buying) | Signed today | 15 | 2026-03-19 | 2026-04-10 | 2026-04-03 | After the rooms are handed over |   |   |   |
| What we are not buying, and why |   |   |   |   |   |   |   |   |   |
| Vendor | As quoted on the walk-round |   | Quoted | Instead | Saves | Why |   |   |   |
| Prairie | Overhaul W2, plus field day |   | 4385 | 5425 | -1040 | Wrong hoist, and 12 business days in the shop. This one line costs more because it is the right repair. |   |   |   |
| Midwest | 8 drivers plus labor |   | 6591 | 869 | 5722 | Two are dead. Five of the eight would not ship until about 4/24. |   |   |   |
| Midwest | 4 dual receivers |   | 9640 | 0 | 9640 | The receivers work. The antenna coax does not. |   |   |   |
| Lakeland | 2 new projectors, option A |   | 146800 | 5480 | 141320 | One bank of eight has failed. Also a 10-week lead. |   |   |   |
| Fondulac | New Zone 2 line |   | 6840 | 0 | 6840 | The line is sound. They told us they had not metered it. |   |   |   |
| James's majors |   |   | 174256 | 11774 | 162482 | Add the \$310 UPS set to get the total above. |   |   |   |
| Overhauling W3 and renting a loaner would come to \$1,985 + \$2,400 + \$420 + \$2,400 (second field day) = \$7,205, against \$5,040 for the exchange. One complete P1 light source (option B, \$18,900) is also unnecessary: three of its four banks are fine. |   |   |   |   |   |   |   |   |   |

**Sheet: Day plan**

| Day plan, Thursday March 19 through Dealer Days |   |   |   |   |   |
|---|---|---|---|---|---|
| AV lead = AV Tech Lead. Nothing overhead moves without C. Kowalski or Prairie's rigger on the floor, and nobody stands under it. C. Kowalski is out 3/24-3/27, J. Okafor until 4/27. |   |   |   |   |   |
| Date | Time | Booked (Arena, Theater) | Work | Who | Before you move on |
| 2026-03-19 | Now |   | Close the Arena apron and put barriers along its edge (30 on the dock). Unplug the steel lectern at TR-2 and SB-3, roll it off and tag it. Do not wait for the notice. | AV lead, C. Gibson | Nobody on the apron. Lectern tagged. |
| 2026-03-19 | By noon |   | Bonnie signs order A (\$5,425) and Dennis places it, holding Fri 3/27. Dennis signs order B (\$869). Dennis tells Customer Visits, Community Relations and S. Soto what changes below. | B. Peters, D. West | Prairie confirms W3, not W2, and Fri 3/27. |
| 2026-03-19 | Noon-1:30 |   | Arena locked and empty. Land the LED wall on its carts, all four points together. W2 is over its rating, so C. Kowalski decides first whether it moves at all. | C. Kowalski in charge, C. Gibson, AV lead | Wall on carts, hoists slack, barriers round it. If not, stop and use the 3 PM line. |
| 2026-03-19 | 2:00-3:00 | Arena: Illowa Aggregates tour, 18 | Wall down: tour walks the dirt floor and looks from behind the barriers. Wall still up: the tour skips the Arena. | AV lead, Customer Visits |   |
| 2026-03-19 | By 3:00 |   | Only if the wall is still up: Dennis calls Prairie's on-call crew (\$1,150), tells Bonnie, and moves FFA to the Theater. | D. West | Arena locked overnight. |
| 2026-03-19 | By 3:30 |   | Theater set: wood lectern, wireless handheld plus a spare, walk-in slides from a laptop at the booth. Nothing plugged into TR-2. A. Mills pulls the gray adapter and starts testing if free. | C. Gibson, A. Mills | Mic and slides checked. |
| 2026-03-19 | 4:00-5:30 | Theater: Retiree reception, 160 | Run the show. | C. Gibson |   |
| 2026-03-20 | 9:00-11:30 | Arena: FFA chapter day, 240. Group photo moves from the apron to the dirt floor, facing the bleachers | PA at talking level. Barriers stay. If the wall is still up, FFA is in the Theater (free all day) and Prairie lands the wall by early afternoon. | C. Gibson |   |
| 2026-03-20 | 9:00-noon |   | Lectern: adapter out, all spare gray adapters in the bin, outlet and lectern tested, isolation transformer fitted on the laptop audio. If FFA is in the Theater this moves to Monday. Noon: last call for the two HF drivers. | A. Mills, AV lead, D. West | Mills signs it safe, or it stays out. |
| 2026-03-20 | Afternoon |   | One unbroken coax to antenna A, then walk-test all eight wireless. Set P1 and P2 to 56% and check with the lux meter. Start moving the 12 new Zone 2 speakers to 5 W. | C. Gibson (coax), AV lead (projectors), C. Kowalski (Zone 2) | Antenna A near -55 dBm. Left and right within 5%. Zone 2 near 19 ohms. |
| 2026-03-21 | Sat-Sun |   | No work planned. |   |   |
| 2026-03-23 | 10:00 | Conf B: Dealer Days planning meeting | Bonnie reports no capital request. Afterwards she looks at the matched projectors in the Theater. By noon she signs order D (\$5,480). | B. Peters, D. West | Order D placed. Bonnie OK with the picture. |
| 2026-03-23 | All day |   | Replace the NL8 line connectors at the PA-L grid from the lift, then re-sweep both sides from the rack. Finish Zone 2 and restore its level. Finish the lectern if it is not done. | C. Gibson, C. Kowalski, A. Mills | L-HFA back to 5.1 ohms at 1 kHz. |
| 2026-03-24 | 8:00-4:00 | Arena: Operator training, 30, dirt floor | Run training. Rebuilt hoist arrives: check model and certificate. | C. Gibson, AV lead | Hoist on site, certificate filed. |
| 2026-03-25 | 8:00-4:00 | Arena: Operator training<br>Theater 1:00-3:00: Benefits Q&amp;A, 140 | Steel lectern if it has passed, wood lectern and handheld if not. Fit the Classroom 4 HDMI plate. | C. Gibson, AV lead |   |
| 2026-03-26 | 8:00-4:00 | Arena: Operator training. Dirt watered Thursday night | Get the wall, carts and power ready for Prairie. Confirm their 7 AM start. | C. Gibson, AV lead | Clear path on the concrete. The dirt will be wet. |
| 2026-03-27 | 7:00-5:00 | Arena and Theater dark | Prairie: exchange hoist at W3, load-test W2, re-fly, level, proof. Keep their truck and lift on the concrete. Wall test pattern. HF drivers arrive. Dennis orders UPS batteries. | Prairie rigger in charge, AV lead, C. Gibson | Certificate. W1-W4 near 1,262 / 1,504 / 1,511 / 1,248 lb. Write down the readings. |
| 2026-03-28 | Sat-Sun |   | No work planned. The load log runs on its own. |   |   |
| 2026-03-30 | 7:00-5:00 | Arena and Theater dark | First: read the wall loads. Then land PA-L and PA-R together, meter boxes 5-8 on each side, fit one driver per side, sweep on the ground, re-fly. | C. Kowalski in charge, C. Gibson, AV lead | No wall point moved more than 25 lb since Friday. Sweeps match 2021. |
| 2026-03-31 | 10:00-4:00 | Arena: Regional sales training, 95. LED wall and full PA | 7:30 wall loads, sound check, wireless check. Run the show. | AV lead, C. Gibson, C. Kowalski |   |
| 2026-04-01 | 10:00-4:00 | Arena: Regional sales training | Same. P1 check for the rental decision: still holding 56% on less than full drive, picture still matched. | AV lead, C. Gibson, C. Kowalski | Tell Bonnie: release or keep the rental. |
| 2026-04-02 | All day | Theater 9:00-10:00: Safety stand-down, 380<br>Arena 10:00-4:00: Regional sales training | By noon Dennis releases the rental with Lakeland, or Bonnie signs \$3,900. | D. West, B. Peters | Lakeland told before noon. |
| 2026-04-03 |   | Good Friday. Building closed, no vendors | No work. |   |   |
| 2026-04-04 | Sat-Sun |   | No work planned. |   |   |
| 2026-04-06 | All day | Arena and Theater dark. The only spare day | Full check of both rooms as the show will use them. UPS batteries. Camera 2 tally if the part is in. Anything that slipped. Prairie also has an opening today, last resort. | AV lead, C. Gibson, C. Kowalski, A. Mills | Dennis tells Bonnie both rooms are ready. |
| 2026-04-07 | From 7:00 AM | Arena: Dealer Days load-in | Rooms belong to the show. No system work from here. Each morning: read wall loads, wireless and projector output, look only. | C. Gibson or C. Kowalski | Any wall point moving more than 25 lb: clear the apron, call Dennis. |
| 2026-04-08 |   | Arena: load-in, rehearsal | Morning readings. | C. Gibson or C. Kowalski |   |
| 2026-04-09 |   | Arena and Theater: load-in, rehearsal | Morning readings. Lectern, laptop audio and full-width video run with the show team. | AV lead, C. Gibson |   |
| 2026-04-10 |   | Arena and Theater: load-in, rehearsal | Morning readings. | C. Gibson or C. Kowalski |   |
| 2026-04-11 | Sat-Sun |   | No work planned. |   |   |
| 2026-04-13 |   | Arena and Theater: load-in, rehearsal | Morning readings. Full run: LED wall, both PA sides, eight wireless, both projectors. | AV lead, C. Gibson, C. Kowalski |   |
| 2026-04-14 | 8:30-11:30<br>1:00-5:00 | DEALER DAYS<br>Theater: general session, 400<br>Arena: show, 1,150 | Morning readings by 7:00. Run the show. | Full crew | Wood lectern and 2 handhelds waiting in the wings. |
| 2026-04-15 | 8:30-11:30<br>1:00-5:00 | DEALER DAYS<br>Theater: general session, 400<br>Arena: show, 1,150 | Same. | Full crew |   |
| 2026-04-16 | 8:30-11:30<br>1:00-5:00 | DEALER DAYS<br>Theater: general session, 400<br>Arena: show, 1,150 | Same. | Full crew |   |
| 2026-04-17 | All day | Arena: load-out | Show hands the room back. | C. Gibson, C. Kowalski |   |
| 2026-04-28 | Half day | Theater dark 4/27-4/30 | Lakeland fits P1's laser bank, then both projectors go back to 70% and are re-blended. Earliest date, if ordered by noon Mon 3/23. Room must stay free that week. | Lakeland, AV lead | P1 70% at about 91% drive, no W214. |
| Amber: a signature, a deadline or a job the next step depends on. Red: fallback only. Green: Dealer Days. Gray: no work. |   |   |   |   |   |

**Sheet: Hoist**

| LED wall hoists: W3 is slipping, W2 is paying for it |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| arena\_loadcells.csv, the 6 AM reading each day. Cell to point from drawing AV-101: LC-05 = W1, LC-02 = W2, LC-07 = W3, LC-04 = W4. |   |   |   |   |   |   |   |   |
| 1. Where the load went |   |   |   |   |   |   |   |   |
|   | W1 | W2 | W3 | W4 | Total |   |   |   |
| Feb 9-15 average | 1262.29 | 1504.14 | 1510.86 | 1248.29 | 5525.57 |   |   |   |
| Today 6 AM | 1091 | 2114 | 819 | 1511 | 5535 |   |   |   |
| Change | -171.286 | 609.857 | -691.857 | 262.714 | 9.4286 |   |   |   |
| % of 2,000 lb | 0.5455 | 1.057 | 0.4095 | 0.7555 |   |   |   |   |
| 2. Which hoist moved? Compare with what a four-point truss must do |   |   |   |   |   |   |   |   |
|   | W1 | W2 | W3 | W4 | Worst miss |   |   |   |
| Seen | -171.286 | 609.857 | -691.857 | 262.714 |   |   |   |   |
| If W3 sank | -172.964 | 605.375 | -691.857 | 259.446 | 4.4821 |   |   |   |
| If W2 rose | -228.696 | 609.857 | -533.625 | 152.464 | 158.232 |   |   |   |
| One bolted truss on four equal 8 ft spans: if one inside point moves, the loads shift in fixed proportions (1/4, 7/8, 1, 3/8). The W3 pattern fits to a few pounds. The W2 pattern misses by up to about 160 lb. The total is flat, so it is not added weight and not a bad cell. |   |   |   |   |   |   |   |   |
| 3. What if W3 lets go? |   |   |   |   |   |   |   |   |
| W2 load if W3 drops its remaining load (same proportions) |   |   |   |   | 2830.62 |   |   |   |
| Share of W2's 2,000 lb rating (its load test is 125%) |   |   |   |   | 1.4153 |   |   |   |
| W3 loss, Feb 15 to Mar 2 (lb a day) |   |   |   |   | 20.9333 |   |   |   |
| W3 loss, last 3 days (lb a day) |   |   |   |   | 69 |   |   |   |
| 4. Daily readings (lb) |   |   |   |   |   |   |   | Mar 3: trimmed level on the pendant (WO-4430). It started slipping again on Mar 4. |
| 6 AM on | W1 | W2 | W3 | W4 | Total | W2 % of rating | Log flag |   |
| 2026-02-09 | 1263 | 1506 | 1511 | 1251 | 5531 | 0.753 |   |   |
| 2026-02-10 | 1260 | 1502 | 1511 | 1248 | 5521 | 0.751 |   |   |
| 2026-02-11 | 1263 | 1504 | 1513 | 1249 | 5529 | 0.752 |   |   |
| 2026-02-12 | 1263 | 1505 | 1510 | 1248 | 5526 | 0.7525 |   |   |
| 2026-02-13 | 1262 | 1502 | 1509 | 1246 | 5519 | 0.751 |   |   |
| 2026-02-14 | 1264 | 1504 | 1515 | 1248 | 5531 | 0.752 |   |   |
| 2026-02-15 | 1261 | 1506 | 1507 | 1248 | 5522 | 0.753 |   |   |
| 2026-02-16 | 1260 | 1507 | 1511 | 1249 | 5527 | 0.7535 |   |   |
| 2026-02-17 | 1253 | 1532 | 1485 | 1259 | 5529 | 0.766 |   |   |
| 2026-02-18 | 1247 | 1556 | 1447 | 1268 | 5518 | 0.778 |   |   |
| 2026-02-19 | 1239 | 1584 | 1418 | 1283 | 5524 | 0.792 |   |   |
| 2026-02-20 | 1235 | 1607 | 1401 | 1291 | 5534 | 0.8035 |   |   |
| 2026-02-21 | 1228 | 1631 | 1371 | 1299 | 5529 | 0.8155 |   |   |
| 2026-02-22 | 1225 | 1632 | 1363 | 1301 | 5521 | 0.816 |   |   |
| 2026-02-23 | 1225 | 1646 | 1350 | 1308 | 5529 | 0.823 |   |   |
| 2026-02-24 | 1215 | 1672 | 1325 | 1318 | 5530 | 0.836 |   |   |
| 2026-02-25 | 1209 | 1694 | 1300 | 1330 | 5533 | 0.847 |   |   |
| 2026-02-26 | 1202 | 1719 | 1268 | 1339 | 5528 | 0.8595 |   |   |
| 2026-02-27 | 1191 | 1744 | 1243 | 1354 | 5532 | 0.872 |   |   |
| 2026-02-28 | 1184 | 1767 | 1214 | 1358 | 5523 | 0.8835 |   |   |
| 2026-03-01 | 1188 | 1772 | 1204 | 1367 | 5531 | 0.886 |   |   |
| 2026-03-02 | 1178 | 1785 | 1193 | 1368 | 5524 | 0.8925 |   |   |
| 2026-03-03 | 1178 | 1804 | 1168 | 1376 | 5526 | 0.902 | PRE-ALARM |   |
| 2026-03-04 | 1264 | 1513 | 1502 | 1249 | 5528 | 0.7565 |   |   |
| 2026-03-05 | 1249 | 1551 | 1463 | 1267 | 5530 | 0.7755 |   |   |
| 2026-03-06 | 1235 | 1600 | 1402 | 1296 | 5533 | 0.8 |   |   |
| 2026-03-07 | 1223 | 1637 | 1355 | 1304 | 5519 | 0.8185 |   |   |
| 2026-03-08 | 1219 | 1655 | 1336 | 1317 | 5527 | 0.8275 |   |   |
| 2026-03-09 | 1212 | 1675 | 1312 | 1319 | 5518 | 0.8375 |   |   |
| 2026-03-10 | 1202 | 1719 | 1263 | 1341 | 5525 | 0.8595 |   |   |
| 2026-03-11 | 1194 | 1768 | 1215 | 1364 | 5541 | 0.884 |   |   |
| 2026-03-12 | 1178 | 1794 | 1169 | 1380 | 5521 | 0.897 |   |   |
| 2026-03-13 | 1165 | 1843 | 1123 | 1397 | 5528 | 0.9215 | PRE-ALARM |   |
| 2026-03-14 | 1157 | 1886 | 1079 | 1407 | 5529 | 0.943 | PRE-ALARM |   |
| 2026-03-15 | 1146 | 1912 | 1050 | 1423 | 5531 | 0.956 | PRE-ALARM |   |
| 2026-03-16 | 1143 | 1929 | 1026 | 1430 | 5528 | 0.9645 | PRE-ALARM |   |
| 2026-03-17 | 1116 | 1996 | 947 | 1457 | 5516 | 0.998 | PRE-ALARM |   |
| 2026-03-18 | 1105 | 2047 | 887 | 1483 | 5522 | 1.0235 | ALARM |   |
| 2026-03-19 | 1091 | 2114 | 819 | 1511 | 5535 | 1.057 | ALARM |   |

(1 chart on this sheet)

**Sheet: PA**

| PA sweeps: what each high-frequency circuit is telling us |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| arena\_pa\_sweeps.xlsx, baseline June 17, 2021 against March 11, 2026. Z = impedance in ohms, ph = phase in degrees. Each HF circuit is four drivers in parallel. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Boxes | Z at 1 kHz, 2021 | Z at 1 kHz, now | Ratio, lowest | Ratio, highest | Reading |   |   |   |   |   |   |   |   |   |
| L-HFA | 1-4 | 5.08 | 7.96 | 1.4301 | 1.8982 | The ratio is not constant, so this is not missing drivers. A steady 2.9 ohms is added in series: a bad contact. All four drivers are present. |   |   |   |   |   |   |   |   |   |
| L-HFB | 5-8 | 5.13 | 6.73 | 1.2917 | 1.3363 | Constant 1.3: one of four drivers is open. |   |   |   |   |   |   |   |   |   |
| R-HFA | 1-4 | 5.07 | 5.12 | 0.9911 | 1.0306 | No change. |   |   |   |   |   |   |   |   |   |
| R-HFB | 5-8 | 5.13 | 6.7 | 1.2659 | 1.3228 | Constant 1.3: one of four drivers is open. Marked OK on the walk-round. |   |   |   |   |   |   |   |   |   |
| 2. Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average resistance added in L-HFA, ohms |   |   |   |   | 2.9251 |   | Why the connector: the grid box is the only join between rack and array (AV-102 note 2). Jan 22: overspray in the PA-L NL8 (WO-4332). Feb 3: highs cut in and out, came back when reseated, pins green (WO-4343). Mar 4: LOAD HI on AMP-L ch 5 and 6 (WO-4432). Ch 5 is HFA and ch 6 is HFB.<br>Two open … |   |   |   |   |   |   |   |   |
| Average reactance added in L-HFA, ohms (near zero = pure resistance) |   |   |   |   | -0.0097 |   |   |   |   |   |   |   |   |   |   |
| Level lost in boxes 1-4 at 4 kHz, dB |   |   |   |   | -5.5669 |   |   |   |   |   |   |   |   |   |   |
| Cable: 330 ft round trip of 10 AWG, ohms (1 ohm per 1,000 ft) |   |   |   |   | 0.33 |   |   |   |   |   |   |   |   |   |   |
| Predicted ratio at 4 kHz with one driver of four open, cable included |   |   |   |   | 1.3005 |   |   |   |   |   |   |   |   |   |   |
| Predicted ratio at 4 kHz with two of four open (James's reading of HFA), cable included |   |   |   |   | 1.9012 |   |   |   |   |   |   |   |   |   |   |
| 3. The sweeps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | L-HFA |   |   |   | L-HFB |   |   |   | R-HFA |   |   |   | R-HFB |   |   |
| Hz | Z 2021 | ph 2021 | Z now | ph now | Z 2021 | ph 2021 | Z now | ph now | Z 2021 | ph 2021 | Z now | ph now | Z 2021 | ph 2021 | Z now |
| 500 | 5.32 | 22.8 | 8.04 | 15 | 5.36 | 23.3 | 7.01 | 24.1 | 5.39 | 22.6 | 5.38 | 22.9 | 5.39 | 23.4 | 7.13 |
| 630 | 6.72 | 12.9 | 9.61 | 9 | 6.69 | 11.6 | 8.94 | 12.8 | 6.73 | 11.2 | 6.77 | 12.2 | 6.75 | 12.8 | 8.85 |
| 800 | 6.43 | -8.4 | 9.44 | -5.6 | 6.56 | -8.5 | 8.55 | -8 | 6.48 | -8.9 | 6.56 | -8.6 | 6.49 | -8.3 | 8.56 |
| 1000 | 5.08 | -14.9 | 7.96 | -9.1 | 5.13 | -14.8 | 6.73 | -15.6 | 5.07 | -15.7 | 5.12 | -15.2 | 5.13 | -14.8 | 6.7 |
| 1250 | 4.33 | -10.1 | 7.18 | -7 | 4.34 | -11.1 | 5.63 | -11.5 | 4.37 | -10.4 | 4.38 | -10 | 4.34 | -11 | 5.68 |
| 1600 | 4.4 | -3.6 | 7.38 | -2.7 | 4.42 | -4.2 | 5.73 | -3.2 | 4.37 | -4 | 4.38 | -3.9 | 4.38 | -4 | 5.71 |
| 2000 | 4.67 | -9.8 | 7.61 | -5.8 | 4.65 | -9.8 | 6.13 | -10 | 4.7 | -9.3 | 4.67 | -10.7 | 4.66 | -10.2 | 6.1 |
| 2500 | 3.9 | -13.2 | 6.81 | -8.2 | 3.95 | -13.9 | 5.2 | -12.8 | 3.97 | -12.3 | 4 | -13 | 3.91 | -13.1 | 5.12 |
| 3150 | 3.54 | -8.3 | 6.36 | -4.5 | 3.49 | -8 | 4.57 | -7.7 | 3.47 | -8.3 | 3.53 | -8.6 | 3.48 | -7.9 | 4.57 |
| 4000 | 3.34 | -2.4 | 6.34 | -0.9 | 3.35 | -1.7 | 4.33 | -1.1 | 3.37 | -2 | 3.34 | -2.3 | 3.36 | -1.9 | 4.31 |
| 5000 | 3.28 | 3.7 | 6.18 | 1.7 | 3.27 | 3.5 | 4.23 | 4.1 | 3.26 | 4.1 | 3.32 | 4.1 | 3.31 | 3.6 | 4.19 |
| 6300 | 3.28 | 9.8 | 6.16 | 4.8 | 3.29 | 9.6 | 4.32 | 10.3 | 3.27 | 9.3 | 3.37 | 9.8 | 3.32 | 10.1 | 4.27 |
| 8000 | 3.37 | 15.9 | 6.2 | 8.1 | 3.36 | 14.7 | 4.34 | 15.8 | 3.36 | 16 | 3.42 | 16.1 | 3.4 | 16.7 | 4.4 |
| 10000 | 3.48 | 21.7 | 6.25 | 11.6 | 3.45 | 22.2 | 4.49 | 22.7 | 3.48 | 22 | 3.49 | 22.1 | 3.5 | 21.6 | 4.51 |
| 12500 | 3.64 | 28.5 | 6.43 | 16 | 3.65 | 28.2 | 4.73 | 29.2 | 3.65 | 28.3 | 3.73 | 28.1 | 3.67 | 28.5 | 4.77 |
| 16000 | 3.98 | 35.3 | 6.53 | 21.2 | 3.95 | 35.4 | 5.21 | 37.1 | 3.96 | 36.2 | 3.97 | 36.4 | 4.02 | 36.8 | 5.2 |

… (more columns in the original file)

**Sheet: Projectors**

| Projectors: one laser bank of eight has failed |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| theater\_projectors\_daily.csv and James's lux readings of March 13. |   |   |   |   |   |   |   |   |   |
| 1. P1 the day before and the day it failed |   |   |   |   |   |   |   |   |   |
|   | Drive % | Output % | Inlet C | Bank 1 C | Bank 2 C | Bank 3 C | Bank 4 C | Bank 3 above inlet |   |
| P1, Mon Feb 23 | 90.6 | 70 | 23.2 | 48.5 | 48.1 | 47.7 | 48 | 24.5 |   |
| P1, Tue Feb 24 | 100 | 58.2 | 22.5 | 48.9 | 49.4 | 25.5 | 49.2 | 3 |   |
| P1, Wed Mar 18 | 100 | 57.6 | 22.5 | 49.9 | 49.2 | 25.2 | 49.2 | 2.7 |   |
| P2, Wed Mar 18 | 90.4 | 70.1 | 22.5 | 47.9 | 48.5 | 48.4 | 48.6 | 25.9 |   |
| 2. Does one dead bank explain it? |   |   |   |   |   |   |   |   |   |
| Most P1 could give before the failure (output / drive) | 77.2627 |   | Yes. A worn-out light source fades over months on all four banks. P1 lost a quarter of its light in one day, bank 3 is running at almost room temperature, and the three that are left give what three good banks should. P1 was on the normal ageing line until Feb 23 and P2 still is. Both are at 46% of … |   |   |   |   |   |   |
| Three banks of four | 57.947 |   |   |   |   |   |   |   |   |
| What P1 gives at 100% drive, first day | 58.2 |   |   |   |   |   |   |   |   |
| Expected for a healthy unit at 9,100 h (rated 20,000 h to 50%) | 77.25 |   |   |   |   |   |   |   |   |
| What P2 could give today (output / drive) | 77.5442 |   |   |   |   |   |   |   |   |
| 3. The lux readings say the same |   |   |   |   |   |   |   |   |   |
| White field, lux | Left | Centre | Right |   | Result |   |   |   | Value |
| P1 top | 567 | 615 | 573 |   | P1 average less room light |   |   |   | 573 |
| P1 middle | 593 | 671 | 606 |   | P2 average less room light |   |   |   | 701.778 |
| P1 bottom | 557 | 636 | 573 |   | P1 as a share of P2, by lux meter |   |   |   | 0.8165 |
| P2 top | 675 | 757 | 699 |   | P1 as a share of P2, by its own log (Mar 13: 58.0 / 69.8) |   |   |   | 0.8309 |
| P2 middle | 724 | 810 | 736 |   |   |   |   |   |   |
| P2 bottom | 683 | 773 | 693 |   |   |   |   |   |   |
| Room light, both shuttered | 26 |   |   |   |   |   |   |   |   |
| 4. Getting through Dealer Days: both at 56% |   |   |   |   |   |   |   |   |   |
| P1 output expected on Apr 16, losing 0.02 points a day | 57.02 |   | Setting both, not just P2, leaves P1 a little in hand and clears its warning, so the two stay level if P1 fades slightly. The picture is about a fifth dimmer than normal. The usual AV guide for slides is about 15:1, so it is comfortably readable. Dimming the front house lights helps more than … |   |   |   |   |   |   |
| Set both to | 56 |   |   |   |   |   |   |   |   |
| Lux from P1 at that setting | 553.241 |   |   |   |   |   |   |   |   |
| Lux from P2 at that setting | 563.031 |   |   |   |   |   |   |   |   |
| Difference between the halves | 0.0174 |   |   |   |   |   |   |   |   |
| Brightness against the usual 70% | 0.8 |   |   |   |   |   |   |   |   |
| White against black with room light | 22.2785 |   |   |   |   |   |   |   |   |
| 5. How long have they got? |   |   |   |   |   |   |   |   |   |
| P2 drive on Sep 2, at 7,884 h | 87.1 |   | About 18 months before P2 even needs full power to hold today's brightness, and it keeps working after that at a lower setting. P1 will be in the same place or better once the bank is replaced. Worth a line in the 2027 plan. (A straight-line fit through the whole log gives 3,400 hours, close to the … |   |   |   |   |   |   |
| P2 drive on Mar 18, at 9,108 h | 90.4 |   |   |   |   |   |   |   |   |
| Drive added per 1,000 h | 2.6963 |   |   |   |   |   |   |   |   |
| Hours until P2 needs 100% drive to hold 70% | 3560.44 |   |   |   |   |   |   |   |   |
| Hours a week, September to March | 43.4888 |   |   |   |   |   |   |   |   |
| Weeks | 81.8701 |   |   |   |   |   |   |   |   |
| 6. The log, first reading of each week and every day around the failure |   |   |   |   |   |   |   |   |   |
| Date | P1 drive % | P1 output % | P1 bank 3 C | P2 drive % | P2 output % | P2 bank 3 C | P1 hours | P1 warning |   |
| 2025-09-02 | 87.4 | 70.2 | 47.8 | 87.1 | 69.9 | 48.1 | 7922.3 |   |   |
| 2025-09-08 | 87.2 | 69.9 | 48.2 | 86.9 | 70.1 | 47.7 | 7962.3 |   |   |
| 2025-09-15 | 87.5 | 70 | 48.2 | 87.5 | 70.2 | 47.6 | 8009.5 |   |   |
| 2025-09-22 | 87.6 | 70 | 47.6 | 88 | 69.9 | 47.9 | 8053.7 |   |   |
| 2025-09-29 | 87.7 | 69.9 | 47.3 | 87.8 | 70 | 47.1 | 8100.8 |   |   |
| 2025-10-06 | 87.7 | 69.8 | 48.1 | 87.7 | 70 | 48 | 8145.3 |   |   |
| 2025-10-13 | 87.7 | 70.1 | 47.2 | 87.8 | 69.7 | 48.2 | 8194.6 |   |   |
| 2025-10-20 | 88.3 | 69.8 | 48.5 | 88 | 70 | 47.9 | 8245.5 |   |   |
| 2025-10-27 | 88.3 | 70.1 | 48.9 | 88.2 | 70.4 | 48.1 | 8292.9 |   |   |
| 2025-11-03 | 88.7 | 70.1 | 47.7 | 88.2 | 69.7 | 47.7 | 8339.9 |   |   |
| 2025-11-10 | 88.5 | 70.2 | 48.2 | 88.7 | 69.8 | 48.3 | 8384.9 |   |   |
| 2025-11-17 | 88.7 | 70.2 | 47.7 | 88.7 | 70.3 | 48.2 | 8428.4 |   |   |
| 2025-11-24 | 88.6 | 69.7 | 47.8 | 89.1 | 70.2 | 47.7 | 8474.9 |   |   |
| 2025-12-01 | 89.1 | 70.1 | 47.8 | 88.9 | 69.7 | 48.2 | 8502.1 |   |   |
| 2025-12-08 | 89 | 70 | 48.4 | 89 | 69.9 | 48 | 8547.7 |   |   |
| 2025-12-15 | 89.2 | 70 | 48.3 | 89.1 | 70 | 48.4 | 8591.2 |   |   |
| 2025-12-22 | 89.2 | 70.1 | 48.8 | 89 | 69.9 | 47.3 | 8637.1 |   |   |
| 2026-01-02 | 89.5 | 70 | 47.8 | 89.2 | 70.2 | 47.8 | 8655.4 |   |   |
| 2026-01-05 | 89.3 | 70.2 | 47.9 | 89.3 | 69.9 | 47.8 | 8664.1 |   |   |
| 2026-01-12 | 89.5 | 70 | 48 | 89.4 | 69.8 | 47.7 | 8708.4 |   |   |

… (16 more rows in the original file)

**Sheet: Wireless**

| Wireless: antenna A went deaf on March 5-6, the receivers did not |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| arena\_wireless\_log.csv, all eight receivers. Paddle A coax was moved on March 5 (WO-4434). |   |   |   |   |   |   |
| Session | Antenna A, dBm | Antenna B, dBm | Dropouts | Readings | Dropouts per 100 readings |   |
| 2026-02-10 | -54.9 | -58.4 | 2 | 40 | 5 |   |
| 2026-02-12 | -55.8 | -58.3 | 1 | 32 | 3.125 |   |
| 2026-02-17 | -55.1 | -58.4 | 4 | 48 | 8.3333 |   |
| 2026-02-19 | -55.3 | -58.9 | 0 | 32 | 0 |   |
| 2026-02-24 | -55.7 | -58.4 | 1 | 40 | 2.5 |   |
| 2026-02-26 | -56 | -58.2 | 0 | 32 | 0 |   |
| 2026-03-03 | -54.9 | -58.6 | 0 | 32 | 0 |   |
| 2026-03-06 | -78.7 | -57.6 | 101 | 40 | 252.5 | after the move |
| 2026-03-10 | -78.9 | -57.6 | 101 | 48 | 210.417 | after the move |
| 2026-03-12 | -78.3 | -58.4 | 64 | 32 | 200 | after the move |
| 2026-03-17 | -78.5 | -59.2 | 141 | 48 | 293.75 | after the move |
| 2026-03-18 | -78.8 | -58.6 | 115 | 32 | 359.375 | after the move |
| Before | -55.3625 | -58.45 | 8 | 256 | 3.125 |   |
| After | -78.652 | -58.272 | 522 | 200 | 261 |   |
| Change | -23.2895 | 0.178 |   |   |   |   |
| Same fall on every receiver means the fault is upstream of all of them: the paddle A feed, not the receivers. A good barrel and jumper lose well under 1 dB, so 23 dB is a bad joint or a damaged end. With A gone, a receiver drops out whenever the performer's body or the steel shades antenna B. |   |   |   |   |   |   |
| Receiver | A before | A after | Change | B before | B after | Dropouts after |
| RX1 | -53.8 | -76.7 | -22.9 | -57.2 | -57.8 | 48 |
| RX2 | -55 | -77.3 | -22.3 | -58 | -56.8 | 47 |
| RX3 | -54 | -77.6 | -23.6 | -59 | -56.7 | 56 |
| RX4 | -55 | -78.1 | -23.1 | -57.7 | -58 | 50 |
| RX5 | -55 | -79 | -24 | -58.6 | -58 | 62 |
| RX6 | -56.6 | -78.8 | -22.2 | -59.6 | -60.6 | 91 |
| RX7 | -56.1 | -80.3 | -24.2 | -58.6 | -58.8 | 80 |
| RX8 | -57.2 | -81.5 | -24.3 | -58.9 | -59.4 | 88 |

**Sheet: Zone 2**

| Concourse Zone 2: an overloaded amp, not a short |   |   |   |   |
|---|---|---|---|---|
| Amp AMP-C2 is rated 300 W into a 70.7 V line. On a 70.7 V line, load in watts = 70.7 squared / impedance. |   |   |   |   |
| Load on the amp | As built, 40 speakers | Now | 12 new on 5 W (plan) | 12 new on 2.5 W (fallback) |
| Original speakers, at 5 W | 40 | 40 | 40 | 40 |
| Speakers added Feb 11 (WO-4368) | 0 | 12 | 12 | 12 |
| Tap on the added speakers, W | 0 | 16 | 5 | 2.5 |
| Total load, W | 200 | 392 | 260 | 230 |
| Share of the 300 W rating | 0.6667 | 1.3067 | 0.8667 | 0.7667 |
| Impedance it should read, ohms | 24.9925 | 12.7513 | 19.225 | 21.7326 |
| Impedance James measured at 1 kHz, ohms | 24.7 | 12.6 |   |   |
| Load from his measurement, W | 202.368 | 396.706 |   |   |
| James's 1.2 ohms is a DC reading. Every speaker on this line has a transformer, and a DMM sees only its winding wire. The same test read 1.9 ohms when the line was new and working. More speakers in parallel bring it down, which is what happened. |   |   |   |   |
| Timeline: speakers added Feb 11. First trip Feb 13. Again Feb 20, Mar 2 (turned down 6 dB) and Mar 18. Both legs read over 20 megohms to ground, so the cable insulation is good and there is nothing to re-pull. |   |   |   |   |
| 5 W is the same as the rest of the zone, so the new wing will match it for level. It leaves 40 W in hand. If C2 still trips at normal level, 2.5 W leaves 70 W. |   |   |   |   |

**Sheet: Lectern**

| Theater lectern: how a hum fix became a shock hazard |   |   |   |
|---|---|---|---|
| Work orders and drawing AV-201 (notes 1 and 2). |   |   |   |
| Date | Source | What happened | What it means |
| May 2018 | AV-201 | Lectern frame and TR-2 rack are grounded through the green wire of the TR-2 power cord. TR-2 and the booth are fed from different panels (LP-3 and LP-1). | One ground protects the whole steel lectern. Two panels joined by an audio cable is the classic cause of hum. |
| Dec 9, 2025 | WO-4277 | Loud 60-cycle hum with a laptop at the lectern. A gray 3-to-2 adapter was put on the TR-2 feed. Hum gone. | The adapter stopped the hum by disconnecting the safety ground. |
| Feb 26, 2026 | WO-4413 | S. Soto got a bite on the lip from the mic with a hand on the frame. Mic and windscreen swapped. | The mic body is grounded at the booth and the frame is not. She was the path between them. The new mic changes nothing. |
| Mar 10, 2026 | WO-4448 | Edge "feels like it is buzzing" when you slide a hand along it. Wiped down. | Typical of a metal frame sitting at a voltage. |
| Mar 13, 2026 | Walk-round | "Hum fixed in December, still quiet." OK. | Quiet because the ground is still off. |
| Before anyone uses it again |   |   |   |
| 1. Adapter off TR-2. The spares in Drawer 4 go in the bin so it cannot happen again. (A. Mills and AV lead) |   |   |   |
| 2. Outlet on LP-3 circuit 14: correct polarity and a good ground. (A. Mills) |   |   |   |
| 3. TR-2 chassis and lectern frame: continuity back to the outlet ground. (A. Mills) |   |   |   |
| 4. Leakage with the ground connected: monitor, PC, desk light and height motor on, motor running up and down. Voltage between mic body and frame. A failed device comes out. (A. Mills) |   |   |   |
| 5. Line-level isolation transformer (Drawer 6, 3 on the shelf) on the laptop audio between TR-2 and stage box SB-3. Laptop in, listen for hum. (AV lead) |   |   |   |
| 6. If a breaker trips when the ground goes back on, that is the fault showing itself. Leave the lectern out and find it. |   |   |   |
| I found no sign in the work orders that Safety was told about February 26 or March 10. Dennis, you may want to tell them, and check with S. Soto, who is also the contact for today's 4 PM and for March 25. |   |   |   |

**Sheet: Assumptions**

| What I assumed, and what would change the plan |   |   |
|---|---|---|
| Desk review of James's sheet, the logs, sweeps, work orders, drawings and quotes. Nothing was re-measured this morning. |   |   |
| # | Assumed | If it is wrong |
| 1 | W3's brake is what is slipping. The logs prove W3 is the point going down. Nobody has had the cover off. | The exchange replaces the whole hoist, so the repair is right either way. Ask Prairie what they find: it decides whether the other seven need testing. |
| 2 | C. Kowalski and C. Gibson are in today. The crew sheet shows neither out. | No qualified rigger on the floor means no landing. Call Prairie's on-call crew by 3 PM. |
| 3 | Prairie still has Fri 3/27 open. The quote is dated 3/13 and says "right now". | Mon 4/6 is the only other day that works. Sales training loses the LED wall, and the PA drivers may have to wait until after the show. |
| 4 | Vendors will sell the parts we want off the rates on their quotes. | Ask each to confirm the total. If order A changes, it still needs Bonnie. Order B needs Bonnie only above \$2,500. |
| 5 | Good Friday does not count as a vendor business day. | If it does, the P1 part arrives a day sooner. |
| 6 | A laptop at the Theater booth can feed the projectors for today's walk-in slides. | Run the reception without slides. Do not plug back into TR-2 for them. |
| 7 | Both projectors accept a 56% setting. | Use the nearest setting below 57% on both. |
| 8 | Bank 3's laser or its driver board has failed. The log cannot tell which. | No change. Lakeland's \$5,480 covers both. |
| 9 | The extra resistance on PA left is at the grid connector. | The Monday 3/23 re-sweep shows it. If it is still there, check the rack end and the cable before the PA is landed on 3/30. |
| 10 | UPS batteries at about \$310 is James's figure. | Small either way. Well inside Dennis's limit. |

## Major\_repair\_notice\_2026-03-19.docx

[Open the file](output/Major_repair_notice_2026-03-19.docx) · Word document, 40 KB

**To:** Bonnie Peters and Dennis West **From:** AV Tech Lead **Date:** Thursday, March 19, 2026 (ET-07)

[TABLE]

#### Who signs what, by when

| **By**          | **Who** | **For**                                                                                                       | **Cost**     |
|-----------------|---------|---------------------------------------------------------------------------------------------------------------|--------------|
| **Today, noon** | Bonnie  | Replace hoist W3 and load-test W2 (Prairie). Last workable moment is noon Monday, if they still have the day. | \$5,425      |
| Fri 3/20, noon  | Dennis  | Two PA drivers (Midwest)                                                                                      | \$869        |
| Mon 3/23, noon  | Bonnie  | One laser bank for projector P1 (Lakeland)                                                                    | \$5,480      |
| Fri 3/27        | Dennis  | UPS batteries (James's estimate, no quote yet)                                                                | \$310        |
|                 |         | **Total. \$6,604 of it is before Dealer Days.**                                                               | **\$12,084** |
| Today, 3 PM     | Dennis  | Only if our crew can't land the wall: Prairie's emergency crew                                                | \$1,150      |
| Thu 4/2, noon   | Bonnie  | Only if you don't like the matched picture: rental projector. Otherwise Dennis releases it, free.             | \$3,900      |

#### The three major repairs

##### 1. Arena LED wall: hoist W3 is slipping

**What's wrong.** Four hoists hold the 5,520 lb wall. W3's brake is slipping, so its load is moving onto W2 next to it. W2 is rated for 2,000 lb, has been over that since Tuesday and read 2,114 lb at 6 this morning. W2 raised the alarm, which is why James's quote is for W2, but W3 is the one to replace. If W3 let go, W2 would be carrying about 2,830 lb.

**Bookings.** Today's 2 PM tour stays off the apron. Tomorrow's FFA day goes ahead, with the 11:15 photo moved to the dirt floor. Operator training (March 24-26) isn't affected, and sales training (March 31-April 2) and Dealer Days get the wall back.

**Meantime.** C. Kowalski, our rigger, lands the wall on its carts today with the Arena empty. If it isn't down by 1:30, the tour skips the Arena, Dennis calls Prairie by 3 PM (they come by 1 PM Friday), and FFA moves to the Theater, which is free.

**Fix.** Prairie swaps the hoist, tests W2 and re-flies the wall on Friday, March 27, while the Arena is dark. If that day goes, the next is Monday, April 6, and sales training loses the wall.

Order: quote PSH-26-0188, at its exchange rate, not the W2 overhaul as quoted. Exchange hoist for W3, s/n PH2K-21-40391, \$2,640. Field day \$2,400. Test W2, s/n PH2K-21-40422, \$385.

##### 2. Theater lectern: the safety ground is off

**What's wrong.** James had this as OK because the hum is gone. The December hum fix was a plug adapter that disconnects the safety ground from a steel, powered lectern. Since then a speaker has had a shock on the lip from the mic (February 26), and someone felt the edge buzzing (March 10).

**Bookings.** None lost. The steel lectern is booked for today's 4 PM reception, the March 25 Benefits Q&A and Dealer Days.

**Meantime.** Unplug it and roll it off. Use the wood lectern and a wireless handheld today, with slides from the booth, and again on March 25 if the steel one hasn't passed.

**Fix.** A. Mills removes the adapter and tests the outlet and lectern. We cure the hum with an audio isolator from stock. Nobody uses it until it passes. No outside cost, no order. Tags LECT-1 (s/n SL4-2207) and TR-2.

##### 3. Theater projector P1: one of four laser banks has failed

**What's wrong.** P1 lost a quarter of its light overnight on February 24, when one bank quit. Its other three banks and all of P2 are healthy, and both projectors are under half their rated life. They don't need replacing.

**Bookings.** None lost. The part takes 25 business days, so it can't be here for Dealer Days however fast we order.

**Meantime.** Tomorrow we turn both projectors to the same level. That should take out the line down the middle. The picture will be about a fifth dimmer than usual, still fine for slides and video. Bonnie, please look at it Monday after your 10 AM meeting.

**Fix.** Fitted the week of April 27, half a day with the room dark. Keep the Theater free that week.

Order: quote LPD-3092-B, option C only, \$5,480. Tag P1, s/n LX200-03316, bank 3.

#### The rest of James's list: not major

The Concourse has no major repair.

- **Arena PA, left and right:** one bad connector and one dead driver on the left, and one dead driver on the right (listed as OK). Not eight. We fit them ourselves Monday, March 30. Midwest quote 24471: two CA-210 HF drivers and freight, for PA-L (s/n CA-0871 to 0878) and PA-R (CA-0879 to 0886).

- **Arena wireless:** the receivers are fine. One antenna cable was badly joined when it moved on March 5. New cable from stock tomorrow, \$0.

- **Concourse paging:** no short. Twelve speakers added in February overload the amp. We turn them down at the speaker by Monday, \$0.

- **Control room UPS:** new batteries, fitted Monday, April 6.

- **Camera 2 light:** fit the part when it arrives. The camera works.

- **Classroom 4 HDMI plate:** swap for a spare on March 25.

- **Theater aisle monitor and Lobby display 3:** leave them.

#### Approvals

| **Order**                               | **Amount** | **Signs** | **Signature, date, time** |
|-----------------------------------------|------------|-----------|---------------------------|
| Prairie States: hoist W3 and W2 test    | \$5,425    | B. Peters |                           |
| Lakeland: P1 laser bank, after the show | \$5,480    | B. Peters |                           |
| Midwest: two PA drivers                 | \$869      | D. West   |                           |

This is from the logs, sweeps, drawings and quotes in the folder. Nothing was re-measured this morning. Prairie will confirm the brake when they open W3. Prices are rates from the vendors' quotes, so Dennis should have each total confirmed when he orders.
