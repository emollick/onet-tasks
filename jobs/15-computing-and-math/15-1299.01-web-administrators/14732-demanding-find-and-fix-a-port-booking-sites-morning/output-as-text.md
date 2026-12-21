# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0041274\_run\_sheet.docx

[Open the file](output/CHG0041274_run_sheet.docx) · Word document, 44 KB

**Change:** CHG0041274 **Window:** Thursday, September 24, 2026, 02:00 to 02:45 EDT **By:** Andre Payne **Systems:** lb01, web01, web02, web03

[TABLE]

| **Order**               | **Files that change** | **What changes**                                                                               |
|-------------------------|-----------------------|------------------------------------------------------------------------------------------------|
| **lb01**                | haproxy.cfg           | Retries only when a server cannot be reached. Health check moves from /health/full to /health. |
| **web03, web02, web01** | gatepass.conf         | Slot board cache works again. /api/slots/held is kept out of it.                               |
| **web03, web02, web01** | app.env               | Pool 20 to 10. Wait for a connection 30 s to 5 s. New 10 s statement limit. Keep-alive 65 s.   |
| **web03 only**          | chrony.conf           | ntp1 and ntp2 in place of the old time server.                                                 |

#### Before the window: Wednesday, in working hours

None of this changes anything that is live. All commands in this sheet run as root on the server named.

[TABLE]

#### In the window

[TABLE]

##### 3. web03, 02:08 to 02:16

[TABLE]

##### 4. web02, 02:16 to 02:22

[TABLE]

##### 5. web01, 02:22 to 02:28

**If it is already past 02:26, do not change web01.** Run only the drain command, leave it out of service on its old settings, and go to step 6. Left in service with the old settings, it could starve the kiosks at 6.

[TABLE]

##### 6. Check the whole thing, 02:28 to 02:37

[TABLE]

#### When to back out

| **What you see**                                                         | **What to do**                                                                               |
|--------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| **web03 clock will not come right**                                      | Leave web03 drained. Carry on with web02 and web01.                                          |
| **web03 fails at any other step**                                        | The files are suspect, not the server. **Full back-out.** Do not touch web02 or web01 first. |
| **web02 or web01 fails after web03 passed**                              | The server is suspect, not the files. Leave it drained and carry on with the others.         |
| **Two web servers have failed**                                          | **Full back-out.**                                                                           |
| **Any check in step 6 says so**                                          | **Full back-out.**                                                                           |
| **The portal is down for customers or the gate for more than 2 minutes** | **Full back-out**, then ring Tammy.                                                          |
| **It is 02:37 and step 6 is not clean**                                  | **Full back-out.** Do not keep looking for the cause.                                        |

#### Full back-out, about 8 minutes

[TABLE]

#### At 6 a.m. Thursday: look, do not touch

No changes are allowed from 05:30 to 07:00, and from 03:00 the peak freeze allows back-out only. If you want to back out after tonight, do it before 05:30 or after 07:00. Anything else needs Linda Munoz.

[TABLE]

After the freeze ends on October 1, delete /root/CHG0041274 on all four servers. Those copies hold live passwords.

## GatePass\_6am\_memo.docx

[Open the file](output/GatePass_6am_memo.docx) · Word document, 40 KB

**To:** Tammy Warren, Linda Munoz **From:** Web Administration **Date:** September 22, 2026

#### In short

**Slipway’s proposal: no.** We have not outgrown the setup. The same number of dispatchers, 92, signed in on each of the three Thursdays. On September 3 they made over 5,400 requests between 5:58 and 6:07 and none failed, on two servers. On September 17, with three servers, 77% of requests in those minutes failed.

The September 8 release broke the arrangement that kept 6 a.m. light on the database. Two of the changes we made afterwards then caused the double bookings, the kiosk failures and the repeat sign-ins. We can correct all of it with our own settings, at no cost, in Thursday’s 02:00 window. The first real proof will be 6 a.m. on Thursday.

#### What is causing each complaint

