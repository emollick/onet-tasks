# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BDR\_Fault\_Workbook\_2026-01-15.xlsx

[Open the file](output/BDR_Fault_Workbook_2026-01-15.xlsx) · Excel workbook, 68 KB

**Sheet: Summary**

| Beaverdam Ridge: what is broken and what we do about it |   |   |   |   |   |
|---|---|---|---|---|---|
| Thuy Garza to Joyce Meyer, Thursday, January 15, 2026. Readings through Tuesday, January 13. |   |   |   |   |   |
| Where the 68 open tickets come from |   |   |   |   |   |
| ID | Cause | Repair | When | Work order | Open tickets |
| P1 | Cold-opening splice SP-2, vault V-12 | Replace the splice | Fri Jan 16 | WO-1 | 12 |
| P2 | DC-7 not passing AC, vault V-7 | Replace the coupler | Tue Jan 20 | WO-7 | 9 |
| P3 | PS-1 battery 3 dead | Put in the shop battery; move the self-test off Monday | Fri Jan 16 | WO-4 | 3 |
| P4 | Evening return noise from L-14 | Repair the drop, fittings and TV leg | Fri Jan 16 | WO-5 | 3 |
| P5 | A2 return pad left at 11 dB (should be 3) | Put the 3 dB pad back | Tue Jan 20 | WO-8 | 9 |
| P6 | Wet riser cable, B1-T4 to B1-T5 | Replace 118 ft of riser cable | Fri Jan 16 | WO-2 | 8 |
| P7 | B1 forward pad left at 0 dB (should be 4) | Put the 4 dB pad back | Fri Jan 16 | WO-3 | 8 |
| U1 | HC-211 room wiring | Remake the room connection | Thu Jan 29 | WO-9 | 2 |
| U2 | L-21 added splitter | Take out the added splitter, wire it correctly | Thu Jan 29 | WO-10 | 2 |
| U3 | R-08 drop | Replace the drop | Thu Jan 29 | WO-11 | 2 |
| U4 | D-05 signal leaking in | Find and close the leak | Thu Jan 29 | WO-12 | 1 |
| U5 | L-31 signal leaking in | Find and close the leak | Thu Jan 29 | WO-13 | 1 |
| U6 | HA-206 modem losing power | Replace the eMTA and its power adapter | Fri Jan 16 (3:30 PM; else Thu Jan 29) | WO-6 | 2 |
| X1 | Resident's own equipment, not the network | Phone the resident | By Fri Jan 16 | - | 5 |
| X2 | Our CCAP upgrade, Dec 22 | Close, no work | Close now | - | 1 |
| Total |   |   |   |   | 68 |
| Needs you today, Thursday, January 15 |   |   |   |   |   |
| 1 | Send Notice 1 (Friday work) so that it reaches Mr. Stallworth before 12:00 noon today. If it does not, Friday's three outages are not allowed. Send Notice 2 (Tuesday, 1:00 AM) with it. Its last moment is 4:30 PM Friday, because Monday is a holiday there. |   |   |   |   |
| 2 | Fill in the night contact number on the notices. It is marked in yellow. No phone numbers were in the folder. |   |   |   |   |
| 3 | Confirm James Patterson can watch the headend at the times on the Crew plan sheet. Several repairs are proved from there after the crew has left. |   |   |   |   |
| 4 | Have the shop test battery BT-1200 today: 920 mhos or more and 12.6 V or more after resting an hour off the charger. If it fails, release PR-1189 today. |   |   |   |   |
| 5 | Have the office phone L-14 (2:15 PM Friday) and HA-206 (3:30 PM Friday) to confirm someone is home. |   |   |   |   |
| 6 | Decide who starts the generator if power fails between Friday night and Tuesday. Until Tuesday it is the only thing that brings the Health Center phones back during a power failure. |   |   |   |   |
| Purchase requests: no to all four |   |   |   |   |   |
| Request | Item and cost | Reason | What would change the answer | Answer | Cost \$ |
| PR-1186 | DC pack for A3, HC-2211 | The pack is good: 24.0 VDC out, 8 mV ripple, and it is rated down to 38 VAC. It quits because DC-7 starves it. The AC is 52.8 V going into DC-7 and 44.2 V coming out. | A3 still dropping out with 52 VAC or more at its input after Tuesday. | NO | 385 |
| PR-1187 | Amp module for B2, HC-2204, with overnight freight | B2 is overdriven, not dying. We took 4 dB out ahead of it on Jan 9. Input is 24.4 against a design 20.6 and output is 54.0 against 50.0. MER on the street was 38 to 39 until that morning. Leave the shelf module on the shelf. | B2 output MER still under 37 dB with the B1 pad back at 4 and B2 output at 50 +/- 1. | NO | 1640 |
| PR-1189 | One battery for PS-1 position 3 | The shop has one on the charger (BT-1200, 03/2023). It goes in Friday, before the ice. A new one ordered today arrives about Jan 21 or 22, after the crew has gone to Brevard. Batteries 1 and 2 still test at 94% and 90% of new, but they are six years old, so plan a full set of three in this year's … | BT-1200 tests under 920 mhos or under 12.6 V rested. Then yes, today. | NO | 268 |
| PR-1190 | 20 eMTAs | Modem age is not the problem. We have already swapped five (R-04, R-21, R-22, R-24, HC-101) and fixed nothing. Only one unit on site needs a modem, HA-206, and the shop has four. | Nothing in these readings. | NO | 1980 |
| Total | Not spent |   |   |   | 4273 |

**Sheet: Faults**

| Every fault, with the readings that prove it |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| P = plant fault, affects more than one home. U = fault in one home. Dates are the dates of the readings. |   |   |   |   |   |   |   |   |   |   |
| ID | Fault | Exact location | Readings that prove it | What else it could have been, and why not | Repair | Parts | Units affected | Open tickets | How sure, and what reading would settle it | When, work order |
| P1 | Hardline splice SP-2 opens when it gets cold | Vault V-12 on Rhododendron Way. Cable run B2-T3 to B2-T4 (335 ft). Splice is 168 ft from T3 and 167 ft from T4. | 120 T4 timeouts, all on the 19 modems past the splice, all when it was 22 F or colder, on 8 mornings. None on R-01 to R-15 or R-17.<br>On those mornings transmit at 17.8 MHz goes from about 35 to the 51 maximum and only about 12 dB up at 37.0 MHz. Downstream at 849 MHz does not move. Losing the low … | B2 module: T1 to T3 are fed by the same amp and never drop. T4 pedestal: opened and tightened Dec 30, and it failed again the next morning. Modems: four swapped on this street, no change. A fault at T3 or T4 alone would echo at 335 ft, not 167. | Cut out SP-2, cut back to clean dry cable, new pins both sides, new splice and heat shrink. | SP-0500 x1<br>CN-0500 x2<br>HS-0014 x2 | 19: R-16, R-18 to R-28, R-30 to R-36. (R-29 has no service.) R-16 is on the T4 pedestal, not T3 as the unit list says. | 12 | Certain of the location. It cannot be proved on a warm afternoon. Saturday's 6 AM poll settles it: no T4 timeouts overnight and no tap 10 echo. | Fri Jan 16, first job<br>WO-1 |
| P2 | DC-7 has high resistance in its AC path and starves amp A3 | Coupler DC-7 in vault V-7 on the back drive, 408 ft past amp A2 and 412 ft before A3. | 52.8 VAC on the A2 side (Jan 7), 44.2 VAC on the A3 side (Jan 12): 8.6 V lost in a part that should lose almost none. At 1.4 A that is about 6 ohms and 12 watts of heat, which is why the V-7 lid was bare and dry at 12 F on Jan 9.<br>A3 gets 43.3 VAC on utility power. When PS-1 goes to inverter its … | A3 pack: 24.0 VDC, 8 mV ripple, in range. "AC is getting through" is true on utility power only. Cable: 820 ft of .500 at 1.4 A loses 2 V, not 10.5. RF through DC-7 is normal (A3 input within 0.5 dB of design), so only its AC path is bad. | Replace DC-7 with the power-passing DC-8 from the shelf. Not the indoor DC-8 (DC-0208), which passes no AC. | DC-1508 x1<br>CN-0500 x2<br>HS-0014 x2<br>(reuse the tap-leg terminator) | 38: all Health Center units in service and nurse stations NS1 to NS3. | 9 | Certain that the loss is between the two sides of DC-7. Not certain whether it is the coupler or a connector pin on it, so WO-7 replaces both. Both sides read minutes apart on Tuesday will show which. | Tue Jan 20, 1:00 AM<br>WO-7 |
| P3 | PS-1 battery 3 is dead, so the site has minutes of backup, not hours | PS-1, Commons basement, battery position 3. | Battery 3 rests at 11.3 V and 395 mhos, case swollen. Batteries 1 and 2: 12.7 V and 1,085 mhos, 12.6 V and 1,040 mhos. New is about 1,150.<br>Jan 4: utility failed 5:22:10 AM, low-battery cutoff 5:43:28 AM. 21 minutes.<br>Self-test Jan 5 failed: 33.5 V in the fourth minute. The same test read 36.9 … | Charger: the string floats at 40.6 V, normal. Batteries 1 and 2 float at 13.9 V; only battery 3 is low. | Replace battery 3 with the shop battery. Move the Monday 3:00 AM self-test, which would drop the Health Center on a holiday. | BT-1200 x1<br>GN-0020 (leave on site) | 182: every modem on site. | 3 | Certain. Not certain of BT-1200, which came off another site. Today's shop test settles it: 920 mhos or more. | Fri Jan 16<br>WO-4 |
| P4 | Unit L-14 puts noise on the return for the whole campus every evening | Unit L-14, tap A2-T3, 123 ft drop. Best fit: drop or fittings open to outside signals, plus a noisy device in the TV corner. | Return SNR at 17.8 MHz drops from 36.4 to about 22 dB from 5 to 10 PM, every evening, all four channels. About 29 since the Dec 17 pad change: less, not gone.<br>Evenings were clean Dec 22 to Jan 1. L-14 was off from 11:12 AM Dec 22 to 3:38 PM Jan 2. The noise was back at 5 PM Jan 2.<br>More … | R-09 was away nearly the same days, but it is on leg B. L-09 was still off Jan 2 when the noise came back. L-22 was back Dec 28 with no noise. D-22 does not match the dates. | Repair the drop and every fitting, replace the splitter, put a high-pass filter on the TV leg. | CN-0006 x6<br>SL-0002 x1<br>FL-0042 x1<br>TM-0075 x1<br>If the drop is bad: CB-1103 130 ft, CN-0011 x2 | 182: shared return port. D-08 and HA-210 have open tickets. | 3 | Confident, not certain. It rests on timing, on the leg test and on L-14's own readings. Nobody has measured it at the tap. Friday 5 PM to 10 PM settles it: 35 dB or better on all four channels. | Fri Jan 16, 2:15 PM (resident is home Fridays after 1)<br>WO-5 |
| P5 | Amp A2 return pad is 11 dB; design is 3. We did this Dec 17. | Amp A2, Laurel Loop, return output pad. | Pad found 11 dB on Jan 7; design 3 dB. All 77 modems behind A2 went up 8 dB between 6 AM and 2 PM on Dec 17.<br>25 now transmit above our 48.0 limit; 10 are stuck at the 51.0 maximum. Before the change the highest was 44.2 in the Health Center and 43.5 on Laurel Loop.<br>Downstream to the same … | HC-101: new eMTA and new fittings on Dec 19, no change. Nothing else on leg A changed that day. | Put the 3 dB pad back and record levels. Only after L-14 is proved quiet, or the noise goes back up. | PA-0075, 3 dB x1 | 77 raised 8 dB: all 39 on Laurel Loop and all 38 in the Health Center. 23 of them over the limit for this reason alone: L-01, L-02, L-03, L-04, L-05, L-06, L-07, L-08, L-09, L-10, L-12, L-22, HC-101, HC-102, HC-103, HC-104, HC-105, HC-106, HC-111, HC-112, HC-205, HC-301, HC-312. | 9 | Certain. | Tue Jan 20, during the DC-7 outage<br>WO-8 |
| P6 | Riser cable soaked by the Jan 2 heating leak | Hawthorn Hall, RG-11 from B1-T4 (2E closet) to B1-T5 (3E closet), 118 ft, through the 2E ceiling and the Stair 2 chase. | All 13 third-floor modems lost signal after the leak: 5 dB at 849 MHz on Jan 3, 7 on Jan 5, 10 on Jan 8 and 12 by Jan 12 with B1's extra 4 dB taken out. Only 3 to 4 dB at 261 MHz. Loss that climbs with frequency is water in the cable.<br>B1-T4 on the second floor has not moved. B1-T5 and B1-T6 … | B1: every other Hawthorn Hall tap held its level. Taking out the B1 pad hid this for one day and caused P7. | Pull new riser-rated RG-11 beside the old one, cut over, leave the old one dead and tagged. | CB-1109 (CATVR) 118 ft plus slack<br>CN-0011 x2<br>Not CB-1107, which is not riser-rated | 13: HA-301, HA-302, HA-304 to HA-314. (HA-303 has no service.) | 8 | Certain of the section. It is still getting worse, about 0.5 dB a day. | Fri Jan 16<br>WO-2 |
| P7 | Amp B1 forward pad is 0 dB; design is 4. We did this Jan 9. | Amp B1, Hawthorn Hall riser room, forward pad. | Pad found 0 dB on Jan 12. B1 output 49.2 at 849 MHz against a design 45. B2 input 24.4 against 20.6, output 54.0 against 50.0.<br>MER fell between 6 AM and 2 PM on Jan 9 on every leg B modem: Rhododendron Way 38.5 to 31, Hawthorn Hall floors 1 and 2 from 39 to 35. B2 output MER 31. | B2 module dying: its input was already down to 35.0, and the street read 38 to 39 the morning before the pad came out. Eight "all channels tiling" tickets date from that afternoon on. | Put the 4 dB pad back, after the riser is fixed. Record B1 levels and check B2. | PA-0075, 4 dB x1 | 75: all 40 in Hawthorn Hall and all 35 on Rhododendron Way. | 8 | Certain. If B2 output MER is still under 37 dB with its output at 50, the module question is open again. | Fri Jan 16<br>WO-3 |
| U1 | Poor center contact in the room cable | Unit HC-211, tap A3-T4. Between the wall and the modem, where the bed was moved Jan 3. | Jan 3, between 6 AM and 2 PM: the return path lost 6 to 8 dB, worst at the low end. 17.8 MHz no longer locks. Downstream did not change. 12 drop-offs since Jan 4. | Not A3 or A3-T4: the other five modems on the tap are normal. | Remake both ends of the room cable or replace it; clear it of the bed. | CN-0006 x2<br>CB-0612 25 ft<br>CM-3010 not needed | 1 | 2 | Sure it is in this unit. Not sure which connector. Transmit at each joint, wall plate then modem, settles it. | Thu Jan 29<br>WO-9 |
| U2 | Added splitter in the house | Unit L-21, tap A2-T4. Splitter put in Dec 28 for two bedroom TVs. | From Dec 29 every downstream channel is 8 dB lower and the return needs 8 dB more. Transmit 51.0 and still 6 dB low at the CCAP. | Tap and drop were normal Dec 28. The A2 pad adds to it but does not explain it. | 2-way splitter at the entry, modem on one leg, a 4-way for the TVs on the other. | SL-0002 x1<br>SL-0004 x1<br>CN-0006 x8<br>TM-0075 x2 | 1 | 2 | Certain. The Tuesday pad brings transmit to about 49.6, still over 48.0. | Thu Jan 29<br>WO-10 |
| U3 | Water in the drop | Unit R-08, tap B2-T2, 106 ft drop. | Between 2 PM Dec 23 and 6 AM Dec 24: 261 MHz fell 5 dB, 741 fell 19, 849 fell 22. Level at 849 will be -10.4 once the B1 pad is back; limit is -8. | Tap B2-T2 is good: the other five units on it did not move. | Replace the drop. | CB-1103 120 ft<br>CN-0011 x2 | 1 | 2 | Sure of the drop side. Not sure it is the cable and not the tap port. The level at the tap port settles it before any cable is laid. | Thu Jan 29<br>WO-11 |
| U4 | Outside signal leaking in at 741 MHz | Unit D-05, tap A1-T1, 102 ft drop. | MER 27.6 dB at 741 MHz, 39 on the others, since the first poll Dec 15. Level is normal. | Tap and plant: the other six units on the tap read 39 dB at 741 MHz. | Find and remake the loose or broken fitting; replace the drop if the shield is broken. | CN-0006 x4<br>SL-0002 x1 | 1 | 1 | Likely a nearby cell carrier. A sweep of 730 to 750 MHz at the set with the drop unhooked at the tap settles where it gets in. | Thu Jan 29<br>WO-12 |
| U5 | Outside signal leaking in at 741 MHz | Unit L-31, tap A2-T6, 148 ft drop. | MER 28.0 dB at 741 MHz, 37.5 to 38.7 on the others, since the first poll Dec 15. Level is normal. | Tap and plant: the other five units on the tap read 38 to 39 dB at 741 MHz. | Same as D-05. | CN-0006 x4<br>SL-0002 x1 | 1 | 1 | Same as D-05. | Thu Jan 29<br>WO-13 |
| U6 | Modem keeps losing power and restarting | Unit HA-206, tap B1-T3. Modem, its power adapter or the outlet. | 49 power-on resets from Dec 8 to Jan 12, about 3 minutes each, any hour. Signal levels and MER are normal. | Not RF: a signal fault logs T3 or T4 timeouts. This unit logs none. | Swap the eMTA and its adapter; plug it straight into a wall outlet. | CM-3010 x1 | 1 | 2 | Sure it is power. Not sure if it is the modem or the outlet. No resets for three days after the swap settles it. | Fri Jan 16 if time, else Thu Jan 29<br>WO-6 |
| Ticket count goes to the main cause. Two tickets have a second cause, shown on the Tickets sheet. Six more tickets are not network faults (X1, X2). |   |   |   |   |   |   |   |   |   |   |
| A3 at 35 V is calculated from the span table footage, loop resistance and amp power draws. The same calculation gives 43.4 V on utility power; Jeffrey measured 43.3. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tickets**

