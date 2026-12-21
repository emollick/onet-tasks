# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## StopLine Q2 2026 bug workbook.xlsx

[Open the file](output/StopLine%20Q2%202026%20bug%20workbook.xlsx) · Excel workbook, 70 KB

**Sheet: Look up a bug**

| StopLine bugs, second quarter 2026 |   |
|---|---|
| Type a ticket number in the yellow box, for example 251. |   |
| Ticket number | 251 |
| What was reported | Driver ticket prints 2 L/min when the order says 2.5 |
| Our decision | Not fixed |
| On time? | Not fixed |
| Why | The fix went live May 13, 19 hours after the report, and passed our retest. The May 19 weekly update was made without it, and so was every update since (Juniper Fork's own source history shows this). Under 4.4 that counts as never fixed. It leaves no error code, so monitoring cannot show it, and we … |
| What happens next | URGENT. Juniper Fork: put the fix back now, not at the next convenient update. Live Oak: check every half-liter patient against the order screen. Ogeechee: rerun it on 26.26.1 at once. |
| Severity we count | 1 |
| Severity on the ticket today | 1 |
| First reported | 2026-05-12 14:20 |
| Target time | 2026-05-13 14:20 |
| Fix reached users | - |
| Hours used | - |
| Hours allowed | 24 |
| Our retests | May 12, 26.19.1: before the fix, failed 4 of 4 (R709)<br>May 13, 26.20.1: after, failed 0 of 6 (R712) |
| Monitoring records | No error code for this bug |
| Counts in quarter | Q2 |
| Brandon's outcome | Fixed |
| Same answer as Brandon? | No, he shows it finished |
| What is in this workbook |   |
| Q2 bugs | One line per ticket, with what we decided and why. Filter on any column. |
| Score and credit | On-time percentages by severity and the credit. Works itself out from the Q2 bugs tab. |
| Brandon's number to ours | Each step from his 97 percent to ours, with the tickets behind it. |
| The \$24,000 | The nine bugs that hold up the Stability Holdback. |
| To do | Who needs to do what, in order. |
| Getting better | First quarter against second, on the same rules. |
| Phones | Which driver phones need updating. |
| How we counted | The rules from the agreement and what we assumed. |
| Q1 bugs | First quarter tickets, same layout. |

**Sheet: Q2 bugs**

| Second quarter bugs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per ticket: everything open, fixed or due between April 1 and June 30, 2026. All times Eastern. Figures from the records pulled July 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | What was reported | Our decision | On time? | Why | What happens next | Severity we count | Severity on the ticket today | First reported | Target time | Fix reached users | Hours used | Hours allowed | Waiting hours taken out | Version with the fix | Our retests |
| LOX-155 | Holiday calendar cannot be edited after it is saved | Fixed | On time | Live March 24, using 94 of 200 working hours. We retested it March 25 and it held. Its target fell in April, so it counts in this quarter. |   | 3 | 3 | 2026-03-10 14:13 | 2026-04-09 14:13 | 2026-03-24 20:49 | 93.8 | 200 |   | 26.13.0 | Mar 10, 26.10.0: before the fix, failed 5 of 5 (R582)<br>Mar 25, 26.13.0: after, failed 0 of 3 (R601) |
| LOX-156 | Quantity arrows very small on tablet | Not fixed | No target | Cosmetic and still open. No target time. |   | 4 | 4 | 2026-03-11 09:46 |   |   |   |   |   |   | None |
| LOX-158 | Statement export has commas inside the name field | Fixed | On time | Live March 31, using 127 of 200 working hours. We retested it March 31 and it held. Its target fell in April, so it counts in this quarter. |   | 3 | 3 | 2026-03-12 10:48 | 2026-04-13 10:48 | 2026-03-31 21:10 | 127.2 | 200 |   | 26.14.0 | Mar 12, 26.11.0: before the fix, failed 5 of 5 (R585)<br>Mar 31, 26.14.0: after, failed 0 of 4 (R605) |
| LOX-162 | Delivery summary email has no subject line | Fixed | On time | Live April 7, using 138 of 200 working hours. We retested it April 7 and it held. |   | 3 | 3 | 2026-03-18 10:25 | 2026-04-16 10:25 | 2026-04-07 21:15 | 137.6 | 200 |   | 26.15.0 | Mar 18, 26.12.0: before the fix, failed 3 of 3 (R590)<br>Apr 7, 26.15.0: after, failed 0 of 4 (R613) |
| LOX-166 | Inventory count sheet prints in landscape but cuts the last column | Fixed | On time | Live April 7, using 109 of 200 working hours. We retested it April 7 and it held. |   | 3 | 3 | 2026-03-23 08:55 | 2026-04-21 08:55 | 2026-04-07 21:15 | 109.1 | 200 |   | 26.15.0 | Mar 23, 26.12.1: before the fix, failed 3 of 3 (R596)<br>Apr 7, 26.15.0: after, failed 0 of 3 (R614) |
| LOX-168 | Barcode label prints off center on the small printer | Fixed | On time | Live April 14, using 115 of 200 working hours. We retested it April 15 and it held. |   | 3 | 3 | 2026-03-27 13:15 | 2026-04-27 13:15 | 2026-04-14 21:17 | 114.8 | 200 |   | 26.16.0 | Mar 27, 26.13.0: before the fix, failed 3 of 3 (R602)<br>Apr 15, 26.16.0: after, failed 0 of 3 (R631) |
| LOX-169 | Pickup orders count as deliveries in driver totals | Fixed | On time | Live March 31, using 23 of 50 working hours. We retested it March 31 and it held. Its target fell in April, so it counts in this quarter. |   | 2 | 2 | 2026-03-27 14:44 | 2026-04-06 14:44 | 2026-03-31 21:10 | 23.3 | 50 |   | 26.14.0 | Mar 27, 26.13.0: before the fix, failed 3 of 3 (R603)<br>Mar 31, 26.14.0: after, failed 0 of 5 (R608) |
| LOX-170 | Month-end delivery report stops with an error on page 2 | Fixed | On time | Went live April 21. Our April 16 retest was on a version without the fix, so we do not rely on it. Monitoring settles it: the error has not been logged once since April 21, through three month ends. |   | 3 | 3 | 2026-03-30 10:25 | 2026-04-28 10:25 | 2026-04-21 21:01 | 157.6 | 200 |   | 26.17.0 | Mar 30, 26.13.0: before the fix, failed 3 of 3 (R604)<br>Apr 16, 26.16.0: after, failed 0 of 3 (R637) |
| LOX-171 | Batch print skips the second copy | Fixed | On time | Our first retest failed it on April 14. The second fix went live April 21 and held, inside 200 hours. We retested it April 21 and it held. |   | 3 | 3 | 2026-03-31 10:40 | 2026-04-29 10:40 | 2026-04-21 21:01 | 147.3 | 200 |   | 26.17.0 | Mar 31, 26.13.0: before the fix, failed 3 of 3 (R607)<br>Apr 14, 26.16.0: after, failed 3 of 3 (R625)<br>Apr 21, 26.17.0: after, failed 0 of 4 (R644) |
| LOX-172 | Monthly delivery report leaves out the last truck | Not fixed | Not fixed | Closed as 'cannot reproduce' after Juniper Fork tried it with 8 trucks. Henry's report is about truck 12. We made it happen 3 times out of 3, and its error was still being logged on July 1. Closing it this way does not make it fixed (4.5). | Juniper Fork: reopen it and test with 12 trucks. | 3 | 3 | 2026-04-01 13:10 | 2026-04-30 13:10 |   |   | 200 |   |   | Apr 1, 26.14.0: before the fix, failed 3 of 3 (R609) |
| LOX-173 | Undo after drag on the board moves the wrong stop | Fixed | On time | Live April 21, using 132 of 200 working hours. We retested it April 22 and it held. |   | 3 | 3 | 2026-04-01 16:20 | 2026-04-30 16:20 | 2026-04-21 21:01 | 131.7 | 200 |   | 26.17.0 | Apr 1, 26.14.0: before the fix, failed 2 of 2 (R610)<br>Apr 22, 26.17.0: after, failed 0 of 3 (R646) |
| LOX-174 | Portal shows times in Eastern with the wrong label | Fixed | Late | Took 279 working hours against 200. Late on Brandon's count too. |   | 3 | 3 | 2026-04-02 09:30 | 2026-05-01 09:30 | 2026-05-12 21:24 | 278.5 | 200 |   | 26.20.0 | Apr 2, 26.14.0: before the fix, failed 3 of 3 (R611)<br>May 12, 26.20.0: after, failed 0 of 4 (R708) |
| LOX-175 | Oxygen order can be saved without a flow rate | Fixed | Late | The ticket says 26.15.0, but the fix missed that version and went live in the next one on April 14. The error was still being logged until then. That makes 74 hours against 50. We retested it April 15 and it held. |   | 2 | 2 | 2026-04-02 14:20 | 2026-04-10 14:20 | 2026-04-14 21:17 | 73.7 | 50 |   | 26.16.0 | Apr 2, 26.14.0: before the fix, failed 3 of 3 (R612)<br>Apr 15, 26.16.0: after, failed 0 of 3 (R633) |
| LOX-177 | Export to Excel puts ZIP codes as numbers | Fixed | On time | Live April 21, using 103 of 200 working hours. We retested it April 22 and it held. |   | 3 | 3 | 2026-04-07 14:46 | 2026-05-05 14:46 | 2026-04-21 21:01 | 103.2 | 200 |   | 26.17.0 | Apr 7, 26.14.0: before the fix, failed 5 of 5 (R615)<br>Apr 22, 26.17.0: after, failed 0 of 4 (R650) |
| LOX-178 | Delivery report crashes at month end | Same bug as LOX-170 | Not counted | Same bug as LOX-170. Counted once, under LOX-170. |   |   | 3 | 2026-04-08 10:10 |   |   |   |   |   |   | None |
| LOX-179 | Night mode makes the address hard to read | Fixed | On time | Live April 29, using 152 of 200 working hours. We retested it April 30 and it held. |   | 3 | 3 | 2026-04-08 10:20 | 2026-05-06 10:20 | 2026-04-29 12:10 | 151.8 | 200 |   | app-5.4.0 | Apr 8, app-5.3.0: before the fix, failed 5 of 5 (R616)<br>Apr 30, app-5.4.0: after, failed 0 of 3 (R676) |
| LOX-180 | Emergency orders land in the normal queue with no alert | Fixed | On time | Live April 9, using 17 of 24 hours, day and night. We retested it April 10 and it held. |   | 1 | 1 | 2026-04-08 16:15 | 2026-04-09 16:15 | 2026-04-09 09:40 | 17.4 | 24 |   | 26.15.1 | Apr 8, 26.15.0: before the fix, failed 3 of 3 (R617)<br>Apr 10, 26.15.1: after, failed 0 of 3 (R622) |
| LOX-181 | Mileage report counts each truck twice | Fixed | On time | Live April 14, using 41 of 50 working hours. We retested it April 14 and it held. |   | 2 | 2 | 2026-04-08 16:34 | 2026-04-15 16:34 | 2026-04-14 21:17 | 41.4 | 50 |   | 26.16.0 | Apr 8, 26.15.0: before the fix, failed 2 of 2 (R618)<br>Apr 14, 26.16.0: after, failed 0 of 3 (R626) |
| LOX-182 | Drive times are zero for every stop in Bryan County | Fixed | Late | Brandon stopped the clock while Juniper Fork waited for its map supplier. The clock only stops for information that Live Oak alone can give (4.2). It took 87.5 hours against 50. We retested it April 22 and it held. |   | 2 | 2 | 2026-04-09 10:30 | 2026-04-16 10:30 | 2026-04-21 21:01 | 87.5 | 50 |   | 26.17.0 | Apr 9, 26.15.1: before the fix, failed 3 of 3 (R619)<br>Apr 22, 26.17.0: after, failed 0 of 5 (R651) |
| LOX-183 | Order occasionally saves with the wrong truck | Fix live, not confirmed | Waiting on retest | The change went live April 14, inside the 50 hours. The bug happened about 1 time in 20, and our retest was only 15 saves, which would look clean nearly half the time anyway. No error code to check against. | Ogeechee: rerun with at least 60 scripted saves. Holds up the \$24,000 until done. | 2 | 2 | 2026-04-09 13:00 | 2026-04-16 13:00 | 2026-04-14 21:17 | 35 | 50 |   | 26.16.0 | Apr 9, 26.15.1: before the fix, failed 8 of 160 (R620)<br>Apr 15, 26.16.0: after, failed 0 of 15 (R630) |
| LOX-184 | Portal upload refuses photos from newer phones | Fixed | On time | Live April 28, using 133 of 200 working hours. We retested it April 29 and it held. |   | 3 | 3 | 2026-04-09 14:47 | 2026-05-07 14:47 | 2026-04-28 21:21 | 133.2 | 200 |   | 26.18.0 | Apr 9, 26.15.1: before the fix, failed 3 of 3 (R621)<br>Apr 29, 26.18.0: after, failed 0 of 5 (R666) |
| LOX-185 | Cannot add a stop to a route that has already started | Fixed | On time | Live April 14, using 21 of 50 working hours. We retested it April 15 and it held. |   | 2 | 2 | 2026-04-10 16:52 | 2026-04-17 16:52 | 2026-04-14 21:17 | 21.1 | 50 |   | 26.16.0 | Apr 10, 26.15.1: before the fix, failed 3 of 3 (R623)<br>Apr 15, 26.16.0: after, failed 0 of 3 (R629) |
| LOX-186 | Cannot print the patient tank list in Spanish | Not fixed | Not fixed | Still open. Brandon moved it from a 3 to a 4 on May 8 and there is no agreement from you, so it stays a 3 and its 200 hours have run out. | Juniper Fork: fix it. Live Oak: say in writing if you are happy for it to be a 4. | 3 | 4 | 2026-04-13 10:50 | 2026-05-11 10:50 |   |   | 200 |   |   | Apr 13, 26.15.1: before the fix, failed 2 of 2 (R624) |
| LOX-187 | Field label 'Adress 2' | Fixed | No target | Cosmetic, so no target. Live April 28. We retested it April 29 and it held. |   | 4 | 4 | 2026-04-13 11:59 |   | 2026-04-28 21:21 |   |   |   | 26.18.0 | Apr 29, 26.18.0: after, failed 0 of 1 (R670) |
| LOX-188 | Saving an order clears the delivery instructions | Same bug as LOX-223 | Not counted | Same bug as LOX-223, same error code. Juniper Fork closed this one as 'cannot reproduce' after about ten tries without a billing hold. We made it happen 3 times in 10. Being the earlier report, it starts the clock for both. Counted once, under LOX-223. |   |   | 2 | 2026-04-14 10:20 |   |   |   |   |   |   | Apr 14, 26.15.1: before the fix, failed 3 of 10 (R627) |
| LOX-189 | Insurance card image rotated sideways | Fixed | On time | Live May 5, using 152 of 200 working hours. We retested it May 5 and it held. |   | 3 | 3 | 2026-04-14 16:25 | 2026-05-12 16:25 | 2026-05-05 21:23 | 151.6 | 200 |   | 26.19.0 | Apr 14, 26.15.1: before the fix, failed 5 of 5 (R628)<br>May 5, 26.19.0: after, failed 0 of 4 (R684) |
| LOX-190 | Warehouse transfer shows stock in both buildings | Fixed | Late | Brandon stops the clock when the developer marks it done on April 21. Users did not get it until April 28, after 93.5 hours against 50. We retested it April 29 and it held. |   | 2 | 2 | 2026-04-15 14:30 | 2026-04-22 14:30 | 2026-04-28 21:21 | 93.5 | 50 |   | 26.18.0 | Apr 15, 26.16.0: before the fix, failed 5 of 5 (R632)<br>Apr 29, 26.18.0: after, failed 0 of 3 (R671) |
| LOX-191 | Stop notes cut off at 80 characters on the route sheet | Fixed | On time | Live April 21, using 43 of 50 working hours. We retested it April 22 and it held. |   | 2 | 2 | 2026-04-15 15:26 | 2026-04-22 15:26 | 2026-04-21 21:01 | 42.6 | 50 |   | 26.17.0 | Apr 15, 26.16.0: before the fix, failed 3 of 3 (R634)<br>Apr 22, 26.17.0: after, failed 0 of 4 (R647) |
| LOX-192 | Delivery fee charged twice on split orders | Fixed | Late | The developer marked it done on April 27, users got it April 28. Brandon also took out a week of waiting on Henry, who had answered the same afternoon. It took 83 hours against 50. We retested it April 28 and it held. |   | 2 | 2 | 2026-04-16 10:00 | 2026-04-23 15:12 | 2026-04-28 21:21 | 82.8 | 50 | 5.2 | 26.18.0 | Apr 16, 26.16.0: before the fix, failed 3 of 3 (R635)<br>Apr 28, 26.18.0: after, failed 0 of 3 (R663) |
| LOX-194 | Lot number search misses tanks swapped in the field | Not fixed | Not fixed | The developer's change was written but never put into the product. The ticket says it is in 26.17.0; it is not in any version. Our April 22 retest passed it because we only searched tanks from the warehouse shelf, not swapped ones. That was our mistake. | Juniper Fork: release the change that is sitting unused. Live Oak: do not rely on lot search for a recall until then. Ogeechee: retest with truck and doorstep swaps. | 2 | 2 | 2026-04-16 13:00 | 2026-04-23 13:00 |   |   | 50 |   |   | Apr 16, 26.16.0: before the fix, failed 5 of 6 (R636)<br>Apr 22, 26.17.0: after, failed 0 of 3 (R645) |
| LOX-195 | New order sometimes fails with "record in use" | Fixed | On time | Happened about 1 time in 20, so our 12 orders were not enough alone. Monitoring settles it: the error was logged every week from March to April 21 and not once in 17,029 transactions since. |   | 2 | 2 | 2026-04-17 11:30 | 2026-04-24 11:30 | 2026-04-21 21:01 | 26.5 | 50 |   | 26.17.0 | Apr 17, 26.16.0: before the fix, failed 6 of 110 (R638)<br>Apr 22, 26.17.0: after, failed 0 of 12 (R648) |
| LOX-196 | Capped rental month count restarts after a hospital stay | Fixed | On time | Live April 21, using 24 of 50 working hours. We retested it April 21 and it held. |   | 2 | 2 | 2026-04-17 14:26 | 2026-04-24 14:26 | 2026-04-21 21:01 | 23.6 | 50 |   | 26.17.0 | Apr 17, 26.16.0: before the fix, failed 3 of 3 (R639)<br>Apr 21, 26.17.0: after, failed 0 of 3 (R643) |
| LOX-197 | Order screen says someone else has the record | Same bug as LOX-195 | Not counted | Same bug as LOX-195. Counted once, under LOX-195. |   |   | 2 | 2026-04-20 09:15 |   |   |   |   |   |   | None |
| LOX-198 | Week view starts on Monday for some users | Fixed | On time | Live May 5, using 117 of 200 working hours. We retested it May 6 and it held. |   | 3 | 3 | 2026-04-20 11:04 | 2026-05-18 11:04 | 2026-05-05 21:23 | 116.9 | 200 |   | 26.19.0 | Apr 20, 26.16.0: before the fix, failed 5 of 5 (R640)<br>May 6, 26.19.0: after, failed 0 of 3 (R690) |
| LOX-199 | Returned mail flag does not carry to the next order | Not fixed | Not fixed | Closed as 'won't fix'. You objected on May 6. Closing it this way does not make it fixed (4.5). | Juniper Fork: reopen it and fix it, unless you agree in writing that it is not a bug. | 3 | 3 | 2026-04-20 14:40 | 2026-05-18 14:40 |   |   | 200 |   |   | Apr 20, 26.16.0: before the fix, failed 2 of 2 (R641) |
| LOX-200 | Proof of delivery PDF is empty when printed from history | Fixed | On time | Live April 23, using 25 of 50 working hours. We retested it April 24 and it held. |   | 2 | 2 | 2026-04-21 11:11 | 2026-04-28 11:11 | 2026-04-23 16:20 | 25.1 | 50 |   | 26.17.1 | Apr 21, 26.16.0: before the fix, failed 5 of 5 (R642)<br>Apr 24, 26.17.1: after, failed 0 of 3 (R656) |
| LOX-201 | Recurring deliveries skip a month that has five Mondays | Fixed | Late | Our first retest failed it on April 28. The second fix went live May 5 and held, after 96 hours against 50. Late on Brandon's count too. We retested it May 6 and it held. |   | 2 | 2 | 2026-04-22 12:10 | 2026-04-29 12:10 | 2026-05-05 21:23 | 95.8 | 50 |   | 26.19.0 | Apr 22, 26.17.0: before the fix, failed 3 of 3 (R649)<br>Apr 28, 26.18.0: after, failed 2 of 3 (R662)<br>May 6, 26.19.0: after, failed 0 of 5 (R689) |
| LOX-202 | Signature does not upload when the phone has weak signal | Not fixed | Not fixed | A change went out in the April 29 app, but signatures still fail to upload on every app version since, the newest included: 197 failures in 9,699 stops opened, about 20 per 1,000, against 24 per 1,000 before. Our retest of 20 signatures was too few to catch something that happens about 1 time in 20. | Juniper Fork: fix it properly. Newer phones will not help. Live Oak: tell Brandon about the nine signatures billing chased in May. | 2 | 2 | 2026-04-22 14:00 | 2026-04-29 14:00 |   |   | 50 |   |   | Apr 22, app-5.3.0: before the fix, failed 7 of 140 (R652)<br>Apr 30, app-5.4.0: after, failed 0 of 20 (R674) |
| LOX-203 | Delivery history export leaves out canceled orders | Fixed | On time | You agreed by email on May 6 to make this a 3. Live May 12, using 143 of 200 working hours. We retested it May 12 and it held. |   | 3 | 3 | 2026-04-22 15:00 | 2026-05-20 15:00 | 2026-05-12 21:24 | 143 | 200 |   | 26.20.0 | Apr 22, 26.17.0: before the fix, failed 3 of 3 (R653)<br>May 12, 26.20.0: after, failed 0 of 3 (R707) |
| LOX-204 | Period missing in confirmation message | Not fixed | No target | Cosmetic and still open. No target time. |   | 4 | 4 | 2026-04-22 15:34 |   |   |   |   |   |   | None |
| LOX-205 | Order history shows oldest first | Fixed | On time | Live May 12, using 138 of 200 working hours. We retested it May 12 and it held. |   | 3 | 3 | 2026-04-23 10:27 | 2026-05-21 10:27 | 2026-05-12 21:24 | 137.6 | 200 |   | 26.20.0 | Apr 23, 26.17.0: before the fix, failed 3 of 3 (R654)<br>May 12, 26.20.0: after, failed 0 of 4 (R705) |
| LOX-206 | Route map draws stops in the wrong county | Fixed | On time | Live April 28, using 33 of 50 working hours. We retested it April 29 and it held. |   | 2 | 2 | 2026-04-23 15:25 | 2026-04-30 15:25 | 2026-04-28 21:21 | 32.6 | 50 |   | 26.18.0 | Apr 23, 26.17.0: before the fix, failed 5 of 5 (R655)<br>Apr 29, 26.18.0: after, failed 0 of 3 (R667) |
| LOX-207 | Regulator not added when an order has only portable tanks | Fixed | On time | Live April 28, using 21 of 50 working hours. We retested it April 28 and it held. |   | 2 | 2 | 2026-04-24 16:44 | 2026-05-01 16:44 | 2026-04-28 21:21 | 21.3 | 50 |   | 26.18.0 | Apr 24, 26.17.1: before the fix, failed 3 of 3 (R657)<br>Apr 28, 26.18.0: after, failed 0 of 4 (R664) |
| LOX-208 | On-call driver app shows no stops for Saturday | Fixed | Late | Reported Friday April 24 at 7:35 pm, fixed Monday at 11:20 am: 64 hours. A severity 1 clock runs day and night with a limit of 24. Brandon counted office hours only, 2.8. |   | 1 | 1 | 2026-04-24 19:35 | 2026-04-25 19:35 | 2026-04-27 11:20 | 63.8 | 24 |   | 26.17.2 | Apr 24, 26.17.1: before the fix, failed 3 of 3 (R658)<br>Apr 27, 26.17.2: after, failed 0 of 3 (R660) |
| LOX-209 | Driver hours report rounds to whole hours | Fixed | On time | You agreed by email on May 6 to make this a 3. Live May 19, using 168 of 200 working hours. We retested it May 20 and it held. |   | 3 | 3 | 2026-04-27 09:30 | 2026-05-26 09:30 | 2026-05-19 20:51 | 168.5 | 200 |   | 26.21.0 | Apr 27, 26.17.1: before the fix, failed 3 of 3 (R659)<br>May 20, 26.21.0: after, failed 0 of 3 (R736) |
| LOX-210 | Tank test date reminder does not count leap years | Fix live, not confirmed | Waiting on retest | The change went live May 19, inside the 200 hours. Our May 14 retest was on a version that did not have the change in it yet, so it proves nothing. | Ogeechee: rerun the same four tank dates on the current version. | 3 | 3 | 2026-04-27 13:20 | 2026-05-26 13:20 | 2026-05-19 20:51 | 164.7 | 200 |   | 26.21.0 | Apr 27, 26.17.2: before the fix, failed 2 of 4 (R661)<br>May 14, 26.20.1: after, failed 0 of 2 (R720) |
| LOX-211 | Privacy notice link underlined twice | Fix live, not confirmed | No target | Cosmetic, so no target. Live May 5. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-04-28 08:44 |   | 2026-05-05 21:23 |   |   |   | 26.19.0 | None |
| LOX-212 | Icon for pickup looks like delivery | Fixed | No target | Cosmetic, so no target. Live May 5. We retested it May 5 and it held. |   | 4 | 4 | 2026-04-28 08:46 |   | 2026-05-05 21:23 |   |   |   | 26.19.0 | May 5, 26.19.0: after, failed 0 of 1 (R686) |
| LOX-213 | Bold missing on section heading, stock report | Fix live, not confirmed | No target | Cosmetic, so no target. Live May 5. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-04-28 08:48 |   | 2026-05-05 21:23 |   |   |   | 26.19.0 | None |
| LOX-214 | Login page tab title says 'untitled' | Fix live, not confirmed | No target | Cosmetic, so no target. Live May 5. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-04-28 10:03 |   | 2026-05-05 21:23 |   |   |   | 26.19.0 | None |
| LOX-215 | Font changes halfway down the route sheet | Fix live, not confirmed | No target | Cosmetic, so no target. Live May 5. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-04-28 12:05 |   | 2026-05-05 21:23 |   |   |   | 26.19.0 | None |
| LOX-216 | Link color same as text on portal FAQ | Fix live, not confirmed | No target | Cosmetic, so no target. Live May 5. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-04-28 14:17 |   | 2026-05-05 21:23 |   |   |   | 26.19.0 | None |
| LOX-217 | Report title not centered when printed | Fixed | No target | Cosmetic, so no target. Live May 5. We retested it May 6 and it held. |   | 4 | 4 | 2026-04-28 14:26 |   | 2026-05-05 21:23 |   |   |   | 26.19.0 | May 6, 26.19.0: after, failed 0 of 1 (R692) |
| LOX-218 | Order search finds nothing for hyphenated last names | Fixed | On time | Live April 30, using 22 of 50 working hours. We retested it May 1 and it held. |   | 2 | 2 | 2026-04-28 15:12 | 2026-05-05 15:12 | 2026-04-30 17:05 | 21.9 | 50 |   | 26.18.1 | Apr 28, 26.17.2: before the fix, failed 5 of 5 (R665)<br>May 1, 26.18.1: after, failed 0 of 3 (R679) |
| LOX-219 | 'Recieved' misspelled on warehouse screen | Fix live, not confirmed | No target | Cosmetic, so no target. Live May 5. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-04-28 15:32 |   | 2026-05-05 21:23 |   |   |   | 26.19.0 | None |
| LOX-220 | Phone number format differs between screens | Fixed | No target | Cosmetic, so no target. Live May 5. We retested it May 5 and it held. |   | 4 | 4 | 2026-04-29 09:59 |   | 2026-05-05 21:23 |   |   |   | 26.19.0 | May 5, 26.19.0: after, failed 0 of 1 (R687) |
| LOX-221 | Truck stock does not go down when a stop is closed from the office | Fixed | Late | Brandon lowered it to a 3. You had said no by email on May 6, so it stays a 2 with 50 hours. It took 98. We retested it May 13 and it held. |   | 2 | 3 | 2026-04-29 10:10 | 2026-05-06 10:10 | 2026-05-12 21:24 | 97.8 | 50 |   | 26.20.0 | Apr 29, 26.18.0: before the fix, failed 3 of 3 (R668)<br>May 13, 26.20.0: after, failed 0 of 5 (R716) |

… (96 more rows and more columns in the original file)

**Sheet: Score and credit**

| Score and credit, second quarter 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Section 5 and 6.2 of the agreement. Change an "On time?" entry on the Q2 bugs tab and these figures follow. |   |   |   |   |   |   |   |   |   |   |
| Severity | Bugs due in the quarter | Waiting on retest (left out) | Counted | On time | Late | Not fixed | Percent on time | Credit percent | Credit |   |
| 1 | 8 | 0 | 8 | 5 | 2 | 1 | 0.625 | 0.1 | 3150 |   |
| 2 | 52 | 2 | 50 | 27 | 15 | 8 | 0.54 | 0.15 | 4725 |   |
| 3 | 33 | 2 | 31 | 25 | 1 | 5 | 0.8065 | 0.03 | 945 |   |
| All | 93 | 4 | 89 | 57 | 18 | 14 | 0.6404 | 0.28 | 8820 |   |
| Quarterly support fee | 31500 |   |   |   |   |   |   |   |   |   |
| Credit due | 8820 |   |   |   |   |   |   |   |   |   |
| Fee after credit | 22680 |   |   |   |   |   |   |   |   |   |
| Credit bands from section 6.2 |   |   |   | How firm is the \$8,820? |   |   |   |   |   |   |
| Severity | Percent on time | Credit |   | If this changes |   |   | S1 | S2 | S3 | Credit |
| 1 | 95% or more | 0 |   | As counted |   |   | 62.5% | 54.0% | 80.6% | 8820 |
| 1 | 80% to under 95% | 5% |   | All four retests pass |   |   | 62.5% | 55.8% | 81.8% | 8820 |
| 1 | Under 80% | 10% |   | All four retests fail |   |   | 62.5% | 51.9% | 75.8% | 8820 |
| 2 | 90% or more | 0 |   | You accept all of Brandon's severity changes, and all four pass |   |   | 71.4% | 59.2% | 82.9% | 8820 |
| 2 | 75% to under 90% | 5% |   | LOX-251 and LOX-246 turn out to be working |   |   | 75.0% | 56.0% | 80.6% | 8820 |
| 2 | 60% to under 75% | 10% |   | The last two lines both happen |   |   | 85.7% | 61.2% | 82.9% | 5670 |
| 2 | Under 60% | 15% |   |   |   |   |   |   |   |   |
| 3 | 85% or more | 0 |   |   |   |   |   |   |   |   |
| 3 | 70% to under 85% | 3% |   |   |   |   |   |   |   |   |
| 3 | Under 70% | 6% |   |   |   |   |   |   |   |   |

**Sheet: Brandon's number to ours**

| From Brandon's number to ours |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each line changes the count of bugs, the count that were on time, or both. |   |   |   |   |   |   |   |
| Step | Change in bugs counted | Change in on time | Bugs counted after | On time after | Percent after | Tickets (LOX-) | Why |
| Brandon's report |   |   | 133 | 129 | 0.9699 |   | Every ticket given any outcome in the tracker between April 1 and June 30. |
| Take out cosmetic bugs | -32 | -32 | 101 | 97 | 0.9604 | 187, 211, 212, 213, 214, 215, 216, 217, 219, 220, 222, 224, 225, 227, 237, 261, 263, 264, 265, 266, 268, 269, 270, 271, 272, 273, 274, 276, 277, 306, 307, 308 | They have no target time, so they cannot be on time or late (3.1, 5.1). He counts all 32 as on time. |
| Take out tickets that are not separate bugs | -10 | -9 | 91 | 88 | 0.967 | 178, 188, 197, 231, 232, 247, 249, 267, 279, 285 | Seven he closed as duplicates, two more that repeat another ticket (188 and 285), and one you agreed was not a bug (247). See 4.3 and 2.1. |
| Move to next quarter | -7 | -7 | 84 | 81 | 0.9643 | 292, 296, 298, 303, 304, 318, 319 | Their target time falls in July, so they count then (5.2). |
| Add bugs due this quarter that he left out | 9 | 4 | 93 | 85 | 0.914 | 155, 158, 169, 186, 236, 254, 259, 278, 295 | Six he shows as open, and three fixed in March but due in April. Four were on time: 155, 158, 169 and 259 (5.2). |
| Set aside until we retest | -4 | -4 | 89 | 81 | 0.9101 | 183, 210, 240, 302 | Live in time, but our own retests do not prove they work. The agreement leaves them out of both numbers until we do (5.4). |
| Not actually fixed | 0 | -9 | 89 | 72 | 0.809 | 172, 194, 199, 202, 242, 245, 246, 251, 289 | He shows them finished. The fix never went in, was lost, did not work, or the ticket was closed without one (2.4, 4.4, 4.5). |
| Fixed, but late | 0 | -16 | 89 | 56 | 0.6292 | 175, 182, 190, 192, 208, 221, 223, 238, 250, 256, 262, 287, 290, 293, 299, 310 | On time by his clock, late by the agreement. Reasons are below. |
| One he shows late was on time | 0 | 1 | 89 | 57 | 0.6404 | 281 | In Juniper Fork's favor: the developer forgot to update the ticket. |
| Our number |   |   | 89 | 57 | 0.6404 |   | Matches the Score and credit tab. |
| Why the 16 are late |   |   |   |   |   |   |   |
| Reason | Bugs | Tickets (LOX-) |   |   |   |   |   |
| The fix reached users later than the day the ticket was marked | 5 | 175, 190, 192, 293, 299 |   |   |   |   |   |
| Severity lowered without your agreement | 3 | 221, 256, 310 |   |   |   |   |   |
| Severity 1 counted in office hours instead of round the clock | 1 | 208 |   |   |   |   |   |
| Clock stopped for waits that do not count | 2 | 182, 238 |   |   |   |   |   |
| The fix was pulled or lost, then came back | 3 | 250, 287, 290 |   |   |   |   |   |
| The same bug had been reported earlier | 2 | 223, 262 |   |   |   |   |   |
| What was fixed, counted the same way |   |   |   |   |   |   |   |
| Bugs open at any time in the quarter | Severity 1 | Severity 2 | Severity 3 | Severity 4 | All |   |   |
| Fixed and confirmed | 7 | 43 | 29 | 15 | 94 |   |   |
| Fix live, not confirmed by us | 0 | 2 | 2 | 17 | 21 |   |   |
| Not fixed at June 30 | 1 | 10 | 8 | 6 | 25 |   |   |
| Total | 8 | 55 | 39 | 38 | 140 |   |   |
| Brandon's 133 finished tickets become 115 fixes: less 10 that are not separate bugs, less 9 not fixed, plus LOX-259. Of the 115, 94 are confirmed and 21 are not. |   |   |   |   |   |   |   |

**Sheet: The \$24,000**

| What holds up the \$24,000 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Section 6.3: every severity 1 and 2 bug first reported by May 31 must be fixed and confirmed at June 30. These nine are not. |   |   |   |   |   |   |
| Ticket | Severity | First reported | What users see | Our decision | Why | In Brandon's email? |
| LOX-251 | 1 | 2026-05-12 14:20 | Half-liter oxygen flow prints wrong on the driver ticket and phone: 2.5 shows as 2, 1.5 as 1. | Not fixed | The fix went live May 13, 19 hours after the report, and passed our retest. The May 19 weekly update was made without it, and so was every update since (Juniper Fork's own source history shows this). Under 4.4 that counts as never fixed. It leaves no error code, so monitoring cannot show it, and we … | No |
| LOX-246 | 2 | 2026-05-11 09:40 | The backup tank line disappears from a stop when the route is optimized. | Not fixed | The fix went live May 15 and passed our retest, but was left out of the May 19 update and every one since, the same way as LOX-251. Counts as never fixed (4.4). It leaves no error code and we have not rerun it on today's version yet. | No |
| LOX-194 | 2 | 2026-04-16 13:00 | Lot search misses tanks swapped truck to truck or at the door. Matters in a recall. | Not fixed | The developer's change was written but never put into the product. The ticket says it is in 26.17.0; it is not in any version. Our April 22 retest passed it because we only searched tanks from the warehouse shelf, not swapped ones. That was our mistake. | No |
| LOX-242 | 2 | 2026-05-07 10:45 | A stop saved without a route never reaches the board. | Not fixed | The change only took away the red error message. The stop still does not reach the board. Monitoring has logged the same event 116 times since May 13 under a quieter code (SYNC-W09), at close to the old rate, and Henry added two stops by hand on May 28. Our retest checked that the message had gone, … | No |
| LOX-202 | 2 | 2026-04-22 14:00 | Signatures taken on a weak signal never reach the office, so the delivery cannot be billed. | Not fixed | A change went out in the April 29 app, but signatures still fail to upload on every app version since, the newest included: 197 failures in 9,699 stops opened, about 20 per 1,000, against 24 per 1,000 before. Our retest of 20 signatures was too few to catch something that happens about 1 time in 20. | No |
| LOX-289 | 2 | 2026-05-28 11:20 | A stop cancelled the same day stays on the driver's phone. | Not fixed | The fix went live June 2 and was pulled with that update the next morning. When the update went back on June 9 this fix had been taken out of it, and it has not returned. The ticket still says fixed. | No |
| LOX-278 | 2 | 2026-05-20 11:00 | Patients moved to hospice keep getting standing deliveries. | Not fixed | Still open. Brandon moved it from a 2 to a 3 on May 26 and you had not agreed, so it stays a 2 (3.2). Henry reported another case on June 22. | No |
| LOX-254 | 2 | 2026-05-13 10:40 | The rental end date moves out a month each time the order is opened. | Not fixed | Still open. The read-only workaround does not count as a fix (2.2). | Yes, as open |
| LOX-183 | 2 | 2026-04-09 13:00 | An order now and then saves with the wrong truck. | Fix live, not confirmed | The change went live April 14, inside the 50 hours. The bug happened about 1 time in 20, and our retest was only 15 saves, which would look clean nearly half the time anyway. No error code to check against. | No |
| LOX-259, the crash Brandon also named, does not hold this up. It is fixed in the current driver app. |   |   |   |   |   |   |
| It comes up again September 30, when the test covers every severity 1 and 2 bug first reported by August 31. LOX-295, 302, 321 and 322 join the list if they are still open or unconfirmed. |   |   |   |   |   |   |

**Sheet: To do**

| What to do, in order |   |   |   |   |
|---|---|---|---|---|
| Dates are proposed. The July 9 update and the July 17 reply date are fixed by Juniper Fork's schedule and the agreement. |   |   |   |   |
| # | Who | What | By when | Tickets |
| 1 | Live Oak | Phone or check every patient on a half-liter flow (0.5, 1.5, 2.5 and so on) against the Orders screen, which shows the right number. Tell drivers to do the same before setting any flow. Cover everyone delivered to since May 19. | July 7 | LOX-251 |
| 2 | Ogeechee | Rerun the flow rate and backup tank tests on the current version, 26.26.1, and tell Deborah and Brandon the result. | July 7 | LOX-251, LOX-246 |
| 3 | Juniper Fork | Put back the three fixes left out since May 19. Ask for the flow rate fix now and the others no later than the Thursday update. Ask for written confirmation that every urgent fix since January is in the new version. | July 9 at the latest | LOX-251, LOX-246, LOX-245 |
| 4 | Live Oak | Do not send Brandon's wording. Send our figures instead. The agreement gives 15 days from his July 2 report. | July 17 | Holdback and credit |
| 5 | Live Oak | Claim the \$8,820 credit against the second quarter fee. | July 17, with the figures |   |
| 6 | Juniper Fork | Release the lot search change that was written in April and never put in. | July 9 update | LOX-194 |
| 7 | Juniper Fork | Real fixes, with dates, for: stops missing from the board, signatures lost on weak signal, cancelled stops still on phones, hospice patients still on standing orders, rental end dates. | Dates by July 17 | LOX-242, 202, 289, 278, 254 |
| 8 | Juniper Fork | Dates for the other overdue bugs, and reopen the two closed without a fix. | Dates by July 17 | LOX-295, 236, 186, 321, 322; reopen 172, 199 |
| 9 | Live Oak | Update the 10 driver phones that are behind, starting with the 7 on versions that still crash, and turn automatic updates on. The agreement asks for this (7.2). | July 10 | LOX-259, Phones tab |
| 10 | Live Oak | Until they are fixed: check the backup tank line after Optimize, check for orders saved without a route, phone the driver about same-day cancellations, and stop standing orders by hand for hospice patients. | Now | LOX-246, 242, 289, 278 |
| 11 | Live Oak | Decide on the five severity changes Brandon made without your answer. If you agree, say so in writing; if you do nothing, the first severity stands. Ask Henry and the others not to agree to these in the tracker, because only you can. It does not change the credit. | July 17 | LOX-186 (3 to 4), 256, 278, 301 (2 to 3), 310 (1 to 2) |
| 12 | Ogeechee | Redo four retests that were too small, were on the wrong version, or never happened: 60 saves, 135 reminders, the four tank dates, and the supplier email. | July 14 | LOX-183, 302, 210, 240 |
| 13 | Ogeechee | Look at the 17 cosmetic fixes nobody here has checked. | July 31 | Filter Q2 bugs for 'not confirmed' |
| 14 | Ogeechee | Change how we retest: check the fix is really in the version under test, run enough tries for a fault that comes and goes, and rerun recent urgent fixes after each weekly update. We passed LOX-194, 202 and 242 when we should not have. | From the July 9 update |   |

**Sheet: Getting better**

| Are they getting better? |   |   |   |
|---|---|---|---|
| Both quarters counted by the rules in the agreement, except where it says otherwise. |   |   |   |
| Measure | First quarter | Second quarter | Reading |
| Severity 1 on time | 4 of 5 (80.0%) | 5 of 8 (62.5%) | Worse, on very small numbers |
| Severity 2 on time | 21 of 26 (80.8%) | 27 of 50 (54.0%) | Worse |
| Severity 3 on time | 14 of 16 (87.5%) | 25 of 31 (80.6%) | Worse |
| Bugs due in the quarter and still not fixed at the end of it | 0 | 14 | Worse |
| Fixes that went live and were then lost | 0 | 5 (LOX-245, 246, 250, 251, 289) | Worse |
| Brandon's average days to resolve, all tickets | 7.4 | 5.8 | Looks better |
| The same average without the cosmetic tickets | 4.9 | 7.3 | Worse |
| Brandon's average days, severity 2 only | 1.9 | 4.8 | Worse |
| Bugs first reported, severity 1 to 3 | 55 | 97 | More work came in |
| Fixes live, severity 1 to 3 | 50 | 83 (79 confirmed) | They are fixing more |
| Why his average fell: 32 of the 133 tickets were cosmetic, and most were closed within a day or two. In the first quarter cosmetic tickets took 23 days on average. Leave them out of both quarters and his own average goes up. |   |   |   |
| Server errors tied to a reported bug, per 1,000 transactions |   |   |   |
| Month | Errors | Transactions | Per 1,000 |
| March | 411 | 7034 | 58.4305 |
| April | 608 | 7042 | 86.3391 |
| May | 477 | 6878 | 69.3516 |
| June | 275 | 7027 | 39.1348 |
| This is the one sign of improvement: the errors monitoring can see were down by June. It misses bugs that leave no error code, LOX-251 and LOX-246 among them. We count SYNC-W09 here because it is LOX-242 under another name. |   |   |   |
| First quarter credit: by the same rules severity 1 was exactly 80.0% and severity 2 was 80.8%, which would be 5% each, or \$3,150. We were not asked to check that quarter and do not know whether it was settled. |   |   |   |

**Sheet: Phones**

| Driver phones |   |   |   |   |   |
|---|---|---|---|---|---|
| From Live Oak's phone manager, July 5 and 6. The current app is 5.5.0, published June 10. The nursing home crash is fixed from 5.4.1 on. |   |   |   |   |   |
| Assigned to | Phone | Model | App version | Automatic updates | What to do |
| Truck 4 | LOH-PH-034 | Moto G Power | 5.4.0 | off | Update first: this version still crashes on stops with more than 12 items |
| Truck 9 | LOH-PH-039 | Samsung A15 | 5.4.0 | off | Update first: this version still crashes on stops with more than 12 items |
| Truck 12 | LOH-PH-042 | Samsung A14 | 5.3.0 | off | Update first: this version still crashes on stops with more than 12 items |
| Hinesville 3 | LOH-PH-045 | Samsung A15 | 5.4.0 | off | Update first: this version still crashes on stops with more than 12 items |
| Hinesville 6 | LOH-PH-048 | Samsung A15 | 5.4.0 | off | Update first: this version still crashes on stops with more than 12 items |
| Spare 1 | LOH-PH-051 | Samsung A15 | 5.3.0 | off | Update first: this version still crashes on stops with more than 12 items |
| Spare 3 | LOH-PH-053 | Samsung A14 | 5.4.0 | off | Update first: this version still crashes on stops with more than 12 items |
| Truck 6 | LOH-PH-036 | Samsung A14 | 5.4.1 | off | Update: behind, but no longer crashes |
| Hinesville 2 | LOH-PH-044 | Samsung A14 | 5.4.1 | off | Update: behind, but no longer crashes |
| Hinesville 8 | LOH-PH-050 | Samsung A14 | 5.4.1 | off | Update: behind, but no longer crashes |
| Truck 1 | LOH-PH-031 | Samsung A14 | 5.5.0 | on | Up to date |
| Truck 2 | LOH-PH-032 | Samsung A14 | 5.5.0 | on | Up to date |
| Truck 3 | LOH-PH-033 | Moto G Power | 5.5.0 | on | Up to date |
| Truck 5 | LOH-PH-035 | Samsung A14 | 5.5.0 | on | Up to date |
| Truck 7 | LOH-PH-037 | Samsung A15 | 5.5.0 | on | Up to date |
| Truck 8 | LOH-PH-038 | Moto G Power | 5.5.0 | on | Up to date |
| Truck 10 | LOH-PH-040 | Samsung A15 | 5.5.0 | on | Up to date |
| Truck 11 | LOH-PH-041 | Samsung A15 | 5.5.0 | on | Up to date |
| Hinesville 1 | LOH-PH-043 | Samsung A15 | 5.5.0 | on | Up to date |
| Hinesville 4 | LOH-PH-046 | Samsung A15 | 5.5.0 | on | Up to date |
| Hinesville 5 | LOH-PH-047 | Samsung A15 | 5.5.0 | on | Up to date |
| Hinesville 7 | LOH-PH-049 | Samsung A14 | 5.5.0 | on | Up to date |
| Spare 2 | LOH-PH-052 | Samsung A14 | 5.5.0 | on | Up to date |
| Spare 4 | LOH-PH-054 | Samsung A14 | 5.5.0 | on | Up to date |

**Sheet: How we counted**

| How we counted |   |   |
|---|---|---|
| Point | What we did | Agreement |
| What counts as fixed | The fix is in the version users have, and we have confirmed it works. The status in the tracker does not decide it. | 2.2, 2.4, 2.5 |
| Is the fix really there | We traced every fix through Juniper Fork's source history and deployment log to see which versions contain it. That is how LOX-194, 245, 246, 250 and 251 turned up. | 1.2, 2.3 |
| Is it confirmed | A passing retest on a version that contains the fix. Where a bug came and went, or our retest was on the wrong version, we relied on monitoring if it had enough to show. If neither was enough, we left it unconfirmed. | 2.5 |
| Clock | Severity 1: 24 hours, day and night. Severity 2 and 3: 50 and 200 hours counted 8 am to 6 pm Eastern, Monday to Friday, less the Exhibit A holidays (Good Friday, Memorial Day and Juneteenth fell in the quarter). | 2.6, 3.1, 4.1 |
| Start and stop | From the first report of the bug, on any ticket, to the time the fix reached users. Server times are from the deployment log; driver app times are when it was published. | 2.3, 4.1, 4.3 |
| Severity | The one first reported, unless Deborah agreed in writing. She agreed to LOX-203, 209 and 280. She refused LOX-221. There is nothing from her on LOX-186, 256, 278, 301 or 310. | 3.2 |
| Waiting on Live Oak | Taken out only between the question and the answer in the tracker, and only where Live Oak alone had the information: LOX-192, 229, 238 and 300. Not LOX-182, which was waiting on the map supplier. | 4.2 |
| Fixes that came undone | Treated as never fixed, with the clock running from the first report until it was fixed again. | 4.4 |
| Same bug, several tickets | One bug. We accepted Juniper Fork's seven duplicates and added two: LOX-188 with 223, and LOX-285 with 250. Both pairs share an error code and a description. | 4.3 |
| Which quarter | The quarter the target time falls in, whenever it was closed. | 5.2 |
| What we have not proved | LOX-251 and LOX-246 are counted as not fixed because the fix is missing from the source of every version since May 19. Neither leaves an error code, nobody has reported either one again in the records we have, and we have not rerun them on 26.26.1 yet. LOX-245 and LOX-250 were lost the same way, … | 4.4 |
| Records used | Tracker, source history, deployment log, monitoring (from March 1), our retest log, the phone list, the agreement, the Q2 report and the emails, pulled July 6. Tracker times were changed from UTC and deployment times from Mountain to Eastern. |   |
| Not listed | The 14 requests for new features. They are not bugs under the agreement. | 2.1 |

**Sheet: Q1 bugs**

| First quarter bugs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fixed before April 1 and not counted in the second quarter. Used for the comparison on the Getting better tab. Monitoring records only start March 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | What was reported | Our decision | On time? | Why | What happens next | Severity we count | Severity on the ticket today | First reported | Target time | Fix reached users | Hours used | Hours allowed | Waiting hours taken out | Version with the fix | Our retests |
| LOX-101 | Average delivery time report includes lunch | Fixed | On time | Live January 20, using 98 of 200 working hours. We retested it January 21 and it held. |   | 3 | 3 | 2026-01-06 09:53 | 2026-02-04 09:53 | 2026-01-20 20:54 | 98.1 | 200 |   | 26.04.0 | Jan 6, 1.9: before the fix, failed 3 of 3 (R501)<br>Jan 21, 26.04.0: after, failed 0 of 3 (R519) |
| LOX-102 | Claim export drops the ordering physician ID | Fixed | On time | Live January 13, using 43 of 50 working hours. We retested it January 14 and it held. |   | 2 | 2 | 2026-01-07 15:04 | 2026-01-14 15:04 | 2026-01-13 21:23 | 42.9 | 50 |   | 26.03.0 | Jan 7, 26.02.0: before the fix, failed 3 of 3 (R502)<br>Jan 14, 26.03.0: after, failed 0 of 4 (R509) |
| LOX-103 | Patient notes field loses line breaks | Fixed | On time | Live January 13, using 34 of 200 working hours. We retested it January 14 and it held. |   | 3 | 3 | 2026-01-08 13:50 | 2026-02-06 13:50 | 2026-01-13 21:23 | 34.2 | 200 |   | 26.03.0 | Jan 8, 26.02.0: before the fix, failed 2 of 2 (R503)<br>Jan 14, 26.03.0: after, failed 0 of 3 (R507) |
| LOX-104 | Portal delivery request does not create an order | Fixed | On time | Live January 13, using 31 of 50 working hours. We retested it January 14 and it held. |   | 2 | 2 | 2026-01-08 16:56 | 2026-01-15 16:56 | 2026-01-13 21:23 | 31.1 | 50 |   | 26.03.0 | Jan 8, 26.02.0: before the fix, failed 3 of 3 (R504)<br>Jan 14, 26.03.0: after, failed 0 of 4 (R506) |
| LOX-105 | Portal footer says 2025 | Fix live, not confirmed | No target | Cosmetic, so no target. Live February 10. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-01-09 15:37 |   | 2026-02-10 21:23 |   |   |   | 26.07.0 | None |
| LOX-107 | Audit list shows user number instead of name | Fixed | On time | Live January 20, using 52 of 200 working hours. We retested it January 20 and it held. |   | 3 | 3 | 2026-01-12 15:41 | 2026-02-10 15:41 | 2026-01-20 20:54 | 52.3 | 200 |   | 26.04.0 | Jan 12, 26.02.0: before the fix, failed 3 of 3 (R505)<br>Jan 20, 26.04.0: after, failed 0 of 3 (R514) |
| LOX-108 | Tooltip covers the first row of the board | Fix live, not confirmed | No target | Cosmetic, so no target. Live February 10. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-01-13 10:00 |   | 2026-02-10 21:23 |   |   |   | 26.07.0 | None |
| LOX-109 | Returned equipment stays on rent | Fixed | On time | Live January 20, using 35 of 50 working hours. We retested it January 21 and it held. |   | 2 | 2 | 2026-01-14 12:37 | 2026-01-22 12:37 | 2026-01-20 20:54 | 35.4 | 50 |   | 26.04.0 | Jan 14, 26.03.0: before the fix, failed 3 of 3 (R508)<br>Jan 21, 26.04.0: after, failed 0 of 3 (R516) |
| LOX-110 | Monthly rental report totals do not include the last day | Fixed | On time | Live January 27, using 82 of 200 working hours. We retested it January 27 and it held. |   | 3 | 3 | 2026-01-14 15:58 | 2026-02-12 15:58 | 2026-01-27 21:14 | 82 | 200 |   | 26.05.0 | Jan 14, 26.03.0: before the fix, failed 2 of 2 (R510)<br>Jan 27, 26.05.0: after, failed 0 of 3 (R525) |
| LOX-111 | Equipment age shows in days only | Fixed | Late | Live February 24. It took 279 hours against 200 working hours. We retested it February 24 and it held. |   | 3 | 3 | 2026-01-15 09:08 | 2026-02-13 09:08 | 2026-02-24 20:53 | 278.9 | 200 |   | 26.09.0 | Jan 15, 26.03.0: before the fix, failed 5 of 5 (R511)<br>Feb 24, 26.09.0: after, failed 0 of 3 (R561) |
| LOX-112 | Oxygen concentrator hours not saved at check | Fixed | Late | Live January 27. It took 75 hours against 50 working hours. We retested it January 28 and it held. |   | 2 | 2 | 2026-01-15 12:51 | 2026-01-23 12:51 | 2026-01-27 21:14 | 75.2 | 50 |   | 26.05.0 | Jan 15, 26.03.0: before the fix, failed 2 of 2 (R512)<br>Jan 28, 26.05.0: after, failed 0 of 3 (R528) |
| LOX-113 | Signed delivery form saves under yesterday's date | Fixed | On time | Live January 20, using 15 of 50 working hours. We retested it January 21 and it held. |   | 2 | 2 | 2026-01-16 12:56 | 2026-01-26 12:56 | 2026-01-20 20:54 | 15.1 | 50 |   | 26.04.0 | Jan 16, 26.03.0: before the fix, failed 3 of 3 (R513)<br>Jan 21, 26.04.0: after, failed 0 of 3 (R517) |
| LOX-114 | Session ends without warning during data entry | Fixed | On time | Live February 3, using 104 of 200 working hours. We retested it February 4 and it held. |   | 3 | 3 | 2026-01-20 14:06 | 2026-02-17 14:06 | 2026-02-03 21:20 | 103.9 | 200 |   | 26.06.0 | Jan 20, 26.03.0: before the fix, failed 5 of 5 (R515)<br>Feb 4, 26.06.0: after, failed 0 of 4 (R532) |
| LOX-115 | Cannot close the day when one stop is refused | Fixed | On time | Live January 22, using 15 of 50 working hours. We retested it January 23 and it held. |   | 2 | 2 | 2026-01-21 12:06 | 2026-01-28 12:06 | 2026-01-22 17:20 | 15.2 | 50 |   | 26.04.1 | Jan 21, 26.04.0: before the fix, failed 3 of 3 (R518)<br>Jan 23, 26.04.1: after, failed 0 of 3 (R524) |
| LOX-116 | Phone icon next to fax number | Fix live, not confirmed | No target | Cosmetic, so no target. Live February 17. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-01-21 15:50 |   | 2026-02-17 21:15 |   |   |   | 26.08.0 | None |
| LOX-117 | Drivers cannot sign in, "account not active" on every phone | Fixed | On time | Live January 22, using 9.2 of 24 hours, day and night. We retested it January 23 and it held. |   | 1 | 1 | 2026-01-22 08:05 | 2026-01-23 08:05 | 2026-01-22 17:20 | 9.2 | 24 |   | 26.04.1 | Jan 22, 26.04.0: before the fix, failed 2 of 2 (R520)<br>Jan 23, 26.04.1: after, failed 0 of 3 (R522) |
| LOX-118 | Night shift cannot see orders created after midnight | Fixed | On time | Live January 27, using 31 of 50 working hours. We retested it January 28 and it held. |   | 2 | 2 | 2026-01-22 16:50 | 2026-01-29 16:50 | 2026-01-27 21:14 | 31.2 | 50 |   | 26.05.0 | Jan 22, 26.04.0: before the fix, failed 3 of 3 (R521)<br>Jan 28, 26.05.0: after, failed 0 of 3 (R527) |
| LOX-119 | Returned tank reason cannot be left blank | Fixed | On time | Live February 3, using 75 of 200 working hours. We retested it February 4 and it held. |   | 3 | 3 | 2026-01-23 13:04 | 2026-02-20 13:04 | 2026-02-03 21:20 | 74.9 | 200 |   | 26.06.0 | Jan 23, 26.04.1: before the fix, failed 2 of 2 (R523)<br>Feb 4, 26.06.0: after, failed 0 of 3 (R533) |
| LOX-121 | Facility orders cannot be filtered by floor | Fixed | On time | Live February 10, using 99 of 200 working hours. We retested it February 11 and it held. |   | 3 | 3 | 2026-01-28 08:53 | 2026-02-25 08:53 | 2026-02-10 21:23 | 99.1 | 200 |   | 26.07.0 | Jan 28, 26.05.0: before the fix, failed 3 of 3 (R526)<br>Feb 11, 26.07.0: after, failed 0 of 5 (R545) |
| LOX-122 | Prescription expiry warning does not show on renewals | Fixed | On time | Live February 3, using 42 of 50 working hours. We retested it February 4 and it held. |   | 2 | 2 | 2026-01-28 16:14 | 2026-02-04 16:14 | 2026-02-03 21:20 | 41.8 | 50 |   | 26.06.0 | Jan 28, 26.05.0: before the fix, failed 2 of 2 (R529)<br>Feb 4, 26.06.0: after, failed 0 of 3 (R534) |
| LOX-123 | Logo stretched on login page | Fix live, not confirmed | No target | Cosmetic, so no target. Live March 3. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-01-29 14:57 |   | 2026-03-03 20:57 |   |   |   | 26.10.0 | None |
| LOX-124 | Standing order end date ignored | Fixed | On time | Live February 3, using 27 of 50 working hours. We retested it February 4 and it held. |   | 2 | 2 | 2026-01-30 11:14 | 2026-02-06 11:14 | 2026-02-03 21:20 | 26.8 | 50 |   | 26.06.0 | Jan 30, 26.05.0: before the fix, failed 3 of 3 (R530)<br>Feb 4, 26.06.0: after, failed 0 of 3 (R535) |
| LOX-125 | Board colors reset after refresh | Fixed | On time | Live February 10, using 65 of 200 working hours. We retested it February 10 and it held. |   | 3 | 3 | 2026-02-02 13:14 | 2026-03-02 13:14 | 2026-02-10 21:23 | 64.8 | 200 |   | 26.07.0 | Feb 2, 26.05.0: before the fix, failed 3 of 3 (R531)<br>Feb 10, 26.07.0: after, failed 0 of 3 (R542) |
| LOX-126 | Date shown as 1/7/26 and 01/07/2026 on one page | Fixed | No target | Cosmetic, so no target. Live March 3. We retested it March 3 and it held. |   | 4 | 4 | 2026-02-03 11:17 |   | 2026-03-03 20:57 |   |   |   | 26.10.0 | Mar 3, 26.10.0: after, failed 0 of 1 (R573) |
| LOX-127 | Ticket shows mask size blank for CPAP orders | Fixed | On time | Live February 10, using 44 of 50 working hours. We retested it February 10 and it held. |   | 2 | 2 | 2026-02-04 14:29 | 2026-02-11 14:29 | 2026-02-10 21:23 | 43.5 | 50 |   | 26.07.0 | Feb 4, 26.06.0: before the fix, failed 3 of 3 (R536)<br>Feb 10, 26.07.0: after, failed 0 of 3 (R541) |
| LOX-128 | Full tanks counted as empty after a cancelled stop | Fixed | Late | Live February 17. It took 86 hours against 50 working hours. We retested it February 17 and it held. |   | 2 | 2 | 2026-02-05 11:40 | 2026-02-12 11:40 | 2026-02-17 21:15 | 86.3 | 50 |   | 26.08.0 | Feb 5, 26.06.0: before the fix, failed 5 of 5 (R537)<br>Feb 17, 26.08.0: after, failed 0 of 4 (R553) |
| LOX-129 | Map zoom jumps out when a stop is clicked | Fixed | On time | Live February 17, using 84 of 200 working hours. We retested it February 17 and it held. |   | 3 | 3 | 2026-02-05 13:48 | 2026-03-05 13:48 | 2026-02-17 21:15 | 84.2 | 200 |   | 26.08.0 | Feb 5, 26.06.0: before the fix, failed 3 of 3 (R538)<br>Feb 17, 26.08.0: after, failed 0 of 5 (R554) |
| LOX-131 | Board filter for Hinesville hides unassigned stops | Fixed | On time | Live February 10, using 21 of 50 working hours. We retested it February 10 and it held. |   | 2 | 2 | 2026-02-06 16:37 | 2026-02-13 16:37 | 2026-02-10 21:23 | 21.4 | 50 |   | 26.07.0 | Feb 6, 26.06.0: before the fix, failed 3 of 3 (R539)<br>Feb 10, 26.07.0: after, failed 0 of 5 (R544) |
| LOX-132 | Tank size filter shows sizes we do not carry | Fixed | On time | Live February 24, using 117 of 200 working hours. We retested it February 25 and it held. |   | 3 | 3 | 2026-02-09 10:37 | 2026-03-09 10:37 | 2026-02-24 20:53 | 117.4 | 200 |   | 26.09.0 | Feb 9, 26.06.0: before the fix, failed 2 of 2 (R540)<br>Feb 25, 26.09.0: after, failed 0 of 3 (R565) |
| LOX-133 | Facility orders split into one order per bed | Fixed | On time | Live February 12, using 24 of 50 working hours. We retested it February 13 and it held. |   | 2 | 2 | 2026-02-10 12:28 | 2026-02-17 12:28 | 2026-02-12 16:10 | 23.7 | 50 |   | 26.07.1 | Feb 10, 26.06.0: before the fix, failed 5 of 5 (R543)<br>Feb 13, 26.07.1: after, failed 0 of 3 (R551) |
| LOX-134 | Reminder text uses the legal name, not the preferred name | Fixed | Late | Live March 24. It took 284 hours against 200 working hours. We retested it March 24 and it held. |   | 3 | 3 | 2026-02-11 13:56 | 2026-03-11 13:56 | 2026-03-24 20:49 | 284.1 | 200 |   | 26.13.0 | Feb 11, 26.07.0: before the fix, failed 2 of 2 (R546)<br>Mar 24, 26.13.0: after, failed 0 of 3 (R597) |
| LOX-135 | Hover text says 'Click me' | Fix live, not confirmed | No target | Cosmetic, so no target. Live March 10. We have not checked it ourselves. | Ogeechee: quick look to confirm. | 4 | 4 | 2026-02-11 15:34 |   | 2026-03-10 21:04 |   |   |   | 26.11.0 | None |
| LOX-136 | Cylinder scan-out rejects every serial number | Fixed | On time | Live February 12, using 8.5 of 24 hours, day and night. We retested it February 13 and it held. |   | 1 | 1 | 2026-02-12 07:40 | 2026-02-13 07:40 | 2026-02-12 16:10 | 8.5 | 24 |   | 26.07.1 | Feb 12, 26.07.0: before the fix, failed 3 of 3 (R547)<br>Feb 13, 26.07.1: after, failed 0 of 3 (R549) |
| LOX-137 | Humidifier bottles not deducted from truck stock | Fixed | On time | Live February 17, using 33 of 50 working hours. We retested it February 18 and it held. |   | 2 | 2 | 2026-02-12 14:54 | 2026-02-19 14:54 | 2026-02-17 21:15 | 33.1 | 50 |   | 26.08.0 | Feb 12, 26.07.0: before the fix, failed 3 of 3 (R548)<br>Feb 18, 26.08.0: after, failed 0 of 4 (R557) |
| LOX-138 | Cannot tab from quantity to item field | Fixed | On time | Live February 24, using 73 of 200 working hours. We retested it February 24 and it held. |   | 3 | 3 | 2026-02-13 14:58 | 2026-03-13 14:58 | 2026-02-24 20:53 | 73 | 200 |   | 26.09.0 | Feb 13, 26.07.1: before the fix, failed 3 of 3 (R550)<br>Feb 24, 26.09.0: after, failed 0 of 3 (R562) |
| LOX-139 | Patient merge deletes the older delivery history | Fixed | Late | Live February 24. It took 63 hours against 50 working hours. We retested it February 24 and it held. |   | 2 | 2 | 2026-02-16 14:59 | 2026-02-23 14:59 | 2026-02-24 20:53 | 63 | 50 |   | 26.09.0 | Feb 16, 26.07.1: before the fix, failed 5 of 5 (R552)<br>Feb 24, 26.09.0: after, failed 0 of 4 (R563) |
| LOX-141 | Saved report filters disappear after logout | Fixed | On time | Live March 3, using 100 of 200 working hours. We retested it March 4 and it held. |   | 3 | 3 | 2026-02-18 08:24 | 2026-03-19 08:24 | 2026-03-03 20:57 | 99.6 | 200 |   | 26.10.0 | Feb 18, 26.08.0: before the fix, failed 3 of 3 (R555)<br>Mar 4, 26.10.0: after, failed 0 of 4 (R574) |
| LOX-142 | Driver change during the day loses completed stops | Fixed | On time | Live February 24, using 46 of 50 working hours. We retested it February 24 and it held. |   | 2 | 2 | 2026-02-18 12:02 | 2026-02-25 12:02 | 2026-02-24 20:53 | 46 | 50 |   | 26.09.0 | Feb 18, 26.08.0: before the fix, failed 3 of 3 (R556)<br>Feb 24, 26.09.0: after, failed 0 of 3 (R560) |
| LOX-143 | 'Are you sure' box has no title | Fixed | No target | Cosmetic, so no target. Live March 17. We retested it March 18 and it held. |   | 4 | 4 | 2026-02-19 16:49 |   | 2026-03-17 21:16 |   |   |   | 26.12.0 | Mar 18, 26.12.0: after, failed 0 of 1 (R589) |
| LOX-144 | Low stock email repeats every hour | Fixed | On time | Live March 10, using 129 of 200 working hours. We retested it March 10 and it held. |   | 3 | 3 | 2026-02-20 09:05 | 2026-03-23 09:05 | 2026-03-10 21:04 | 128.9 | 200 |   | 26.11.0 | Feb 20, 26.08.0: before the fix, failed 5 of 5 (R558)<br>Mar 10, 26.11.0: after, failed 0 of 3 (R579) |
| LOX-145 | Claims export repeats the batch number | Fixed | On time | Live February 24, using 26 of 50 working hours. We retested it February 25 and it held. |   | 2 | 2 | 2026-02-20 12:29 | 2026-02-27 12:29 | 2026-02-24 20:53 | 25.5 | 50 |   | 26.09.0 | Feb 20, 26.08.0: before the fix, failed 3 of 3 (R559)<br>Feb 25, 26.09.0: after, failed 0 of 3 (R566) |
| LOX-146 | Version number missing from About box | Fixed | No target | Cosmetic, so no target. Live March 24. We retested it March 25 and it held. |   | 4 | 4 | 2026-02-24 12:19 |   | 2026-03-24 20:49 |   |   |   | 26.13.0 | Mar 25, 26.13.0: after, failed 0 of 1 (R598) |
| LOX-147 | Loaner equipment billed as a sale | Fixed | On time | Live March 3, using 47 of 50 working hours. We retested it March 3 and it held. |   | 2 | 2 | 2026-02-25 11:17 | 2026-03-04 11:17 | 2026-03-03 20:57 | 46.7 | 50 |   | 26.10.0 | Feb 25, 26.09.0: before the fix, failed 2 of 2 (R564)<br>Mar 3, 26.10.0: after, failed 0 of 3 (R571) |
| LOX-148 | Dispatch board will not load for anyone after morning login | Fixed | On time | Live February 26, using 22 of 24 hours, day and night. We retested it February 27 and it held. |   | 1 | 1 | 2026-02-25 17:25 | 2026-02-26 17:25 | 2026-02-26 15:35 | 22.2 | 24 |   | 26.09.1 | Feb 25, 26.09.0: before the fix, failed 2 of 2 (R567)<br>Feb 27, 26.09.1: after, failed 0 of 3 (R570) |
| LOX-149 | New user email has last year's phone number for help desk | Fixed | On time | Live March 10, using 90 of 200 working hours. We retested it March 11 and it held. |   | 3 | 3 | 2026-02-26 08:05 | 2026-03-27 08:05 | 2026-03-10 21:04 | 89.9 | 200 |   | 26.11.0 | Feb 26, 26.09.0: before the fix, failed 3 of 3 (R568)<br>Mar 11, 26.11.0: after, failed 0 of 5 (R583) |
| LOX-150 | Board drops stops with an apostrophe in the name | Fixed | On time | Live March 3, using 34 of 50 working hours. We retested it March 3 and it held. |   | 2 | 2 | 2026-02-26 13:36 | 2026-03-05 13:36 | 2026-03-03 20:57 | 34.4 | 50 |   | 26.10.0 | Feb 26, 26.09.0: before the fix, failed 3 of 3 (R569)<br>Mar 3, 26.10.0: after, failed 0 of 5 (R572) |
| LOX-152 | Two dispatchers editing one route, second save wins | Fixed | On time | Live March 10, using 46 of 50 working hours. We retested it March 10 and it held. |   | 2 | 2 | 2026-03-04 11:39 | 2026-03-11 11:39 | 2026-03-10 21:04 | 46.4 | 50 |   | 26.11.0 | Mar 4, 26.10.0: before the fix, failed 3 of 3 (R575)<br>Mar 10, 26.11.0: after, failed 0 of 3 (R578) |
| LOX-153 | New orders stop saving, save button just greys out | Fixed | Late | Reported March 5, live March 10: over five days against 24 hours. |   | 1 | 1 | 2026-03-05 13:10 | 2026-03-06 13:10 | 2026-03-10 21:04 | 126.9 | 24 |   | 26.11.0 | Mar 5, 26.10.0: before the fix, failed 3 of 3 (R576)<br>Mar 10, 26.11.0: after, failed 0 of 5 (R581) |
| LOX-154 | Delivery window text sends in 24-hour time without the date | Fixed | On time | Live March 10, using 23 of 50 working hours. We retested it March 10 and it held. |   | 2 | 2 | 2026-03-06 15:11 | 2026-03-13 15:11 | 2026-03-10 21:04 | 22.8 | 50 |   | 26.11.0 | Mar 6, 26.10.0: before the fix, failed 2 of 2 (R577)<br>Mar 10, 26.11.0: after, failed 0 of 3 (R580) |
| LOX-157 | Password reset email never arrives for portal users | Fixed | On time | Live March 17, using 34 of 50 working hours. We retested it March 18 and it held. |   | 2 | 2 | 2026-03-11 14:12 | 2026-03-19 14:12 | 2026-03-17 21:16 | 33.8 | 50 |   | 26.12.0 | Mar 11, 26.11.0: before the fix, failed 3 of 3 (R584)<br>Mar 18, 26.12.0: after, failed 0 of 3 (R588) |
| LOX-160 | Phone number change does not reach the driver ticket | Fixed | Late | Live March 24. It took 75 hours against 50 working hours. We retested it March 25 and it held. |   | 2 | 2 | 2026-03-12 13:19 | 2026-03-20 13:19 | 2026-03-24 20:49 | 74.7 | 50 |   | 26.13.0 | Mar 12, 26.11.0: before the fix, failed 2 of 2 (R586)<br>Mar 25, 26.13.0: after, failed 0 of 3 (R600) |
| LOX-161 | Refused delivery still reduces patient's on-hand count | Fixed | On time | Live March 17, using 16 of 50 working hours. We retested it March 18 and it held. |   | 2 | 2 | 2026-03-13 11:51 | 2026-03-23 11:51 | 2026-03-17 21:16 | 16.1 | 50 |   | 26.12.0 | Mar 13, 26.11.0: before the fix, failed 2 of 2 (R587)<br>Mar 18, 26.12.0: after, failed 0 of 5 (R591) |
| LOX-163 | Portal shows another patient's delivery date after back button | Fixed | On time | Live March 24, using 44 of 50 working hours. We retested it March 25 and it held. |   | 2 | 2 | 2026-03-18 13:40 | 2026-03-25 13:40 | 2026-03-24 20:49 | 44.3 | 50 |   | 26.13.0 | Mar 18, 26.12.0: before the fix, failed 3 of 3 (R592)<br>Mar 25, 26.13.0: after, failed 0 of 5 (R599) |
| LOX-164 | Every route shows yesterday's stops | Fixed | On time | Live March 19, using 11 of 24 hours, day and night. We retested it March 20 and it held. |   | 1 | 1 | 2026-03-19 07:55 | 2026-03-20 07:55 | 2026-03-19 18:40 | 10.8 | 24 |   | 26.12.1 | Mar 19, 26.12.0: before the fix, failed 3 of 3 (R593)<br>Mar 20, 26.12.1: after, failed 0 of 3 (R595) |
| LOX-165 | Billing hold does not stop the delivery | Fixed | Late | Live March 31. It took 86 hours against 50 working hours. We retested it March 31 and it held. |   | 2 | 2 | 2026-03-19 11:47 | 2026-03-26 11:47 | 2026-03-31 21:10 | 86.2 | 50 |   | 26.14.0 | Mar 19, 26.12.0: before the fix, failed 3 of 3 (R594)<br>Mar 31, 26.14.0: after, failed 0 of 4 (R606) |

… (more columns in the original file)

## StopLine Q2 2026 memo for Harold.docx

[Open the file](output/StopLine%20Q2%202026%20memo%20for%20Harold.docx) · Word document, 40 KB

**To:** Harold Goldberg, Treasurer **Copy:** Deborah Ramos **From:** Ogeechee Test Works **Date:** July 7, 2026

Live Oak should **not release the \$24,000** yet, and is due a **credit of \$8,820** on the second quarter support fee. By the agreement's rules Juniper Fork fixed 57 of 89 bugs on time. That is 64 percent, not the 97 percent in Brandon Snyder's report. They are not getting better. Your reply to him is due by **July 17**, 15 days after his report.

| **One thing cannot wait for the 14th.** Driver tickets may again be printing oxygen flow wrong: an order for 2.5 liters a minute prints as 2 (LOX-251). It was fixed on May 13, but Juniper Fork's own records show the fix was left out of the May 19 update and every one since. We have not yet rerun the test on the current version. Until this is settled, every patient on a half-liter flow should be checked against the Orders screen, which shows the right number. |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### What was fixed, and how much of it on time

During the quarter 140 bugs were open at one time or another. By June 30, 94 were fixed and confirmed, 25 were not fixed, and 21 had a fix in use that we have not confirmed, 17 of them cosmetic. The agreement scores on-time work for each severity separately, using the bugs whose deadline fell in the quarter.

| **Severity**                                                | **Bugs due** | **On time** | **Percent** | **Credit rate** | **Credit**  |
|-------------------------------------------------------------|--------------|-------------|-------------|-----------------|-------------|
| 1 Patient safety at risk, or dispatch or orders cannot work | 8            | 5           | 62.5%       | 10%             | \$3,150     |
| 2 A main function fails, with no reasonable way around it   | 50           | 27          | 54.0%       | 15%             | \$4,725     |
| 3 Part of a function fails, or there is a way around it     | 31           | 25          | 80.6%       | 3%              | \$945       |
| **Total**                                                   | **89**       | **57**      | **64.0%**   | **28%**         | **\$8,820** |

The credit comes off the \$31,500 fee, leaving \$22,680. Four more bugs are left out because our own retests do not yet settle them. The credit is the same however those turn out.

#### From Brandon's 97 percent to our 64 percent

| **Step**                                                                          | **Bugs** | **On time** |
|-----------------------------------------------------------------------------------|----------|-------------|
| Brandon's report                                                                  | 133      | 129         |
| Take out 32 cosmetic bugs, which have no deadline                                 | 101      | 97          |
| Take out 10 tickets that repeat another ticket or were not bugs                   | 91       | 88          |
| Move 7 that were not due until July to next quarter                               | 84       | 81          |
| Add 9 that were due this quarter and are not in his count; 4 of them were on time | 93       | 85          |
| Set aside 4 that we still have to confirm                                         | 89       | 81          |
| Nine he shows as finished are not fixed                                           | 89       | 72          |
| **Sixteen he shows as on time were late, and one he shows as late was on time**   | **89**   | **57**      |

The sixteen are late because of how the clock runs. Five were marked done in time but reached your staff too late. Three were pulled or lost and had to be put back. Three had been moved to a lower severity without Deborah's agreement. Three had the clock paused, or counted in office hours only, when the agreement does not allow it. Two had been reported earlier on another ticket.

#### The \$24,000

Brandon's wording says every severity 1 and 2 bug reported by May 31 has been resolved. Eight have not, and a ninth we cannot yet confirm. His email mentions only one of the nine, LOX-254. Signing would also accept his report, which shows no credit due. The money stays held until at least September 30, the next test date.

| **Ticket** | **What happens**                                                        | **Where it stands**                       |
|------------|-------------------------------------------------------------------------|-------------------------------------------|
| LOX-251    | Half-liter oxygen flow prints wrong on driver tickets                   | Fixed May 13, lost in the May 19 update   |
| LOX-246    | Backup tank line drops off when a route is optimized                    | Fixed May 15, lost in the May 19 update   |
| LOX-194    | Lot search misses tanks swapped in the field, which matters in a recall | Change written in April, never put in     |
| LOX-242    | Some stops never reach the dispatch board                               | Only the error message was removed        |
| LOX-202    | Signatures lost when the phone signal is weak, so no billing            | Still failing on every version of the app |
| LOX-289    | Stops cancelled the same day stay on the driver's phone                 | Fixed June 2, taken out again June 3      |
| LOX-278    | Hospice patients still get standing deliveries                          | Open                                      |
| LOX-254    | Rental end date moves out a month each time the order is opened         | Open; a workaround is not a fix           |
| LOX-183    | An order now and then saves with the wrong truck                        | Fix in use; we must retest it properly    |

#### Are they getting better?

No. Scored by the same rules, the second quarter was worse than the first at every severity.

|                                                              | **First quarter** | **Second quarter** |
|--------------------------------------------------------------|-------------------|--------------------|
| Severity 1 fixed on time                                     | 4 of 5 (80.0%)    | 5 of 8 (62.5%)     |
| Severity 2 fixed on time                                     | 21 of 26 (80.8%)  | 27 of 50 (54.0%)   |
| Severity 3 fixed on time                                     | 14 of 16 (87.5%)  | 25 of 31 (80.6%)   |
| Bugs due in the quarter and still not fixed at the end of it | 0                 | 14                 |
| Fixes that went in and were later lost                       | 0                 | 5                  |
| Brandon's average days to resolve, as he reports it          | 7.4               | 5.8                |
| The same average without cosmetic bugs                       | 4.9               | 7.3                |

Brandon's average looks better only because his team cleared 32 cosmetic bugs quickly. In fairness, Juniper Fork had far more to do, with 97 new bugs above cosmetic against 55, and it put in more fixes, 83 against 50. The errors its servers record were also down by a third between March and June.

#### The nursing home crash

Henry is right that it still happens, but the current driver app fixes it: no crashes in 5,073 stops opened on the fixed versions. Truck 9 is on an older one. Ten of Live Oak's 24 phones are behind, seven of them on versions that still crash, and all ten have automatic updates turned off. The agreement makes keeping them current Live Oak's job.

#### What needs doing

| **Who**      | **What**                                                                                                                                                                                                       | **By**        |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Live Oak     | Check every half-liter patient against the Orders screen, back to deliveries on May 19.                                                                                                                        | July 7        |
| Juniper Fork | Put back the oxygen flow and backup tank fixes, then the lot search change.                                                                                                                                    | July 9 update |
| Live Oak     | Update the ten phones, starting with the seven that crash.                                                                                                                                                     | July 10       |
| Live Oak     | Send Brandon our figures in place of his wording, claim the \$8,820, and ask for a date for each bug above.                                                                                                    | July 17       |
| Ogeechee     | Rerun the oxygen flow and backup tank tests now. Redo the four retests that did not settle the matter by July 14. We also passed LOX-194, 202 and 242 when we should not have, and are changing how we retest. | July 7 and 14 |