| **Complaint**                     | **Cause**                                                                                                                                                                                                                                                                                                                                                                         | **How we know**                                                                                                                                                                                                                                                                              | **Thursday’s fix**                                                             |
|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| **Slot board down at 6**          | Every open slot board asks for a new copy every 5 seconds. Our web servers used to keep each copy for 10 seconds and share it. Release 7.2 marks every request as unique, so nothing is shared and each one goes to the database, which is swamped. The front door (load balancer) tests each server by way of the database, so it then takes healthy servers out of service too. | On September 3, 76% of boards came from a shared copy. On the 10th and 17th, none did. Each board takes about 0.9 seconds of database work, so the database tops out near 530 a minute. On the 17th it was asked for up to 1,540, counting resends.                                          | Share the board again. Test each server on its own health, not the database’s. |
| **Gate kiosks lose the database** | The September 15 change let GatePass open up to 240 database connections. Only 145 are free once the kiosks and other systems have theirs.                                                                                                                                                                                                                                        | The database turned kiosks away 26 times between 5:58 and 6:06 on the 17th, because GatePass had taken every connection. The first kiosk ticket came the morning after the change.                                                                                                           | Cap GatePass at 120 connections.                                               |
| **Double bookings**               | Two causes. Since September 11 the front door resends any request that fails or is slow, including bookings, and both copies get saved. Also, the front door gives up after 20 seconds while GatePass carries on, so it can save a booking after telling the customer it failed. The customer then books again.                                                                   | The September 17 logs show 36 double bookings. In 13, one press of Book was saved two or three times. In the rest, the customer was shown an error first. On September 10, before the resending began, 96 bookings were saved after an error. On September 3, before the release, none were. | Stop resending bookings. Make GatePass give up before the front door does.     |
| **Signing in twice**              | The clock on web03, the server added on September 15, is 94 seconds fast. It takes its time from a machine we switched off on August 28. A sign-in it issues is dated in the future, so the other two servers refuse it until their clocks catch up.                                                                                                                              | On the 17th, 38 sign-ins made on web03 were next checked by another server, and all 38 were refused. None of the sign-ins made on web01 or web02 were.                                                                                                                                       | Point web03 at the right time servers.                                         |
| **Occasional “502” when booking** | An older, separate fault. GatePass closes a quiet connection after 5 seconds, sometimes just as the web server is using it.                                                                                                                                                                                                                                                       | The web servers logged it every day from September 1 to 21. The September 11 change hid it from customers by resending, which is what made double bookings.                                                                                                                                  | Keep quiet connections open longer.                                            |

**It is not drivers’ phones.** The “499” entries Astrid saw are our own front door hanging up. There are 231 on the 10th and 17th, every one came from its address, and every one was cut at exactly 20 seconds.

**The September 10 firewall change** did nothing for this, and did no harm. It can stay.

#### Why not Slipway’s four items

| **They propose**                             | **Why not**                                                                                                                                                                                                     |
|----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A fourth web server**                      | The web servers are not short of capacity. The database is. Each extra web server opens more connections and keeps its own copy of the board, which adds database work.                                         |
| **Up to 30 connections per worker, from 20** | With four servers that is 480 connections against the 145 available. Going from 10 to 20, with the third server, is what shut out the kiosks.                                                                   |
| **Database limit from 200 to 500**           | It needs a database restart, and the next one allowed is October 4. The database has 8 processors and all 8 were flat out, so more connections would only mean more waiting. Its memory is also set up for 200. |
| **Front door waits 120 seconds, not 20**     | Customers would watch a spinner for up to two minutes. It treats the symptom. We get the protection we need by making GatePass give up sooner.                                                                  |

Slipway has not seen the double bookings or the repeat sign-ins elsewhere because both came from our own settings. The slot board fault does come from their release, and we should report it to them. The Friday price deadline is no reason to buy. If the fixes do not hold, we would need a different answer from this one anyway.

#### What to expect, and what is not certain

- **Wednesday’s 6 a.m. will still be bad.** Nothing changes before Thursday.

- **Thursday:** I estimate about 135 board lookups a minute at the peak, or roughly a quarter of what the database can do. I replayed the busiest minute of the 17th against the new web server settings on a test copy with a stand-in for GatePass: 765 requests became 86 lookups. That is one server; with three it will be more.

- **The front door file has not been run.** I had no copy of that software here. Andre checks it on the server before it goes live.

- **A new 10-second limit on database work** could cut off a long report or the nightly export. I saw no sign of that in the logs, but they cover only 05:30 to 07:00. The run sheet has a check for it.

#### What we need from you

- **Tammy:** tell Christian no before Friday, and approve the run sheet, including its back-out steps, for CHG0041274.

- **Linda:** the peak freeze starts at 03:00 on Thursday, right after this window. If 6 a.m. shows a problem, anything except backing out will need your approval. Please be reachable from 5:45 to 7:00.

- **Cheryl:** void the 33 appointments on her list before 18:00 on Wednesday, when GatePass closes cancellations for Thursday. Her list also has 15 bookings whose customers were told they had failed.