| Every open ticket and its cause |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 68 open tickets, export of January 14, 2026, 8:40 AM. Filter column F to see one fault at a time. |   |   |   |   |   |   |   |   |   |   |
| Ticket | Opened | Unit | Category | What the caller said | Cause | Cause in words | Reading for this unit | Fixed by | Date | Close it when |
| CV25-4450 | 2025-12-16 18:15 | D-08 | Internet | Cuts out every evening around the news. | P4 | Evening return noise from L-14 | Return SNR at 17.8 MHz averaged 21.8 dB from 5 to 10 PM on Dec 16; about 36.4 the rest of the day. Last evening on file (Jan 12): 28.6. | WO-5 | Fri Jan 16 | Return SNR 35 dB or better on all four channels, 5 to 10 PM, Fri Jan 16 through Mon Jan 19. |
| CV25-4452 | 2025-12-16 19:45 | HA-210 | Phone | Evening calls break up. Wants to know when it will be fixed for good, not just better. | P4 | Evening return noise from L-14 | Return SNR at 17.8 MHz averaged 21.8 dB from 5 to 10 PM on Dec 16; about 36.4 the rest of the day. Last evening on file (Jan 12): 28.6. | WO-5 | Fri Jan 16 | Return SNR 35 dB or better on all four channels, 5 to 10 PM, Fri Jan 16 through Mon Jan 19. |
| CV25-4460 | 2025-12-18 09:15 | L-01 | Internet | Upload is terrible since yesterday. Cannot send photos at any hour. | P5 | A2 return pad left at 11 dB (should be 3) | Transmit 43.2 dBmV before 1:40 PM on Dec 17, 51.0 now (modem maximum); arrives -0.6 at the CCAP. | WO-8 | Tue Jan 20 | Transmit 48.0 dBmV or less (about 8 dB below today). |
| CV25-4461 | 2025-12-18 13:50 | HC-103 | Phone | Other party cannot hear resident well, she hears them fine. All day, not just evenings. | P5 | A2 return pad left at 11 dB (should be 3) | Transmit 44.2 dBmV before 1:40 PM on Dec 17, 51.0 now (modem maximum); arrives -1.3 at the CCAP. | WO-8 | Tue Jan 20 | Transmit 48.0 dBmV or less (about 8 dB below today). |
| CV25-4467 | 2025-12-19 02:40 | HC-NS1 | Phone | Nurse station phone and both hall phones dead about 10 minutes at 2:15 am. Back now. | P2 | DC-7 not passing AC, vault V-7 | Modem off Dec 19 2:14:49 AM, back 2:25:05 AM. Utility failed 2:14:22 AM. | WO-7 | Tue Jan 20 | All 38 Health Center modems stay online through the Wed Jan 21, 3:00 AM self-test. |
| CV25-4468 | 2025-12-19 08:10 | HC-207 | Phone | Phone and TV both went off in the night. Aide says whole building. | P2 | DC-7 not passing AC, vault V-7 | Modem off Dec 19 2:14:53 AM, back 2:23:51 AM. Utility failed 2:14:22 AM. | WO-7 | Tue Jan 20 | All 38 Health Center modems stay online through the Wed Jan 21, 3:00 AM self-test. |
| CV25-4470 | 2025-12-19 11:20 | HC-101 | Phone | One-way audio on calls, daytime too. Started this week. | P5 | A2 return pad left at 11 dB (should be 3) | Transmit 43.5 dBmV before 1:40 PM on Dec 17, 51.0 now (modem maximum); arrives -0.5 at the CCAP. | WO-8 | Tue Jan 20 | Transmit 48.0 dBmV or less (about 8 dB below today). |
| CV25-4484 | 2025-12-20 10:30 | L-06 | Internet | Video calls freeze on the other person's end. Started Thursday. | P5 | A2 return pad left at 11 dB (should be 3) | Transmit 43.0 dBmV before 1:40 PM on Dec 17, 51.0 now (modem maximum). | WO-8 | Tue Jan 20 | Transmit 48.0 dBmV or less (about 8 dB below today). |
| CV25-4487 | 2025-12-21 16:20 | HA-206 | Internet | Internet drops any time of day for 2 or 3 minutes, all the lights go out and start over. | U6 | HA-206 modem losing power | 49 power-on resets, Dec 8 to Jan 12, about 3 minutes each. Levels, MER and transmit are normal. No other unit on its tap does this. | WO-6 | Fri Jan 16 (3:30 PM; else Thu Jan 29) | No power-on resets for three full days. |
| CV25-4489 | 2025-12-22 08:05 | HC-NS2 | Phone | 3 am outage again at the Health Center, about 8 minutes. Night supervisor logged it. | P2 | DC-7 not passing AC, vault V-7 | Modem off Dec 22 3:00:12 AM, back 3:10:23 AM. PS-1 self-test 3:00:04 to 3:05:04 AM. | WO-7 | Tue Jan 20 | All 38 Health Center modems stay online through the Wed Jan 21, 3:00 AM self-test. |
| CV25-4492 | 2025-12-22 10:24 | HC-308 | Internet | No internet or phone right now, mid-morning. | X2 | Our CCAP upgrade, Dec 22 | All 180 modems then online went off 10:15 AM and were back by 10:44 AM, Dec 22. Site log: CCAP software upgrade. | None | Close now | Tell the caller it was our planned upgrade. |
| CV25-4499 | 2025-12-23 09:40 | HC-105 | Phone | Family says her voice cuts in and out on every call. | P5 | A2 return pad left at 11 dB (should be 3) | Transmit 44.0 dBmV before 1:40 PM on Dec 17, 51.0 now (modem maximum); arrives -0.9 at the CCAP. | WO-8 | Tue Jan 20 | Transmit 48.0 dBmV or less (about 8 dB below today). |
| CV25-4506 | 2025-12-23 14:10 | D-17 | Internet | Printer will not connect to the wireless since new router from grandson. | X1 | Resident's own equipment, not the network | Modem online. 849 MHz 10.5 dBmV, transmit 37.0: normal before the pad changes. | Phone call | By Fri Jan 16 | Office talks the resident through it. No truck. |
| CV25-4511 | 2025-12-26 11:15 | R-08 | TV | The high definition channels at the top of the guide break into squares. Started with the rain on Christmas Eve. | U3 | R-08 drop | Between 2 PM Dec 23 and 6 AM Dec 24: 261 MHz fell 5 dB, 849 MHz fell 22 dB. Other R-07 to R-12 units on the same tap did not move. | WO-11 | Thu Jan 29 | 849 MHz at or above +9 dBmV, MER 37 or better. |
| CV25-4513 | 2025-12-27 13:30 | L-05 | Internet | Upload test shows under 1 meg. Download is normal. | P5 | A2 return pad left at 11 dB (should be 3) | Transmit 42.5 dBmV before 1:40 PM on Dec 17, 50.5 now. | WO-8 | Tue Jan 20 | Transmit 48.0 dBmV or less (about 8 dB below today). |
| CV25-4516 | 2025-12-29 09:50 | L-21 | TV | Son-in-law put TVs in both bedrooms yesterday using a splitter he had. Now pictures freeze and the phone cuts out. | U2 | L-21 added splitter | From Dec 29: every downstream channel down about 8 dB (849 MHz 3.4 to -4.9); transmit 51.0 and still 6 dB low at the CCAP. | WO-10 | Thu Jan 29 | Transmit 48.0 or less; phone and every TV outlet working. |
| CV25-4517 | 2025-12-29 17:58 | HC-NS1 | Phone | All phones and TVs out at Health Center for 15 minutes from about 5:40 pm. Lights flickered first. | P2 | DC-7 not passing AC, vault V-7 | Modem off Dec 29 5:41:35 PM, back 5:56:55 PM. Utility failed 5:40:51 PM. | WO-7 | Tue Jan 20 | All 38 Health Center modems stay online through the Wed Jan 21, 3:00 AM self-test. |
| CV25-4518 | 2025-12-29 18:05 | HC-310 | TV | TV went black at supper time, back now. | P2 | DC-7 not passing AC, vault V-7 | Modem off Dec 29 5:41:06 PM, back 5:54:47 PM. Utility failed 5:40:51 PM. | WO-7 | Tue Jan 20 | All 38 Health Center modems stay online through the Wed Jan 21, 3:00 AM self-test. |
| CV25-4523 | 2025-12-30 07:20 | R-31 | Phone | No phone when he woke up, second time this month. | P1 | Cold-opening splice SP-2, vault V-12 | 6 T4 timeouts on 4 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 33.8 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV25-4530 | 2025-12-30 08:30 | R-24 | Internet | Internet down this morning, modem keeps hunting. | P1 | Cold-opening splice SP-2, vault V-12 | 6 T4 timeouts on 4 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 35.0 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV25-4532 | 2025-12-30 08:45 | D-28 | TV | Cannot find the movie app on the new TV. | X1 | Resident's own equipment, not the network | Modem online. 849 MHz 5.9 dBmV, transmit 37.0: normal before the pad changes. | Phone call | By Fri Jan 16 | Office talks the resident through it. No truck. |
| CV25-4534 | 2025-12-31 07:15 | R-18 | Phone | Pendant base says NO LINE this morning. Resident worried about falling. | P1 | Cold-opening splice SP-2, vault V-12 | 9 T4 timeouts on 6 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 35.8 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV25-4539 | 2025-12-31 08:25 | R-23 | Internet | Out at breakfast, fine by lunch. Same as yesterday. | P1 | Cold-opening splice SP-2, vault V-12 | 6 T4 timeouts on 4 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 37.8 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV25-4546 | 2025-12-31 08:40 | R-16 | Phone | Phone dead early this morning and yesterday too. | P1 | Cold-opening splice SP-2, vault V-12 | 3 T4 timeouts on 2 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 33.2 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV26-1004 | 2026-01-01 07:50 | R-32 | TV | Low number channels break up and internet is out. Cold in the house, is it related? | P1 | Cold-opening splice SP-2, vault V-12 | 2 T4 timeouts on 2 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 34.0 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV26-1006 | 2026-01-01 08:35 | R-28 | Phone | No dial tone at 7:30. Third time. | P1 | Cold-opening splice SP-2, vault V-12 | 11 T4 timeouts on 7 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 37.8 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV26-1007 | 2026-01-03 08:30 | HA-308 | TV | Top of the guide channels tiling since last night. Wet ceiling in the stairwell by her door. | P6 | Wet riser cable, B1-T4 to B1-T5 | 849 MHz: 0.5 dBmV before Jan 2, -9.7 on Jan 8, -7.1 now even with B1 4 dB hot. | WO-2 | Fri Jan 16 | 849 MHz level back to its Dec 15-17 reading, within 1.5 dB. |
| CV26-1009 | 2026-01-03 09:15 | HA-305 | Internet | Internet slow since the pipe leak. | P6 | Wet riser cable, B1-T4 to B1-T5 | 849 MHz: 4.0 dBmV before Jan 2, -6.3 on Jan 8, -3.9 now even with B1 4 dB hot. | WO-2 | Fri Jan 16 | 849 MHz level back to its Dec 15-17 reading, within 1.5 dB. |
| CV26-1014 | 2026-01-03 11:40 | L-14 | TV | Home from trip. Same two channels break up that broke up before Christmas. Others perfect. Home Fridays after 1 pm, out most other days. | P4 | Evening return noise from L-14 | MER at 741 MHz 26.3 dB; its other channels 38.9. Campus noise stopped while L-14 was switched off (Dec 22 to Jan 2) and came back the evening it was switched on. | WO-5 | Fri Jan 16 | Return SNR 35 dB or better on all four channels, 5 to 10 PM, Fri Jan 16 through Mon Jan 19. |
| CV26-1016 | 2026-01-04 05:55 | D-10 | All services | Everything went off around quarter to six and is still off. Power company outage too. | P3 | PS-1 battery 3 dead | Modem off Jan 4 5:44:03 AM, back 5:56:12 AM. Utility failed 5:22:10 AM; PS-1 low-battery cutoff 5:43:28 AM. | WO-4 | Fri Jan 16 | PS-1 battery voltage at 36.0 V or higher in the fourth minute of the Wed Jan 21 self-test. |
| CV26-1017 | 2026-01-04 06:10 | HA-204 | All services | TV, phone and internet all out before 6. Thought we had batteries for this. | P3 | PS-1 battery 3 dead | Modem off Jan 4 5:43:53 AM, back 5:57:11 AM. Utility failed 5:22:10 AM; PS-1 low-battery cutoff 5:43:28 AM. | WO-4 | Fri Jan 16 | PS-1 battery voltage at 36.0 V or higher in the fourth minute of the Wed Jan 21 self-test. |
| CV26-1018 | 2026-01-04 06:15 | HC-NS3 | Phone | Health Center lost phones at 5:22, a good 20 minutes before the rest of campus did. Supervisor wants to know why. | P2 | DC-7 not passing AC, vault V-7. Also P3: PS-1 battery 3 dead | Modem off Jan 4 5:22:27 AM, back 5:58:37 AM. Utility failed 5:22:10 AM; PS-1 low-battery cutoff 5:43:28 AM. | WO-7 and WO-4 | Tue Jan 20 | All 38 Health Center modems stay online through the Wed Jan 21, 3:00 AM self-test. |
| CV26-1019 | 2026-01-04 07:30 | L-16 | All services | Off this morning about 10 minutes. | P3 | PS-1 battery 3 dead | Modem off Jan 4 5:43:38 AM, back 5:57:31 AM. Utility failed 5:22:10 AM; PS-1 low-battery cutoff 5:43:28 AM. | WO-4 | Fri Jan 16 | PS-1 battery voltage at 36.0 V or higher in the fourth minute of the Wed Jan 21 self-test. |
| CV26-1024 | 2026-01-04 18:10 | HC-211 | Phone | Calls drop and the phone goes dead by itself, off and on all day since they moved the bed yesterday. | U1 | HC-211 room wiring | Transmit pinned at 51.0 dBmV since Jan 3 and still arrives 5 to 6 dB low; 17.8 MHz channel lost. Downstream unchanged (1.8 dBmV at 849). | WO-9 | Thu Jan 29 | All four channels locked, transmit 48.0 or less. |
| CV26-1031 | 2026-01-05 08:15 | HC-NS1 | Phone | Another 3 am outage, 8 or 9 minutes. Night supervisor asks if somebody is working on it at that hour. | P2 | DC-7 not passing AC, vault V-7 | Modem off Jan 5 3:00:26 AM, back 3:08:06 AM. PS-1 self-test 3:00:05 to 3:05:05 AM. | WO-7 | Tue Jan 20 | All 38 Health Center modems stay online through the Wed Jan 21, 3:00 AM self-test. |
| CV26-1036 | 2026-01-05 13:20 | HA-301 | TV | Picture squares on upper channels, worse than the weekend. | P6 | Wet riser cable, B1-T4 to B1-T5 | 849 MHz: 3.5 dBmV before Jan 2, -6.8 on Jan 8, -4.3 now even with B1 4 dB hot. | WO-2 | Fri Jan 16 | 849 MHz level back to its Dec 15-17 reading, within 1.5 dB. |
| CV26-1039 | 2026-01-05 15:10 | D-05 | TV | Two channels side by side break up all the time, rest are fine. | U4 | D-05 signal leaking in | MER at 741 MHz 27.6 dB; 597 and 849 MHz read 39.0 and 39.2. Codeword errors 3.2% corrected. | WO-12 | Thu Jan 29 | MER at 741 MHz 37 dB or better. |
| CV26-1046 | 2026-01-06 10:00 | L-35 | Internet | Wireless does not reach the sunroom. | X1 | Resident's own equipment, not the network | Modem online. 849 MHz 1.5 dBmV, transmit 38.2: normal before the pad changes. | Phone call | By Fri Jan 16 | Office talks the resident through it. No truck. |
| CV26-1047 | 2026-01-06 14:45 | HA-313 | TV | Third floor lounge TV and hers both freezing. | P6 | Wet riser cable, B1-T4 to B1-T5 | 849 MHz: -0.6 dBmV before Jan 2, -10.5 on Jan 8, -8.5 now even with B1 4 dB hot. | WO-2 | Fri Jan 16 | 849 MHz level back to its Dec 15-17 reading, within 1.5 dB. |
| CV26-1052 | 2026-01-06 16:20 | HC-106 | Phone | Daughter can barely hear resident. Every call. | P5 | A2 return pad left at 11 dB (should be 3) | Transmit 43.8 dBmV before 1:40 PM on Dec 17, 51.0 now (modem maximum); arrives -0.9 at the CCAP. | WO-8 | Tue Jan 20 | Transmit 48.0 dBmV or less (about 8 dB below today). |
| CV26-1054 | 2026-01-07 11:05 | HC-211 | Internet | Tablet keeps losing connection. Room phone still drops. | U1 | HC-211 room wiring | Transmit pinned at 51.0 dBmV since Jan 3 and still arrives 5 to 6 dB low; 17.8 MHz channel lost. Downstream unchanged (1.8 dBmV at 849). | WO-9 | Thu Jan 29 | All four channels locked, transmit 48.0 or less. |
| CV26-1059 | 2026-01-07 13:15 | HA-206 | Phone | Phone restarts itself. Happened while she was on with the pharmacy. | U6 | HA-206 modem losing power | 49 power-on resets, Dec 8 to Jan 12, about 3 minutes each. Levels, MER and transmit are normal. No other unit on its tap does this. | WO-6 | Fri Jan 16 (3:30 PM; else Thu Jan 29) | No power-on resets for three full days. |
| CV26-1060 | 2026-01-07 16:40 | HA-310 | TV | Channels above the 60s unwatchable. | P6 | Wet riser cable, B1-T4 to B1-T5 | 849 MHz: 1.9 dBmV before Jan 2, -8.4 on Jan 8, -5.9 now even with B1 4 dB hot. | WO-2 | Fri Jan 16 | 849 MHz level back to its Dec 15-17 reading, within 1.5 dB. |
| CV26-1067 | 2026-01-08 07:10 | R-21 | Phone | No dial tone. You replaced the box last month and it is the same. | P1 | Cold-opening splice SP-2, vault V-12 | 10 T4 timeouts on 5 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 36.5 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV26-1068 | 2026-01-08 07:35 | R-20 | Phone | Phone out since before 5. Pendant base beeping. | P1 | Cold-opening splice SP-2, vault V-12 | 9 T4 timeouts on 6 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 36.5 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV26-1071 | 2026-01-08 09:00 | L-31 | TV | Channel in the middle of the guide breaks up morning and night. Two channels next to each other. | U5 | L-31 signal leaking in | MER at 741 MHz 28.0 dB; 597 and 849 MHz read 38.0 and 37.5. Codeword errors 2.2% corrected. | WO-13 | Thu Jan 29 | MER at 741 MHz 36 dB or better. |
| CV26-1074 | 2026-01-08 10:20 | HA-302 | Internet | Download is a crawl since the weekend of the leak. | P6 | Wet riser cable, B1-T4 to B1-T5 | 849 MHz: 5.3 dBmV before Jan 2, -5.4 on Jan 8, -2.6 now even with B1 4 dB hot. | WO-2 | Fri Jan 16 | 849 MHz level back to its Dec 15-17 reading, within 1.5 dB. |
| CV26-1076 | 2026-01-08 14:00 | L-02 | Internet | Security camera will not upload. | P5 | A2 return pad left at 11 dB (should be 3) | Transmit 43.5 dBmV before 1:40 PM on Dec 17, 51.0 now (modem maximum); arrives -0.6 at the CCAP. | WO-8 | Tue Jan 20 | Transmit 48.0 dBmV or less (about 8 dB below today). |
| CV26-1081 | 2026-01-09 07:20 | R-27 | Phone | Dead this morning. Very cold out. | P1 | Cold-opening splice SP-2, vault V-12 | 4 T4 timeouts on 3 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 35.0 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV26-1084 | 2026-01-09 07:45 | R-35 | Internet | Modem cycling since about 6. | P1 | Cold-opening splice SP-2, vault V-12 | 8 T4 timeouts on 5 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 30.2 dBmV warm, 47.9 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV26-1091 | 2026-01-09 09:05 | HA-306 | TV | Upper channels gone. | P6 | Wet riser cable, B1-T4 to B1-T5 | 849 MHz: -1.6 dBmV before Jan 2, -11.7 on Jan 8, -9.3 now even with B1 4 dB hot. | WO-2 | Fri Jan 16 | 849 MHz level back to its Dec 15-17 reading, within 1.5 dB. |
| CV26-1098 | 2026-01-09 16:50 | R-02 | TV | Started this afternoon, squares and sound skips on all channels. Was perfect before. | P7 | B1 forward pad left at 0 dB (should be 4) | MER (worst channel) 38.5 dB before Jan 9 11:20 AM, 30.8 since. Level at 849 MHz 8.1 before, 12.1 now. | WO-3 | Fri Jan 16 | MER 37 dB or better on every channel. |
| CV26-1101 | 2026-01-09 19:15 | R-10 | TV | All channels tiling tonight. | P7 | B1 forward pad left at 0 dB (should be 4) | MER (worst channel) 39.0 dB before Jan 9 11:20 AM, 31.1 since. Level at 849 MHz 12.8 before, 16.4 now. | WO-3 | Fri Jan 16 | MER 37 dB or better on every channel. |
| CV26-1106 | 2026-01-10 08:05 | R-30 | Phone | Out again at 7:30 this morning. | P1 | Cold-opening splice SP-2, vault V-12 | 7 T4 timeouts on 4 mornings, all at 22 F or colder. Transmit at 17.8 MHz: 38.0 dBmV warm, 51.0 at 6 AM on the cold mornings. | WO-1 | Fri Jan 16 | 6 AM poll Sat Jan 17: no T4 timeouts overnight and transmit at 17.8 MHz back at its warm reading. |
| CV26-1107 | 2026-01-10 10:30 | R-13 | TV | Every channel skipping since yesterday afternoon. | P7 | B1 forward pad left at 0 dB (should be 4) | MER (worst channel) 38.9 dB before Jan 9 11:20 AM, 30.8 since. Level at 849 MHz 11.0 before, 14.7 now. | WO-3 | Fri Jan 16 | MER 37 dB or better on every channel. |
| CV26-1109 | 2026-01-10 12:15 | R-24 | TV | Now the TV is bad too, all day since Friday after lunch. | P7 | B1 forward pad left at 0 dB (should be 4) | MER (worst channel) 38.5 dB before Jan 9 11:20 AM, 30.8 since. Level at 849 MHz 5.8 before, 9.8 now. | WO-3 | Fri Jan 16 | MER 37 dB or better on every channel. |
| CV26-1110 | 2026-01-10 15:05 | R-05 | TV | Picture breaks up every few minutes on everything. | P7 | B1 forward pad left at 0 dB (should be 4) | MER (worst channel) 38.8 dB before Jan 9 11:20 AM, 31.1 since. Level at 849 MHz 11.8 before, 16.1 now. | WO-3 | Fri Jan 16 | MER 37 dB or better on every channel. |

