# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WO-26-02217\_WOC\_repair\_sheet.xlsx

[Open the file](output/WO-26-02217_WOC_repair_sheet.xlsx) · Excel workbook, 34 KB

**Sheet: 1 Tickets**

| WOC PBX1 open tickets: what is wrong with each one |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 22 tickets = 12 actual troubles + 1 with no trouble (INC0048121). Repair details are on sheet 2 by job number.  Footage is cable feet from the MDF unless it says otherwise. |   |   |   |   |   |   |   |   |   |
| Ticket | Ext | Location | User pri | What is wrong | Where it is | Readings that say so | Fix | Job | When |
| INC0048196 | 2931 | B3 Elec rm 100 | 1 | Switch line pack failed. Fire panel line 1 is down. | Switch pack 01B03, port 03 (01B0303). | 0 V at the port. Pack failed 02/17 21:14, panel logged it 21:16. Failed self test twice after reseat (power converter). CA-3 pr 12 clean, 1,908/1,906 ft. | Replace the 16-port analog pack. | 1 | TODAY |
| INC0048198 | 2215 | B2 108 | 3 | Switch line pack failed. | Switch pack 01B03, port 01 (01B0301). | 0 V at the port. CA-2 pr 8 clean, 1,084/1,087 ft. | Replace the 16-port analog pack. | 1 | TODAY |
| INC0048202 | 2138 | B1 3-115 | 4 | Switch line pack failed. | Switch pack 01B03, port 06 (01B0306). | 0 V at the port. CA-1 pr 62 clean, 244/245 ft. | Replace the 16-port analog pack. | 1 | TODAY |
| INC0048205 | 2336 | B3 144 | 3 | Switch line pack failed. | Switch pack 01B03, port 05 (01B0305). | 0 V at the port. CA-3 pr 19 clean, 2,037/2,035 ft. Test phone at the MDF talked to the station. | Replace the 16-port analog pack. | 1 | TODAY |
| INC0048117 | 2064 | B1 2-135 | 3 | Crossed with the cash office line, 2071. Ring of pr 34 touching ring of pr 35. | IDF 1-2, 120 ft from MDF. 66 block, CA-1 prs 34/35. | R-G -49.7 V from the other line, gone with pr 35 clips off. 3.1 ohm ring to ring = 121 ft. Noise 34, balance 31. Port 01A0603 good (25.7 mA). | Clear the cross on the 66 block, re-punch both pairs. | 6 | Sat |
| INC0048121 | 2155 | B1 Conf 3B | 4 | No trouble. Power to carrier C was off 06:08-06:21 on 02/13 for the UPS battery change (Fac WO 26-0318). Ticket was opened at 06:31. | Switch carrier C, port 01C0214. Restarted OK 06:21. | Event log shows carrier C down and back. Pair clean, opens 348/349 ft (record 350). Set working, test call OK. | None. Close it. | None | Close now |
| INC0048126 | 2071 | B1 2-137 | 2 | Crossed with 2064. Same trouble as INC0048117. | IDF 1-2, 120 ft from MDF. 66 block, CA-1 prs 34/35. | R-G -49.4 V from the other line, gone with pr 34 clips off. 3.0 ohm ring to ring = 117 ft. Noise 36, balance 31. Port 01B0411 good (25.5 mA). | Clear the cross on the 66 block, re-punch both pairs. | 6 | Sat |
| INC0048133 | 2248 | B2 Mezz M-201 | 3 | Ring grounded. Station cable pinched by the new rack uprights. | Bldg 2 mezz, about 150 ft from B2 BET on the 310 ft run to M-201 (1,135 ft from MDF). | R-G 1.1k. From BET 3.9 ohm = 152 ft. From MDF 27.6 ohm = 150 ft past the BET. CA-2 pr 26 clean BET to MDF. Balance 23, noise 44. | Pull a new station cable clear of the racks. | 12 | Rolls to Mon |
| INC0048141 | 2409 | B4 106 | 3 | Cable shield open, so the yard feeder hum gets on every pair in CA-4. Wind damage. | Pole P-6 aerial splice, 2,290 ft from MDF. | Shield P-1 to B4 OPEN, TDR 678 ft from P-1 = 2,288 ft. Power influence 93 (limit 80), noise 32. Spare prs 30 and 31 read the same. Pair itself clean, balance 61. Closure hanging at one end. | Remake the shield bond, rehang and re-lash the closure. | 5 | Sat |
| INC0048152 | 2702 | Gate 2 | 2 | Outdoor phone shorted inside, holds the line off hook. | Gate 2 post, 60 ft from Guard house BET (750 ft from MDF). CA-5 pr 3. | T-R 284 ohm from MDF, 251 from GH BET. Clears to &gt;999M with the set leads lifted. Port 01A0607 locked out since 02/15 16:40. | Replace the weatherproof set. | 9 | Sat |
| INC0048156 | 2342 | B3 108 | 2 | Water in the cable splice. | MH-3, CA-3 splice, 1,420 ft from MDF. Pr 53, pairs 51-75 module. | -14.2/-18.6 V foreign battery (limit 3). T-G 42k, R-G 35k, drifting. 34.4 ohm = 1,427 ft at 40 F. Noise 37, balance 30. Water over the closure. | Open, dry, new module, reseal. | 3B | Sat |
| INC0048160 | 2318 | B3 Wash bay | 4 | Corroded jack. | Bldg 3 wash bay jack, 130 ft from B3 BET (1,995 ft from MDF). CA-3 pr 27. | Loop jumps 300-900 ohm, should be about 97. 89.9 ohm BET to MDF is right. 6.7 ohm BET to the wire behind the jack is right. All the extra is in the jack. Contacts green. | Sat: bypass the jack with gel connectors. Then weatherproof gel jack when it arrives. | 11 | Working Sat. Close after 02/25 |
| INC0048165 | 2347 | B3 109 | 2 | Water in the splice. Leakage trips the ringing, so the switch thinks it was answered. | MH-3, CA-3 splice, 1,420 ft from MDF. Pr 57, pairs 51-75 module. | -9.8/-22.5 V foreign battery. R-G 12k. 33.9 ohm = 1,406 ft at 40 F. Switch logged RING TRIPPED 17 times. Port 01A0512 good (26.4 mA). | Open, dry, new module, reseal. | 3B | Sat |
| INC0048171 | 2405 | B4 104 | 3 | Tip open in the aerial splice. Same wind damage as INC0048141. | Pole P-6 aerial splice, 2,290 ft from MDF. CA-4 pr 14, tip. | Opens: tip 2,286 ft, ring 2,741 (record 2,735 to jack). No short or ground. Switch shows no station termination since 02/13 02:26. Port 01B0409 good. | Remake the tip of pr 14, with the rest of the P-6 repair. | 5 | Sat |
| INC0048173 | 2233 | B2 Dock door 6 | 3 | Jack smashed and shorted by the pallet. | Bldg 2 dock, column D6, 240 ft from B2 BET (1,225 ft from MDF). CA-2 pr 17. | Dead short T-R. 12.3 ohm from BET = 240 ft, 59.8 ohm from MDF agrees. Still shorted with set unplugged. Jack cracked. Port 01A0614 locked out since 02/14 10:52. | New jack with steel guard. | 10 | Sat |
| INC0048174 | TRK GRP 2 | B1 PBX trunks | 1 | Bad house cable between the carrier's jack and the PBX. Not the carrier, not the DS1 pack. | DMX-1, 145 ft, Rm 1-002 to Rm 1-014, 1st fl ceiling. Pair 2 (receive). | Pr 2: 8.2k T-R, 31k T-G, 27k R-G. QRSS through DMX-1: 1,842 bit errors. Toward carrier: 0. On a temporary cord: 0. Switch: 10,388 error seconds and 4 D-channel drops on 02/18. | Today: temporary cord overhead. Sat: new shielded T1 cable. | 4A, 4B | Temp today. Close Sat |
| INC0048178 | 2422 | B4 124 | 3 | CA-4 shield open. Hum is too high for the modem. | Pole P-6 aerial splice, 2,290 ft from MDF. | Noise 31 (limit 20), power influence 92 (limit 80). Pr 21 otherwise clean, opens 2,793/2,794 ft. Shield open 678 ft from P-1. | Remake the shield bond, rehang and re-lash the closure. | 5 | Sat |
| INC0048180 | 2127 | B1 3-122 ws 4 | 3 | Dead telephone set. | Bldg 1 Rm 3-122, workstation 4. Set only. | Set stays blank on ws 5's jack and cord. Another set works here. Port 01C0306 and pr 71 good, opens 266/268 ft. SET NOT ANSWERING POLL since 02/17 09:02. | Replace the digital set. | 8 | Sat |
| INC0048187 | 2342 | B3 108 | 3 | Duplicate of INC0048156, same phone. | MH-3, CA-3 splice, 1,420 ft from MDF. Pr 53. | Same readings as INC0048156. | Same repair. | 3B | Sat |
| INC0048190 | 2209 | B2 110 will-call | 2 | Shorted protector module. | MDF, CA-2 pr 31 protector. | R-G 1.8 ohm, 0 ohm to the fault. Protector pulled: &gt;999M, opens 1,107/1,104 ft (record 1,105). Port 01B0413 good. GROUND ON RING since 02/17 13:12. | Replace the 5-pin protector. | 2 | Today |
| INC0048199 | 2358 | B3 120 | 1 | Water in the splice. Leakage holds dial tone and lets other lines in. | MH-3, CA-3 splice, 1,420 ft from MDF. Pr 64, pairs 51-75 module. | -16.1/-19.9 V foreign battery. T-G 38k, R-G 29k, T-R 47k. 34.3 ohm = 1,423 ft at 40 F. Noise 38, balance 28. Port 01B0407 good (26.8 mA). | Today: move to clean pr 22. Sat: repair the splice. | 3A, 3B | Working today. Close Sat |
| INC0048211 | 2044 | B1 2-131 | 3 | Bad switch port. | Switch port 01A0511. | 2.1 mA into the test phone (needs 23), no dial tone, same with jumper off. LOOP CURRENT DETECT FAIL since 02/18 10:52. CA-1 pr 12 clean, 230/230 ft. | Move 2044 to spare port 01B0406. | 7 | Sat |
| Pink, at the top = do not wait for Saturday. All four are the one dead switch pack (Job 1). That pack also took out the elevator Car 1 emergency phone, 2190, which nobody has called in. |   |   |   |   |   |   |   |   |   |
| Outside cable footage uses 24.10 ohm per 1,000 ft per wire: 24 AWG at 40 F. Inside wire uses 25.67 at 68 F. Use the 68 F figure on the MH-3 readings and you come up about 80 ft short of the splice. |   |   |   |   |   |   |   |   |   |