- **Other mornings:** some or all of these faults ran on every release since September 9, and slots from Friday the 25th on are still to come. Send me the logs and appointment exports for September 18 to 23 and I will make the same list. Cheryl may also have no-show fees to reverse for dates already past.

- **After the freeze:** add web03 to the automatic time settings so this cannot return, have monitoring watch the database link now that the front door will not, and ask Ebony to cap GatePass’s connections at the database itself.

## gatepass\_config\_CHG0041274.zip

[Open the file](output/gatepass_config_CHG0041274.zip) · ZIP archive, 7 KB

```
lb01/etc/haproxy/haproxy.cfg  (1,909 bytes)
web01/etc/gatepass/app.env  (1,099 bytes)
web01/etc/nginx/conf.d/gatepass.conf  (2,090 bytes)
web02/etc/gatepass/app.env  (1,099 bytes)
web02/etc/nginx/conf.d/gatepass.conf  (2,090 bytes)
web03/etc/chrony/chrony.conf  (386 bytes)
web03/etc/gatepass/app.env  (1,099 bytes)
web03/etc/nginx/conf.d/gatepass.conf  (2,090 bytes)
```

## GatePass\_double\_bookings\_Sept17.xlsx

[Open the file](output/GatePass_double_bookings_Sept17.xlsx) · Excel workbook, 18 KB

**Sheet: Void list**