… (12 more rows in the original file)

**Sheet: Units needing a visit**

| Units that need their own visit |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| I compared all 182 modems with our turn-up limits as they will read after the plant repairs. Five still fail after Tuesday. Two more are done on Friday. |   |   |   |   |   |   |   |   |
| Unit | Tap | What is wrong | What it will read after the plant repairs, if nobody goes | What to do there | Parts | Hours | When | Work order |
| HC-211 | A3-T4 | Poor center contact in the room cable | Transmit about 49.3 dBmV at 24.2 MHz (limit 48.0). 17.8 MHz marginal or still missing. | Remake or replace the room cable | CN-0006 x2, CB-0612 25 ft | 1.25 | Thu Jan 29, 10:15 AM | WO-9 |
| L-21 | A2-T4 | Splitter added Dec 28 | Transmit about 49.6 dBmV (limit 48.0). 849 MHz -4.8. | Rewire with a 2-way and a 4-way | SL-0002, SL-0004, CN-0006 x8, TM-0075 x2 | 1.25 | Thu Jan 29, 9:00 AM | WO-10 |
| R-08 | B2-T2 | Water in the drop | 849 MHz -10.4 dBmV (limit -8). MER about 31 dB (limit 33). | Replace the 106 ft drop | CB-1103 120 ft, CN-0011 x2 | 1.25 | Thu Jan 29, 10:15 AM | WO-11 |
| D-05 | A1-T1 | Outside signal leaking in | MER 28 dB at 741 MHz (limit 33). | Find and close the leak | CN-0006 x4, SL-0002 | 1.25 | Thu Jan 29, 9:00 AM | WO-12 |
| L-31 | A2-T6 | Outside signal leaking in | MER 28 dB at 741 MHz (limit 33). | Find and close the leak | CN-0006 x4, SL-0002 | 1.25 | Thu Jan 29, 12:00 noon | WO-13 |
| L-14 | A2-T3 | Campus noise source; outside signal leaking in | MER 26 dB at 741 MHz (limit 33), and campus noise every evening. | Repair drop, fittings, splitter; filter the TV leg | See WO-5 | 1.25 | Fri Jan 16, 2:15 PM | WO-5 |
| HA-206 | B1-T3 | Modem losing power | Levels pass. It will keep restarting. | Swap eMTA and adapter | CM-3010 | 0.5 | Fri Jan 16, 3:30 PM if L-14 is done; else Thu Jan 29, 12:00 noon | WO-6 |
| Shaded rows wait until January 29. The check behind this list is on the sheet "All units after repair". |   |   |   |   |   |   |   |   |
| Open tickets that need a phone call, not a visit |   |   |   |   |   |   |   |   |
| Unit | Ticket | What the caller said | What to tell them |   |   |   |   |   |
| HC-308 | CV25-4492 | No internet or phone right now, mid-morning. | That was our planned software upgrade on Dec 22. Close it. |   |   |   |   |   |
| D-17 | CV25-4506 | Printer will not connect to the wireless since new router from grandson. | The signal is good. Connect the printer to the new router's Wi-Fi name and password. |   |   |   |   |   |
| D-28 | CV25-4532 | Cannot find the movie app on the new TV. | TV app question. Walk the resident through it. |   |   |   |   |   |
| L-35 | CV26-1046 | Wireless does not reach the sunroom. | The modem is good. The Wi-Fi does not reach the sunroom. The router can be moved or an extender added; that is the resident's equipment. |   |   |   |   |   |
| HA-102 | CV26-1126 | Screen says No Signal, input changed when dusting. | The TV is on the wrong input. Press Input until the picture returns. |   |   |   |   |   |
| R-06 | CV26-1143 | Cordless handset dead, corded phone works. | The corded phone works, so the line is good. Replace the cordless handset or its battery. |   |   |   |   |   |

