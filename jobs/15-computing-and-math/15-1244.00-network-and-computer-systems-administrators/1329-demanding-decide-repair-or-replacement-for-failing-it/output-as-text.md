# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Equipment\_decisions\_2026-02-13.xlsx

[Open the file](output/Equipment_decisions_2026-02-13.xlsx) · Excel workbook, 69 KB

**Sheet: Summary**

| Server room and closets: repair or replace |   |   |
|---|---|---|
| For Marilyn Guerrero. From Ravi Lane. February 13, 2026. Records through February 9, 2026. |   |   |
| Upper Rogue Section A, as quoted | 42613 | Do not sign. One of her lines stands in part: one drive of four on line 8. |
| What we order February 17 | 5469 | Nine lines, all from her price list, on a purchase order. |
| Uncommitted in account 5470 | 5600 | Ruth, February 9. Nothing more until July 1. |
| Left over | 131 | Held for extra freight. |
| Waits for July 1 | 1835 | Shipping fiber, two UPS batteries, one spare drive, freight. At today's prices. |
| Check: Decisions minus Order list | 0 | Zero means the two sheets agree. |
| Decision | Units | Which |
| Replace | 3 | UPS-A (whole unit). UPS-IDF3 (battery). SRV-MES1 (both SSDs). BK1 bays 7 and 10 are in the BK1 repair. |
| Repair | 4 | SRV-ERP1 (controller battery). SRV-BK1 (bay 5 slot, drives in bays 7 and 10). SRV-VH1 (Dell warranty). Shipping uplink fiber, SW-IDF4. |
| Keep | 10 | SRV-VH2, SW-CORE (one optic from the shelf), SW-IDF1 (new filter), SW-IDF2, SW-IDF3, FW1 (cord moved), UPS-B and UPS-IDF1 (batteries in July), UPS-IDF2, UPS-IDF4. |
| Sheet |   | What is on it |
| Decisions |   | One row per unit and per BK1 bay: readings, source, fault, action, cost, date, confidence, and what would change my mind. |
| Order list |   | The February 17 order, stock and warranty items, changes if a weekend test fails, and the July 1 list. |
| Work schedule |   | Every job by date and time, who does it, who notices, what must be true first. |
| Quote answers |   | Upper Rogue line by line. |
| What waits |   | What is delayed, for how long, and the risk. |
| Not settled |   | Questions the records cannot answer, and what will. |
| Evidence |   | Worked tables behind the main findings. |
| Charts, Weekly data |   | Seven charts and the weekly numbers. |
| Assumptions |   |   |
| Business days are Monday to Friday. Upper Rogue counts from the PO date and works on neither February 16 nor July 3. |   |   |
| The new UPS fits UPS-A's rack space and outlet, and its price includes rails. Evelyn to confirm. |   |   |
| Times shown for work are my estimates, except the BK1 rebuild (31 hours 23 minutes in September) and the Planer restarts. |   |   |
| Nothing on the schedule has been started. Dell has not been called. |   |   |

**Sheet: Decisions**