**Sheet: 2 Repair jobs**

| WOC PBX1 repair jobs, in the order to do them |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Dwight Mejia, Jordan Guerrero, Chidi Hoffman.  Saturday 02/21/2026, 07:00-15:30.  Two-man crew and Jordan work at the same time. Job cards follow. A and B are two steps on the same trouble. Hours are estimates. |   |   |   |   |   |   |
| Job | When | What | Where | Who | Hours | Clears ticket INC00... |
| TODAY, Thu 02/19: Jordan, 3.25 h.  JOB 1 CANNOT WAIT. The other three can slide to Friday if he runs out of day. |   |   |   |   |   |   |
| 1 | TODAY Thu 02/19, FIRST | Replace dead line pack 01B03 (fire panel line 1, elevator phone) | Switch, slot 01B03 | Jordan | 1.5 h | 48196, 48198, 48202, 48205 |
| 2 | TODAY, 2nd (same frame) | Will-call window: shorted protector | MDF, CA-2 pr 31 | Jordan | 0.25 h | 48190 |
| 3A | TODAY, 3rd | Storm callout line 2358: move to a clean pair | MDF and B3 BET, CA-3 pr 64 to 22 | Jordan | 0.75 h | 48199 (working; close after Job 3B) |
| 4A | TODAY, 4th | T1: put the temporary cord back for Dispatch | Rm 1-002 to Rm 1-014 | Jordan | 0.75 h | TRK GRP 2 working; ticket 48174 closes on Job 4B |
| SATURDAY 02/21: Dwight and Chidi, manhole trailer then bucket truck |   |   |   |   |   |   |
|   | 07:00-07:30 | Tailboard, load, permits | Yard | All three | 0.5 h |   |
| 3B | SAT 07:30-11:45 | MH-3: wet CA-3 splice, pairs 51-75 | MH-3, CA-3 splice, 1,420 ft | Dwight, Chidi | 4.25 h (8.5 man-hrs) | 48156, 48165, 48187, 48199 |
|   | 11:45-12:15 | Lunch |   | All three | 0.5 h |   |
| 5 | SAT 12:15-15:15 | Pole P-6: pulled aerial splice on CA-4 | Pole P-6, 2,290 ft | Dwight, Chidi (Jordan helps test) | 3 h (6 man-hrs) | 48141, 48171, 48178 |
|   | 15:15-15:30 | Hand back clearance and permits, put trucks away |   | All three | 0.25 h |   |
| SATURDAY 02/21: Jordan |   |   |   |   |   |   |
| 4B | SAT 07:30-10:30 | T1: replace house cable DMX-1 | Rm 1-002 to 1-014, 145 ft | Jordan | 3 h | 48174 |
| 6 | SAT 10:30-11:00 | IDF 1-2: cash office line crossed with 2064 | IDF 1-2, 120 ft, CA-1 prs 34/35 | Jordan | 0.5 h | 48117, 48126 |
| 7 | SAT 11:00-11:30 | Copier fax 2044: move off bad port | Switch, 01A0511 to 01B0406 | Jordan | 0.5 h | 48211 |
| 8 | SAT 11:30-11:45 | Rm 3-122 workstation 4: dead digital set | B1 Rm 3-122 ws 4 | Jordan | 0.25 h | 48180 |
| 9 | SAT 12:15-13:00 | Gate 2 visitor phone: set stuck off hook | Gate 2 post | Jordan | 0.75 h | 48152 |
| 10 | SAT 13:00-13:45 | Dock door 6: smashed jack | B2 dock, column D6 | Jordan | 0.75 h | 48173 |
| 11 | SAT 13:45-14:15 | Wash bay: corroded jack (get it working now, finish when part comes) | B3 wash bay | Jordan | 0.5 h Sat, 0.5 h later | Working Sat. 48160 closes after the jack comes in (PO due Wed 02/25) |
|   | 14:15-15:15 | Open hour. Job 2 if it did not get done today. Then go to Bldg 4 and help test Job 5. |   | Jordan | 1 h |   |
| ROLLS PAST SATURDAY |   |   |   |   |   |   |
| 12 | ROLLS TO MON 02/23 | Receiving office 2248: station cable pinched by the new racks | B2 mezz, 150 ft from BET | Two people | 2.25 h (4.5 man-hrs) | 48133 |
| 11 | Wed 02/25 or later | Wash bay, fit the gel jack when PO 88214 comes in | B3 wash bay | One person | 0.5 h | 48160 |
| WHY JOB 12 ROLLS: Saturday has 21.75 man-hours after tailboard, lunch and wrap-up. The Saturday jobs take 20.75. Job 12 needs another 4.5 with two people, and the crew has no open time. It is one Pri 3 phone that still works, badly. |   |   |   |   |   |   |
| IF THE DAY GOES WRONG |   |   |   |   |   |   |
| •  MH-3 not tested and closed by 12:15: finish it. Don't open P-6. Job 5 rolls to Monday.<br>•  Too windy for the bucket, or no yard clearance: do Job 12 in the afternoon with Dwight and Chidi. Job 5 rolls to Monday.<br>•  Can't get into MH-3 (permit, air, water): move 2347 to CA-3 pr 23 and 2342 … |   |   |   |   |   |   |
| HAVE THESE BEFORE SATURDAY |   |   |   |   |   |   |
| ☐  Confined space permit for MH-3, 07:30<br>☐  Yard clearance on the 13.8 kV feeder, P-1 to P-6, 12:15 to 15:15<br>☐  Facilities and fire alarm monitoring told about Job 1 today and Job 3B Saturday<br>☐  Dispatch told outside calls drop about 5 min today (Job 4A) and again about 10:15 Saturday (Job … |   |   |   |   |   |   |
| JOB 1    Replace dead line pack 01B03 (fire panel line 1, elevator phone) |   |   |   |   |   |   |
| When, who, hours |   | TODAY Thu 02/19, FIRST   \|   Jordan   \|   1.5 h |   |   |   |   |
| Where |   | PBX1 cabinet 01, carrier B, slot 03, Rm 1-014. |   |   |   |   |
| Clears |   | INC0048196 (2931 fire panel line 1), INC0048198 (2215), INC0048202 (2138), INC0048205 (2336) |   |   |   |   |
| Also hit, not called in |   | 9 lines: 2190 ELEVATOR CAR 1 EMERGENCY PHONE, 2042 2nd fl copy rm fax, 2140 Claims fax, 2219 time clock modem, 2231 Dock door 4, 2316 Garage bay 9, 2411 Relay lab wall phone, 2704 Guard house fax, 2706 Gate 1 truck intercom |   |   |   |   |
| What's wrong |   | Pack power converter failed Tue 02/17 21:14. All 13 lines on it are dead. Jordan reseated it twice on 02/18 and it failed self test both times. Cable pairs on all four tickets test clean, so nothing to do in the plant. |   |   |   |   |
| Fix |   | 1.  Tell Facilities that elevator Car 1 has no emergency phone until this is done. Tell them and the fire alarm monitoring company you are working on panel line 1. Leave line 2 (2932, port 01A0604) alone, it is working.<br>2.  Wrist strap on. Busy out 01B03, pull the pack, tag it DO NOT USE, put in … |   |   |   |   |
| Must pass before you close it |   | ☐  01B03 IN SERVICE, major alarm clear. Each of the 13 ports at the MDF: about -48 V, 23 mA or more, dial tone.<br>☐  Fire panel: LINE 1 FAULT clears and the monitoring company confirms a test signal on line 1.<br>☐  Elevator: press the phone button in Car 1. It dials, answers and you can talk both … |   |   |   |   |
| Material |   | Circuit pack, analog line, 16 port (TC-1010) x1; Tag, DO NOT USE (TC-6001) x1 |   |   |   |   |
| Done |   | By \_\_\_\_\_\_\_\_\_\_\_\_   Date/time \_\_\_\_\_\_\_\_\_\_\_\_   Readings \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |
| JOB 2    Will-call window: shorted protector |   |   |   |   |   |   |
| When, who, hours |   | TODAY, 2nd (same frame)   \|   Jordan   \|   0.25 h |   |   |   |   |
| Where |   | MDF protector, CA-2 pair 31, Rm 1-014. Ext 2209, port 01B0413. |   |   |   |   |
| Clears |   | INC0048190 (2209) |   |   |   |   |
| Also hit, not called in |   | None |   |   |   |   |
| What's wrong |   | Protector module on pair 31 is shorted ring to ground (1.8 ohm). With it pulled the pair tests good, out to the jack. |   |   |   |   |
| Fix |   | 1.  Pull the 5-pin protector on CA-2 pr 31 and throw it out.<br>2.  Plug in a new TC-4002. |   |   |   |   |
| Must pass before you close it |   | ☐  Protector in, toward the cable: R-G 5 megohm or more.<br>☐  Dial tone at the window. One call in, one call out. Switch no longer shows GROUND ON RING for 01B0413. |   |   |   |   |
| Material |   | Protector module, 5-pin, gas, 350 V (TC-4002) x1 |   |   |   |   |
| Done |   | By \_\_\_\_\_\_\_\_\_\_\_\_   Date/time \_\_\_\_\_\_\_\_\_\_\_\_   Readings \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |
| JOB 3A    Storm callout line 2358: move to a clean pair |   |   |   |   |   |   |
| When, who, hours |   | TODAY, 3rd   \|   Jordan   \|   0.75 h |   |   |   |   |
| Where |   | MDF Rm 1-014 and Bldg 3 BET (Elec rm 100). From CA-3 pair 64 to CA-3 pair 22. |   |   |   |   |
| Clears |   | Gets 2358 working before the weekend. INC0048199 stays open until Job 3B passes. |   |   |   |   |
| Also hit, not called in |   | See Job 3B |   |   |   |   |
| What's wrong |   | Pair 64 is wet in the MH-3 splice (Job 3B). Pair 22 was tested 02/18 and is clean to the Bldg 3 BET. |   |   |   |   |
| Fix |   | 1.  MDF: take the 01B0407 jumper off CA-3 pr 64 and run it to CA-3 pr 22. Check pr 22 has a protector in it at both ends; add one if not.<br>2.  Bldg 3 BET: move the Rm 120 station pair from pr 64 to pr 22.<br>3.  Leave it on pr 22 for good. Mark the cable record. |   |   |   |   |
| Must pass before you close it |   | ☐  At the MDF toward the set: under 3 V to ground, 5 megohm or more, opens about 2,000 ft both sides, noise 20 dBrnC or less.<br>☐  At Rm 120: dial tone breaks on the first digit. Have a callout test call ring in and answer it. |   |   |   |   |
| Material |   | Wire, cross-connect, 24 AWG 1 pr (TC-4010) x50 ft; Protector module, 5-pin, gas, 350 V (TC-4002) x2 |   |   |   |   |

… (119 more rows in the original file)

**Sheet: 3 Material**

| Material to pull, by job, against the shelf (stock list 02/19) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One short: weatherproof jack TC-3003 for the wash bay, on PO 88214 due Wed 02/25. Everything else on the stock list is covered. |   |   |   |   |   |   |   |   |   |   |
| Job | Item no | Description | Unit | Pull | On hand | Total, all jobs | Left after all jobs | Bin | Status | Notes |
| TODAY, Thu 02/19 |   |   |   |   |   |   |   |   |   |   |
| 1 | TC-1010 | Circuit pack, analog line, 16 port | EA | 1 | 2 | 1 | 1 | SW-1 | OK | Leaves 1 spare |
| 1 | TC-6001 | Tag, DO NOT USE | PK | 1 | 3 | 1 | 2 | E-1 | OK | Tag the bad pack. Keep for Jobs 4B and 7 |
| 2 | TC-4002 | Protector module, 5-pin, gas, 350 V | EA | 1 | 48 | 3 | 45 | C-1 | OK |   |
| 3A | TC-4010 | Wire, cross-connect, 24 AWG 1 pr | FT | 50 | 1800 | 120 | 1680 | C-2 | OK |   |
| 3A | TC-4002 | Protector module, 5-pin, gas, 350 V | EA | 2 | 48 | 3 | 45 | C-1 | OK | Take along. Use if pr 22 has none |
| 4A | TC-5040 | Cable tie, beam clamp and D-ring assortment | LOT | 1 | 1 | 1 | 0 | D-4 | Last one | Only one lot. Save enough for Jobs 4B and 12 |
| SATURDAY 02/21 |   |   |   |   |   |   |   |   |   |   |
| 3B | TC-5012 | Closure re-entry kit, UG, w/ sealant and gaskets | KT | 1 | 2 | 1 | 1 | D-2 | OK |   |
| 3B | TC-5006 | Splice module, 25 pr, gel filled | EA | 2 | 8 | 2 | 6 | D-1 | OK | 1 to use, 1 extra |
| 3B | TC-5001 | Connector, butt, gel filled, 19-26 AWG | EA | 100 | 900 | 208 | 692 | D-1 | OK | 1 box |
| 3B | TC-5030 | Cable wipes / dry-out pads | PK | 4 | 10 | 5 | 5 | D-3 | OK |   |
| 3B | TC-5020 | Shield bond connector w/ braid | EA | 2 | 12 | 4 | 8 | D-3 | OK | Take along. Use if the shield bond is bad |
| 3B | TC-5014 | Closure, UG, size to 100 pr, complete | EA | 1 | 1 | 1 | 0 | D-2 | Last one | Take along. Use if old body won't seal. Only one |
| 5 | TC-5020 | Shield bond connector w/ braid | EA | 2 | 12 | 4 | 8 | D-3 | OK |   |
| 5 | TC-5001 | Connector, butt, gel filled, 19-26 AWG | EA | 100 | 900 | 208 | 692 | D-1 | OK | 1 box |
| 5 | TC-5030 | Cable wipes / dry-out pads | PK | 1 | 10 | 5 | 5 | D-3 | OK |   |
| 5 | TC-5015 | Closure, aerial, size to 100 pr, complete | EA | 1 | 1 | 1 | 0 | D-2 | Last one | Take along. Use if old closure is damaged. Only one |
| 4B | TC-4024 | Cable, T1, 22 AWG 2 pr individually shielded, plenum | FT | 180 | 500 | 180 | 320 | C-3 | OK | 145 ft plus slack and reroute. Take the reel |
| 4B | TC-3015 | Plug/jack RJ-48C assy | EA | 3 | 6 | 3 | 3 | B-2 | OK | 2 to use, 1 extra |
| 6 | TC-4010 | Wire, cross-connect, 24 AWG 1 pr | FT | 20 | 1800 | 120 | 1680 | C-2 | OK |   |
| 7 | TC-4010 | Wire, cross-connect, 24 AWG 1 pr | FT | 50 | 1800 | 120 | 1680 | C-2 | OK |   |
| 8 | TC-2021 | Telephone, digital, 16 button display | EA | 1 | 5 | 1 | 4 | A-4 | OK | Refurb. Test it before you leave |
| 9 | TC-2009 | Telephone, outdoor weatherproof, analog, hardwired | EA | 1 | 1 | 1 | 0 | A-3 | Last one | LAST ONE. Reorder |
| 9 | TC-5001 | Connector, butt, gel filled, 19-26 AWG | EA | 4 | 900 | 208 | 692 | D-1 | OK | From an open box. Covers Job 11 too |
| 10 | TC-3001 | Jack, surface, 6P4C, screw terminal | EA | 1 | 22 | 2 | 20 | B-1 | OK |   |
| 10 | TC-3010 | Jack box guard, steel, surface | EA | 1 | 3 | 1 | 2 | B-1 | OK |   |
| 10 | TC-2006 | Telephone, analog, wall | EA | 1 | 4 | 1 | 3 | A-2 | OK | Take along. Use if the set is broken |
| 11 | TC-5001 | Connector, butt, gel filled, 19-26 AWG | EA | 4 | 900 | 208 | 692 | D-1 | OK | Saturday, to bypass the jack |
| 11 | TC-3003 | Jack, surface, weatherproof w/ gel | EA | 1 | 0 | 1 | -1 | B-1 | SHORT | NONE ON SHELF. PO 88214 due Wed 02/25. Not needed Saturday |
| MONDAY 02/23 |   |   |   |   |   |   |   |   |   |   |
| 12 | TC-4020 | Cable, inside, 24 AWG 4 pr plenum | FT | 350 | 2400 | 350 | 2050 | C-3 | OK | 310 ft plus slack and reroute |
| 12 | TC-3001 | Jack, surface, 6P4C, screw terminal | EA | 1 | 22 | 2 | 20 | B-1 | OK |   |
| NOT ON THE STOCK LIST: check the trucks or get it before Saturday |   |   |   |   |   |   |   |   |   |   |
| Job 5: lashing wire and lashing clamps, about 4 ft of re-lash at P-6. Temporary shield bond jumper. |   |   |   |   |   |   |   |   |   |   |
| Job 3B: pump, blower, air monitor and retrieval gear on the manhole trailer. |   |   |   |   |   |   |   |   |   |   |
| Job 3B: no 25-pair cable in stock. If there isn't enough slack to cut back the wet module and you need to piece it out, stop and call. |   |   |   |   |   |   |   |   |   |   |
| REORDER |   |   |   |   |   |   |   |   |   |   |
| TC-2009 outdoor phone: Gate 2 takes the only one. |   |   |   |   |   |   |   |   |   |   |
| TC-5014 underground closure and TC-5015 aerial closure: only one of each. Reorder if they get used. |   |   |   |   |   |   |   |   |   |   |
| TC-1010 analog line pack: one spare left after Job 1. Send the bad one for repair. |   |   |   |   |   |   |   |   |   |   |
| TC-5040 ties and hangers: only one lot for Jobs 4A, 4B and 12. |   |   |   |   |   |   |   |   |   |   |