**Sheet: Crew plan**

| Crew plan: Randy Chapman and Jeffrey Washington |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Times are the shop standard times. Interrupting work on Friday stays between 9:00 AM and 4:00 PM; Tuesday stays inside 1:00 to 4:00 AM and 60 minutes of Health Center outage. |   |   |   |   |   |   |
| Friday, January 16, 8:00 AM to 4:30 PM |   |   |   |   |   |   |
| Time | Randy | Jeffrey | Service off | Who loses service | Standard hours | Tech-hours |
| 8:00 - 8:15 | Drive to site | Drive to site |   |   | 0.25 | 0.5 |
| 8:15 - 10:45 | WO-1 Splice SP-2, vault V-12 | WO-1 with Randy | 9:15 - 10:15, 60 min | 19 units: R-16, R-18 to R-28, R-30 to R-36 | 2.5 | 5 |
| 10:45 - 12:15 | WO-2 Riser: pull the new cable | WO-2 with Randy | None yet |   | 1.5 | 3 |
| 12:15 - 12:45 | Lunch | Lunch |   |   | 0.5 |   |
| 12:45 - 2:15 | WO-2 Riser: cut over and level check | WO-2 with Randy | 1:00 - 1:45, 45 min | 13 units: HA-301 to HA-314 | 1.5 | 3 |
| 2:15 - 3:00 | WO-3 B1 forward pad | (on WO-5) | 2:30, 5 min | 75 units: Hawthorn Hall, Rhododendron Way | 0.75 | 0.75 |
| 2:15 - 3:30 | (on WO-3, WO-4) | WO-5 Unit L-14 | L-14 only | L-14 | 1.25 | 1.25 |
| 3:00 - 4:00 | WO-4 PS-1 battery, self-test date, generator | (on WO-5, WO-6) | None while utility power is on |   | 1 | 1 |
| 3:30 - 4:00 | (on WO-4) | WO-6 HA-206, only if L-14 is finished | HA-206 only | HA-206 | 0.5 | 0.5 |
| 4:00 - 4:15 | Spare: read B2 output test point | Spare |   |   | 0.25 |   |
| 4:15 - 4:30 | Drive to shop | Drive to shop |   |   | 0.25 | 0.5 |
| Tech-hours used |   |   |   |   |   | 15.5 |
| Tech-hours available | Two techs, 8.5 hours less half-hour lunch |   |   |   |   | 16 |
| Tuesday, January 20, on site 1:00 to 4:00 AM |   |   |   |   |   |   |
| Time | Randy | Jeffrey | Service off | Who loses service | Standard hours | Tech-hours |
| 1:00 - 1:30 | WO-7 Open V-7, pump it, read both sides of DC-7 | Night supervisor confirms backup radios at all three nurse stations. Then A2. | None |   | 0.5 | 1 |
| 1:30 - 2:20 | WO-7 Replace DC-7 | 1:30 Pull the A2 express AC fuse, swap the return pad 11 to 3 (WO-8), then go to V-7 | Health Center 1:30 to 2:27 at most. Laurel Loop 5 min at 1:30. | 38 Health Center units; 39 on Laurel Loop | 0.83 | 1.66 |
| 2:20 - 2:30 | Readings at A3, heat shrink | Nurse stations as they come back | Modems back by 2:27 (limit 2:30) |   | 0.17 | 0.34 |
| 2:30 - 3:15 | WO-8 A2 levels, close up | Dial tone at each nurse station, night supervisor signs off | None |   | 0.75 | 0.75 |
| 3:15 - 4:00 | Spare | Spare |   |   |   |   |
| Health Center off | 50 min for DC-7 plus up to 6 min 44 s for modems to come back (longest of six events on file) |   |   |   |   | 56.7 of 60 min |
| Why together | If the A2 pad were its own outage it would add 5 min plus another 6 min 44 s |   |   |   |   | 68.5 min: over |
| Thursday, January 29 (what waits) |   |   |   |   |   |   |
| Time | Randy | Jeffrey | Service off | Who loses service | Standard hours | Tech-hours |
| 8:00 - 9:00 | Drive in. Read the Jan 28 evening and overnight polls with James | Same |   |   | 1 | 2 |
| 9:00 - 10:15 | WO-10 Unit L-21 | WO-12 Unit D-05 | That unit only |   | 1.25 | 2.5 |
| 10:15 - 11:30 | WO-11 Unit R-08 | WO-9 Unit HC-211, with a Community escort | That unit only |   | 1.25 | 2.5 |
| 11:30 - 12:00 | Lunch | Lunch |   |   | 0.5 |   |
| 12:00 - 1:15 | WO-6 HA-206 if it was not done Jan 16 (30 min) | WO-13 Unit L-31 | That unit only |   | 1.25 | 2.5 |
| After 1:15 | Return visits. If WO-8 was held on Jan 20, it needs its own night: Thu Jan 29, 1:00 to 4:00 AM is the first, with notice received by 4:30 PM Fri Jan 23. | Open |   |   |   |   |
| Headend checks (James Patterson). These prove the work after the crew has left. |   |   |   |   |   |   |
| When | What to look at | Pass | If it fails |   |   |   |
| Fri 10:25 AM | 19 modems past SP-2 | All online | Tell Randy before he closes V-12 |   |   |   |
| Fri 1:55 PM | 13 third-floor modems, 849 MHz | At the WO-2 table, within 1.5 dB | Recheck both new connectors |   |   |   |
| Fri 2:45 PM | Worst MER, all leg B modems except R-08 | 37 dB or better (HA-304, HA-306 and R-28 run about 36.7 when healthy; 36 passes) | Randy reads B2 output MER |   |   |   |
| Fri to Mon, 5 to 10 PM | Hourly return SNR, four channels | 35 dB or better on every channel, every hour | Noise source is still there: hold WO-8 |   |   |   |
| Sat 6:00 AM | 19 modems past SP-2; overnight offline log; pre-equalization export | No T4 timeouts. Transmit at 17.8 MHz 40 or less. Tap 10 at -40 dB or lower | Next suspect is the T4 input connector; tell Joyce Saturday |   |   |   |
| Mon 10:00 PM | Go or no-go for WO-8 | All four evenings pass: GO. Any evening fails: leave the A2 pad at 11. WO-7 goes either way. | Tell Randy before midnight |   |   |   |
| Tue 1:30 to 2:30 AM | 38 Health Center modems | All back by 2:30 AM | Stay on the phone with Randy |   |   |   |
| Wed 3:00 AM | PS-1 self-test and the offline log | 0 of 38 Health Center modems drop. Battery 36.0 V or higher in the fourth minute | Call Joyce. A3 or the battery is not right |   |   |   |
| Parts to load, checked against the January 12 shelf count |   |   |   |   |   |   |
| Part | Description | Used on | Load (with spares) | Note | On hand | Left after use |
| SP-0500 | Splice, pin, .500 | WO-1 | 2 (use 1) | One spare; also the fallback on WO-7 | 3 | 2 |
| CN-0500 | Connector, pin, .500 | WO-1, WO-7 | 6 (use 4) |   | 9 | 5 |
| HS-0014 | Heat shrink, 14 in | WO-1, WO-7 | 6 (use 4) |   | 12 | 8 |
| CB-1109 | RG-11 CATVR, ft | WO-2 | 165 (use 135) | Take the whole reel end. Measure before cutting. | 165 | 30 |
| CN-0011 | F connector, RG-11 | WO-2, WO-5, WO-11 | 8 (use 6) |   | 22 | 16 |
| PA-0075 | Pads: 4 dB and 3 dB | WO-3, WO-8 | 6 (use 2) | Load 1, 2, 3 and 4 dB | 64 | 62 |
| BT-1200 | Battery, 03/2023 | WO-4 | 1 (use 1) | Only if it passes today's test | 1 | 0 |
| GN-0020 | Generator, 2 kW | WO-4 | 1 (use 0) | Left on site to Jan 20, then back to the cage | 1 | 1 |
| DC-1508 | DC-8, hardline, 15 A | WO-7 | 1 (use 1) | The only one. Load it Friday in case DC-7 fails over the weekend | 1 | 0 |
| CM-3010 | eMTA | WO-6 | 1 (use 1) |   | 4 | 3 |
| CN-0006 | F connector, RG-6 | WO-5, 9, 10, 12, 13 | 30 (use 24) |   | 140 | 116 |
| SL-0002 | 2-way splitter | WO-5, 10, 12, 13 | 5 (use 4) |   | 31 | 27 |
| SL-0004 | 4-way splitter | WO-10 | 1 (use 1) |   | 12 | 11 |
| FL-0042 | High-pass filter | WO-5 | 2 (use 1) |   | 6 | 5 |