| Decision for every unit, and every drive bay in SRV-BK1 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 17 units and 12 bays. Red = replace, amber = repair, green = keep. "Row" and "line" numbers count from the top of the file as delivered, header included. Costs link to the Order list. "Cost now" comes out of account 5470. |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Where / role | Decision | What the records show | Where to find it | What is wrong | What we do | Cost now | Cost from July 1 | When | How sure | What would settle it, or change my mind | Upper Rogue said |
| SRV-VH1 | MDF rack 2<br>VM host | REPAIR under Dell warranty | Memory slot A3 logged 14 correctable-error alerts from Aug 6 to Nov 10, 2025.<br>On Nov 16 we swapped the A3 and B3 modules. The errors stayed in slot A3: 23 more alerts from Dec 1, 2025 to Feb 5, 2026. B3, now holding the old A3 module, has logged none.<br>The gap between alerts has shrunk from … | vmhost\_hardware\_log.csv rows 67-110 (before), 111-116 (swap), 123-168 (after)<br>Tickets HD-14377, HD-14835<br>Register, Equipment, row 2 | The slot, the board or the processor that drives it. Not the memory module. | Open a Dell case by Fri Feb 13 (tag 7QK2N93). Run Dell's tests on Sun Feb 15. Dell replaces the board, or the processor if its tests say so, on Sun Mar 1. Move all VMs to VH2 first with WSUS, ERP-TEST and DEV1 off: that needs 328 GB of VH2's 368 GB. | 0 |   | Sun Feb 15 (tests)<br>Sun Mar 1 (repair)<br>Contract ends Thu Mar 12 | High that the module is good.<br>Medium on board or processor. | Records cannot separate slot, board and processor. Dell's tests, or swapping the two processors to see if the error moves, would.<br>Moves it up: any UNcorrectable memory error. Empty the host that day. | Line 7: two new modules, \$830. Wrong part, and memory is covered by the contract anyway. |
| SRV-VH2 | MDF rack 2<br>VM host | KEEP | No memory, disk or fan faults in twelve months. One event: power supply 1 lost input on May 4, 2025 at 09:14:02, back at 09:15:27. The cord was loose. | vmhost\_hardware\_log.csv row 33<br>Ticket HD-13902 | Nothing. | Leave in service. It carries all production VMs while VH1 is repaired. | 0 |   | No work | High | Any MEM0701 or MEM0702 alert, or a lost power input that is not a cord. Before Mar 12 that is a free Dell case; after that we pay. | No action. Agreed. |
| SRV-ERP1 | MDF rack 1<br>ERP application and database | REPAIR<br>controller battery | Average disk write is 1.07 ms when the controller battery is good and 12.6 ms when it is not.<br>Battery dropped out Oct 11, 2025 02:14, came back Nov 2 04:40, out Nov 19 23:52, back Dec 14 04:31, out again Dec 17 01:08. At 07:08 that day: "Battery needs replacement - SOH Bad." Write time changed … | raid\_controller\_events.txt lines 57, 64, 69, 76, 80, 82<br>erp1\_disk\_perf\_hourly.csv rows 5835-5836, 6366-6367, 6793-6794, 7374-7375, 7442-7443<br>Evidence sheet, table 1<br>Tickets HD-14725, HD-14790, HD-14869 | The disk controller's backup battery is dead, so the controller has turned off its write cache. The Oct 18 upgrade did not cause it: the slowdown began a week earlier. | Replace the controller battery. Do not force the cache on without a battery: a power cut could then corrupt the ERP database. The server stays until its planned FY28 replacement. | 148 |   | Sun Mar 1<br>6 to 9 am | High. Cause and effect line up five times. | Settled if writes average under 2 ms for the week after Mar 1.<br>Reopen the server question if writes stay over 3 ms with the battery reading good, or any drive logs an uncorrected error. | Line 1: new server, \$21,480. The reading is right, the cause is not. |
| SRV-MES1 | MDF rack 1<br>Chop line optimizer, scanner images | REPLACE<br>both SSDs | Both SSDs have written about 1,000 TB of their 1,366 TB rating (1,003.9 and 997.7 TB on Feb 9, 2026). Wear shows 26% left on both.<br>Writing went from 0.60 to 2.25 TB a day when the second scanner started on Oct 20, 2025. At that rate they reach the rating about July 19 and July 23, 2026.<br>No … | smart\_weekly\_history.csv attributes 241 and 177, bays 0 and 1; last readings rows 9745 and 9753<br>Ticket HD-14718<br>Register, Equipment, row 5<br>Evidence sheet, table 4 | The drives are wearing out almost four times faster than before. Both reach the limit within days of each other, so the mirror does not protect us. | Buy two mixed-use SSDs and swap them one at a time with the server running. Take a full copy first. A July 1 order would not arrive until July 30 to Aug 6, after the limit. | 1296 |   | Wed Mar 25 and Thu Mar 26, 3 pm | High on the date.<br>Medium on what happens after it: drives often run past their rating, but none is promised to. | Before the new pair is in: any reallocated sector or reserve block used (attributes 5, 179), or wear at 15% or less. Then move scanner images off MES1 that day.<br>After: wear falling faster than 2 points a month. | No action, "healthy, 26% life left". Missed. 26% is about 23 weeks. |
| SRV-BK1 | MDF rack 3<br>Backup repository | REPAIR<br>(see bays 5, 7, 10) | RAID-6, 12 drives, no hot spare. Array is OPTIMAL since Sep 15, 2025. Controller battery good, last relearn Jan 4, 2026.<br>Three bays have live faults: 5, 7 and 10. The other nine have not moved in twelve months.<br>Restore test from the cloud copy passed Jan 18, 2026. | raid\_controller\_events.txt lines 91-263 (rebuild at 174-176)<br>smart\_weekly\_history.csv, host SRV-BK1<br>Ticket HD-15071 | One bad slot and two failing drives. The server itself is sound. | Fix the slot first, then one drive at a time, each rebuild finished (about 31 hours) before the next pull. Confirm the cloud copy before each step. The array can lose two drives and keep its data. Buy a SATA cold spare July 1. | 0 | 329 | Wed Feb 25 to Wed Mar 4, daytime | High | Move to a new server if bay 5 keeps counting errors after the new backplane and cable, or if a third drive starts to fail before July. | Line 8: four drives, \$1,316. One of the four is right, and it misses bay 10. |
| BK1 bay 0 | Drive WKD01P13 | KEEP | No reallocated, pending, uncorrectable or link errors, Feb 10, 2025 to Feb 9, 2026. 44,081 hours. | smart\_weekly\_history.csv, bay 0 | Nothing. | Leave in place. | 0 |   | No work | High | Any pending or uncorrectable sector (attributes 197, 187), or 24 or more new reallocated sectors in a month. | No action. Agreed. |
| BK1 bay 1 | Drive WKD03DVN | KEEP | No errors of any kind all year. 44,092 hours. | smart\_weekly\_history.csv, bay 1 | Nothing. | Leave in place. | 0 |   | No work | High | Any pending or uncorrectable sector (attributes 197, 187), or 24 or more new reallocated sectors in a month. | No action. Agreed. |
| BK1 bay 2 | Drive WKD0LV3Z | KEEP | 312 reallocated sectors on Feb 10, 2025 and still 312 on Feb 9, 2026. No pending, no uncorrectable. | smart\_weekly\_history.csv, bay 2, attribute 5, rows 23 and 9591 | Old damage, not growing. | Leave in place. | 0 |   | No work | High | Reallocated count moves off 312 by 8 or more, or any pending sector. | Line 8: replace. No. The count has been flat for 53 weeks. |
| BK1 bay 3 | Drive WKD0J9JZ | KEEP | 2 link errors all year, same 2 at start and end. Nothing else. 44,084 hours. | smart\_weekly\_history.csv, bay 3, attribute 199 | Nothing. | Leave in place. | 0 |   | No work | High | Any pending or uncorrectable sector (attributes 197, 187), or 24 or more new reallocated sectors in a month. | No action. Agreed. |
| BK1 bay 4 | Drive WKD0KZLR | KEEP | 8 reallocated sectors, unchanged all year. No pending, no uncorrectable. | smart\_weekly\_history.csv, bay 4, attribute 5 | Nothing active. | Leave in place. | 0 |   | No work | High | Any pending or uncorrectable sector (attributes 197, 187), or 24 or more new reallocated sectors in a month. | No action. Agreed. |
| BK1 bay 5 | Drive WRS2E4M1<br>(since Sep 14, 2025) | REPAIR the slot<br>KEEP the drive | Last year's drive (WRQ1K7PE) went from 388 to 2,874 link errors and was failed Sep 13, 2025. The new drive started at 0 on Sep 15 and is at 1,533 on Feb 9, 2026, adding about 128 a week.<br>Controller log: 48 resets and 15 timeouts in this bay, 22 of the resets on the new drive. An earlier drive … | smart\_weekly\_history.csv, bay 5, attribute 199, rows 61, 5581 (old drive), 9629 (new)<br>raid\_controller\_events.txt lines 170-176 and "PD 05" lines<br>Tickets HD-10830, HD-14530 | The slot or its wiring. Three drives in a row have had trouble in it, and the surfaces of the last two are clean. | Replace the backplane and cable with BK1 shut down. Keep every drive in its own bay. Watch the count for two nights of backups before touching bay 10. | 312 |   | Wed Feb 25<br>8 am to noon | High that it is not the drive.<br>Medium on backplane over cable: the other 11 bays are clean, which points to the slot. | Settled if attribute 199 stays at the same number from Feb 25 to Feb 27. It now gains about 18 a day.<br>If it still climbs, the controller is next. | Line 8: replace drive. No. That has been tried twice. |
| BK1 bay 6 | Drive WKD003WX | KEEP | Two old command timeouts, unchanged all year. No reallocated or pending sectors. 44,080 hours. | smart\_weekly\_history.csv, bay 6, attribute 188 (8590065666 = 2 events) | Nothing active. | Leave in place. | 0 |   | No work | High | Any pending or uncorrectable sector (attributes 197, 187), or 24 or more new reallocated sectors in a month. | No action. Agreed. |
| BK1 bay 7 | Drive WKD05M1H | REPLACE<br>new drive | Reallocated sectors: 112 on Feb 10, 2025; 432 on Sep 15; 1,904 on Feb 9, 2026. Growth has gone from under 10 a week last spring to about 100 a week now.<br>No pending or uncorrectable sectors yet. | smart\_weekly\_history.csv, bay 7, attribute 5, rows 73 and 9641 | The disk surface is failing and speeding up. | Replace with the new drive, after bay 10 has finished rebuilding. | 329 |   | Tue Mar 3, 8 am. Rebuilt about 3:30 pm Wed Mar 4 | High | Goes first if it shows any pending or uncorrectable sector before Feb 27. | Line 8: replace. Yes. The one drive of the four to buy. |
| BK1 bay 8 | Drive WKD0S4JC | KEEP | No errors of any kind all year. 44,092 hours. | smart\_weekly\_history.csv, bay 8 | Nothing. | Leave in place. | 0 |   | No work | High | Any pending or uncorrectable sector (attributes 197, 187), or 24 or more new reallocated sectors in a month. | No action. Agreed. |
| BK1 bay 9 | Drive WKD0RSGR | KEEP | 1,086 link errors on Feb 10, 2025 and still 1,086 on Feb 9, 2026. They date from January 2023, when the drive was not fully seated. It was reseated and passed a full read. | smart\_weekly\_history.csv, bay 9, attribute 199, rows 101 and 9669<br>Ticket HD-10561 | Nothing. That counter never resets. | Leave in place. | 0 |   | No work | High | Link error count moves off 1,086. | Line 8: replace. No. No new errors in 53 weeks. |
| BK1 bay 10 | Drive WKD0LD02 | REPLACE<br>with the tested shelf drive | Clean until Nov 17, 2025. On Feb 9, 2026: 72 pending sectors, 72 offline-uncorrectable, 41 uncorrectable reads, 8 reallocated.<br>The controller has logged 19 unreadable-sector events since Nov 20, 2025. Still reports PASSED. | smart\_weekly\_history.csv, bay 10, attributes 197 and 187, rows 9677 and 9674<br>raid\_controller\_events.txt from line 199 ("PD 0a", Sense 3/11/00) | The drive cannot read parts of its own surface. This is the worst drive in the array. | Use WRQ1K7PE, tagged "BAD" on the shelf. Its last readings show 0 reallocated, 0 pending, 0 uncorrectable (Sep 8, 2025, rows 5573-5580); only the bay 5 slot made it look bad. Full read in the USB dock first, started Fri Feb 13. | 0 |   | Fri Feb 27, 8 am. Rebuilt about 3:30 pm Sat Feb 28 | High that bay 10 is failing.<br>Medium-high that the shelf drive is good. | The dock test settles the shelf drive: pass is a full read with attributes 5, 187, 197 and 199 unchanged.<br>Swap at once, without waiting for Feb 27, if bay 10 drops offline or passes 150 pending sectors. | "All other drives report PASSED." Missed. |
| BK1 bay 11 | Drive WKD0RHYG | KEEP | No errors of any kind all year. 34,946 hours, about 9,100 fewer than its neighbors, so it was replaced at some point. No ticket on file. | smart\_weekly\_history.csv, bay 11 | Nothing. | Leave in place. | 0 |   | No work | High | Any pending or uncorrectable sector (attributes 197, 187), or 24 or more new reallocated sectors in a month. | No action. Agreed. |
| SW-CORE | MDF rack 1<br>Core switch | KEEP<br>swap one optic | Inlet 22 to 24 C, fans and power OK in all 53 weekly polls.<br>The optic in port Te1/1/3 (Finger-joint) is dying: transmit fell from -2.4 to -7.2 dBm while its drive current rose from about 6.5 to 10.7 mA, Aug 2025 to Feb 9, 2026. | switch\_weekly\_poll.xlsx, Environment, row 314; DOM weekly, rows 4, 228, 420 | One worn-out optic in port 3. The switch is fine. | Put the sealed spare (AVD2519K0PL) in port Te1/1/3. The core stays up; only the Finger-joint link blinks. | 0 |   | Sun Feb 15<br>6:30 am | High | Inlet over 30 C, any fan or power supply not OK, or a second optic losing 1 dB of transmit power.<br>Support ends Oct 2026: renew in the new budget. | No action ("no alarms"). |
| SW-IDF1 | Moulder building<br>Access switch | KEEP<br>change the filter | Inlet reached 46 C on Jun 9, 2025. The filter was changed Jun 12 and inlet read 28 C on Jun 16. It is back to 47 C on Feb 9, 2026. Nothing was changed on the switch either time.<br>Fans and power OK all year; no errors on the uplink. Yellow alarm is 46 C, red is 56 C. | switch\_weekly\_poll.xlsx, Environment, rows 105, 111, 315; Thresholds<br>switch\_syslog\_utc.txt lines 2106-2381<br>Ticket HD-14041 | The enclosure filter is plugged again, eight months after the last change. | Change the filter now, then every 13 weeks. No outage. The switch also carries a limited lifetime warranty. | 0 |   | Fri Feb 13, then May 15, Aug 14 | High. The same fix worked in June. | Inlet still over 35 C on Feb 20, a week after the new filter. Then look for a failed enclosure fan. Any switch fan or power fault: warranty claim. | Line 3: new switch, \$6,940. A new switch would sit behind the same plugged filter. |
| SW-IDF2 | Finger-joint building<br>Access switch | KEEP | Receive power here fell from -5.2 to -9.9 dBm (warning level) by Feb 9, 2026. The signal it sends back arrives steady at -5.3.<br>Input errors: 38 in Dec, 611 in Jan, 940 in the first days of Feb. | switch\_weekly\_poll.xlsx, DOM weekly, rows 5 and 421; Uplink errors, rows 77, 85, 93<br>switch\_syslog\_utc.txt lines 2023-2380<br>Ticket HD-15102 | Nothing in this building. The weak optic is at the far end, in the core switch. | No work here. See SW-CORE. | 0 |   | Sun Feb 15 | High. Transmit power at the core fell in step with receive power here. | If receive here is not back above -6.5 dBm after the swap, the fiber or this end's optic is also bad. | Line 4: new optic here, \$465. Wrong end, and we have a spare. |
| SW-IDF3 | Planer / dry shed<br>Access switch | KEEP | 8 unplanned restarts, Nov 12, 2025 to Feb 4, 2026, each about 5.5 minutes, 44 minutes in all. Every one starts within seconds of its UPS going to battery: 6 at the UPS's own self-test, 2 at power blips (Dec 17, Jan 24) that no other closet noticed.<br>A new switch power supply on Dec 13 changed … | switch\_syslog\_utc.txt, core port Te1/1/4: lines 245, 567, 844, 1056, 1566, 1873, 1955, 2245<br>ups\_event\_logs.txt lines 469-505<br>Tickets HD-14826 to HD-15127<br>Evidence sheet, table 2 | Nothing in the switch. Its UPS drops it. | No work on the switch. See UPS-IDF3. Re-tag the power supply pulled Dec 13 as a good spare. | 0 |   | No work | High. 8 of 8 match. | Any restart after Feb 23 that does not line up with a UPS event. Then claim on the lifetime warranty. | Line 2: new switch, \$6,940. It would restart on the same schedule. |
| SW-IDF4 | Shipping<br>Access switch | KEEP switch<br>REPAIR fiber | Receive power dropped at both ends at once, from about -5 to about -10.8 dBm, between the Sep 29 and Oct 6, 2025 polls. Both optics still transmit normally. On Oct 3 maintenance moved the trays at dock 4.<br>A new optic here on Oct 9 made no difference. Errors run about 2,500 to 3,400 a month at … | switch\_weekly\_poll.xlsx, DOM weekly, rows 272-273, 280-281, 424-425; Uplink errors, rows 64-65 to 96-97<br>Tickets HD-14655, HD-14661 | The fiber was bent or a connector was damaged when the trays were moved. | Sun Feb 15: clean both ends, change the patch cords, follow the cable through dock 4 and free any tight bend. If that does not bring it back, the \$740 fiber technician goes on the July 1 order. | 0 | 740 | Sun Feb 15 (free try)<br>Technician from Mon Jul 13 | High on the fiber path.<br>Low on which spot: bend or connector. | The technician's OTDR trace finds the spot.<br>Does not wait for July if either end falls to -12.5 dBm (alarm is -13.9), errors pass 5,000 in a month, or the link drops once. | Line 5: two new optics, \$930. One was already tried and did nothing. |
| FW1 | MDF rack 1<br>Firewall | KEEP<br>move its power cord | Inlet 23 to 25 C, fans and power OK, CPU at or under 14% in all 53 polls.<br>One power cord, plugged into UPS-A, the failing unit. | switch\_weekly\_poll.xlsx, Environment, row 319<br>Register, MDF power, row 8 | Nothing in the firewall. It is on the wrong UPS. | Move the cord to UPS-B and leave it there. | 0 |   | Sun Feb 15, 6:00 am, about 10 min off | High | A fan or power fault, inlet over 30 C, or CPU over 60% for a week.<br>Support ends Jan 2027: renew in the new budget. | No action. Agreed. |
| UPS-A | MDF rack 3<br>Server room leg A | REPLACE<br>the whole unit | Runtime 14 min, then 11 (Jun 8, 2025), then 6 (Dec 7, 2025). Our shutdown takes 9.<br>Battery life in this unit: 3 years, 22 months, 22 months, 13 months. The last pack came out swollen.<br>Charging voltage has climbed from 56.1 to 58.0 V and temperature from 27 to 33 C in a year. UPS-B, same model … | ups\_event\_logs.txt lines 41, 84, 95-106 (UPS-A); 190 (UPS-B)<br>ups\_data\_log.csv rows 2-1458 (UPS-A), 1459-2915 (UPS-B)<br>Tickets HD-08114, HD-10644, HD-13290, HD-15080<br>Evidence sheet, table 3 | The charger is overcharging and cooking the batteries. A fifth battery would go the same way. | Replace the unit; the network card moves over. Until then: FW1 to UPS-B, shutdown starts after 15 seconds on battery with ERP first, and we look at the pack on Feb 15. | 3130 |   | Sun Mar 15<br>6 to 10 am | High that a battery alone will not last.<br>Medium-high that the charger is the cause. | A meter on the battery terminals would confirm the charger. Not worth delaying for.<br>Pull the pack the same day, Sunday or not, if it bulges, smells, passes 40 C or passes 58.5 V. | Line 6: new battery, \$512. Right that the battery is finished, wrong on why. |
| UPS-B | MDF rack 3<br>Server room leg B | KEEP<br>battery in July | Runtime 17, 16, 15 min at the last three readings (Dec 14, 2025 the latest). 54.6 V and 25 C all year. All self-tests passed. Battery from May 14, 2022; the one before lasted four years. | ups\_event\_logs.txt lines 145, 190<br>ups\_data\_log.csv rows 1459-2915<br>Ticket HD-09702 | Normal aging. The pack reaches four years in May 2026. | New battery from the July 1 order. It holds the whole room alone during the UPS-A swap on Mar 15, at up to about 86% load. | 0 | 512 | July. Needs one down Sunday from Gary. | High | Runtime under 12 min, a failed self-test, or a replace-battery alert. Then it cannot wait for July. | No action. Agreed. |
| UPS-IDF1 | Moulder building<br>Closet UPS | KEEP<br>battery in July | Battery compartment at 48 C, up from 33 C in July after the last filter change. Runtime fell from 34 to 27 min on Jul 13, 2025, the last time it was measured. Self-tests pass, latest Feb 2, 2026. Battery from Jan 29, 2022; the one before died in under a year from heat. | ups\_event\_logs.txt lines 251-253<br>ups\_data\_log.csv rows 2916-4372<br>Ticket HD-09377 | An old battery that has been run hot. | The new filter cools it. Measure runtime Sun Feb 15. New battery from the July 1 order. | 0 | 219 | Sun Feb 15 (test)<br>July (battery) | Medium. It has not been measured since July. | Sunday's test settles it. Under 15 min, or the switch drops: buy the battery on Tuesday's PO (Order list, rule b). Later: a missed self-test, or over 40 C for a week. | No action. Agreed. |
| UPS-IDF2 | Finger-joint building<br>Closet UPS | KEEP | Shows 45 min, but that figure has not moved all year because it was never measured. Battery from Sep 16, 2023. Self-tests pass, rode through all four power blips. | ups\_event\_logs.txt from line 306<br>ups\_data\_log.csv rows 4373-5829<br>Ticket HD-11407 | Nothing found. The runtime is an estimate. | Measure the runtime while the plant is down. | 0 |   | Sun Feb 15 | Medium, until tested. | The test settles it. Replace the battery (\$219) if it runs under 22 min, or on any self-test with no "Passed" line. | No action. Agreed. |
| UPS-IDF3 | Planer / dry shed<br>Closet UPS | REPLACE<br>the battery | On 8 of its last 9 trips to battery the unit lost power: the log shows "Started a self-test" or "On battery", no "Passed", and a cold start about 78 seconds later. The last clean test before that was Oct 29, 2025.<br>Battery is original, Feb 2021, the only one never changed. It still reports 100% … | ups\_event\_logs.txt lines 469-505<br>ups\_data\_log.csv rows 5830-7286<br>Register, Equipment, row 17<br>Evidence sheet, table 2 | A dead battery. Every second Wednesday at about 3:30 am the self-test switches the building onto it. | Turn off the automatic self-test now; the next is Wed Feb 18, 3:32 am. New battery Feb 23. Then turn the test back on, and set its clock to network time (it runs 2 min slow with no daylight saving). | 219 |   | Fri Feb 13 (test off)<br>Mon Feb 23, 3 pm | High. 8 of 8 restarts match. | Settled when it passes a manual self-test on Feb 23 and a runtime test on Mar 1.<br>If it drops again on the new battery, replace the UPS. | No action: "100% charge, 38 min, no alarms". Missed. This is the cause of her line 2. |
| UPS-IDF4 | Shipping<br>Closet UPS | KEEP | Shows 49 min, never measured. Battery from Sep 16, 2023. Self-tests pass, rode through all four power blips. 24 C. | ups\_event\_logs.txt from line 510<br>ups\_data\_log.csv rows 7287-8743<br>Ticket HD-11407 | Nothing found. The runtime is an estimate. | Measure the runtime while the plant is down. | 0 |   | Sun Feb 15 | Medium, until tested. | The test settles it. Replace the battery (\$219) if it runs under 24 min, or on any self-test with no "Passed" line. | No action. Agreed. |
| Freight |   |   | Small parts, one order, \$35. UPS freight is in the UPS-A row. July freight, \$35. |   |   |   | 35 | 35 |   |   |   |   |
| Total |   |   | Must equal the Order list totals. |   |   |   | 5469 | 1835 |   |   |   |   |