| GatePass double bookings to void: slots for Thursday, September 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 33 appointments to void, from 29 double bookings made on the morning of Thursday, September 17. Please void before 18:00 on Wednesday, September 23, when GatePass closes cancellations for Thursday. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Before each one, look up both numbers. The statuses here are from Monday afternoon's export. If the KEEP number has since been cancelled, do not void: the customer has already tidied up and would be left with nothing. If a customer booked again after 07:00 on the 17th, that will not be on this list. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| KEEP is the number GatePass gave the customer. It is not always the first or the last one made. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VOID | KEEP | Company | SCAC | Booked by | Ter-minal | Slot date | VOID slot | KEEP slot | Move | Container or booking | Size | Why | Tell the customer | Ticket | Voided by |
| 4429627 | 4429656 | Bulls Bay Hauling | BUBH | bubh.rhonda | DCT | 2026-09-24 | 13:00 | 13:00 | Import pick-up | BXKU1346992 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429731 | 4429724 | Clements Creek Cartage | CLCC | clcc.nightdesk | DCT | 2026-09-24 | 09:00 | 09:00 | Import pick-up | CRLU3264008 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   |   |   |
| 4429668 | 4429675 | Coosaw Carriers | COCA | coca.rhonda | DCT | 2026-09-24 | 07:00 | 07:00 | Export drop-off | HLX42915736 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429560 | 4429571 | Dewees Motor Lines | DEML | deml.wes | SFT | 2026-09-24 | 07:00 | 07:00 | Import pick-up | BXKU0720048 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429725 | 4429733 | Dewees Motor Lines | DEML | deml.wes | SFT | 2026-09-24 | 07:00 | 07:00 | Import pick-up | BXKU3326721 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429740 | 4429759 | Fenwick Drayage | FEDR | fedr.marcus | DCT | 2026-09-24 | 16:00 | 16:00 | Export drop-off | HLX42834414 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429613 | 4429565 | Folly Road Container Service | FORC | forc.jtaylor | DCT | 2026-09-24 | 06:00 | 06:00 | Empty return | OWPU7312713 | 40 | Customer pressed Book twice, got an error both times, and both were saved. | Call: they were never given either number. They still have 4429565. |   |   |
| 4429684 | 4429707 | Folly Road Container Service | FORC | forc.jtaylor | DCT | 2026-09-24 | 11:00 | 11:00 | Empty return | CRLU7062432 | 40 | Customer got an error, but this was saved anyway (that one press was saved twice). They then booked again and were given the KEEP number. |   |   |   |
| 4429708 | 4429707 | Folly Road Container Service | FORC | forc.jtaylor | DCT | 2026-09-24 | 11:00 | 11:00 | Empty return | CRLU7062432 | 40 | Customer got an error, but this was saved anyway (that one press was saved twice). They then booked again and were given the KEEP number. |   |   |   |
| 4429683 | 4429712 | Huger Road Trucking | HURT | hurt.rhonda | DCT | 2026-09-24 | 06:00 | 10:00 | Export drop-off | CRL49906118 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. | Call: the two are at different hours. Confirm 10:00, the hour they were given, not 06:00. |   |   |
| 4429805 | 4429807 | Huger Road Trucking | HURT | hurt.rhonda | DCT | 2026-09-24 | 10:00 | 15:00 | Export drop-off | SEW43688164 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. | Call: the two are at different hours. Confirm 15:00, the hour they were given, not 10:00. |   |   |
| 4429619 | 4429653 | Intracoastal Drayage | INDR | indr.nightdesk | DCT | 2026-09-24 | 16:00 | 16:00 | Import pick-up | BXKU6103418 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429710 | 4429723 | Intracoastal Drayage | INDR | indr.nightdesk | DCT | 2026-09-24 | 12:00 | 12:00 | Empty return | TGRU4821845 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   | SD089218 |   |
| 4429729 | 4429723 | Intracoastal Drayage | INDR | indr.nightdesk | DCT | 2026-09-24 | 12:00 | 12:00 | Empty return | TGRU4821845 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   | SD089218 |   |
| 4429674 | 4429666 | Ladson Motor Lines | LAML | laml.cmoore2 | DCT | 2026-09-24 | 16:00 | 16:00 | Import pick-up | HXLU7693271 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   | SD089178 |   |
| 4429677 | 4429673 | Ladson Motor Lines | LAML | laml.dana | SFT | 2026-09-24 | 06:00 | 06:00 | Import pick-up | HXLU8483963 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   |   |   |
| 4429789 | 4429785 | Ladson Motor Lines | LAML | laml.dana | SFT | 2026-09-24 | 13:00 | 13:00 | Import pick-up | BXKU9551822 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   |   |   |
| 4429618 | 4429639 | Live Oak Transport | LIOT | liot.office | DCT | 2026-09-24 | 11:00 | 11:00 | Import pick-up | CRLU1673497 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429702 | 4429689 | Meeting Street Trucking | MEST | mest.jtaylor | DCT | 2026-09-24 | 12:00 | 12:00 | Import pick-up | LNGU3271898 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   |   |   |
| 4429782 | 4429787 | Meeting Street Trucking | MEST | mest.jtaylor | DCT | 2026-09-24 | 06:00 | 06:00 | Import pick-up | SEWU0125492 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   |   |   |
| 4429718 | 4429730 | Oak Terrace Hauling | OATH | oath.terri | DCT | 2026-09-24 | 06:00 | 06:00 | Import pick-up | CRLU3972603 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429609 | 4429608 | Palmetto Box Container Service | PABC | pabc.dispatch | DCT | 2026-09-24 | 07:00 | 07:00 | Import pick-up | SEWU7853566 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   |   |   |
| 4429692 | 4429749 | Palmetto Box Container Service | PABC | pabc.dispatch | SFT | 2026-09-24 | 12:00 | 12:00 | Empty pick-up | HLX42715258 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   | SD089369 |   |
| 4429720 | 4429749 | Palmetto Box Container Service | PABC | pabc.dispatch | SFT | 2026-09-24 | 12:00 | 12:00 | Empty pick-up | HLX42715258 | 40 | Customer got an error, but this was saved anyway (that one press was saved twice). They then booked again and were given the KEEP number. |   | SD089369 |   |
| 4429742 | 4429749 | Palmetto Box Container Service | PABC | pabc.dispatch | SFT | 2026-09-24 | 12:00 | 12:00 | Empty pick-up | HLX42715258 | 40 | Customer got an error, but this was saved anyway (that one press was saved twice). They then booked again and were given the KEEP number. |   | SD089369 |   |
| 4429747 | 4429758 | Rantowles Drayage | RADR | radr.dispatch2 | DCT | 2026-09-24 | 12:00 | 12:00 | Import pick-up | HXLU9103311 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429645 | 4429630 | Ridgeville Transport | RITR | ritr.jtaylor | DCT | 2026-09-24 | 11:00 | 11:00 | Import pick-up | CRLU2203116 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429686 | 4429699 | Ridgeville Transport | RITR | ritr.jtaylor | DCT | 2026-09-24 | 13:00 | 13:00 | Import pick-up | MBCU2024411 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429654 | 4429625 | Ten Mile Cartage | TEMC | temc.dispatch2 | DCT | 2026-09-24 | 07:00 | 07:00 | Import pick-up | LNGU0290180 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   |   |   |
| 4429727 | 4429737 | Wassamassaw Container Service | WACC | wacc.kev | DCT | 2026-09-24 | 09:00 | 09:00 | Export drop-off | SEW43641026 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   |   |   |
| 4429616 | 4429628 | Westvaco Road Container Service | WERC | werc.marcus | SFT | 2026-09-24 | 07:00 | 07:00 | Empty return | CRLU3097770 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |
| 4429704 | 4429698 | Windjammer Carriers | WICA | wica.tjw | DCT | 2026-09-24 | 06:00 | 06:00 | Export drop-off | SEW41619230 | 40 | One press of Book, saved more than once. The customer was given the KEEP number. |   |   |   |
| 4429598 | 4429636 | Yemassee Transport | YETR | yetr.dispatch1 | DCT | 2026-09-24 | 06:00 | 06:00 | Empty return | SEWU9835284 | 40 | Customer got an error, but this was saved anyway. They then booked again and were given the KEEP number. |   |   |   |