… (3 more rows in the original file)

**Sheet: All units after repair**

| All 182 modems: today, and after the plant repairs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "After" is what the modem read Dec 15 to 17, before either pad was changed and before the riser got wet, plus any fault of its own that started later. Yellow cells in row 4 are our turn-up limits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Limits: | -8 | 15 | 33 | 48 | low / high / MER / transmit |   |   |
| Unit | Tap | Device | Today: lowest level dBmV | Today: highest level dBmV | Today: worst MER dB | Today: transmit needed dBmV | Own fault: change in level | After: lowest level | After: highest level | After: worst MER | After: transmit | Own fault: change in transmit | Result | Note |
| D-01 | A1-T1 | CM | 5.5 | 9.8 | 38.7 | 44 | 0 | 5.6 | 9.9 | 38.5 | 44.2 | 0 | Passes |   |
| D-02 | A1-T1 | eMTA | 9.7 | 14.1 | 39 | 40 | 0 | 9.9 | 14.2 | 38.8 | 40 | 0 | Passes |   |
| D-03 | A1-T1 | eMTA | 4.7 | 7.2 | 38.6 | 44 | 0 | 4.8 | 7.2 | 38.6 | 44 | 0 | Passes |   |
| D-04 | A1-T1 | eMTA | 4.1 | 6.5 | 38.5 | 44.5 | 0 | 4.2 | 6.6 | 38.6 | 44.5 | 0 | Passes |   |
| D-05 | A1-T1 | CM | 8.2 | 11.4 | 27.6 | 40.8 | 0 | 7.9 | 11.5 | 28 | 40.8 | 0 | Own visit | Outside signal at 741 MHz |
| D-06 | A1-T1 | eMTA | 6.7 | 10.4 | 38.9 | 44 | 0 | 7.2 | 10.3 | 38.9 | 44 | 0 | Passes |   |
| D-07 | A1-T1 | CM | 5 | 9.2 | 38.7 | 44.2 | 0 | 5.1 | 9.1 | 38.5 | 44.5 | 0 | Passes |   |
| D-08 | A1-T2 | eMTA | 6.1 | 7.7 | 38.6 | 42.5 | 0 | 5.9 | 7.7 | 38.7 | 42.2 | 0 | Passes |   |
| D-09 | A1-T2 | eMTA | 8.7 | 10.2 | 38.9 | 39.5 | 0 | 8.6 | 10.1 | 38.8 | 39.5 | 0 | Passes |   |
| D-10 | A1-T2 | CM | 5.9 | 7.9 | 38.8 | 41.5 | 0 | 5.9 | 7.8 | 38.8 | 41.5 | 0 | Passes |   |
| D-11 | A1-T2 | CM | 8.4 | 9.3 | 38.8 | 38.8 | 0 | 8.4 | 9.2 | 38.8 | 38.8 | 0 | Passes |   |
| D-12 | A1-T2 | eMTA | 6.2 | 8.1 | 38.7 | 42.5 | 0 | 6.5 | 7.9 | 38.6 | 42.2 | 0 | Passes |   |
| D-13 | A1-T2 | CM | 6.9 | 8.5 | 38.7 | 41.5 | 0 | 6.8 | 8.5 | 38.5 | 41.5 | 0 | Passes |   |
| D-14 | A1-T2 | eMTA | 6.1 | 7.2 | 38.7 | 42.5 | 0 | 6.1 | 7.5 | 38.7 | 42.5 | 0 | Passes |   |
| D-15 | A1-T3 | CM | 9.3 | 10 | 38.9 | 39.2 | 0 | 9.3 | 10.2 | 38.8 | 39 | 0 | Passes |   |
| D-16 | A1-T3 | eMTA | 10.8 | 11.7 | 39 | 36.8 | 0 | 10.5 | 12.1 | 39 | 36.8 | 0 | Passes |   |
| D-17 | A1-T3 | CM | 9.9 | 10.4 | 39 | 37 | 0 | 9.7 | 10.5 | 38.8 | 37 | 0 | Passes |   |
| D-18 | A1-T3 | eMTA | 8.8 | 9.7 | 38.8 | 40.2 | 0 | 8.6 | 9.9 | 38.8 | 40.2 | 0 | Passes |   |
| D-19 | A1-T3 |   |   |   |   |   |   |   |   |   |   |   | No service |   |
| D-20 | A1-T3 | CM | 10 | 10.5 | 38.9 | 37.2 | 0 | 9.9 | 10.7 | 38.8 | 37.5 | 0 | Passes |   |
| D-21 | A1-T4 | CM | 1.7 | 3.6 | 38 | 41.8 | 0 | 1.7 | 3.6 | 37.9 | 41.8 | 0 | Passes |   |
| D-22 | A1-T4 | CM | 0.7 | 3.2 | 37.7 | 42.8 | 0 | 0.5 | 3.3 | 37.8 | 42.5 | 0 | Passes |   |
| D-23 | A1-T4 | CM | 8 | 8.9 | 38.8 | 37.8 | 0 | 7.8 | 9.2 | 38.8 | 37.8 | 0 | Passes |   |
| D-24 | A1-T4 | eMTA | 7.6 | 8.7 | 38.8 | 38.5 | 0 | 7.5 | 8.8 | 38.8 | 38.5 | 0 | Passes |   |
| D-25 | A1-T4 | eMTA | 7.7 | 10.4 | 38.9 | 36 | 0 | 8 | 10.1 | 38.8 | 35.5 | 0 | Passes |   |
| D-26 | A1-T4 | CM | 1.5 | 3.7 | 38.1 | 42 | 0 | 1.7 | 3.9 | 38 | 42 | 0 | Passes |   |
| D-27 | A1-T5 | eMTA | 9 | 11.9 | 38.9 | 33.5 | 0 | 9.1 | 12 | 38.9 | 33.8 | 0 | Passes |   |
| D-28 | A1-T5 | CM | 5.8 | 9 | 38.6 | 37 | 0 | 5.9 | 8.9 | 38.9 | 37 | 0 | Passes |   |
| D-29 | A1-T5 | CM | 5.1 | 8.1 | 38.4 | 37.8 | 0 | 5.2 | 8.2 | 38.6 | 37.5 | 0 | Passes |   |
| D-30 | A1-T5 |   |   |   |   |   |   |   |   |   |   |   | No service |   |
| D-31 | A1-T5 | eMTA | 4 | 7.5 | 38.5 | 37.5 | 0 | 4.1 | 7.5 | 38.4 | 37 | 0 | Passes |   |
| D-32 | A1-T5 | eMTA | 5.1 | 8.2 | 38.6 | 37.2 | 0 | 5 | 8.1 | 38.6 | 37.5 | 0 | Passes |   |
| L-01 | A2-T1 | eMTA | 6.7 | 9.6 | 38.8 | 51.6 | 0 | 6.5 | 9.8 | 38.6 | 43.2 | 0 | Passes |   |
| L-02 | A2-T1 | eMTA | 6.7 | 9.4 | 38.8 | 51.6 | 0 | 6.5 | 9.5 | 38.8 | 43.5 | 0 | Passes |   |
| L-03 | A2-T1 | CM | 9.6 | 12.6 | 39 | 48.8 | 0 | 9.6 | 12.5 | 38.9 | 40.8 | 0 | Passes |   |
| L-04 | A2-T1 | eMTA | 6.2 | 8.4 | 38.7 | 50.8 | 0 | 5.6 | 8.4 | 38.5 | 42.8 | 0 | Passes |   |
| L-05 | A2-T1 | CM | 7.1 | 10.5 | 38.8 | 50.5 | 0 | 7.1 | 10.5 | 38.8 | 42.5 | 0 | Passes |   |
| L-06 | A2-T1 | CM | 4.7 | 7.2 | 38.6 | 51 | 0 | 4.8 | 6.9 | 38.7 | 43 | 0 | Passes |   |
| L-07 | A2-T2 | eMTA | 6.5 | 7.5 | 38.7 | 48.8 | 0 | 6.5 | 7.3 | 38.7 | 41 | 0 | Passes |   |
| L-08 | A2-T2 | CM | 7.2 | 9.4 | 38.8 | 49.2 | 0 | 7.2 | 9.6 | 38.8 | 41.2 | 0 | Passes |   |
| L-09 | A2-T2 | CM | 6.6 | 7.8 | 38.7 | 50.2 | 0 | 6.4 | 7.9 | 38.5 | 42.2 | 0 | Passes |   |
| L-10 | A2-T2 | CM | 8.1 | 9.9 | 38.9 | 48.2 | 0 | 7.9 | 9.8 | 39 | 40.2 | 0 | Passes |   |
| L-11 | A2-T2 | eMTA | 11.2 | 13 | 38.9 | 45.8 | 0 | 11 | 13.1 | 39.1 | 37.8 | 0 | Passes |   |
| L-12 | A2-T2 | eMTA | 9.6 | 12.5 | 38.9 | 48.8 | 0 | 9.6 | 12.4 | 38.9 | 40.8 | 0 | Passes |   |
| L-13 | A2-T3 | CM | 9.6 | 11.1 | 38.9 | 45.8 | 0 | 9.5 | 11 | 38.9 | 38.2 | 0 | Passes |   |
| L-14 | A2-T3 | CM | 7.4 | 7.9 | 26.3 | 47.5 | 0 | 7.5 | 8.1 | 26.2 | 39.2 | 0 | Own visit | Outside signal at 741 MHz; campus noise. Done Jan 16 |
| L-15 | A2-T3 | CM | 8.3 | 8.9 | 38.9 | 47 | 0 | 8.5 | 9.1 | 38.7 | 39 | 0 | Passes |   |
| L-16 | A2-T3 | eMTA | 8.2 | 8.6 | 38.8 | 47.8 | 0 | 8.1 | 8.5 | 38.5 | 39.8 | 0 | Passes |   |
| L-17 | A2-T3 | CM | 7.4 | 8.1 | 38.8 | 47.8 | 0 | 6.9 | 8.3 | 38.7 | 39.8 | 0 | Passes |   |
| L-18 | A2-T3 |   |   |   |   |   |   |   |   |   |   |   | No service |   |
| L-19 | A2-T4 | CM | 9.7 | 10.4 | 38.9 | 44.8 | 0 | 9.9 | 10 | 38.8 | 36.5 | 0 | Passes |   |
| L-20 | A2-T4 | eMTA | 10.6 | 11.9 | 38.9 | 43.2 | 0 | 10.4 | 11.8 | 38.8 | 35.2 | 0 | Passes |   |
| L-21 | A2-T4 | CM | -4.9 | -2.8 | 35.6 | 57.4 | -8.2 | -4.7 | -2.6 | 35.6 | 49.7 | 7.9 | Own visit | Added splitter |
| L-22 | A2-T4 | CM | 5.9 | 6.3 | 38.7 | 48.5 | 0 | 5.7 | 6.7 | 38.5 | 40.5 | 0 | Passes |   |
| L-23 | A2-T4 | eMTA | 5.7 | 7.9 | 38.8 | 46.5 | 0 | 5.5 | 7.9 | 38.6 | 38.5 | 0 | Passes |   |
| L-24 | A2-T4 | CM | 10.1 | 11.9 | 39 | 43 | 0 | 10 | 12 | 38.8 | 35 | 0 | Passes |   |

… (136 more rows in the original file)

**Sheet: Evidence**

