Tammy,

I've finished the memo, the corrected config files, Andre's run sheet and Cheryl's list. **My answer on Slipway is no.** We haven't outgrown the setup, and our own settings can fix this at no cost.

**What is wrong**
- **6 a.m. outage:** release 7.2 stopped our web servers sharing the slot board, so every refresh goes to the database and swamps it.
- **Kiosks:** the September 15 change let GatePass take every free database connection.
- **Double bookings:** since September 11 the load balancer has been resending slow or failed bookings. GatePass also saves some bookings after telling the customer they failed.
- **Signing in twice:** the clock on web03, the server added on September 15, is 94 seconds fast.
- **Drivers' phones:** these are not the cause. The 499s are our own load balancer hanging up at 20 seconds.

**Needed on Wednesday**
- **Cheryl, before 18:00:** there are 33 appointments to void, from 29 double bookings. GatePass closes cancellations for Thursday at 18:00. Her people should check both numbers first, because the statuses date from Monday.
- **Cheryl, calls to make:** another 15 customers were told their booking failed, but it was saved. They may not know they have a slot.
- **Andre, in working hours:** the run sheet has five checks to do before the window. The main one is testing the load balancer file, because I had no HAProxy here. I tested the web server file against a stand-in for GatePass, not the real application.
- **Andre, deploy job:** I assumed it can place files without reloading anything. He needs to confirm that.

**Still open**
- Wednesday's 6 a.m. will still be bad. Thursday's is the first real test.
- The peak freeze starts at 03:00 Thursday. After that, anything except backing out needs Linda's approval.
- Bookings made on other mornings have the same problem, including slots from Friday the 25th on. Send me the logs and appointment exports for September 18 to 23 and I'll make the same list.
- Fifteen bookings for the 24th were made between 05:34 and 05:49 on the 17th, before the 06:00 release. I can't explain that from the logs, and these fixes don't address it.

Files are in output/:
- GatePass_6am_memo.docx
- gatepass_config_CHG0041274.zip
- CHG0041274_run_sheet.docx
- GatePass_double_bookings_Sept17.xlsx