… (more columns in the original file)

**Sheet: All 36 double bookings**

| Every double booking GatePass made on September 17, 05:30 to 07:00 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 36 in all. 29 still need a void (33 numbers, on the first sheet). In the other 7 the customer has already cancelled one, and the one left must stay. |   |   |   |   |   |   |   |   |   |   |   |
| Company | SCAC | Ter-minal | Slot date | Move | Container or booking | How many | Appointments | Number the customer was given | KEEP | What to do | Ticket |
| Bohicket Drayage | BODR | DCT | 2026-09-24 | Import pick-up | SEWU6571130 | 2 | 4429678 at 08:00, booked<br>4429696 at 08:00, cancelled | 4429696 | 4429678 | Nothing to void. Customer cancelled 4429696 on Sep 18. 4429678 is all they have left, so leave it. | SD089323 |
| Bulls Bay Hauling | BUBH | DCT | 2026-09-24 | Import pick-up | BXKU1346992 | 2 | 4429627 at 13:00, booked<br>4429656 at 13:00, booked | 4429656 | 4429656 | Void 4429627 |   |
| Cainhoy Logistics | CALO | DCT | 2026-09-24 | Import pick-up | OWPU2910733 | 2 | 4429632 at 08:00, booked<br>4429637 at 08:00, cancelled | 4429632 | 4429632 | Nothing to void. Customer cancelled 4429637 on Sep 17. |   |
| Clements Creek Cartage | CLCC | DCT | 2026-09-24 | Import pick-up | CRLU3264008 | 2 | 4429724 at 09:00, booked<br>4429731 at 09:00, booked | 4429724 | 4429724 | Void 4429731 |   |
| Coosaw Carriers | COCA | DCT | 2026-09-24 | Export drop-off | HLX42915736 | 2 | 4429668 at 07:00, booked<br>4429675 at 07:00, booked | 4429675 | 4429675 | Void 4429668 |   |
| Dewees Motor Lines | DEML | SFT | 2026-09-24 | Import pick-up | BXKU0720048 | 2 | 4429560 at 07:00, booked<br>4429571 at 07:00, booked | 4429571 | 4429571 | Void 4429560 |   |
| Dewees Motor Lines | DEML | SFT | 2026-09-24 | Import pick-up | BXKU3326721 | 2 | 4429725 at 07:00, booked<br>4429733 at 07:00, booked | 4429733 | 4429733 | Void 4429725 |   |
| Fenwick Drayage | FEDR | DCT | 2026-09-24 | Export drop-off | HLX42834414 | 2 | 4429740 at 16:00, booked<br>4429759 at 16:00, booked | 4429759 | 4429759 | Void 4429740 |   |
| Folly Road Container Service | FORC | DCT | 2026-09-24 | Empty return | OWPU7312713 | 2 | 4429565 at 06:00, booked<br>4429613 at 06:00, booked | none | 4429565 | Void 4429613 |   |
| Folly Road Container Service | FORC | DCT | 2026-09-24 | Empty return | CRLU7062432 | 3 | 4429684 at 11:00, booked<br>4429707 at 11:00, booked<br>4429708 at 11:00, booked | 4429707 | 4429707 | Void 4429684, 4429708 |   |
| Folly Road Container Service | FORC | DCT | 2026-09-24 | Empty return | CRLU1333814 | 2 | 4429746 at 09:00, booked<br>4429764 at 09:00, cancelled | 4429764 | 4429746 | Nothing to void. Customer cancelled 4429764 on Sep 18. 4429746 is all they have left, so leave it. |   |
| Huger Road Trucking | HURT | DCT | 2026-09-24 | Export drop-off | CRL49906118 | 2 | 4429683 at 06:00, booked<br>4429712 at 10:00, booked | 4429712 | 4429712 | Void 4429683 |   |
| Huger Road Trucking | HURT | DCT | 2026-09-24 | Export drop-off | SEW43688164 | 2 | 4429805 at 10:00, booked<br>4429807 at 15:00, booked | 4429807 | 4429807 | Void 4429805 |   |
| Intracoastal Drayage | INDR | DCT | 2026-09-24 | Import pick-up | BXKU6103418 | 2 | 4429619 at 16:00, booked<br>4429653 at 16:00, booked | 4429653 | 4429653 | Void 4429619 |   |
| Intracoastal Drayage | INDR | DCT | 2026-09-24 | Empty return | TGRU4821845 | 3 | 4429710 at 12:00, booked<br>4429723 at 12:00, booked<br>4429729 at 12:00, booked | 4429723 | 4429723 | Void 4429710, 4429729 | SD089218 |
| Ladson Motor Lines | LAML | DCT | 2026-09-24 | Import pick-up | HXLU7693271 | 2 | 4429666 at 16:00, booked<br>4429674 at 16:00, booked | 4429666 | 4429666 | Void 4429674 | SD089178 |
| Ladson Motor Lines | LAML | SFT | 2026-09-24 | Import pick-up | HXLU8483963 | 2 | 4429673 at 06:00, booked<br>4429677 at 06:00, booked | 4429673 | 4429673 | Void 4429677 |   |
| Ladson Motor Lines | LAML | SFT | 2026-09-24 | Import pick-up | BXKU9551822 | 2 | 4429785 at 13:00, booked<br>4429789 at 13:00, booked | 4429785 | 4429785 | Void 4429789 |   |
| Live Oak Transport | LIOT | DCT | 2026-09-24 | Import pick-up | CRLU1673497 | 2 | 4429618 at 11:00, booked<br>4429639 at 11:00, booked | 4429639 | 4429639 | Void 4429618 |   |
| Meeting Street Trucking | MEST | DCT | 2026-09-24 | Import pick-up | LNGU3271898 | 2 | 4429689 at 12:00, booked<br>4429702 at 12:00, booked | 4429689 | 4429689 | Void 4429702 |   |
| Meeting Street Trucking | MEST | DCT | 2026-09-24 | Import pick-up | SEWU0125492 | 2 | 4429782 at 06:00, booked<br>4429787 at 06:00, booked | 4429787 | 4429787 | Void 4429782 |   |
| Moultrie Transport | MOTR | DCT | 2026-09-24 | Import pick-up | TGRU7252594 | 2 | 4429745 at 09:00, cancelled<br>4429768 at 09:00, booked | 4429768 | 4429768 | Nothing to void. Customer cancelled 4429745 on Sep 19. |   |
| Oak Terrace Hauling | OATH | DCT | 2026-09-24 | Import pick-up | CRLU3972603 | 2 | 4429718 at 06:00, booked<br>4429730 at 06:00, booked | 4429730 | 4429730 | Void 4429718 |   |
| Palmetto Box Container Service | PABC | DCT | 2026-09-24 | Import pick-up | SEWU7853566 | 2 | 4429608 at 07:00, booked<br>4429609 at 07:00, booked | 4429608 | 4429608 | Void 4429609 |   |
| Palmetto Box Container Service | PABC | SFT | 2026-09-24 | Empty pick-up | HLX42715258 | 4 | 4429692 at 12:00, booked<br>4429720 at 12:00, booked<br>4429742 at 12:00, booked<br>4429749 at 12:00, booked | 4429749 | 4429749 | Void 4429692, 4429720, 4429742 | SD089369 |
| Rantowles Drayage | RADR | DCT | 2026-09-24 | Import pick-up | HXLU9103311 | 2 | 4429747 at 12:00, booked<br>4429758 at 12:00, booked | 4429758 | 4429758 | Void 4429747 |   |
| Rantowles Drayage | RADR | DCT | 2026-09-24 | Import pick-up | OWPU3415122 | 2 | 4429786 at 13:00, cancelled<br>4429790 at 14:00, booked | 4429790 | 4429790 | Nothing to void. Customer cancelled 4429786 on Sep 17. |   |
| Ridgeville Transport | RITR | DCT | 2026-09-24 | Import pick-up | CRLU2203116 | 2 | 4429630 at 11:00, booked<br>4429645 at 11:00, booked | 4429630 | 4429630 | Void 4429645 |   |
| Ridgeville Transport | RITR | DCT | 2026-09-24 | Import pick-up | MBCU2024411 | 2 | 4429686 at 13:00, booked<br>4429699 at 13:00, booked | 4429699 | 4429699 | Void 4429686 |   |
| Sand Dollar Motor Lines | SADM | SFT | 2026-09-24 | Import pick-up | MBCU7693873 | 2 | 4429685 at 07:00, cancelled<br>4429697 at 07:00, booked | 4429697 | 4429697 | Nothing to void. Customer cancelled 4429685 on Sep 21. |   |
| Stono Logistics | STLO | DCT | 2026-09-24 | Export drop-off | HLX41410181 | 2 | 4429766 at 07:00, booked<br>4429770 at 07:00, cancelled | 4429770 | 4429766 | Nothing to void. Customer cancelled 4429770 on Sep 21. 4429766 is all they have left, so leave it. |   |
| Ten Mile Cartage | TEMC | DCT | 2026-09-24 | Import pick-up | LNGU0290180 | 2 | 4429625 at 07:00, booked<br>4429654 at 07:00, booked | 4429625 | 4429625 | Void 4429654 |   |
| Wassamassaw Container Service | WACC | DCT | 2026-09-24 | Export drop-off | SEW43641026 | 2 | 4429727 at 09:00, booked<br>4429737 at 09:00, booked | 4429737 | 4429737 | Void 4429727 |   |
| Westvaco Road Container Service | WERC | SFT | 2026-09-24 | Empty return | CRLU3097770 | 2 | 4429616 at 07:00, booked<br>4429628 at 07:00, booked | 4429628 | 4429628 | Void 4429616 |   |
| Windjammer Carriers | WICA | DCT | 2026-09-24 | Export drop-off | SEW41619230 | 2 | 4429698 at 06:00, booked<br>4429704 at 06:00, booked | 4429698 | 4429698 | Void 4429704 |   |
| Yemassee Transport | YETR | DCT | 2026-09-24 | Empty return | SEWU9835284 | 2 | 4429598 at 06:00, booked<br>4429636 at 06:00, booked | 4429636 | 4429636 | Void 4429598 |   |