| The readings behind the four less obvious findings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Built from the headend SNR file, the offline log, the PS-1 log and the modem polls. |   |   |   |   |   |   |
| 1. Evening noise follows unit L-14 (return SNR at 17.8 MHz, dB) |   |   |   |   |   |   |
| Date | 5 to 10 PM | Rest of the day | L-14 at 5 PM | A2 return pad dB |   |   |
| Dec 8 | 21.2 | 36.3 | on | 3 |   |   |
| Dec 9 | 21.5 | 36.3 | on | 3 |   |   |
| Dec 10 | 21.3 | 36.3 | on | 3 |   |   |
| Dec 11 | 21.9 | 36.2 | on | 3 |   |   |
| Dec 12 | 21.4 | 36.3 | on | 3 |   |   |
| Dec 13 | 21.5 | 36.3 | on | 3 |   |   |
| Dec 14 | 21.2 | 36.3 | on | 3 |   |   |
| Dec 15 | 21.7 | 36.3 | on | 3 |   |   |
| Dec 16 | 21.8 | 36.3 | on | 3 |   |   |
| Dec 17 | 28.7 | 36.3 | on | 11 |   |   |
| Dec 18 | 28.3 | 36.3 | on | 11 |   |   |
| Dec 19 | 28.5 | 36.2 | on | 11 |   |   |
| Dec 20 | 28.4 | 36.2 | on | 11 |   |   |
| Dec 21 | 28.7 | 36.3 | on | 11 |   |   |
| Dec 22 | 36.4 | 36.3 | OFF | 11 |   |   |
| Dec 23 | 36.4 | 36.2 | OFF | 11 |   |   |
| Dec 24 | 36.1 | 36.3 | OFF | 11 |   |   |
| Dec 25 | 36.4 | 36.3 | OFF | 11 |   |   |
| Dec 26 | 36.4 | 36.3 | OFF | 11 |   |   |
| Dec 27 | 36.4 | 36.2 | OFF | 11 |   |   |
| Dec 28 | 36.3 | 36.2 | OFF | 11 |   |   |
| Dec 29 | 36.2 | 36.3 | OFF | 11 |   |   |
| Dec 30 | 36.3 | 36.3 | OFF | 11 |   |   |
| Dec 31 | 36.2 | 36.3 | OFF | 11 |   |   |
| Jan 1 | 36.3 | 36.2 | OFF | 11 |   |   |
| Jan 2 | 28.7 | 36.3 | on | 11 |   |   |
| Jan 3 | 28.5 | 36.3 | on | 11 |   |   |
| Jan 4 | 28.6 | 36.3 | on | 11 |   |   |
| Jan 5 | 28.4 | 36.4 | on | 11 |   |   |
| Jan 6 | 27.8 | 36.3 | on | 11 |   |   |
| Jan 7 | 29.3 | 36.3 | on | 11 |   |   |
| Jan 8 | 28.7 | 36.3 | on | 11 |   |   |
| Jan 9 | 28.8 | 36.3 | on | 11 |   |   |
| Jan 10 | 28.4 | 36.3 | on | 11 |   |   |
| Jan 11 | 28.5 | 36.3 | on | 11 |   |   |
| Jan 12 | 28.6 | 36.3 | on | 11 |   |   |
| 2. Health Center outages: every transfer to inverter since December 19 |   |   |   |   |   |   |
| Date | What happened | PS-1 output on inverter | First HC modem off | Last HC modem back | HC modems off | Other modems off |
| Dec 8, 3:00 AM | PS-1 self-test | 57.2 V | none | none | 0 | 0 |
| Dec 19, 2:14 AM | Power failure, 6 min | 56.8 V | 2:14:32 AM | 2:27:11 AM | 38 | 0 |
| Dec 22, 3:00 AM | PS-1 self-test, 5 min | 56.8 V | 3:00:12 AM | 3:11:36 AM | 38 | 0 |
| Dec 29, 5:40 PM | Power failure, 11 min | 56.7 V | 5:40:59 PM | 5:58:49 PM | 38 | 0 |
| Jan 4, 5:22 AM | Power failure, 31 min; batteries quit at 21 | 56.6 V | 5:22:19 AM | 5:59:40 AM | 38 | 144 |
| Jan 5, 3:00 AM | PS-1 self-test, 5 min | 56.2 V | 3:00:13 AM | 3:11:27 AM | 38 | 0 |
| Jan 10, 10:05 PM | Power failure, 4 min | 56.5 V | 10:05:45 PM | 10:16:19 PM | 38 | 0 |
| The Dec 22, 10:15 AM outage was our CCAP upgrade, not PS-1. It took the Health Center phones down for about 28 minutes, outside the hours in C-2(b). |   |   |   |   |   |   |
| 3. AC voltage along leg A, and what amp A3 gets |   |   |   |   |   |   |
| Point | Measured | Calculated, today | Calculated, on inverter today | Calculated, after DC-7 | Calculated, on inverter after |   |
| PS-1 output | 61.2 | 61.2 | 56.5 | 61.2 | 56.5 |   |
| A1 | 56.7 | 56.7 | 51.3 | 57.1 | 52 |   |
| A2 | 53.8 | 53.8 | 47.8 | 54.5 | 49.1 |   |
| DC-7, A2 side | 52.8 | 52.9 | 46.6 | 53.7 | 48.2 |   |
| DC-7, A3 side | 44.2 | 44.3 | 35.9 | 53.7 | 48.1 |   |
| A3 | 43.3 | 43.4 | 34.7 | 52.9 | 47.2 |   |
| A3's pack needs 38 VAC. Calculated from the sheet 2 footage, loop resistance and power draws, with 6.15 ohms in DC-7 today and 0.05 after. |   |   |   |   |   |   |
| 4. SP-2 in the cold: 6 AM readings, middle value of the 18 modems on taps B2-T4 to B2-T7 |   |   |   |   |   |   |

… (27 more rows in the original file)

(1 chart on this sheet)

**Sheet: Assumptions**

| What I assumed, and what to correct in our records |   |
|---|---|
| Assumptions |   |
| 1 | James Patterson is available at the headend at the times on the Crew plan. The folder does not say. |
| 2 | Monday, January 19 is Martin Luther King Jr. Day, a Community holiday. That is why 4:30 PM Friday is the last moment for the 72-hour notice. |
| 3 | The "service down" minutes in the shop times do not include the time modems take to come back. On six outages that took 6 min 19 s to 6 min 44 s, so I added it to the Health Center total. |
| 4 | PS-1 lets us set the date of the next self-test. If it does not, WO-4 says to switch the self-test off and WO-7 to switch it on again. |
| 5 | A new 14-day count from Wednesday, January 21 keeps later self-tests on Wednesdays at 3:00 AM, inside the hours in C-2(b). |
| 6 | The TVs in L-14 are one-way sets with no box that needs a return path. If there is such a box, the high-pass filter stops it working. WO-5 covers this. |
| 7 | A 14 F low on January 20 means frozen water in V-7 is possible. WO-7 starts with the pump and 30 minutes of preparation before anything goes down. |
| 8 | January 29 is a normal 8:00 to 4:30 shift for both techs. |
| Records to correct |   |
| 1 | Unit list: move R-16 from tap B2-T3 to B2-T4. Drawing Rev G, note of 03/2024, moved the drop. R-16 drops out with the T4 group and its neighbors do not. |
| 2 | Unit list: the R-16 drop length (102 ft) is probably still the old one. Measure it on Friday. |
| 3 | As-built: show DC-7 and SP-2 as replaced, and the new riser cable, once done. |
| 4 | Site log, Dec 17: "good enough to close the noise tickets." The noise fell about 7 dB; it did not stop. |
| 5 | Site log, Dec 17: the change of the A2 pad is logged but nobody was told to expect transmit to rise 8 dB on 77 modems. Any pad change at BDR should end with a modem poll of everything behind the amp. |

## BDR\_Memo\_WorkOrders\_Notices\_2026-01-15.docx

[Open the file](output/BDR_Memo_WorkOrders_Notices_2026-01-15.docx) · Word document, 54 KB

#### Memo: Beaverdam Ridge, what is wrong and what we do

**To:** Joyce Meyer **From:** Thuy Garza **Date:** Thursday, January 15, 2026

The 68 open tickets come from seven plant faults (52 tickets) and six homes with a fault of their own (10). The other six are not network faults. Two of the seven plant faults are amp pads we changed ourselves and left wrong. The five modems we swapped fixed nothing. Randy and Jeffrey can repair all seven plant faults on Friday and Tuesday. Five homes wait until January 29.

**Before noon today:** send Notice 1 to Frank Stallworth, or Friday's outages are not allowed. Send Notice 2 with it. Both need a night contact number from you.

| **Fault**                                                                                               | **Tickets** | **Repair**             | **When** |
|---------------------------------------------------------------------------------------------------------|-------------|------------------------|----------|
| Splice SP-2, vault V-12, opens at 22 F and colder. 19 homes on Rhododendron Way go off.                 | 12          | New splice             | Fri      |
| Riser cable to Hawthorn Hall third floor is soaked. 13 homes.                                           | 8           | New cable, 118 ft      | Fri      |
| Amp B1 forward pad: we left it at 0, should be 4. All channels tiling, 75 homes.                        | 8           | Put the pad back       | Fri      |
| Battery 3 in PS-1 is dead. The site has 20 minutes of backup.                                           | 3           | Shop battery           | Fri      |
| Home L-14 puts noise on everyone's return, 5 to 10 PM.                                                  | 3           | Drop, fittings, filter | Fri      |
| Coupler DC-7, vault V-7, starves the Health Center amp. Its phones drop whenever we run on battery.     | 9           | New coupler            | Tue      |
| Amp A2 return pad: we left it at 11, should be 3. Callers are not heard, Laurel Loop and Health Center. | 9           | Put the pad back       | Tue      |

##### What waits, and what that risks

- **Health Center phones, until Tuesday 1:00 AM.** Their agreement needs 72 hours' notice and a Tuesday to Thursday night. Until then every power failure takes down the nurse stations and pendant bases. Since December 19 the site has gone to battery six times and they have dropped all six times. Ice is possible Sunday. The new battery does not prevent it. A generator at PS-1 brings them back once someone starts it, so **please decide who that is.**

- **People who cannot be heard, until Tuesday.** The A2 pad goes back only if L-14 tests quiet through Monday, 10 PM. If not, this waits for January 29.

- **HC-211, L-21, R-08, D-05 and L-31, until January 29.** The HC-211 phone will keep dropping. Ask the Health Center to give that resident another way to call. I put the battery ahead of HC-211 on Friday because it protects all 182 modems in an ice storm.

##### Purchase requests: no to all four (\$4,273)

- **PR-1186, pack for A3: no.** The pack is good. It gets 43 V because DC-7 loses 8.6 V.

- **PR-1187, module for B2: no.** B2 is overdriven by 4 dB from the B1 pad. It was clean until the morning we pulled it.

- **PR-1189, battery: no.** The shop has one, and a new one would miss the ice. If the shop battery fails its test today, change this to yes.

- **PR-1190, 20 eMTAs: no.** One home needs one. The shop has four.

##### What you should know before Frank asks

The 3 AM Health Center outages on December 22 and January 5 were our own power supply testing itself. The next test is set for 3 AM Monday; Randy moves it on Friday. Our December 22 upgrade also took their phones down at 10:15 AM, outside the hours in the agreement.

**Least certain:** L-14 as the noise source. The dates, the leg test and its own readings all point there, but nobody has measured it at the tap. Friday evening's return SNR settles it: 35 dB or better.

#### Crew schedule for Randy and Jeffrey

##### Friday, January 16, 8:00 AM to 4:30 PM

| **Time**          | **Randy**                  | **Jeffrey**                            | **Service off**         |
|-------------------|----------------------------|----------------------------------------|-------------------------|
| **8:00**          | Drive to site              | Drive to site                          |                         |
| **8:15 - 10:45**  | WO-1 Splice SP-2           | WO-1 with Randy                        | 9:15 to 10:15, 19 homes |
| **10:45 - 12:15** | WO-2 Riser, pull new cable | WO-2 with Randy                        |                         |
| **12:15 - 12:45** | Lunch                      | Lunch                                  |                         |
| **12:45 - 2:15**  | WO-2 Riser, cut over       | WO-2 with Randy                        | 1:00 to 1:45, 13 homes  |
| **2:15 - 3:00**   | WO-3 B1 pad                | WO-5 Home L-14 (to 3:30)               | 2:30, 5 min, 75 homes   |
| **3:00 - 4:00**   | WO-4 PS-1 battery          | 3:30 WO-6 Home HA-206, if L-14 is done |                         |
| **4:00 - 4:15**   | Spare: B2 test points      | Spare                                  |                         |
| **4:15 - 4:30**   | Drive to shop              | Drive to shop                          |                         |

No outage starts before 9:00 AM or runs past 4:00 PM. If you run late, WO-6 drops off first. WO-1, WO-2, WO-3, WO-4 and WO-5 all have to be done Friday.

##### Tuesday, January 20, on site 1:00 to 4:00 AM

| **Time**        | **Randy**                             | **Jeffrey**                                              | **Service off**                            |
|-----------------|---------------------------------------|----------------------------------------------------------|--------------------------------------------|
| **1:00 - 1:30** | WO-7 Open and pump V-7, take readings | Radios confirmed at NS1, NS2, NS3. Then to A2            | None                                       |
| **1:30 - 2:20** | WO-7 Cut in the new DC-7              | Pull A2 express fuse, swap return pad (WO-8), join Randy | Health Center from 1:30. Laurel Loop 5 min |
| **2:20 - 2:30** | A3 readings                           | Nurse stations as they return                            | All back by 2:30 at the latest             |
| **2:30 - 3:15** | WO-8 A2 levels, close up              | Dial tone at each nurse station, supervisor signs off    | None                                       |
| **3:15 - 4:00** | Spare                                 | Spare                                                    |                                            |

**The Health Center limit is 60 minutes in total for the night.** DC-7 takes 50. Modems take up to 7 more to come back. There is no room for a second outage, so the A2 pad is changed while the Health Center is already off.

##### What James Patterson checks from the headend

| **When**                   | **Pass**                                                                                                        |
|----------------------------|-----------------------------------------------------------------------------------------------------------------|
| **Fri 10:25 AM**           | All 19 modems past SP-2 are online                                                                              |
| **Fri 1:55 PM**            | 13 third-floor modems at the WO-2 table, within 1.5 dB                                                          |
| **Fri 2:45 PM**            | MER 37 dB or better on leg B (36 on HA-304, HA-306 and R-28; R-08 excepted)                                     |
| **Fri to Mon, 5 to 10 PM** | Return SNR 35 dB or better, all four channels, every hour                                                       |
| **Sat 6:00 AM**            | No T4 timeouts overnight past SP-2; transmit at 17.8 MHz 40 or less; pre-equalization tap 10 at -40 dB or lower |
| **Mon 10:00 PM**           | Go or no-go to Randy for WO-8                                                                                   |
| **Wed Jan 21, 3:00 AM**    | PS-1 self-test: no Health Center modem drops; battery 36.0 V or higher in the fourth minute                     |

##### Load on Friday, for both shifts