**Sheet: Order list**

| Order list - purchase order for Tuesday, February 17, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All prices from Upper Rogue quote URB-26-0217, good through March 13, 2026. Her page 2 allows items to be ordered singly from either section. Account 5470. No sales tax in Oregon. |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Item | Part no. | For | Qty | Unit price | Extended | Where on the quote | Lead, bus. days | PO date | Arrives by | Install date | Why this one |
| 1 | Smart-UPS 3000VA rackmount, new, battery included | SMT3000RM2UC | UPS-A | 1 | 2985 | 2985 | Section B, line 1 | 10 | 2026-02-17 | 2026-03-03 | 2026-03-15 | A battery alone (\$512) goes back into the charger that is ruining batteries. |
| 2 | RAID controller battery, R730 H730P Mini | (not given) | SRV-ERP1 | 1 | 148 | 148 | Section B, line 4 | 5 | 2026-02-17 | 2026-02-24 | 2026-03-01 | This is the fault behind the slow posting. Replaces her \$21,480 server. |
| 3 | Battery cartridge, SMT1500RM2U | APCRBC133 | UPS-IDF3 | 1 | 219 | 219 | Section B, line 3 | 3 | 2026-02-17 | 2026-02-20 | 2026-02-23 | This is the fault behind the Planer restarts. Replaces her \$6,940 switch. |
| 4 | 960GB SATA SSD, mixed use, 5,256 TBW, Dell carrier | PM897 | SRV-MES1 | 2 | 648 | 1296 | Section B, line 9 | 25 | 2026-02-17 | 2026-03-24 | 2026-03-25 | At today's write rate these last about 6.4 years. The \$398 read-intensive drive lasts about 2.1. |
| 5 | Drive backplane, R540 12 x 3.5", tested pull, 90-day warranty | (not given) | SRV-BK1, bay 5 slot | 1 | 264 | 264 | Section B, line 5 | 5 | 2026-02-17 | 2026-02-24 | 2026-02-25 | Errors have followed the slot through a change of drive. |
| 6 | Mini-SAS cable, R540 backplane to controller | (not given) | SRV-BK1, bay 5 slot | 1 | 48 | 48 | Section B, line 6 | 5 | 2026-02-17 | 2026-02-24 | 2026-02-25 | The records cannot fully rule the cable out. Ordering it later would cost \$83 with freight and a second week. |
| 7 | 8TB 7.2K SATA 512e, Dell carrier | ST8000NM000A | SRV-BK1, bay 7 | 1 | 329 | 329 | Section A, line 8 (1 of her 4), or Section B, line 7 | 3 | 2026-02-17 | 2026-02-20 | 2026-03-03 | Bay 7 is the only drive of her four that is wearing out. |
| 8 | Freight, rackmount UPS |   | UPS-A | 1 | 145 | 145 | Section B, last line |   | 2026-02-17 |   |   |   |
| 9 | Freight, small parts, one order |   | All small parts above | 1 | 35 | 35 | Section B, second-to-last line |   | 2026-02-17 |   |   | Quoted per order, any quantity. Have Evelyn confirm it still applies if parts ship as they come in. |
|   | Order total |   |   |   |   | 5469 |   |   |   |   |   |   |
|   | Uncommitted in account 5470 through June 30, 2026 |   |   |   |   | 5600 |   |   |   |   |   |   |
|   | Left over |   |   |   |   | 131 |   |   |   |   |   | Held for split-shipment freight. No other use planned. |
| Two changes to make before the PO is cut, if the weekend tests go badly |   |   |   |   |   |   |   |   |   |   |   |   |
| Both tests finish before Tuesday. Either failure is paid for by buying the read-intensive SSDs (PM893, \$398 each, \$500 less for the pair) in place of the mixed-use ones. The price of doing that is replacing the SSDs again in about two years. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | If this happens |   | Then change the PO |   |   | New total |   |   |   |   |   |   |
| a | The shelf drive WRQ1K7PE fails its read test (needed for bay 10) |   | Order 2 of line 7, and PM893 in line 4 |   |   | 5298 |   |   |   |   |   |   |
| b | UPS-IDF1 runs under 15 minutes in Sunday's test |   | Order 2 of line 3, and PM893 in line 4 |   |   | 5188 |   |   |   |   |   |   |
| c | Both |   | Both of the above, PM893 in line 4 |   |   | 5517 |   |   |   |   |   |   |
| Used from stock or warranty, no charge |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Item | Part no. / serial | For | Qty |   | Cost | Where it comes from |   |   |   | Use date | Note |
|   | System board or processor repair | Svc tag 7QK2N93 | SRV-VH1 | 1 |   | 0 | Dell ProSupport, parts and labor, ends Mar 12, 2026 |   |   |   | 2026-03-01 | Open the case by Friday, February 13. |
|   | 10G optic, new, sealed | SFP-10G-SR<br>AVD2519K0PL | SW-CORE port Te1/1/3 (Finger-joint link) | 1 |   | 0 | Spares shelf |   |   |   | 2026-02-15 | Goes in the server room end, not the Finger-joint end. |
|   | 8TB SATA drive tagged "BAD - BK1 bay 5" | ST8000NM000A<br>WRQ1K7PE | SRV-BK1, bay 10 | 1 |   | 0 | Spares shelf |   |   |   | 2026-02-27 | The drive was not bad. Full read test first. |
|   | Enclosure filter, 24 x 24 |   | SW-IDF1 and UPS-IDF1 enclosure | 1 |   | 0 | Maintenance stores, 9 on hand Feb 2 |   |   |   | 2026-02-13 | Then every 13 weeks. |
|   | Patch cords, LC-LC OM3 2m, and cleaning kit |   | Shipping link | 2 |   | 0 | Spares shelf |   |   |   | 2026-02-15 | First try at the Shipping link before anyone pays \$740. |
| Do not use: the sealed cold spare (ST8000NM001A, serial WSD8T20C) |   |   |   |   |   |   |   |   |   |   |   |   |
| It is a 12Gb/s SAS drive. BK1's array is SATA, and the controller will not mix the two in one array. BK1 therefore has no working cold spare today. It is still sealed, so ask whoever sold it in October to exchange it for an ST8000NM000A. |   |   |   |   |   |   |   |   |   |   |   |   |
| Order on or after Wednesday, July 1, 2026 (new budget year). Today's prices; get a fresh quote, these expire March 13. |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Item | Part no. | For | Qty | Unit price | Extended | Where on the quote | Lead, bus. days | PO date | Arrives by |   | Cancel it if |
| 1 | Fiber technician, one link, fixed price |   | Shipping uplink (SW-IDF4) | 1 | 740 | 740 | Section B, line 12 | 7 | 2026-07-01 | 2026-07-13 |   | Sunday's cleaning brings both ends back above -7 dBm. |
| 2 | Battery cartridge, SMT3000RM2U | APCRBC43 | UPS-B | 1 | 512 | 512 | Section B, line 2 | 3 | 2026-07-01 | 2026-07-07 |   | Do not cancel. The pack will be four years old in May. |
| 3 | Battery cartridge, SMT1500RM2U | APCRBC133 | UPS-IDF1 | 1 | 219 | 219 | Section B, line 3 | 3 | 2026-07-01 | 2026-07-07 |   | It had to be bought in February (rule b above). |
| 4 | 8TB SATA cold spare | ST8000NM000A | SRV-BK1 | 1 | 329 | 329 | Section B, line 7 | 3 | 2026-07-01 | 2026-07-07 |   | The SAS spare was exchanged for the right part. |
| 5 | Freight, small parts |   |   | 1 | 35 | 35 | Section B |   | 2026-07-01 |   |   |   |
|   | July total |   |   |   |   | 1835 |   |   |   |   |   | Not counted: support renewals for VH1 and VH2 (end Mar 12, 2026), SW-CORE (Oct 2026), FW1 (Jan 2027). No price in the file. |