**Sheet: Leave alone**

| These look like duplicates but are not. Do not void. |   |   |   |   |   |
|---|---|---|---|---|---|
| The same booking or container number appears more than once, but the customer asked for each one and was given each number. |   |   |   |   |   |
| Company | SCAC | Container or booking | Appointments | Why they stay | Ticket |
| Coosaw Carriers | COCA | CRL46303574 | 4429610, Sep 24 08:00, booked<br>4429688, Sep 24 08:00, booked | 2 separate presses of Book, and the customer was given both numbers: one per truck. |   |
| Harbor Pilot Hauling | HAPH | HLX42323353 | 4429563, Sep 21 06:00, completed<br>4429586, Sep 21 08:00, completed | 2 separate presses of Book, and the customer was given both numbers: one per truck. |   |
| Jedburg Transport | JETR | OWP47136897 | 4429853, Sep 24 14:00, booked<br>4429854, Sep 24 14:00, booked<br>4429855, Sep 24 14:00, booked<br>4429856, Sep 24 14:00, booked | 4 separate presses of Book, and the customer was given all 4 numbers: one per truck. |   |
| Live Oak Transport | LIOT | HLX44267187 | 4429657, Sep 24 10:00, booked<br>4429703, Sep 24 10:00, booked | 2 separate presses of Book, and the customer was given both numbers: one per truck. |   |
| Sand Dollar Motor Lines | SADM | SEW45716847 | 4429592, Sep 24 14:00, booked<br>4429606, Sep 24 14:00, booked | 2 separate presses of Book, and the customer was given both numbers: one per truck. |   |
| Stono Logistics | STLO | HLX42533001 | 4429691, Sep 24 07:00, booked<br>4429728, Sep 24 15:00, booked<br>4429743, Sep 24 07:00, booked | 3 separate presses of Book, and the customer was given all 3 numbers: one per truck. |   |
| Summerville Carriers | SUCA | SEW47345075 | 4429848, Sep 24 06:00, booked<br>4429849, Sep 24 06:00, booked | 2 separate presses of Book, and the customer was given both numbers: one per truck. |   |
| Wassamassaw Container Service | WACC | OWP49879891 | 4429587, Sep 20 16:00, completed<br>4429693, Sep 20 16:00, completed | 2 separate presses of Book, and the customer was given both numbers: one per truck. |   |
| York Bridge Hauling | YOBH | HLX42614522 | 4429676, Sep 24 07:00, booked<br>4429721, Sep 24 12:00, booked<br>4429735, Sep 24 06:00, booked<br>4429760, Sep 24 15:00, booked | 4 separate presses of Book, and the customer was given all 4 numbers: one per truck. The customer confirmed four trucks, four boxes. | SD089402 |
| Blackwater Transport | BLTR | OWPU4684168 | 4429539, Sep 24 09:00, import pick-up, booked<br>4429553, Sep 24 10:00, empty return, booked | Import pick-up and empty return of the same box. Both are wanted. |   |
| Coosaw Carriers | COCA | BXKU6553164 | 4429734, Sep 20 09:00, import pick-up, completed<br>4429802, Sep 20 09:00, empty return, no-show | Import pick-up and empty return of the same box. Both are wanted. |   |
| Intracoastal Drayage | INDR | BXKU9031625 | 4429548, Sep 24 08:00, import pick-up, booked<br>4429667, Sep 24 09:00, empty return, booked | Import pick-up and empty return of the same box. Both are wanted. |   |
| Otranto Intermodal | OTIN | LNGU7673149 | 4429537, Sep 24 09:00, import pick-up, booked<br>4429538, Sep 24 10:00, empty return, booked | Import pick-up and empty return of the same box. Both are wanted. |   |
| Strawberry Chapel Cartage | STCC | CRLU4865092 | 4429542, Sep 24 16:00, import pick-up, booked<br>4429564, Sep 24 07:00, empty return, booked | Import pick-up and empty return of the same box. Both are wanted. |   |