SP-0500 x2, CN-0500 x6, HS-0014 x6, DC-1508 x1, CB-1109 (whole 165 ft end), CN-0011 x8, PA-0075 pads 1, 2, 3 and 4 dB, BT-1200, GN-0020, CM-3010 x1, CN-0006 x30, CN-0011 tool, SL-0002 x2, FL-0042 x2, TM-0075 x6, CB-1103 x130 ft, vault pump, pin and coring tools for .500, torch, signal meter, true RMS clamp meter, battery conductance tester. **Keep DC-1508 on the truck all weekend.** If the Health Center goes off and stays off, rule C-3 lets us replace DC-7 at any hour.

#### WO-1 Replace splice SP-2, vault V-12

| **Where**       | Rhododendron Way, vault V-12. Cable run B2-T3 to B2-T4, 168 ft from T3, 167 ft from T4.         |
|-----------------|-------------------------------------------------------------------------------------------------|
| **When**        | Friday, January 16, 8:15 to 10:45 AM. Randy and Jeffrey.                                        |
| **Service off** | 9:15 to 10:15 AM, 60 minutes. R-16, R-18 to R-28, R-30 to R-36. Nobody before SP-2 is affected. |

##### Why

The center conductor opens in SP-2 when it is 22 F or colder. It closes again by late morning, so it has tested good every afternoon. The low is 9 to 14 F every night from Friday. This is the one repair that must not slip.

##### Parts

SP-0500 x1, CN-0500 x2, HS-0014 x2. One spare SP-0500 and two spare CN-0500 are on the truck.

##### Steps

1\. Pump V-12. Photograph the splice before you touch it. Find the slack on both sides.

2\. At the B2-T4 pedestal, read a spare tap port at 57, 261, 597 and 849 MHz. Write the levels down.

3\. Slide heat shrink on both cables. Meter the cable for AC. The drawing says this feeder carries none.

4\. 9:15 AM: tell James, then cut SP-2 out.

5\. Cut each cable back until the center conductor is bright and the foam is dry and white. Leave a slack loop on each side.

6\. Core, prep and fit a new CN-0500 on each side. Trim the pin to the length on the connector sheet. A short pin is the likely cause of this fault, so measure it.

7\. Join with the new SP-0500 and tighten to the connector maker's torque. Signal back by 10:15 AM.

8\. Flex the splice and both slack loops by hand while Jeffrey watches the meter at T4. Then shrink the sleeves and close the vault.

9\. Open the old splice. Photograph both pins. Bag it, tag it SP-2, and bring it back.

10\. Measure the R-16 drop at the T4 pedestal and write it down. The unit list still has it on T3.

##### The job is done when

| **Reading**                       | **Now**                   | **Done when**          | **Left at** |
|-----------------------------------|---------------------------|------------------------|-------------|
| T4 tap port, 4 frequencies        | Your step 2 reading       | Within 1 dB of step 2  |             |
| Level while flexing the splice    | Not tested                | Moves less than 0.5 dB |             |
| 19 modems (James, 10:25 AM)       | Online                    | All 19 online          |             |
| T4 timeouts, Sat 6 AM             | 8 to 21 a night when cold | None overnight         |             |
| Transmit, 17.8 MHz, Sat 6 AM      | 51.0 when cold            | 40 or less, all 19     |             |
| Pre-equalization tap 10, Sat 6 AM | -17 dB when cold          | -40 dB or lower        |             |

##### If it does not go to plan

- A good reading at 10:30 AM does not prove this job. It read good before. Saturday at 6:00 AM proves it.

- If the old pins look long, tight and clean, tell James on Friday. The next suspect is the input connector at B2-T4, the far end of the same 167 ft. If there is time before 10:45, open it and look. A new connector there takes the same 19 homes off, so do it inside the 9:00 to 4:00 window.

#### WO-2 Replace the riser cable, Hawthorn Hall

| **Where**       | Hawthorn Hall. B1-T4 in the 2E closet, through the 2E ceiling and the Stair 2 chase, to B1-T5 in the 3E closet. 118 ft. |
|-----------------|-------------------------------------------------------------------------------------------------------------------------|
| **When**        | Friday, January 16, 10:45 AM to 12:15 PM and 12:45 to 2:15 PM. Randy and Jeffrey.                                       |
| **Service off** | 1:00 to 1:45 PM, 45 minutes. HA-301, HA-302, HA-304 to HA-314, and the third-floor lounge.                              |

##### Why

The January 2 heating leak soaked this cable. The third floor has lost 12 dB at the top channels and loses more each day. The second floor, on the tap before it, has lost nothing.

##### Parts

CB-1109 RG-11 **CATVR**, 118 ft plus slack; the reel end is 165 ft. CN-0011 x2, plus 2 spare. **Do not use CB-1107.** It is marked CATV and may not run between floors.

##### Steps

1\. Walk the route from 2E to 3E. Measure it before you cut. Two feet of slack at each end.

2\. Pull the new cable beside the old one. Keep it off wet insulation and off the heating line. The third floor stays on while you do this.

3\. Fit CN-0011 on both ends. Check the new cable end to end for a short and for continuity before you connect it.

4\. 1:00 PM: tell James. Move the B1-T4 output and the B1-T5 input to the new cable. Nothing else changes at either tap.

5\. Cut the connectors off the old cable. Tag it DEAD 1/16/26 at both ends and leave it in place.

6\. Support the new cable in the chase. Photograph the Stair 2 chase and the 2E ceiling for the Community.

##### The job is done when

| **Reading**                  | **Now**       | **Done when**                                | **Left at** |
|------------------------------|---------------|----------------------------------------------|-------------|
| 13 modems at 849 MHz (James) | See table     | Within 1.5 dB of the table                   |             |
| Worst MER, third floor       | 30.5 (HA-304) | 34 dB or better now; 36 or better after WO-3 |             |

**Level at 849 MHz at each modem, dBmV.** James reads these to you. Take the middle column when you finish this job and the last one after WO-3.

| **Home** | **Now** | **WO-2** | **WO-3** | **Home** | **Now** | **WO-2** | **WO-3** |
|----------|---------|----------|----------|----------|---------|----------|----------|
| HA-301   | -4.3    | 7.5      | 3.5      | HA-309   | -9.4    | 2.7      | -1.3     |
| HA-302   | -2.6    | 9.3      | 5.3      | HA-310   | -5.9    | 5.9      | 1.9      |
| HA-304   | -10.2   | 1.3      | -2.7     | HA-311   | -2.5    | 9.4      | 5.4      |
| HA-305   | -3.9    | 8.0      | 4.0      | HA-312   | -4.1    | 8.3      | 4.3      |
| HA-306   | -9.3    | 2.4      | -1.6     | HA-313   | -8.5    | 3.4      | -0.6     |
| HA-307   | -5.1    | 7.0      | 3.0      | HA-314   | -3.4    | 8.5      | 4.5      |
| HA-308   | -7.1    | 4.5      | 0.5      |          |         |          |          |

##### If it does not go to plan

- If a home is still low and the rest are right, it is that home. Write it down and move on.

- If all 13 are still low, remake the connector at B1-T5 first, then B1-T4.

- If the reel end is too short, stop and call the shop. Do not splice in the chase.

#### WO-3 Put the 4 dB pad back in amp B1

| **Where**       | Hawthorn Hall riser room, amp B1, forward pad.                                                                |
|-----------------|---------------------------------------------------------------------------------------------------------------|
| **When**        | Friday, January 16, 2:15 to 3:00 PM, after WO-2. Randy.                                                       |
| **Service off** | 2:30 PM, 5 minutes, all of Hawthorn Hall and Rhododendron Way. Phones take up to 7 minutes more to come back. |

##### Why

The 4 dB pad came out on January 9 to help the third floor. The trouble there was the wet riser. With the pad out, B1 runs 4 dB hot and pushes B2 4 dB over its design output. Every channel on Rhododendron Way has been tiling since that afternoon. The B2 module is not the problem.

##### Parts

PA-0075, 4 dB x1.

##### Steps

1\. Check with James that WO-2 is good. If this pad goes in before the riser is fixed, the third floor loses 4 dB.

2\. Read B1 input and both outputs. Write them down.

3\. 2:30 PM: tell James. Pull the 0 dB forward pad. Put in the 4 dB pad. Leave the return pad at 3.

4\. Read both outputs again at 57 and 849 MHz and compare with the table. Do not change the equalizer to chase the last half dB.

5\. Write the pad, the levels and the time on the site log and inside the amp lid.

6\. 4:00 PM, in the spare quarter hour: read B2 feeder output and MER at the pedestal.

##### The job is done when

| **Reading**               | **Now**     | **Done when**            | **Left at** |
|---------------------------|-------------|--------------------------|-------------|
| B1 forward pad            | 0 dB        | 4 dB                     |             |
| B1 feeder out, 849 / 57   | 49.2 / 38.9 | 45 / 35, within 1 dB     |             |
| B1 express out, 849 / 57  | 44.9 / 34.9 | 41 / 31, within 1 dB     |             |
| B1 feeder out MER         | 35.1        | 38 dB or better          |             |
| B2 input, 849 / 57        | 24.4 / 30.0 | 20.6 / 26.1, within 1 dB |             |
| B2 feeder out, 849 / 57   | 54.0 / 44.2 | 50 / 40, within 1 dB     |             |
| B2 feeder out MER         | 31.0        | 37 dB or better          |             |
| R-01 modem, 849 MHz / MER | 16.1 / 31.0 | 11.9 / 37 or better      |             |

##### If it does not go to plan

- If B2 output is right at 50 and its MER is still under 37 dB, tell James the same day. Then, and only then, the B2 module is in question. Do not swap it on Friday.

- R-08 will still have bad upper channels. Its drop is wet and has its own visit.

#### WO-4 Replace battery 3 in PS-1 and move the self-test

| **Where**       | Commons basement, PS-1, battery position 3. |
|-----------------|---------------------------------------------|
| **When**        | Friday, January 16, 3:00 to 4:00 PM. Randy. |
| **Service off** | None while utility power is on.             |

##### Why

Battery 3 is dead and swollen. On January 4 the batteries lasted 21 minutes. The self-test is set for 3:00 AM Monday. It would drop the Health Center phones, because DC-7 is not fixed until Tuesday.

##### Parts

BT-1200 (date code 03/2023), tested at the shop Thursday at 920 mhos or more. Generator GN-0020 with the PS cord.

##### Steps

1\. **Do not run a self-test or switch PS-1 to inverter today.** Either one drops the Health Center.

2\. Check that PS-1 shows LINE mode, about 61 V out. If the lights are flickering, wait.

3\. Open the battery disconnect. Photograph the wiring. Rubber gloves and eye protection: the case is swollen.

4\. Take out battery 3. Put in BT-1200. Keep batteries 1 and 2 where they are. Check polarity with the meter before you close the string.

5\. Clean the posts and tighten to the torque on the battery label. Close the disconnect.

6\. After 15 minutes read float voltage on each battery and on the string. Read conductance on all three.

7\. Move the next self-test from **Monday, January 19, 3:00 AM to Wednesday, January 21, 3:00 AM.** If PS-1 will not take a date, switch the self-test off and tell James. Photograph the screen.

8\. Leave the generator outside the Commons, chained and covered, at least 20 ft from any door or window. Tape this to it: "Run outdoors only. If power fails, start the generator, let it settle, then plug PS-1 into it. PS-1 goes back to LINE, and the Health Center phones return in about 7 minutes."

9\. Take the old battery to the shop for recycling.

##### The job is done when

| **Reading**                        | **Now**             | **Done when**            | **Left at** |
|------------------------------------|---------------------|--------------------------|-------------|
| Battery 3, conductance             | 395 mhos            | 920 mhos or more         |             |
| Battery 3, float                   | 12.8 V              | 13.5 to 14.0 V           |             |
| Batteries 1 and 2, float           | 13.9 V each         | 13.5 to 14.0 V           |             |
| String, float                      | 40.6 V              | 40.4 to 40.8 V           |             |
| PS-1 mode and output               | LINE, 61.2 V        | LINE, 61 V               |             |
| Next self-test                     | Mon Jan 19, 3:00 AM | Wed Jan 21, 3:00 AM      |             |
| Self-test, 4th minute (James, Wed) | 33.5 V, failed      | 36.0 V or higher, passed |             |

##### If it does not go to plan

- If BT-1200 reads under 920 mhos on site, put it in as long as it beats battery 3 (395). Tell Joyce, so she can release PR-1189.

#### WO-5 Stop the noise from home L-14

| **Where**       | Laurel Loop, home L-14. Tap A2-T3, 123 ft drop.                                           |
|-----------------|-------------------------------------------------------------------------------------------|
| **When**        | Friday, January 16, 2:15 to 3:30 PM. Jeffrey. The resident is home Fridays after 1:00 PM. |
| **Service off** | L-14 only.                                                                                |

##### Why

Every evening from 5 to 10 PM, noise comes up the return and breaks up calls on the whole campus. It stopped the day this home was switched off for a trip and came back the evening it was switched on. Two TV channels here have also broken up since before Christmas, so outside signal is getting into this wiring. The drop shows a reflection about 82 ft long. Look for damage 82 ft from one end or the other.

##### Parts

CN-0006 x6, SL-0002 x1, FL-0042 x1, TM-0075 x1. On the truck in case the drop is bad: CB-1103 130 ft, CN-0011 x2.

##### Steps

1\. At the pedestal, read the L-14 tap port at 261, 741 and 849 MHz. MER at 741 should be about 39 dB. That clears the tap.