**Sheet: Work schedule**

| Work schedule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pacific time. Server room work that touches ERP, the core, the firewall or a single power leg is on Gary's down Sundays only: February 15, March 1, March 15. Closet work is at shift change, 3:00 to 3:30 pm, with a day's notice to Julie Stewart, or on a down Sunday. |   |   |   |   |   |   |   |
| Date | Time | Unit | Work | Who | What people will notice | Must be true first | Done when |
| 2026-02-13 | After noon | UPS-IDF3 | Turn off the automatic self-test. | Ravi | Nothing | - | Next test (Wed Feb 18, 3:32 am) no longer scheduled. |
| 2026-02-13 | After noon | SRV-VH1 | Open the Dell case, tag 7QK2N93. Send the log and the Nov 16 swap result. Ask for tests to run on Feb 15 and a technician with parts on Sun Mar 1. | Ravi | Nothing | - | Case number in hand, Mar 1 visit agreed. |
| 2026-02-13 | After noon | SW-IDF1, UPS-IDF1 | Change the enclosure filter. | Roy | Nothing | - | Inlet under 35 C on Feb 20. |
| 2026-02-13 | After noon | SRV-BK1 (shelf drive) | Start a full read of WRQ1K7PE in the USB dock. About 12 to 16 hours. | Roy | Nothing | - | Full read done, no new errors. Result by Monday night, before the PO. |
| 2026-02-13 | After noon | UPS-A | Set the server shutdown to start after 15 seconds on battery, with ERP first. The longest blip all year was 6 seconds. | Ravi | Nothing | - | Setting saved and read back. |
| 2026-02-13 | After noon | Notice | Tell Julie Stewart about Sunday's closet work. | Roy | Nothing | - | Julie has replied. |
| 2026-02-15 | 6:00 to 6:15 am | FW1 | Move its power cord from UPS-A to UPS-B. | Ravi | Internet and VPN off about 10 minutes. ERP stays up inside the plant. | Free outlet on UPS-B | Firewall back up, UPS-B load under 50%. |
| 2026-02-15 | 6:15 to 6:30 am | UPS-A | Open the front and look at the battery. Do not pull it. | Ravi | Nothing | - | No bulge, no smell. Photo taken. |
| 2026-02-15 | 6:30 to 6:45 am | SW-CORE, SW-IDF2 | Swap the optic in core port Te1/1/3 for the sealed spare. | Roy | Finger-joint network off about 2 minutes. Plant is down. | - | Receive at Finger-joint above -6.5 dBm. No new errors for a week. |
| 2026-02-15 | 6:30 am to noon | SRV-VH1 | Turn off WSUS, ERP-TEST and DEV1. Move the rest to VH2. Run Dell's tests. Move everything back. | Ravi | The three test and patching VMs are off. Nothing else. | Dell case open | Test report sent to Dell. All VMs back home. |
| 2026-02-15 | 7:00 to 8:30 am | SW-IDF4 | Clean and scope both ends, new patch cords, follow the cable through dock 4 and free any tight bend. | Roy | Shipping network on and off. Plant is down. | Julie notified | Both ends above -7 dBm: fixed. If not, technician goes on the July list. |
| 2026-02-15 | 8:30 to 10:45 am | UPS-IDF2, IDF4, IDF1 | Runtime test on each, one after another (about 36, 39 and 22 minutes). | Roy | That building's network could drop for about 6 minutes if its battery is bad. Plant is down. | New filter in at Moulder | Real runtimes written into the register. |
| 2026-02-17 | Ruth's PO run | Order list | PO for the nine lines on the Order list. Send a PO, not her acceptance form. | Marilyn, Ruth | Nothing | Sunday and dock results checked against the Order list change rules | PO number sent to Evelyn Andrews. |
| 2026-02-20 | Morning | Order list | 3-day parts due: UPS-IDF3 battery, 8TB drive. Give Julie notice for Monday. | Roy | Nothing | - | Both checked in. |
| 2026-02-23 | 3:00 to 3:30 pm | UPS-IDF3 | New battery. Set the clock to network time. Run a self-test, then turn the schedule back on. | Roy | Planer network may be off about 6 minutes. | Julie notified Friday | "Passed a self-test" in the log. |
| 2026-02-25 | 8:00 am to noon | SRV-BK1 | Shut down. New backplane and cable. Label drives; each goes back to its own bay. | Ravi, Roy | Nothing. Outside the 10 pm to 5 am backups. | Cloud copy from last night complete. Parts in (due Feb 24). | Array OPTIMAL. Bay 5 count written down. |
| 2026-02-27 | 8:00 am | SRV-BK1 bay 10 | Replace with WRQ1K7PE. Rebuild runs about 31 hours. | Roy | Nothing. That night's backup runs slower. | Bay 5 count unchanged since Wednesday. Cloud copy complete. | Rebuild complete, about 3:30 pm Sat Feb 28. |
| 2026-03-01 | 6:00 to 9:00 am | SRV-ERP1 | Shut ERP down. New controller battery. Start up, check the cache comes back on. | Ravi | ERP off up to 3 hours. | Part in (due Feb 24). Saturday night's ERP backup good. | Battery optimal and write cache on. Writes under 2 ms on Monday. |
| 2026-03-01 | 9:00 am to 4:00 pm | SRV-VH1 | Dell replaces the board or processor. VMs on VH2 as on Feb 15. | Ravi, Dell | Test and patching VMs off. Nothing else. | ERP1 finished. Dell technician on site. | No A3 alerts for two weeks. |
| 2026-03-01 | 10:00 to 10:45 am | UPS-IDF3 | Runtime test on the new battery. | Roy | Nothing expected. Plant is down. | Battery in since Feb 23 | Real runtime recorded. |
| 2026-03-03 | 8:00 am | SRV-BK1 bay 7 | Replace with the new drive. Rebuild runs about 31 hours. | Roy | Nothing | Bay 10 rebuild complete. Cloud copy complete. | Rebuild complete, about 3:30 pm Wed Mar 4. |
| 2026-03-03 | By end of day | Order list | New UPS due (10 business days). | Roy | Nothing | - | Checked in, undamaged, plugged in to charge. |
| 2026-03-12 | Last day | SRV-VH1, SRV-VH2 | Dell contract ends. Fallback if Dell cannot come on Mar 1: a weekday, Mar 2 to 11, with VH1 already empty and Gary's agreement. | Ravi | Nothing. There is no spare host during the visit. | - | VH1 repair finished, or the case number carries past the end date in writing. |
| 2026-03-15 | 6:00 to 10:00 am | UPS-A | Shut ERP and BK1 down. Swap in the new UPS with the old network card. Bring up. | Ravi, Roy | ERP off up to 4 hours. The room runs on UPS-B alone. | UPS on site. UPS-B passed its last self-test. | All cords back, load shared. Charging voltage 54 to 55 V. |
| 2026-03-15 | 1:00 to 1:30 pm | UPS-A | Runtime test on the new unit, if it shows 100% charge. | Ravi | Nothing | Swap finished, battery full | Runtime over 12 minutes. |
| 2026-03-25 | 3:00 pm | SRV-MES1 bay 0 | Full copy first. Swap the first SSD with the server running. | Ravi | Nothing expected. Chop line keeps running. | SSDs in (due Mar 17 to 24). Copy verified. | Mirror rebuilt. |
| 2026-03-26 | 3:00 pm | SRV-MES1 bay 1 | Swap the second SSD the same way. | Ravi | Nothing expected | Bay 0 rebuild complete | Mirror rebuilt. Wear reads 99 or 100. |
| 2026-05-15 | Daytime | SW-IDF1, UPS-IDF1 | Change the filter. Repeat every 13 weeks; next Aug 14. | Roy | Nothing | - | Inlet under 35 C a week later. |
| 2026-07-01 | First day allowed | July list | Order the July items on the Order list. | Marilyn, Ruth | Nothing | Fresh quote from Evelyn in June | PO sent. |
| 2026-07-14 | 3:00 to 3:30 pm | UPS-IDF1 | New battery. Technician for Shipping fiber on or after Mon Jul 13. | Roy | A short network drop in each building at shift change. | July order in. Julie notified. | Self-test passed. Shipping above -7 dBm at both ends. |
| July, one Sunday, date from Gary | 6:00 to 7:00 am | UPS-B | New battery. | Ravi, Roy | Nothing expected. The room is on UPS-A alone for minutes. | A down Sunday from Gary | Self-test and runtime test passed. |
| If a date slips |   |   |   |   |   |   |   |
| UPS late: it is due March 3 and has 8 business days of slack. If it misses March 15 we need a Sunday from Gary before April 19, or UPS-A runs on its 6 minutes until the spring Sundays end. |   |   |   |   |   |   |   |
| ERP battery late: move ERP to March 15 alongside the UPS. Posting stays slow two more weeks. |   |   |   |   |   |   |   |
| Bay 5 still counting errors on February 27: stop. Do not start the bay 10 rebuild until the controller has been checked. |   |   |   |   |   |   |   |