**Sheet: Customer may not know**

| Booked, but the customer was told it failed. Do not void without asking. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 appointments. These are not double bookings. GatePass showed an error and then saved the booking anyway, and the customer did not book that box again by 07:00. They may not know they have a slot on Thursday, and could be charged a no-show. |   |   |   |   |   |   |   |   |   |   |
| Suggest a call to each. Void only if the customer does not want it or made other arrangements. |   |   |   |   |   |   |   |   |   |   |
| Appointment | Company | SCAC | Booked by | Ter-minal | Slot date | Slot | Move | Container or booking | Size | Saved at (Sept 17) |
| 4429681 | Dewees Motor Lines | DEML | deml.wes | SFT | 2026-09-24 | 10:00 | Import pick-up | MBCU5458094 | 40 | 06:02:25 |
| 4429694 | Folly Road Container Service | FORC | forc.office | DCT | 2026-09-24 | 08:00 | Empty return | TGRU3807605 | 40 | 06:02:36 |
| 4429631 | Goose Landing Transport | GOLT | golt.dispatch | DCT | 2026-09-24 | 08:00 | Empty return | LNGU4623524 | 40 | 06:01:38 |
| 4429602 | Huger Road Trucking | HURT | hurt.deb | DCT | 2026-09-24 | 07:00 | Import pick-up | TGRU9538653 | 40 | 06:01:10 |
| 4429715 | Kiawah Drayage | KIDR | kidr.deb | SFT | 2026-09-24 | 15:00 | Import pick-up | CRLU8646718 | 40 | 06:03:03 |
| 4429615 | Ladson Motor Lines | LAML | laml.cmoore2 | DCT | 2026-09-24 | 13:00 | Import pick-up | OWPU8972049 | 40 | 06:01:29 |
| 4429744 | Ladson Motor Lines | LAML | laml.dana | SFT | 2026-09-24 | 13:00 | Import pick-up | BXKU3759444 | 40 | 06:03:52 |
| 4429614 | Live Oak Transport | LIOT | liot.deb | DCT | 2026-09-24 | 06:00 | Export drop-off | SEW44068597 | 40 | 06:01:28 |
| 4429748 | Meeting Street Trucking | MEST | mest.jtaylor | DCT | 2026-09-24 | 11:00 | Import pick-up | LNGU2856928 | 40 | 06:03:56 |
| 4429622 | Moultrie Transport | MOTR | motr.wes | DCT | 2026-09-24 | 06:00 | Import pick-up | SEWU6596102 | 20 | 06:01:35 |
| 4429567 | Pepperhill Drayage | PEDR | pedr.bsmalls | DCT | 2026-09-24 | 13:00 | Export drop-off | SEW44069782 | 40 | 06:00:39 |
| 4429670 | Strawberry Chapel Cartage | STCC | stcc.jtaylor | DCT | 2026-09-24 | 09:00 | Empty return | HXLU0945026 | 40 | 06:02:10 |
| 4429679 | Strawberry Chapel Cartage | STCC | stcc.rhonda | DCT | 2026-09-24 | 09:00 | Import pick-up | MBCU6153525 | 40 | 06:02:19 |
| 4429612 | Windjammer Carriers | WICA | wica.tjw | DCT | 2026-09-24 | 16:00 | Export drop-off | OWP43669885 | 40 | 06:01:19 |
| 4429741 | Yemassee Transport | YETR | yetr.dispatch1 | DCT | 2026-09-24 | 06:00 | Empty return | HXLU3963527 | 40 | 06:03:49 |