2\. Unhook the drop at the tap and put a terminator on the **drop**, not the tap. In the home, put the meter on the other end of the drop and sweep 730 to 750 MHz. Anything above the noise floor is coming in through the drop.

3\. Remake both ends of the drop. Repeat the sweep. If the signal is still there, the drop is broken: run CB-1103 from tap to house. Lay it on the surface and flag it. We bury it later.

4\. In the home, trace every fitting, jumper and splitter, above all in the TV corner. Replace every push-on or loose connector and the splitter. Cap unused ports.

5\. Put the modem on one leg of the new splitter. Put the high-pass filter on the other leg, ahead of all the TVs.

6\. With the meter on the drop, switch the TV-corner power strip on and off while you watch 5 to 42 MHz. If the noise jumps, switch on one item at a time, find the one, unplug it, and tell the resident why. The noise has only been seen after 5 PM, so a quiet result here does not clear the home.

7\. Turn everything back on. Check the picture on each TV, the two bad channels first. Call James for the modem readings.

##### The job is done when

| **Reading**                          | **Now**     | **Done when**                          | **Left at** |
|--------------------------------------|-------------|----------------------------------------|-------------|
| MER at 741 MHz                       | 26.3 dB     | 37 dB or better                        |             |
| Level at 849 MHz                     | 7.9 dBmV    | 6 to 10 dBmV                           |             |
| Transmit (A2 pad still 11)           | 47.5        | 48.0 or less; about 39.5 after Tuesday |             |
| Pre-equalization tap 9               | -21 dB      | -30 dB or lower                        |             |
| Return SNR 5 to 10 PM, worst channel | About 29 dB | 35 dB or better, Fri to Mon            |             |

##### If it does not go to plan

- If the resident is out or says no: remake the fitting at the tap, and tell James and Joyce that day. WO-8 then stays on hold.

- If a TV has a box that needs a return path, the filter will stop it working. Take the filter off that set only and write it down.

- If the noise is still there Friday evening, James asks the resident to switch the TV corner and then the modem off for ten minutes while he watches the SNR. If it clears, it is still L-14. If not, it is another home behind A2.

#### WO-6 Replace the eMTA at HA-206

| **Where**       | Hawthorn Hall, home HA-206, tap B1-T3.                                                                                                  |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| **When**        | Friday, January 16, 3:30 to 4:00 PM, only if WO-5 is finished. If not, Thursday, January 29, 12:00 noon. Jeffrey, or Randy on the 29th. |
| **Service off** | HA-206 only.                                                                                                                            |

##### Why

This modem has lost power and restarted 49 times since December 8, about 3 minutes each time. Its signal is good. The modem, its adapter or the outlet is at fault.

##### Parts

CM-3010 x1, with its own new power adapter.

##### Steps

1\. See what the modem is plugged into. If it is a power strip or a switched outlet, that may be the whole fault. Write it down.

2\. Wiggle the adapter at the outlet and at the modem. If the lights go out, you have found it. Change the eMTA and adapter anyway.

3\. Put in the new eMTA and the new adapter. Plug it straight into a wall outlet that no wall switch controls.

4\. Give James the new MAC address. Wait for all four upstream channels.

5\. Make a call in and a call out with the resident's phone.

##### The job is done when

| **Reading**             | **Now**        | **Done when**            | **Left at** |
|-------------------------|----------------|--------------------------|-------------|
| Transmit                | 41.0           | 48.0 or less             |             |
| Level at 849 MHz        | 13.1 (pad out) | 9.3 within 1.5 dB        |             |
| Power-on resets (James) | 49 in 36 days  | None for three full days |             |

##### If it does not go to plan

- If it resets again on a wall outlet with the new adapter, the outlet is losing power. That is for the Community's electrician. Tell the office.

#### WO-7 Replace coupler DC-7, vault V-7

| **Where**       | Back drive, vault V-7. 408 ft past amp A2, 412 ft before amp A3 in the Health Center.                                                       |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| **When**        | Tuesday, January 20, 1:00 to 2:30 AM. Randy and Jeffrey.                                                                                    |
| **Service off** | From 1:30 AM. Coupler in by 2:20. All modems back by 2:27. **Never past 2:30.** 38 Health Center units and nurse stations NS1, NS2 and NS3. |

##### Why

DC-7 passes signal but not AC. It loses 8.6 V and runs warm, which is why the lid had no frost. On battery the amp in the Health Center gets about 35 V. It stops at 38. The pack in A3 is good.

##### Parts

**DC-1508** x1 (hardline, 15 A power-passing), CN-0500 x2, HS-0014 x2. Not DC-0208: it is the indoor one and passes no AC. Fallback: SP-0500 and pads of 1 and 2 dB.

##### Steps

1\. 1:00 AM. Jeffrey: confirm with the night supervisor that backup radios are in hand at NS1, NS2 and NS3. **Nothing goes off until that is done.** Randy: open and pump V-7.

2\. Randy: with the power still on, read AC on the A2 side and the A3 side of DC-7, one right after the other. Set out the coupler and prep tools. Slide on the heat shrink.

3\. 1:30 AM. Jeffrey at A2: call James, note the time, pull the **express port AC fuse**. Swap the return pad (WO-8) if James gave the go. Keep the fuse in your pocket and walk to V-7.

4\. Randy: meter both sides of DC-7. They must read 0 V before you cut. Cut DC-7 out.

5\. Cut back to bright, dry cable on both sides. Fit two new CN-0500.

6\. Fit DC-1508: A2 cable to the input, **A3 cable to the through port**, terminator from the old coupler to the tap port. Tighten to the maker's torque.

7\. **2:05 AM check.** If the new coupler is not in line, stop. Join the two cables with SP-0500. The tap leg feeds nothing, so a straight splice works. Change the A3 forward pad from 1 to 2.

8\. 2:10 AM. Jeffrey walks back to A2. At 2:15, on Randy's word, he puts the fuse back. Randy reads AC on both sides, then goes to A3. Signal and power back by 2:20.

9\. Jeffrey: check dial tone at NS1, NS2 and NS3. The night supervisor confirms each one. Do this before you leave the building.

10\. Shrink the sleeves and close V-7. Bag and tag the old coupler.

##### The job is done when

| **Reading**                           | **Now**      | **Done when**        | **Left at** |
|---------------------------------------|--------------|----------------------|-------------|
| AC across DC-7 (A2 side less A3 side) | 8.6 V        | 0.3 V or less        |             |
| AC at A3                              | 43.3 V       | 52 to 54 V           |             |
| A3 current                            | 1.4 A        | 1.1 to 1.2 A         |             |
| A3 B+ and ripple                      | 24.0 V, 8 mV | 24.0 V, under 10 mV  |             |
| A3 input, 849 / 57                    | 21.0 / 26.0  | Within 1 dB          |             |
| A3 feeder out, 849 / 57               | 45.9 / 35.8  | 46 / 36, within 1 dB |             |
| PS-1 output current (James)           | 6.0 A        | About 5.8 A          |             |
| Health Center modems online           | 38           | 38 by 2:30 AM        |             |
| Self-test, Wed Jan 21, 3:00 AM        | All 38 drop  | None drop            |             |

##### If it does not go to plan

- If A3 reads 52 V or more and still drops on Wednesday, the A3 pack is in question. Tell Joyce. PR-1186 is then worth another look.

- If the job is called off, PS-1's Wednesday self-test must be moved again, or it will drop the Health Center. If the self-test was switched off on Friday, set it for Wednesday, 3:00 AM, before you leave.

#### WO-8 Put the 3 dB return pad back in amp A2

| **Where**       | Laurel Loop, amp A2, return output pad.                                                                                    |
|-----------------|----------------------------------------------------------------------------------------------------------------------------|
| **When**        | Tuesday, January 20. Pad at 1:30 AM with DC-7 down; levels 2:30 to 3:15 AM. Jeffrey swaps the pad, Randy takes the levels. |
| **Service off** | Laurel Loop, 5 minutes at 1:30 AM. The Health Center is already off for WO-7.                                              |

##### Why

The pad was changed from 3 to 11 on December 17 to hold down the evening noise. It made all 77 modems behind A2 shout 8 dB louder. Twenty-five are over our limit and ten are at their maximum. The caller on the other end cannot hear them.

##### Parts

PA-0075, 3 dB x1.

##### Steps

1\. **Go or no-go.** James calls by 10:00 PM Monday. He says go only if the return SNR held at 35 dB or better on all four channels from 5 to 10 PM on Friday, Saturday, Sunday and Monday. Without a go, leave the pad at 11 and do WO-7 only.

2\. 1:30 AM, right after you pull the express fuse: take out the 11 dB return output pad and put in the 3 dB pad. Leave the forward pad at 2.

3\. **Do not pull this pad again after the Health Center is back.** A second outage breaks the 60-minute limit.

4\. 2:30 AM: read the A2 feeder and express outputs through the test points. Nothing forward should have moved.

5\. James polls every modem on Laurel Loop and in the Health Center.

6\. Write the pad, the levels and the time on the site log and inside the amp lid.

##### The job is done when

| **Reading**                     | **Now**                    | **Done when**                        | **Left at** |
|---------------------------------|----------------------------|--------------------------------------|-------------|
| A2 return out pad               | 11 dB                      | 3 dB                                 |             |
| A2 feeder out, 849 / 57         | 48.8 / 39.0                | Within 1 dB                          |             |
| A2 express out, 849 / 57        | 42.0 / 31.9                | Within 1 dB                          |             |
| Transmit L-01                   | 51.0 (maximum)             | 43 to 44                             |             |
| Transmit HC-101, HC-103, HC-111 | 51.0 (maximum)             | 43 to 45                             |             |
| Transmit, all 77 modems         | 25 over 48.0               | 48.0 or less, except HC-211 and L-21 |             |
| Return SNR, Tue 5 to 10 PM      | About 29 dB, worst channel | 35 dB or better                      |             |

##### If it does not go to plan

- HC-211 and L-21 will read about 49 to 50. Each has its own fault and its own visit on January 29.

- If the evening noise comes back on Tuesday, tell Joyce. The next night this pad can be changed is a Tuesday, Wednesday or Thursday with a new 72-hour notice.

#### WO-9 to WO-13 Home visits, Thursday, January 29

These wait. Each takes 1 hour 15 minutes for one tech, and only that home goes off. All readings are with the plant repairs done. Homes may be entered from 9:00 AM to 5:00 PM with the resident or an escort. HC-211 is 10:00 AM to 4:00 PM with a Community escort.

##### WO-9 HC-211, room cable. Jeffrey, 10:15 AM

| **Why**       | Return lost 6 to 8 dB when the bed was moved January 3. Downstream did not change. One center pin is not making contact.                                                                                                                                                                                                                                       |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Parts**     | CN-0006 x2, CB-0612 25 ft                                                                                                                                                                                                                                                                                                                                      |
| **Steps**     | 1\. Look for the cable pinched or pulled behind the bed. 2. Plug the modem in at the wall plate, then at the end of the room cable. If transmit falls to 43 or less at the plate, the room cable is bad; if not, the plate or the cable behind it is. 3. Remake both ends or replace the cable. 4. Route it clear of the bed wheels. 5. Make a call both ways. |
| **Done when** | Four upstream channels locked. Transmit 41 to 43 dBmV (now 51 and still short). 849 MHz 1 to 3 dBmV.                                                                                                                                                                                                                                                           |

##### WO-10 L-21, splitter. Randy, 9:00 AM

| **Why**       | A splitter added December 28 costs the modem 8 dB each way.                                                                                                                                        |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Parts**     | SL-0002 x1, SL-0004 x1, CN-0006 x8, TM-0075 x2                                                                                                                                                     |
| **Steps**     | 1\. Take out the added splitter. 2. Put SL-0002 where the drop comes in. 3. Modem on one leg. 4. SL-0004 on the other leg for the TVs. 5. Terminate unused ports. 6. Remake any push-on connector. |
| **Done when** | Transmit 48.0 or less (about 45 expected). 849 MHz at the modem -2 dBmV or higher. Every TV outlet -8 dBmV or higher at 849 MHz.                                                                   |
| **If not**    | If a far TV outlet is under -8, move that TV's leg to the first splitter output and measure again before you leave.                                                                                |

##### WO-11 R-08, drop. Randy, 10:15 AM

| **Why**       | 849 MHz fell 22 dB in the December 24 rain, 261 MHz only 5. Water in the drop.                                                                                                                                                                                                                                             |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Parts**     | CB-1103 120 ft, CN-0011 x2                                                                                                                                                                                                                                                                                                 |
| **Steps**     | 1\. Read the R-08 port at tap B2-T2 first. If 849 MHz is low there too, the port is bad: move to a spare port or replace the tap plate, and leave the drop. 2. If the port is good, run the new drop. Lay it on the surface and flag it if the ground is frozen. 3. Seal both ends. 4. Cut the old drop dead at both ends. |
| **Done when** | 849 MHz at least +9 dBmV (now -6.2). MER 37 dB or better on every channel.                                                                                                                                                                                                                                                 |

##### WO-12 D-05, signal leaking in at 741 MHz. Jeffrey, 9:00 AM

| **Why**       | MER is 28 dB at 741 MHz and 39 on every other channel. The six neighbors on the tap are clean.                                                                                                                           |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Parts**     | CN-0006 x4, SL-0002 x1                                                                                                                                                                                                   |

… (the rest is in the original file)