**Sheet: Quote answers**

| Answer to Upper Rogue quote URB-26-0217 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Do not sign the acceptance line at the bottom. It accepts the whole of Section A, and the \$3,200 labor with it. Send a purchase order for the items on the Order list. |   |   |   |   |   |   |   |
| Line | Unit | She proposes | Her price | Sign? | Why | What we do instead | Cost now |
| 1 | SRV-ERP1 | PowerEdge R760 replacement server | 21480 | No | Writes are slow because a \$148 battery died on Oct 11, 2025. They returned to 1 ms both times it came back. | Controller battery, Mar 1. The server stays on the FY28 list. | 148 |
| 2 | SW-IDF3 | C9300-48P-E switch | 6940 | No | All 8 restarts begin the moment UPS-IDF3 goes to battery. The switch is not at fault. | Battery for UPS-IDF3, Feb 23. | 219 |
| 3 | SW-IDF1 | C9300-48P-E switch | 6940 | No | The enclosure filter is plugged. A new filter took it from 46 C to 28 C last June. | New filter, Feb 13, then every 13 weeks. | 0 |
| 4 | SW-IDF2 | One SFP-10G-SR optic at IDF2 | 465 | No | Wrong end. The failing optic is in the core switch. | Sealed spare from the shelf into the core, Feb 15. | 0 |
| 5 | SW-IDF4 | Two SFP-10G-SR optics | 930 | No | Both optics transmit normally, and a new one on Oct 9 changed nothing. The fiber was damaged when the trays moved Oct 3. | Clean and re-route Feb 15. Fiber technician (\$740) from July 1 if needed. | 0 |
| 6 | UPS-A | APCRBC43 battery | 512 | No | The last three batteries in this unit lasted 22, 22 and 13 months. Its charger is overcharging them. | New UPS, with freight, Mar 15. | 3130 |
| 7 | SRV-VH1 | Two 32GB memory modules | 830 | No | We swapped the module and the errors stayed with the slot. Dell covers parts and labor until Mar 12. | Dell repair, Mar 1. | 0 |
| 8 | SRV-BK1 | Four 8TB drives, bays 2, 5, 7, 9 | 1316 | 1 of 4 | Bay 7 only. Bays 2 and 9 have not changed in 53 weeks. Bay 5 is the slot, not the drive. | One drive for bay 7, plus a backplane and cable for bay 5. Bay 10, which she missed, gets a tested drive off the shelf. | 641 |
| - | Labor | Installation, fixed price | 3200 | No | Applies only if all of Section A is accepted. | Ravi and Roy, and Dell for VH1. | 0 |
|   |   | Section A total | 42613 |   |   | Subtotal for her lines | 4138 |
|   | SRV-MES1 | "SSDs healthy, 26% life left" |   | Missed | At 2.25 TB a day the pair reaches its rated limit about July 19. | Two mixed-use SSDs, Mar 25 and 26. | 1296 |
|   | UPS-IDF3 | "100% charge, 38 min runtime, no alarms" |   | Missed | Its dead battery is the cause of her line 2. | Counted in line 2 above. | 0 |
|   | BK1 bay 10 | "All other drives report PASSED" |   | Missed | 72 unreadable sectors and growing every week. | Counted in line 8 above. Shelf drive, no charge. | 0 |
|   | Freight | Small parts, one order |   |   |   |   | 35 |
|   |   |   |   |   |   | Order total | 5469 |

**Sheet: What waits**

| What waits, how long, and what we are risking |   |   |   |   |   |
|---|---|---|---|---|---|
| Two kinds of waiting: money (nothing more until July 1) and dates (parts lead times and Gary's Sundays). |   |   |   |   |   |
| What | Waits until | What we risk in the meantime | What we do to lower it | What would stop us waiting | Later cost |
| Shipping network fiber (SW-IDF4) | Order July 1. Technician from Mon July 13. | Labels stay slow. If the fiber goes completely, Shipping has no network until a technician comes, 7 business days from the order. The \$131 left would not cover the \$740. | Free repair attempt Sun Feb 15. Maintenance stays off the dock 4 trays. The readings have been level for 18 weeks. | Either end at -12.5 dBm, over 5,000 errors in a month, or one link drop. Ruth would then need to find \$609 more. | 740 |
| Battery for UPS-B | Order July 1. Needs a Sunday in July. | The pack passes four years in May. Less runtime than we think in a long outage. | It ran 15 minutes on Dec 14, and has lost 1 minute every six months. | Under 12 minutes, a failed self-test or an alert. | 512 |
| Battery for UPS-IDF1 (Moulder) | Order July 1. Install about July 14. | If it dies, Moulder gets what Planer has had: a 5 to 6 minute network drop at each self-test or power blip. | New filter Feb 13 cools it. Runtime test Feb 15, before the PO. | Under 15 minutes on Sunday. Then it goes on Tuesday's PO (Order list, rule b). | 219 |
| Cold spare for BK1 | Order July 1. | If another BK1 drive fails before July, the array runs with one less drive of protection until a new one is bought. | The array survives two lost drives, and a nightly copy goes to the cloud (restore tested Jan 18). Try to exchange the SAS spare. | Any new pending sectors on the nine drives we keep. | 329 |
| UPS-A replacement | Sun March 15. The part takes 10 business days, so March 1 is too soon. | In a real outage both legs may carry the servers only 8 to 9 minutes (my estimate), against 9 for a clean shutdown. ERP could go down hard. The pack may also be swelling. | Firewall moves to UPS-B. Shutdown starts at 15 seconds with ERP first. Look at the pack Feb 15. | A bulge, a smell, 40 C or 58.5 V. Then the pack comes out that day and we call Gary. | 0 |
| ERP posting speed | Sun March 1. | Posting stays slow. No data at risk: the controller turned its cache off to protect it. | None. We do not force the cache on. | - | 0 |
| VH1 memory slot | Sun March 1. Dell contract ends March 12. | A correctable error becomes an uncorrectable one and the host crashes. Its 8 VMs restart on VH2 only if the test VMs are off. | Dell case now. Tests Feb 15. Weekdays Mar 2 to 11 in reserve. | Any uncorrectable error. Empty VH1 that day. | 0 |
| Support on VH1 and VH2 after March 12 | Not decided. No price in the file. | Two five-year-old hosts with no parts cover. One host can only carry everything with the test VMs off. | Ask Dell for a renewal price when the case is opened. | Your decision once there is a price. | No price |
| ERP server | Planned FY28 replacement. | Out of support since 2022. Disks are 8.5 years old by running hours. | All 8 disks are clean. Nightly backup, restore tested Jan 18. | Any uncorrected disk error, or slow writes with a good battery. | FY28 list |

**Sheet: Not settled**

| What the records cannot settle |   |   |   |
|---|---|---|---|
| What we do about each one, and what will answer it. |   |   |   |
| Question | What the records do and do not say | What settles it | By |
| VH1: slot, board or processor? | The swap on Nov 16 clears the module. It does not separate the slot from the board or the processor behind it. | Dell's tests, or swapping the two processors to see whether the error moves to B3. | Sun Feb 15 to Sun Mar 1 |
| BK1 bay 5: backplane or cable? | Only one of twelve bays has errors, which points to the slot. The log does not show the wiring. | Change both at once. Attribute 199 stays level for two nights. | Fri Feb 27 |
| Is the drive tagged BAD good? | Its last readings are clean except link errors, which came from the slot. It has sat on a shelf since September. | Full read in the dock with no new errors. | Mon Feb 16 |
| UPS-A: charger or something else? | Voltage has climbed all year and three packs in a row have died early. UPS-B has done neither. No one has put a meter on it. | A meter on the terminals, or the new unit holding 54 to 55 V. Either way the unit is eight years old and the answer does not change the order. | Sun Mar 15 |
| How long do the Moulder, Finger-joint and Shipping UPSs really run? | Moulder was last measured in July 2025. The other two have not been measured in the log at all. The Planer UPS said 38 minutes and had nothing. | A runtime test on each. | Sun Feb 15 |
| Where is the Shipping fiber damaged? | Both directions lost about 6 dB in the week of the tray move. No trace has been taken. | Looking at the cable and scoping the ends, then an OTDR trace. | Sun Feb 15, or July |
| How long would the room last on both UPSs? | UPS-A says 6 minutes at 46% load and UPS-B 15 at 41%. When A quits, B takes about 86%. My estimate for the pair is 8 to 9 minutes. B has never been tested at that load. | Not worth testing with UPS-A in this state. The new unit removes the question. | Sun Mar 15 |
| Will Dell send a technician on a Sunday? | The contract is next business day. It does not mention Sundays. | Dell's answer when the case is opened. Fallback: weekdays Mar 2 to 11. | Fri Feb 13 |
| Is small-parts freight one charge if parts ship separately? | The quote says \$35 per order, any quantity. Lead times run from 3 to 25 days. | Ask Evelyn. The \$131 left covers three more charges. | Before the PO |

**Sheet: Evidence**

| Evidence tables |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Worked from the files in the folder. Line and row numbers count from the top of each file. |   |   |   |   |   |   |   |
| 1. SRV-ERP1: write time follows the controller battery |   |   |   |   |   |   |   |
| Period starts | Period ends | Controller battery | Hours | Average write, ms | Highest hour, ms | Controller log | Note |
| 2025-02-10 00:00 | 2025-10-11 01:00 | Good | 5834 | 1.07 | 1.5 | line 57: BBU disabled 2025-10-11 02:14:00 | Baseline |
| 2025-10-11 03:00 | 2025-11-02 03:00 | Out | 529 | 12.73 | 18.8 | line 64: BBU enabled 2025-11-02 04:40:00 | Began 7 days before the Oct 18 ERP upgrade |
| 2025-11-02 05:00 | 2025-11-19 23:00 | Good | 427 | 1.06 | 1.5 | line 69: BBU disabled 2025-11-19 23:52:00 | "Back to normal" (HD-14790) |
| 2025-11-20 00:00 | 2025-12-14 03:00 | Out | 580 | 12.52 | 18.9 | line 76: BBU enabled 2025-12-14 04:31:00 | "Slow posting again" (HD-14869) |
| 2025-12-14 05:00 | 2025-12-17 00:00 | Good | 68 | 1.03 | 1.5 | line 80: BBU disabled 2025-12-17 01:08:00 |   |
| 2025-12-17 02:00 | 2026-02-09 23:00 | Out | 1318 | 12.51 | 19.5 | line 82: needs replacement 2025-12-17 07:08:00 | Still out |
| Hours in which the battery changed state are left out. Source: erp1\_disk\_perf\_hourly.csv and raid\_controller\_events.txt. |   |   |   |   |   |   |   |
| 2. Planer (SW-IDF3) restarts against UPS-IDF3 events |   |   |   |   |   |   |   |
| UPS log time (clock 2 min slow) | True Pacific time | Core switch sees link drop (UTC) | Syslog line | Link down for | UPS log, cold start | What put the UPS on battery | Other closets at the same moment |
| 2025-11-12 03:30:00 | 03:32:09 | 2025-11-12 11:32:09 | 245 | 5 min 22 s | line 469 | Scheduled self-test | Not testing |
| 2025-11-26 03:30:00 | 03:32:08 | 2025-11-26 11:32:08 | 567 | 5 min 32 s | line 473 | Scheduled self-test | Not testing |
| 2025-12-10 03:30:00 | 03:32:09 | 2025-12-10 11:32:09 | 844 | 5 min 17 s | line 477 | Scheduled self-test | Not testing |
| 2025-12-17 19:44:20 | 19:46:22 | 2025-12-18 03:46:22 | 1056 | 5 min 40 s | line 481 | 4-second power blip | All rode through it |
| 2026-01-07 03:30:00 | 03:32:05 | 2026-01-07 11:32:05 | 1566 | 5 min 29 s | line 487 | Scheduled self-test | Not testing |
| 2026-01-21 03:30:00 | 03:32:05 | 2026-01-21 11:32:05 | 1873 | 5 min 48 s | line 493 | Scheduled self-test | Not testing |
| 2026-01-24 06:10:44 | 06:12:46 | 2026-01-24 14:12:46 | 1955 | 5 min 22 s | line 497 | 6-second power blip | All rode through it |
| 2026-02-04 03:30:00 | 03:32:05 | 2026-02-04 11:32:05 | 2245 | 5 min 27 s | line 505 | Scheduled self-test | Not testing |
| The test on Dec 24, 2025 passed, so one pass does not clear this battery. A ninth restart on Dec 13 was planned (syslog line 936, power supply swap) and is not counted. Total unplanned: 44 minutes. |   |   |   |   |   |   |   |
| 3. UPS-A against UPS-B: same model, same age, same room |   |   |   |   |   |   |   |
| Month | UPS-A battery volts | UPS-B battery volts | UPS-A temp, C | UPS-B temp, C | UPS-A runtime, min | UPS-B runtime, min | Note |
| 2025-02 | 56.2 | 54.6 | 27.7 | 25 | 14 | 17 |   |
| 2025-03 | 56.3 | 54.6 | 28.4 | 25.2 | 14 | 17 |   |
| 2025-04 | 56.4 | 54.6 | 29.2 | 25.5 | 14 | 17 |   |
| 2025-05 | 56.6 | 54.6 | 30.1 | 26 | 14 | 17 |   |
| 2025-06 | 56.8 | 54.6 | 31.1 | 26.3 | 11 | 16 | UPS-A measured Jun 8: 14 to 11 min |
| 2025-07 | 56.9 | 54.6 | 31.6 | 26.4 | 11 | 16 |   |
| 2025-08 | 57.1 | 54.6 | 32.1 | 26.3 | 11 | 16 |   |
| 2025-09 | 57.2 | 54.6 | 32.3 | 26 | 11 | 16 |   |
| 2025-10 | 57.4 | 54.6 | 32.4 | 25.6 | 11 | 16 |   |
| 2025-11 | 57.6 | 54.6 | 32.5 | 25.3 | 11 | 16 |   |
| 2025-12 | 57.7 | 54.6 | 32.7 | 24.9 | 6 | 15 | UPS-A measured Dec 7: 11 to 6 min |
| 2026-01 | 57.9 | 54.6 | 33.1 | 24.8 | 6 | 15 | First replace-battery alert Jan 19, 13 months after the battery was new |
| 2026-02 | 58 | 54.6 | 33.4 | 24.9 | 6 | 15 | Through Feb 9 |
| A 48-volt lead-acid string normally floats near 54 to 55 V. Monthly averages from ups\_data\_log.csv; runtime is the last reading of the month. |   |   |   |   |   |   |   |
| 4. SRV-MES1: when the SSDs reach their rating |   |   |   |   |   |   |   |
|   | Bay 0 (..611482) | Bay 1 (..611507) |   |   |   | Source | Note |
| LBAs written, Feb 10, 2025 | 1173442506492 | 1165767423721 |   |   |   | attribute 241 |   |
| LBAs written, Oct 20, 2025 | 1468022480812 | 1459134427848 |   |   |   | attribute 241 | Second scanner starts (HD-14718) |
| LBAs written, Feb 9, 2026 | 1960770042402 | 1948682134669 |   |   |   | attribute 241, rows 9745, 9753 |   |
| TB written, Feb 9, 2026 | 1003.91 | 997.725 |   |   |   | 512 bytes per LBA |   |
| TB a day before Oct 20 | 0.5985 | 0.596 |   |   |   | 252 days |   |
| TB a day since Oct 20 | 2.2526 | 2.2379 |   |   |   | 112 days |   |
| Rated TB | 1366 | 1366 |   |   |   | Register, Equipment, row 5 |   |
| Days left at today's rate | 160.744 | 164.56 |   |   |   |   |   |
| Reaches rating on | 2026-07-19 17:51 | 2026-07-23 13:26 |   |   |   |   | A July 1 order arrives July 30 to Aug 6 |
| Years, read intensive 1,752 TBW | 2.1309 | 2.1448 |   |   |   | Quote, Section B | \$398 each |
| Years, mixed use 5,256 TBW | 6.3927 | 6.4345 |   |   |   | Quote, Section B | \$648 each. Chosen. |
| 5. Can VH2 carry everything while VH1 is repaired? |   |   |   |   |   |   |   |
|   | GB |   |   |   |   | Source | Note |
| VMs on VH1 | 224 |   |   |   |   | Register, VMs, rows 2-9 |   |
| VMs on VH2 | 176 |   |   |   |   | Register, VMs, rows 10-17 |   |
| All VMs | 400 |   |   |   |   |   |   |
| Usable on one host | 368 |   |   |   |   | Register, VMs, note | 16 GB kept for the hypervisor |
| Short by, with everything on | 32 |   |   |   |   |   |   |
| WSUS 16, ERP-TEST 32, DEV1 24 | 72 |   |   |   |   | Register, VMs, rows 8, 9, 16 | Marked "yes, can be off" |
| Needed with those off | 328 |   |   |   |   |   |   |

… (10 more rows in the original file)

**Sheet: Charts**

- The seven readings that decide most of this
- Weekly readings, February 10, 2025 to February 9, 2026. Numbers are on the Weekly data sheet.

(7 charts on this sheet)

**Sheet: Weekly data**

| Weekly series behind the charts |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Taken from the files in the folder. ERP is the average of hourly readings for the week starting on that date; the last week is one day. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of | ERP1 write, ms (week average) | MES1 bay 0, TB written | MES1 rated limit, TB | BK1 bay 7 reallocated | BK1 bay 2 reallocated | BK1 bay 5 link errors | BK1 bay 9 link errors | BK1 bay 10 pending sectors | UPS-A battery volts | UPS-B battery volts | SW-IDF1 inlet, C | Finger-joint receive, dBm | Shipping receive, dBm |
| 2025-02-10 | 1.08 | 600.8 | 1366 | 112 | 312 | 388 | 1086 | 0 | 56.05 | 54.58 | 36 | -5.2 | -4.9 |
| 2025-02-17 | 1.07 | 604.9 | 1366 | 112 | 312 | 426 | 1086 | 0 | 56.1 | 54.52 | 37 | -5.3 | -5 |
| 2025-02-24 | 1.07 | 609.2 | 1366 | 112 | 312 | 465 | 1086 | 0 | 56.23 | 54.67 | 37 | -5.2 | -5.1 |
| 2025-03-03 | 1.07 | 613.1 | 1366 | 112 | 312 | 504 | 1086 | 0 | 56.23 | 54.58 | 38 | -5.1 | -5 |
| 2025-03-10 | 1.06 | 617.6 | 1366 | 120 | 312 | 543 | 1086 | 0 | 56.27 | 54.6 | 38 | -5.2 | -5 |
| 2025-03-17 | 1.08 | 621.6 | 1366 | 120 | 312 | 582 | 1086 | 0 | 56.23 | 54.62 | 39 | -5.2 | -5 |
| 2025-03-24 | 1.07 | 625.9 | 1366 | 120 | 312 | 621 | 1086 | 0 | 56.38 | 54.62 | 39 | -5.3 | -4.9 |
| 2025-03-31 | 1.07 | 630 | 1366 | 128 | 312 | 660 | 1086 | 0 | 56.38 | 54.58 | 40 | -5.2 | -4.9 |
| 2025-04-07 | 1.07 | 634.3 | 1366 | 128 | 312 | 699 | 1086 | 0 | 56.42 | 54.62 | 40 | -5.2 | -5 |
| 2025-04-14 | 1.07 | 638.5 | 1366 | 128 | 312 | 737 | 1086 | 0 | 56.48 | 54.67 | 41 | -5.2 | -4.9 |
| 2025-04-21 | 1.07 | 642.4 | 1366 | 136 | 312 | 776 | 1086 | 0 | 56.5 | 54.58 | 42 | -5.3 | -5 |
| 2025-04-28 | 1.06 | 646.7 | 1366 | 136 | 312 | 815 | 1086 | 0 | 56.45 | 54.58 | 41 | -5.3 | -5 |
| 2025-05-05 | 1.06 | 650.8 | 1366 | 136 | 312 | 854 | 1086 | 0 | 56.62 | 54.52 | 42 | -5.3 | -4.9 |
| 2025-05-12 | 1.08 | 655.2 | 1366 | 144 | 312 | 893 | 1086 | 0 | 56.6 | 54.6 | 43 | -5.3 | -4.9 |
| 2025-05-19 | 1.08 | 659.3 | 1366 | 144 | 312 | 932 | 1086 | 0 | 56.58 | 54.58 | 44 | -5.1 | -5.1 |
| 2025-05-26 | 1.06 | 663.4 | 1366 | 144 | 312 | 971 | 1086 | 0 | 56.68 | 54.65 | 44 | -5.3 | -5.1 |
| 2025-06-02 | 1.05 | 667.9 | 1366 | 152 | 312 | 1010 | 1086 | 0 | 56.6 | 54.55 | 44 | -5.3 | -5.1 |
| 2025-06-09 | 1.07 | 672.2 | 1366 | 160 | 312 | 1143 | 1086 | 0 | 56.73 | 54.6 | 46 | -5.2 | -5 |
| 2025-06-16 | 1.07 | 676.2 | 1366 | 176 | 312 | 1276 | 1086 | 0 | 56.7 | 54.62 | 28 | -5.2 | -5 |
| 2025-06-23 | 1.06 | 680.5 | 1366 | 192 | 312 | 1409 | 1086 | 0 | 56.75 | 54.62 | 29 | -5.1 | -4.8 |
| 2025-06-30 | 1.05 | 684.7 | 1366 | 208 | 312 | 1542 | 1086 | 0 | 56.88 | 54.62 | 30 | -5.2 | -4.9 |
| 2025-07-07 | 1.07 | 688.8 | 1366 | 224 | 312 | 1675 | 1086 | 0 | 56.82 | 54.62 | 30 | -5.2 | -5 |
| 2025-07-14 | 1.08 | 693 | 1366 | 240 | 312 | 1808 | 1086 | 0 | 56.88 | 54.65 | 31 | -5.3 | -5 |
| 2025-07-21 | 1.09 | 697.2 | 1366 | 248 | 312 | 1942 | 1086 | 0 | 56.92 | 54.58 | 32 | -5.2 | -5 |
| 2025-07-28 | 1.08 | 701.3 | 1366 | 264 | 312 | 2075 | 1086 | 0 | 56.95 | 54.68 | 32 | -5.3 | -5 |
| 2025-08-04 | 1.1 | 705.7 | 1366 | 280 | 312 | 2208 | 1086 | 0 | 57.02 | 54.6 | 33 | -5.2 | -4.9 |
| 2025-08-11 | 1.07 | 710 | 1366 | 296 | 312 | 2341 | 1086 | 0 | 57.05 | 54.6 | 33 | -5.3 | -4.9 |
| 2025-08-18 | 1.09 | 713.9 | 1366 | 312 | 312 | 2474 | 1086 | 0 | 57.1 | 54.62 | 33 | -5.3 | -5 |
| 2025-08-25 | 1.05 | 718.1 | 1366 | 328 | 312 | 2607 | 1086 | 0 | 57.15 | 54.68 | 34 | -5.3 | -4.9 |
| 2025-09-01 | 1.06 | 722.6 | 1366 | 344 | 312 | 2740 | 1086 | 0 | 57.2 | 54.6 | 35 | -5.6 | -5 |
| 2025-09-08 | 1.07 | 726.6 | 1366 | 384 | 312 | 2874 | 1086 | 0 | 57.15 | 54.68 | 36 | -5.8 | -5.1 |
| 2025-09-15 | 1.06 | 730.8 | 1366 | 432 | 312 | 0 | 1086 | 0 | 57.2 | 54.62 | 35 | -5.9 | -4.9 |
| 2025-09-22 | 1.07 | 734.9 | 1366 | 480 | 312 | 15 | 1086 | 0 | 57.3 | 54.55 | 36 | -6.1 | -5 |
| 2025-09-29 | 1.08 | 739.4 | 1366 | 528 | 312 | 30 | 1086 | 0 | 57.27 | 54.6 | 37 | -6.3 | -5 |
| 2025-10-06 | 3.85 | 743.6 | 1366 | 568 | 312 | 45 | 1086 | 0 | 57.33 | 54.58 | 36 | -6.4 | -10.6 |
| 2025-10-13 | 12.77 | 747.5 | 1366 | 616 | 312 | 61 | 1086 | 0 | 57.35 | 54.6 | 35 | -6.5 | -10.8 |
| 2025-10-20 | 12.78 | 751.6 | 1366 | 664 | 312 | 110 | 1086 | 0 | 57.42 | 54.65 | 37 | -6.8 | -10.7 |
| 2025-10-27 | 11.7 | 767.5 | 1366 | 712 | 312 | 159 | 1086 | 0 | 57.45 | 54.55 | 38 | -7 | -10.6 |
| 2025-11-03 | 1.06 | 783.5 | 1366 | 760 | 312 | 209 | 1086 | 0 | 57.5 | 54.62 | 38 | -7.1 | -10.8 |
| 2025-11-10 | 1.07 | 799.1 | 1366 | 832 | 312 | 258 | 1086 | 0 | 57.5 | 54.6 | 38 | -7.2 | -10.7 |
| 2025-11-17 | 7.4 | 814.8 | 1366 | 904 | 312 | 308 | 1086 | 0 | 57.52 | 54.6 | 39 | -7.5 | -10.6 |
| 2025-11-24 | 11.92 | 830.5 | 1366 | 976 | 312 | 357 | 1086 | 8 | 57.62 | 54.6 | 39 | -7.8 | -10.7 |
| 2025-12-01 | 12.77 | 846.2 | 1366 | 1048 | 312 | 407 | 1086 | 8 | 57.68 | 54.6 | 39 | -7.8 | -10.7 |
| 2025-12-08 | 11.77 | 861.8 | 1366 | 1120 | 312 | 504 | 1086 | 16 | 57.67 | 54.6 | 40 | -8.1 | -10.8 |
| 2025-12-15 | 9.23 | 878 | 1366 | 1192 | 312 | 602 | 1086 | 16 | 57.68 | 54.58 | 41 | -8.2 | -10.6 |
| 2025-12-22 | 12.13 | 893.6 | 1366 | 1264 | 312 | 700 | 1086 | 24 | 57.77 | 54.6 | 42 | -8.3 | -10.7 |
| 2025-12-29 | 11.94 | 909.5 | 1366 | 1336 | 312 | 798 | 1086 | 24 | 57.77 | 54.6 | 42 | -8.7 | -10.5 |
| 2026-01-05 | 12.63 | 925.3 | 1366 | 1408 | 312 | 896 | 1086 | 32 | 57.85 | 54.62 | 43 | -8.9 | -10.7 |
| 2026-01-12 | 12.61 | 940.8 | 1366 | 1504 | 312 | 1023 | 1086 | 32 | 57.9 | 54.58 | 43 | -9.1 | -10.8 |
| 2026-01-19 | 12.62 | 956.6 | 1366 | 1600 | 312 | 1150 | 1086 | 40 | 57.85 | 54.62 | 45 | -9.3 | -10.6 |
| 2026-01-26 | 12.71 | 972.3 | 1366 | 1704 | 312 | 1278 | 1086 | 48 | 57.95 | 54.52 | 46 | -9.5 | -10.7 |
| 2026-02-02 | 12.67 | 988.3 | 1366 | 1800 | 312 | 1405 | 1086 | 56 | 57.98 | 54.68 | 46 | -9.8 | -10.7 |
| 2026-02-09 | 13.75 | 1003.9 | 1366 | 1904 | 312 | 1533 | 1086 | 72 | 57.9 | 54.5 | 47 | -9.9 | -10.6 |

## Repair\_or\_replace\_memo\_2026-02-13.docx

[Open the file](output/Repair_or_replace_memo_2026-02-13.docx) · Word document, 40 KB

**Memo**

**To:** Marilyn Guerrero, IT Manager **From:** Ravi Lane, Systems Administrator **Date:** February 13, 2026

**Subject:** Repair or replace: server room and closet equipment

**Do not sign Upper Rogue's \$42,613 quote.** We can fix what needs fixing now for **\$5,469**, which leaves \$131 of the \$5,600 in account 5470. We need no new ERP server and no new switches. ERP will be off for up to seven hours in total, all on two of Gary's down Sundays. One repair, the Shipping network cable, may have to wait for July 1.

##### What we do with each line of the quote

| **Her line**                         | **Price** | **Sign?** | **What we do instead**                                                  |
|--------------------------------------|-----------|-----------|-------------------------------------------------------------------------|
| **1. New ERP server**                | \$21,480  | No        | Replace a \$148 battery inside the server we have.                      |
| **2. New Planer switch**             | \$6,940   | No        | Replace the \$219 battery in that closet's power backup unit.           |
| **3. New Moulder switch**            | \$6,940   | No        | Change the clogged air filter. We have them in stores.                  |
| **4. Optic, Finger-joint**           | \$465     | No        | The bad one is at the server room end. We have a spare.                 |
| **5. Two optics, Shipping**          | \$930     | No        | The optics work. The cable was damaged when trays were moved October 3. |
| **6. Battery, server room backup A** | \$512     | No        | Replace the whole unit. It ruins batteries.                             |
| **7. Memory for a VM host**          | \$830     | No        | Dell repairs the host at no charge. The memory is good.                 |
| **8. Four backup server drives**     | \$1,316   | One of 4  | Buy one drive, repair one slot, and use one good drive we already own.  |
| **Installation labor**               | \$3,200   | No        | Applies only if we accept everything.                                   |

##### What we buy on Tuesday, February 17

| **Item**                                        | **Why**                                              | **Installed**     | **Cost**    |
|-------------------------------------------------|------------------------------------------------------|-------------------|-------------|
| **Server room backup unit A, with freight**     | Lasts 6 minutes on battery; a clean shutdown takes 9 | Sun Mar 15        | \$3,130     |
| **Two chop line server drives**                 | Worn out by about July 19 at today's rate            | Wed-Thu Mar 25-26 | \$1,296     |
| **Backup server: one drive, slot board, cable** | One drive failing; one slot causing errors           | Feb 25 to Mar 4   | \$641       |
| **Planer closet battery**                       | Cause of all eight network drops                     | Mon Feb 23        | \$219       |
| **ERP controller battery**                      | Cause of slow posting                                | Sun Mar 1         | \$148       |
| **Freight, small parts**                        |                                                      |                   | \$35        |
| **Total**                                       |                                                      |                   | **\$5,469** |

##### What Gary will see

| **When**                     | **What is affected**                                                                  | **How long**            |
|------------------------------|---------------------------------------------------------------------------------------|-------------------------|
| **Sun Feb 15, 6 am to noon** | Internet and VPN. Closet networks on and off while we test. ERP stays up.             | Internet 10 minutes     |
| **Mon Feb 23, 3:00 pm**      | Planer network, at shift change. We give Julie Stewart notice.                        | About 6 minutes at most |
| **Sun Mar 1, 6 to 9 am**     | ERP. Dell then works on the VM host until 4 pm, with production systems moved off it. | ERP up to 3 hours       |
| **Sun Mar 15, 6 to 10 am**   | ERP, while the new backup unit goes in.                                               | Up to 4 hours           |
| **Wed-Thu Mar 25-26, 3 pm**  | Chop line server. Drives are changed while it runs.                                   | None expected           |

##### Why

**ERP.** Posting slowed on October 11, a week before the upgrade. That day a battery inside the server failed, and the server switched to a safe mode that writes to disk about twelve times slower. The battery recovered twice and failed twice more, and the speed changed within the hour each time. The disks are clean. The server stays until its planned FY28 replacement.

**Planer.** The network has dropped 8 times since November 12, for 44 minutes in all. Each time the closet's backup unit had just switched to its battery, six times for its own 3:30 am test. The battery dates from 2021 and is dead, though the unit still reports it full. We turn the test off today. A power blip before February 23 could still drop Planer.

**Server room backup unit A.** Its last three batteries lasted 22, 22 and 13 months. The same model beside it gets about four years. Unit A's charger runs too high and its last battery came out swollen, so another \$512 battery would go the same way.

**Chop line server.** Upper Rogue called these drives healthy. Since the second scanner started in October they write almost four times as much. Drives ordered on July 1 would arrive July 30 at the earliest, after they reach their rated limit. A cheaper pair saves \$500 but lasts about two years instead of six.

**Backup server.** Of the four drives she listed, one is failing. Two have old errors that have not changed in a year, and one is a good drive in a bad slot. She missed the worst drive. A drive on our shelf, wrongly tagged bad, can replace it. We test that drive before we use it.

**VM host,** one of the two machines that run our other systems. We swapped its memory in November and the errors stayed in the same slot. Dell's contract covers the repair but ends **March 12**, so March 1 is the date to hold. Dell has not yet confirmed a Sunday visit.

**What stays.** Ten of the 17 units stay in service: the other VM host, the core switch, the Moulder, Finger-joint and Planer switches, the firewall, and four backup units. The ERP server stays too, after its repair. If its disks are still slow a week after March 1, or any disk reports data it cannot read, I will reopen that decision. The workbook gives the reading that would change my mind on every unit.

##### What waits, and the risk

- **Shipping cable, \$740, to July 1 (technician about July 13).** Labels stay slow. If the cable fails completely, Shipping has no network for at least seven business days, and we would need \$609 more from Ruth. The signal has been level since October, while the chop line and backup drives are getting worse every week, so those come first. We try a free repair on February 15.

- **Server room backup unit A, to March 15.** The new one takes ten business days. Until then a long power cut could take ERP down before it shuts down cleanly. We start shutdown sooner and move the firewall to the healthy unit. If the new unit is late, I need another Sunday before April 19.

- **Two more batteries and a spare backup drive, to July 1.** With the Shipping cable and freight, the July order is \$1,835 at today's prices. If a battery fails first, we lose backup time in the server room, or the Moulder network for about six minutes at a time. If another backup drive fails, we run with less protection until we buy one; the nightly cloud copy still covers us.

##### What the records do not settle

Whether Dell must replace the board or the processor, where the Shipping cable is damaged, and how long three closet batteries really last. We check all three on February 15; the cable may still need the technician to find the spot. If the Moulder battery or the shelf drive fails its test, we change Tuesday's order; the most it can reach is \$5,517.

##### What I need

**Marilyn and Ruth:** a purchase order on February 17 for the items above, not a signature on the quote. **Gary:** your agreement to the dates above, and one down Sunday in July. **Later:** Dell support on both VM hosts ends March 12. I do not have a renewal price and will bring it to you separately.
