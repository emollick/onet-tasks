# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DockBook\_service\_levels\_2026-09.pdf

[Open the file](output/DockBook_service_levels_2026-09.pdf) · PDF, 170 KB

```
--- page 1 of 4 ---
DockBook service levels: September 2026
Prepared for Harvest Row Markets by Ormewood Cold Storage, Inc., under Exhibit C, Rev. 2, of MSA-2024-0117. All times are 
Eastern. Each figure is worked in the accompanying workbook on the sheet named in brackets.
Ormewood missed three of the four Service Levels in September. The credit due to Harvest Row is $1,413.00.
There is reason to doubt that the portal will carry the Thanksgiving build. Since the September 10 release the 
two servers that run it have been filling up their memory. One stopped on September 24. Unless they are 
restarted on purpose or the program is corrected, we estimate that both will stop on or about Wednesday, 
October 21, the third day of the build, with nothing left to take the load.
Service Level
Target
September
Result
What lies behind it
SL-1 Availability
99.50% or more
99.81%
Met
61 minutes down in three episodes, 
September 10, 18 and 27
SL-2 Response
95.00% or more within 
2.0 seconds
94.51%
Missed
Servers short of memory, September 18 to 
24
SL-3 Failed bookings
1.00% or less
1.52%
Missed
89 of 5,870 booking requests failed; 43 of 
them because one server ran out of 
memory
SL-4 Purchase order 
file
Missed on no more 
than 2 days
7 days missed
Missed
Five loads finished one to three minutes 
late, one 42 minutes late; one was 
incomplete
Calls for Monday morning. Of the 89 failed requests, 36 need a telephone call. Six come first, because the 
appointment asked for is on October 5, 6 or 7. The most urgent is carrier DRLN, PO 4528686. It asked to move to 
Monday, October 5, 8:30 a.m., dock 27; the move did not go through, and no door is held for it. [Failed requests]
What lies behind each result
SL-1 Availability: 99.81%, met
The portal answered in 32,279 of 32,340 minutes. The announced maintenance hour on September 10 is left out 
of both numbers. [SL-1 outages]
When the portal was down
Minutes
Why
Thu Sep 10, 5:00 to 5:16 a.m.
17
Maintenance ran past the announced hour.
Fri Sep 18, 9:36 to 9:38 p.m.
3
The database was restarting. The logs supplied do not show why.
Sun Sep 27, 5:42 to 6:22 a.m.
41
The single web server through which all carriers reach the portal 
stopped. The logs do not show why.
SL-2 Response: 94.51%, missed
Of 5,870 booking requests, 5,548 were answered within 2.0 seconds. The other 322 were the 89 failures and 233 
answered late, in 2.1 to 9.4 seconds. The week of September 18 to 24 decided it: 86.37% in time, against 97.21% 
on all other days. In that week both servers were running short of memory. [SL-2 by day]
DockBook service levels, September 2026    Page 1 of 4

--- page 2 of 4 ---
SL-3 Failed bookings: 1.52%, missed
There were no failed bookings from September 1 to 9. All 89 came on or after September 10, the day release 4.8.0 
was installed. Without the 43 memory failures the result would have been 0.78%, and met. [SL-2 SL-3 by cause]
Cause
Failed
When
What happened
Server 1 out of 
memory
43
Wed Sep 23, 1:52, 2:37 and 3:26 
p.m. (10). Thu Sep 24, 8:32 to 
10:04 a.m. (33)
The server froze for seconds at a time, then 
stopped at 10:04 a.m. and restarted itself by 10:06. 
All 33 requests sent to it that morning failed; the 
other server answered all 25 it received.
No database 
connection
32
On 14 days from Sep 10 to 30
The booking was undone and the carrier got a 
page with “notice E207”, sent with a success code. 
A carrier’s software may have recorded it as 
booked.
Program error
9
On 7 days from Sep 10 to 29
The carrier got an error page. This fault was in the 
program before release 4.8.0.
Maintenance overrun
3
Sep 10, 5:03, 5:08 and 5:13 a.m.
The carrier got the maintenance page.
Database restarting
2
Sep 18, 9:36 and 9:37 p.m.
The carrier got an error.
SL-4 Purchase order file: 7 days missed
The day’s full file was due by 4:30 a.m. Two misses in the month are allowed; there were seven. [SL-4 PO file]
Day
Full file loaded
Why
Wed Sep 2
5:12 a.m.
The 3:30 a.m. load failed at 3:52. It was restarted by hand at 4:21.
Sep 14, 17, 19, 21, 22
4:31 to 4:33 a.m.
The clock on server 2, which runs the load, had been losing time since 
September 4 and was four to six minutes slow. The load therefore started 
late. Server 2’s own log shows these five as on time; the other server’s 
clock shows they were not. The clock was put right on September 23.
Mon Sep 28
11:55 a.m.
The load stopped at 2,000 of 3,214 orders and reported “OK”. The full file 
was loaded by hand late that morning. Until then four booking requests 
were refused as “purchase order not found”, perhaps wrongly. [Other 
calls]
Credit due
Three Service Levels missed earns 18% of the monthly Portal fee: 18% of $7,850.00 is $1,413.00, to be credited 
against the next invoice (Exhibit C.4).
DockBook service levels, September 2026    Page 2 of 4

--- page 3 of 4 ---
Will the portal carry the Thanksgiving build?
Not as it stands. Since release 4.8.0 each server has held on to a little more memory with every booking and never 
given it back. In the nine days before the release this did not happen. Memory rises in step with bookings, so at 
1.6 times September’s bookings a server that lasted 14 days will last about nine. [Memory, Forecast]
Solid: from the logs. Dashed: estimate, assuming no deliberate restart and no correction. A cross marks a server stopping. Server 2 
escaped in September only because an automatic software update happened to restart it on September 23.
When (estimate)
What we expect if nothing is changed
About Oct 7 to 9
Each server stops once, server 2 first. These come before the build and will show whether 
the estimate is right.
From about Oct 15
Answers slow down again, as they did from September 18.
Oct 20 to 22, most likely 
Wed Oct 21
Both servers stop within a day of each other, possibly together. In September the server 
that stopped froze on and off for 20 hours beforehand, and failed every booking in the last 
hour and a half. A healthy server carried the rest. This time neither will be healthy. If they fail 
together, no carrier can book.
Then about every nine days
Around October 30, November 8 and 17, and again about Thanksgiving Day, November 26. 
The later the date, the rougher the estimate.
If your bookings did not rise at all, the October 21 date would move only to about October 22 or 23.
Four smaller points bear on the build:

Failures that look like bookings. The “notice E207” failure hit 32 of the 4,235 requests since the release. At 
build volume that is about 17 a week. With the program error it comes to 0.97% of requests, so SL-3 has 
almost no room even if no server stops.

Purchase order file. The load starts at 3:30 a.m. and in September took 41 to 58 minutes of the 60 allowed. 
Larger files did not clearly take longer. If build-size files do, every load could be late.

One web server. The server that stopped on September 27 has no stand-in, and the cause of that stop is not 
known.

Our own records. The disk holding the access log will be full again about October 12. Carriers would not 
notice, but October’s results would then rest on secondary records.
The processors are not a concern: outside the morning of September 24 no ten-minute reading was above about 
one-third busy.
What would prevent it. Restarting the servers one at a time between 10:00 p.m. and 4:00 a.m., outside Service 
Hours, clears the memory. At build volume each would need it at least weekly. That buys time; the lasting remedy 
is to correct the release. The papers behind this report show neither as scheduled. Scott Richards is the person to 
ask for a commitment and dates.
DockBook service levels, September 2026    Page 3 of 4

--- page 4 of 4 ---
Where a figure is estimated or the logs fall short

How failures are counted decides SL-2 and SL-3. The 89 include 33 requests where the carrier’s system gave 
up, mostly after 10 seconds, with no reply, and the 32 “notice E207” pages. The Exhibit counts a request as 
failed if the carrier got neither a confirmation nor a refusal, and these got neither. If the 33 were dropped 
from the count altogether, or the 32 accepted as answers, SL-2 and SL-3 would both fall just inside target and 
the credit would be 4%, $314.00.

September 16, 1:18 to 4:01 p.m. The access log was not being written because its disk was full. The 64 
booking requests in that gap, five of them failed, come from the application servers’ logs, and their times are 
estimates. Both results are missed with or without them.

Older records deleted. To free that disk, archived logs more than 60 days old were deleted from the web 
server that afternoon. September’s are not affected. Exhibit C.3(d) requires thirteen months; the logs do not 
show whether other copies exist.

Not in the logs: anything after midnight on September 30, whether any truck arrived, the PO numbers of five 
failed requests, and any carrier who tried to connect while the web server was down on September 27.

August is not comparable. Its figures were not measured as Exhibit C requires. The same method would have 
shown all four levels met in September, and no credit. August’s logs are not in this set, so August has not been 
reworked.
DockBook service levels, September 2026    Page 4 of 4
```

## DockBook\_workings\_2026-09.xlsx

[Open the file](output/DockBook_workings_2026-09.xlsx) · Excel workbook, 1.7 MB

**Sheet: Summary**

| DockBook service levels, September 2026: results and where each comes from |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Service Level | Target | September | Met? | Numerator | Denominator | What the two numbers are | Worked on sheet |
| SL-1 Availability | 99.50% or more | 0.9981 | Met | 32279 | 32340 | Minutes answering, of minutes counted | SL-1 outages, SL-1 minutes |
| SL-2 Response | 95.00% or more within 2.0 s | 0.9451 | Missed | 5548 | 5870 | Booking requests answered within 2.0 s, of all booking requests | SL-2 by day, SL-2 SL-3 requests |
| SL-3 Failed bookings | 1.00% or less | 0.0152 | Missed | 89 | 5870 | Failed booking requests, of all booking requests | Failed requests, SL-2 SL-3 by cause |
| SL-4 Purchase order file | No more than 2 days missed | 7 | Missed | 7 | 30 | Days missed, of days in the month | SL-4 PO file, app02 clock |
| Credit |   |   |   |   |   |   |   |
| Service Levels missed |   | 3 |   |   |   |   |   |
| Monthly Portal fee |   | 7850 |   |   |   |   |   |
| Share credited (C.4) |   | 0.18 |   |   |   |   |   |
| Credit due for September |   | 1413 |   |   |   |   |   |
| Failed requests by what is to be done |   |   |   |   |   |   |   |
| Group A |   | 6 | Call first. The date asked for is Monday, October 5 or later; the carrier has the wrong picture or none |   |   |   |   |
| Group B |   | 25 | Call next. The date asked for has passed (or falls on October 1 or 2) and the matter is unresolved in the logs |   |   |   |   |
| Group C |   | 5 | Call last. PO number not recorded |   |   |   |   |
| Group D |   | 53 | No call. The carrier rebooked, or learned that the PO was already booked |   |   |   |   |
| Total |   | 89 | Agrees with SL-3 above |   |   |   |   |
| September measured the way the August report was |   |   |   |   |   |   |   |
| SL-1 | Share of outside monitor probes answered 200, all hours |   |   |   |   | 99.80% | Met |
| SL-2 | Average time of all lines in the access log |   |   |   |   | 0.19 s | “Met” |
| SL-3 | Lines with status 500 to 599, of all lines in the access log |   |   |   |   | 0.18% | Met |
| SL-4 | Finish time and “OK” status as written by app02 |   |   |   |   | 1 day missed | Met |
| That method would have shown four Service Levels met and no credit for September. These four figures are typed in, not formulas, because they rest on requests from outside your account. The August logs are not in this set, so August has not been reworked. |   |   |   |   |   |   |   |
| All times are Eastern. How requests were counted, what was estimated and what the logs do not show: see Basis. |   |   |   |   |   |   |   |

**Sheet: Failed requests**

| Harvest Row booking requests that failed in September 2026 (Exhibit C), in calling order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Call group A first, top to bottom: appointments for Monday, October 5 or later. Then B, then C. Group D needs no call. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every status is as the logs stood at midnight on September 30. Bookings made since then are not in them: look the PO up in DockBook before dialing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All times are Eastern. The logs hold no telephone numbers and do not record whether any truck arrived. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Call group | Date | Time | Carrier | PO number | What the carrier asked for | What the carrier was shown or sent | What became of it | Appointment now? | Appt. no. | Appt. date and time | Dock | What to tell or ask the carrier | Sent from | Cause |
| 1 | A | 2026-09-29 | 19:17 | DRLN | 4528686 | Move A7724364 to Mon Oct 5, 8:30 a.m., dock 27 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not moved. A7724364 still stands at its old time, Wed Sep 30, 10:30 a.m., dock 39. | Yes, at the old time | A7724364 | 2026-09-30 10:30 | 39 | Your move to Mon Oct 5, 8:30 a.m., dock 27 did NOT go through, and no door is held then. A7724364 is still down for Wed Sep 30, 10:30 a.m., dock 39, which has passed. Do not send the truck until a new time is confirmed. | Booking software (LoadPilot-TMS) | Notice E207: no database connection |
| 2 | A | 2026-09-30 | 09:55 | BTFL | 4417164 | New: Mon Oct 5, 1:30 p.m., dock 9 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked. No later booking for this PO in the logs. | No |   |   |   | You do NOT have an appointment for Mon Oct 5, 1:30 p.m., dock 9. Do not send the truck until a new booking is confirmed. | Web browser | Notice E207: no database connection |
| 3 | A | 2026-09-23 | 14:37 | BRKH | 4454884 | New: Mon Oct 5, 2:30 p.m., dock 6 | Nothing. Carrier’s side disconnected after 10 seconds | Booked exactly as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7719651 | 2026-10-05 14:30 | 6 | You do have this appointment: A7719651, Mon Oct 5, 2:30 p.m., dock 6. Do not book again; a second booking for the PO will be refused. | Booking software or app (okhttp) | App server 1 out of memory, Sep 23 |
| 4 | A | 2026-09-29 | 07:04 | LTHN | 4554829 | New: Tue Oct 6, 7:30 a.m., dock 3 | Server error page (500) | Not booked. No later booking for this PO in the logs. The dock and time asked for were given to another Harvest Row load (A7725402) on Sep 30. | No |   |   |   | You do NOT have an appointment for Tue Oct 6, 7:30 a.m., dock 3. Do not send the truck until a new booking is confirmed. That dock is taken; offer another time. | Booking software (LoadPilot-TMS) | Program error (dockGroup) |
| 5 | A | 2026-09-23 | 15:26 | MPRT | 4477613 | New: Wed Oct 7, 9:00 a.m., dock 23 | Nothing. Carrier’s side disconnected after 10 seconds | Booked exactly as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7719705 | 2026-10-07 09:00 | 23 | You do have this appointment: A7719705, Wed Oct 7, 9:00 a.m., dock 23. Do not book again; a second booking for the PO will be refused. | Booking software (LoadPilot-TMS) | App server 1 out of memory, Sep 23 |
| 6 | A | 2026-09-30 | 11:44 | ROSW | 4536162 | New: Wed Oct 7, 10:00 a.m., dock 16 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked. No later booking for this PO in the logs. | No |   |   |   | You do NOT have an appointment for Wed Oct 7, 10:00 a.m., dock 16. Do not send the truck until a new booking is confirmed. | Booking software or app (okhttp) | Notice E207: no database connection |
| 7 | B | 2026-09-24 | 09:19 | DRLN | 4529500 | Move A7718446 to Fri Oct 2, 3:30 p.m., dock 34 | Nothing. Carrier’s side disconnected after 10 seconds | Moved as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7718446 | 2026-10-02 15:30 | 34 | Your move went through: A7718446 became Fri Oct 2, 3:30 p.m., dock 34. Was the load delivered? If not, A7718446 must be moved to a new time. | Booking software (LoadPilot-TMS) | App server 1 out of memory, Sep 24 |
| 8 | B | 2026-09-30 | 08:52 | ALPH | 4588346 | New: Fri Oct 2, 11:00 a.m., dock 1 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Fri Oct 2, 11:00 a.m., dock 1 was not booked. Was the load delivered? If not, book a new time. | Web browser | Notice E207: no database connection |
| 9 | B | 2026-09-24 | 09:41 | GRNB | 4583187 | New: Fri Oct 2, 6:30 a.m., dock 4 | Nothing. Carrier’s side disconnected after 20 seconds | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Fri Oct 2, 6:30 a.m., dock 4 was not booked. Was the load delivered? If not, book a new time. | Web browser | App server 1 out of memory, Sep 24 |
| 10 | B | 2026-09-23 | 15:26 | BRKH | 4538067 | New: Thu Oct 1, 5:30 a.m., dock 23 | Nothing. Carrier’s side disconnected after 10 seconds | Booked exactly as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7719709 | 2026-10-01 05:30 | 23 | Appointment A7719709 was made for Thu Oct 1, 5:30 a.m., dock 23, though you got no answer. Was the load delivered? If not, A7719709 must be moved to a new time; while it stands, a second booking for the PO may be refused. | Booking software or app (okhttp) | App server 1 out of memory, Sep 23 |
| 11 | B | 2026-09-24 | 09:25 | PCHT | 4542166 | New: Wed Sep 30, 8:30 p.m., dock 1 | Nothing. Carrier’s side disconnected after 14 seconds | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Wed Sep 30, 8:30 p.m., dock 1 was not booked. Was the load delivered? If not, book a new time. | Web browser | App server 1 out of memory, Sep 24 |
| 12 | B | 2026-09-24 | 10:03 | KSTN | 4462171 | New: Wed Sep 30, 9:30 a.m., dock 19 | Nothing. Carrier’s side disconnected after 10 seconds | No record of a booking. The server stopped while handling it. Six carriers cut off in the same stop tried again and all six were accepted as new, so this one almost certainly was not saved either. Check the PO in DockBook. | No |   |   |   | Your request for Wed Sep 30, 9:30 a.m., dock 19 was not booked, as far as the logs show. Was the load delivered? If not, book a new time. | Booking software or app (okhttp) | App server 1 out of memory, Sep 24 |
| 13 | B | 2026-09-24 | 10:04 | MRTA | 4485906 | New: Mon Sep 28, 8:30 a.m., dock 33 | Gateway error page (502) | No record of a booking. The server stopped while handling it. Six carriers cut off in the same stop tried again and all six were accepted as new, so this one almost certainly was not saved either. Check the PO in DockBook. | No |   |   |   | Your request for Mon Sep 28, 8:30 a.m., dock 33 was not booked, as far as the logs show. Was the load delivered? If not, book a new time. | Web browser | App server 1 out of memory, Sep 24 |
| 14 | B | 2026-09-24 | 16:33 | BTFL | 4513190 | New: Mon Sep 28, 7:30 a.m., dock 18 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Mon Sep 28, 7:30 a.m., dock 18 was not booked. Was the load delivered? If not, book a new time. | Web browser | Notice E207: no database connection |
| 15 | B | 2026-09-24 | 09:04 | HSCH | 4524922 | New: Mon Sep 28, 6:30 a.m., dock 17 | Nothing. Carrier’s side disconnected after 10 seconds | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Mon Sep 28, 6:30 a.m., dock 17 was not booked. Was the load delivered? If not, book a new time. | Booking software or app (okhttp) | App server 1 out of memory, Sep 24 |
| 16 | B | 2026-09-24 | 09:06 | HKRD | 4494444 | New: Sun Sep 27, 2:30 p.m., dock 6 | Nothing. Carrier’s side disconnected after 10 seconds | Booked exactly as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7720366 | 2026-09-27 14:30 | 6 | Appointment A7720366 was made for Sun Sep 27, 2:30 p.m., dock 6, though you got no answer. Was the load delivered? If not, A7720366 must be moved to a new time; while it stands, a second booking for the PO may be refused. | Booking software (FreightDeck) | App server 1 out of memory, Sep 24 |
| 17 | B | 2026-09-18 | 21:36 | GRNB | 4430542 | New: Sat Sep 26, 5:00 p.m., dock 7 | Server error (503) | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Sat Sep 26, 5:00 p.m., dock 7 was not booked. Was the load delivered? If not, book a new time. | Web browser | Database restarting |
| 18 | B | 2026-09-23 | 15:26 | HKRD | 4499473 | New: Fri Sep 25, 7:30 p.m., dock 31 | Nothing. Carrier’s side disconnected after 10 seconds | Booked exactly as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7719707 | 2026-09-25 19:30 | 31 | Appointment A7719707 was made for Fri Sep 25, 7:30 p.m., dock 31, though you got no answer. Was the load delivered? If not, A7719707 must be moved to a new time; while it stands, a second booking for the PO may be refused. | Booking software (FreightDeck) | App server 1 out of memory, Sep 23 |
| 19 | B | 2026-09-24 | 09:02 | PNVL | 4483734 | New: Fri Sep 25, 6:30 p.m., dock 24 | Nothing. Carrier’s side disconnected after 10 seconds | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Fri Sep 25, 6:30 p.m., dock 24 was not booked. Was the load delivered? If not, book a new time. | Booking software (LoadPilot-TMS) | App server 1 out of memory, Sep 24 |
| 20 | B | 2026-09-23 | 20:02 | MRTA | 4433762 | Cancel A7718678 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not cancelled. A7718678 still stands at Fri Sep 25, 4:30 p.m., dock 3. | Yes (cancel failed) | A7718678 | 2026-09-25 16:30 | 3 | Your cancellation of A7718678 did not go through. Was the load delivered at Fri Sep 25, 4:30 p.m., or is it still to come? If it was withdrawn, have A7718678 cancelled; if it is still to come, A7718678 must be moved to a new time. | Web browser | Notice E207: no database connection |
| 21 | B | 2026-09-24 | 08:33 | SWNE | 4479250 | New: Fri Sep 25, 12:30 p.m., dock 4 | Nothing. Carrier’s side disconnected after 18 seconds | Booked exactly as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7720315 | 2026-09-25 12:30 | 4 | Appointment A7720315 was made for Fri Sep 25, 12:30 p.m., dock 4, though you got no answer. Was the load delivered? If not, A7720315 must be moved to a new time; while it stands, a second booking for the PO may be refused. | iPhone browser | App server 1 out of memory, Sep 24 |
| 22 | B | 2026-09-22 | 06:04 | HSCH | 4484326 | New: Fri Sep 25, 8:00 a.m., dock 13 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Fri Sep 25, 8:00 a.m., dock 13 was not booked. Was the load delivered? If not, book a new time. | Booking software or app (okhttp) | Notice E207: no database connection |
| 23 | B | 2026-09-24 | 09:04 | KSTN | 4510426 | New: Fri Sep 25, 6:00 a.m., dock 38 | Nothing. Carrier’s side disconnected after 10 seconds | Booked exactly as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7720365 | 2026-09-25 06:00 | 38 | Appointment A7720365 was made for Fri Sep 25, 6:00 a.m., dock 38, though you got no answer. Was the load delivered? If not, A7720365 must be moved to a new time; while it stands, a second booking for the PO may be refused. | Booking software or app (okhttp) | App server 1 out of memory, Sep 24 |
| 24 | B | 2026-09-23 | 14:37 | HSCH | 4586118 | Move A7718055 to Thu Sep 24, 8:00 p.m., dock 23 | Nothing. Carrier’s side disconnected after 10 seconds | Moved as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7718055 | 2026-09-24 20:00 | 23 | Your move went through: A7718055 became Thu Sep 24, 8:00 p.m., dock 23. Was the load delivered? If not, A7718055 must be moved to a new time. | Booking software or app (okhttp) | App server 1 out of memory, Sep 23 |
| 25 | B | 2026-09-23 | 15:26 | TUCK | 4468060 | New: Thu Sep 24, 12:30 p.m., dock 21 | Nothing. Carrier’s side disconnected after 10 seconds | Booked exactly as requested, but the carrier was never told. No later contact about this PO in the logs. | Yes | A7719708 | 2026-09-24 12:30 | 21 | Appointment A7719708 was made for Thu Sep 24, 12:30 p.m., dock 21, though you got no answer. Was the load delivered? If not, A7719708 must be moved to a new time; while it stands, a second booking for the PO may be refused. | Booking software (FreightDeck) | App server 1 out of memory, Sep 23 |
| 26 | B | 2026-09-21 | 17:25 | ALPH | 4552319 | New: Wed Sep 23, 6:30 a.m., dock 31 | Server error page (500) | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Wed Sep 23, 6:30 a.m., dock 31 was not booked. Was the load delivered? If not, book a new time. | Web browser | Program error (dockGroup) |
| 27 | B | 2026-09-17 | 10:54 | RBTH | 4570369 | New: Mon Sep 21, 7:00 a.m., dock 39 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Mon Sep 21, 7:00 a.m., dock 39 was not booked. Was the load delivered? If not, book a new time. | iPhone browser | Notice E207: no database connection |
| 28 | B | 2026-09-17 | 12:19 | LNOX | 4537725 | Move A7712963 to Sun Sep 20, 7:30 p.m., dock 15 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not moved. A7712963 still stands at its old time, Thu Sep 17, 4:30 p.m., dock 39. | Yes, at the old time | A7712963 | 2026-09-17 16:30 | 39 | Your move to Sun Sep 20, 7:30 p.m., dock 15 did not go through; A7712963 stayed at Thu Sep 17, 4:30 p.m., dock 39. Was the load delivered? If not, A7712963 must be moved to a new time. | Web browser | Notice E207: no database connection |
| 29 | B | 2026-09-18 | 09:21 | LNOX | 4422730 | New: Sun Sep 20, 4:30 a.m., dock 12 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Sun Sep 20, 4:30 a.m., dock 12 was not booked. Was the load delivered? If not, book a new time. | Web browser | Notice E207: no database connection |
| 30 | B | 2026-09-14 | 07:16 | GWEX | 4510346 | New: Wed Sep 16, 10:00 a.m., dock 26 | Server error page (500) | Not booked. No later booking for this PO in the logs. | No |   |   |   | Your request for Wed Sep 16, 10:00 a.m., dock 26 was not booked. Was the load delivered? If not, book a new time. | Web browser | Program error (dockGroup) |
| 31 | B | 2026-09-10 | 14:59 | KNSW | 4422577 | Move A7709127 to Wed Sep 16, 5:30 a.m., dock 26 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not moved. A7709127 still stands at its old time, Fri Sep 11, 5:30 a.m., dock 7. | Yes, at the old time | A7709127 | 2026-09-11 05:30 | 7 | Your move to Wed Sep 16, 5:30 a.m., dock 26 did not go through; A7709127 stayed at Fri Sep 11, 5:30 a.m., dock 7. Was the load delivered? If not, A7709127 must be moved to a new time. | Web browser | Notice E207: no database connection |
| 32 | C | 2026-09-24 | 10:04 | KNSW | Not in logs | New appointment (slot not recorded) | Gateway error page (502) | Not booked by this request: the portal was failing and it was never processed. The logs do not record the PO number, so they cannot show whether the load was booked later. This carrier’s next booking was PO 4578260 on Sep 24, 10:22 a.m. (A7720453); that may or may not be the same load. | Not known |   |   |   | Ask which PO they tried to book at Sep 24, 10:04 a.m. and whether it now has an appointment. | Web browser | App server 1 out of memory, Sep 24 |
| 33 | C | 2026-09-24 | 10:04 | CHMB | Not in logs | New appointment (slot not recorded) | Gateway error page (502) | Not booked by this request: the portal was failing and it was never processed. The logs do not record the PO number, so they cannot show whether the load was booked later. This carrier’s next booking was PO 4434081 on Sep 24, 11:24 a.m. (A7720526); that may or may not be the same load. | Not known |   |   |   | Ask which PO they tried to book at Sep 24, 10:04 a.m. and whether it now has an appointment. | Booking software or app (okhttp) | App server 1 out of memory, Sep 24 |
| 34 | C | 2026-09-10 | 05:13 | PCHT | Not in logs | New appointment (slot not recorded) | Maintenance page (503) | Not booked by this request: the portal was closed for maintenance and it was never processed. The logs do not record the PO number, so they cannot show whether the load was booked later. This carrier’s next booking was PO 4468324 on Sep 10, 3:25 p.m. (A7709576); that may or may not be the same load. | Not known |   |   |   | Ask which PO they tried to book at Sep 10, 5:13 a.m. and whether it now has an appointment. | Web browser | Maintenance overran |
| 35 | C | 2026-09-10 | 05:08 | MPRT | Not in logs | New appointment (slot not recorded) | Maintenance page (503) | Not booked by this request: the portal was closed for maintenance and it was never processed. The logs do not record the PO number, so they cannot show whether the load was booked later. This carrier’s next booking was PO 4473974 on Sep 10, 6:51 a.m. (A7709069); that may or may not be the same load. | Not known |   |   |   | Ask which PO they tried to book at Sep 10, 5:08 a.m. and whether it now has an appointment. | Booking software (LoadPilot-TMS) | Maintenance overran |
| 36 | C | 2026-09-10 | 05:03 | SMYR | Not in logs | New appointment (slot not recorded) | Maintenance page (503) | Not booked by this request: the portal was closed for maintenance and it was never processed. The logs do not record the PO number, so they cannot show whether the load was booked later. This carrier’s next booking was PO 4463022 on Sep 11, 12:49 p.m. (A7710305); that may or may not be the same … | Not known |   |   |   | Ask which PO they tried to book at Sep 10, 5:03 a.m. and whether it now has an appointment. | Web browser | Maintenance overran |
| 37 | D | 2026-09-10 | 16:14 | MPRT | 4416722 | New: Fri Sep 11, 12:30 p.m., dock 37 | Server error page (500) | Not booked by this request. The dock office entered it on Sep 11, 4:40 p.m., after the appointment time. | Yes | A7710536 | 2026-09-11 12:30 | 37 | No call needed. | Booking software (LoadPilot-TMS) | Program error (dockGroup) |
| 38 | D | 2026-09-11 | 06:15 | SWNE | 4511116 | New: Sun Sep 13, 5:00 p.m., dock 33 | Server error page (500) | Not booked by this request. The carrier booked again on Sep 11, 6:34 a.m. | Yes | A7709932 | 2026-09-13 17:00 | 33 | No call needed. | iPhone browser | Program error (dockGroup) |
| 39 | D | 2026-09-15 | 09:20 | PCHT | 4425108 | New: Sat Sep 19, 5:30 a.m., dock 27 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 15, 9:50 a.m. | Yes | A7712859 | 2026-09-19 05:30 | 27 | No call needed. | Web browser | Notice E207: no database connection |
| 40 | D | 2026-09-16 | 11:42 | ROSW | 4514442 | New: Tue Sep 22, 6:30 a.m., dock 26 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 16, 11:59 a.m. | Yes | A7713974 | 2026-09-22 06:30 | 26 | No call needed. | Booking software or app (okhttp) | Notice E207: no database connection |
| 41 | D | 2026-09-16 | 13:20 | PDMT | 4494514 | New: Sat Sep 19, 4:30 p.m., dock 27 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 16, 1:39 p.m. | Yes | A7714072 | 2026-09-19 16:30 | 27 | No call needed. | iPhone browser | Notice E207: no database connection |
| 42 | D | 2026-09-16 | 14:02 | MPRT | 4418816 | New: Thu Sep 24, 3:00 p.m., dock 14 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The dock office entered it on Sep 16, 6:11 p.m. | Yes | A7714348 | 2026-09-24 15:00 | 14 | No call needed. | Booking software (LoadPilot-TMS) | Notice E207: no database connection |
| 43 | D | 2026-09-16 | 14:11 | BTFL | 4597207 | New: Thu Sep 17, 6:00 a.m., dock 17 | Server error page (500) | Not booked by this request. The carrier booked again on Sep 16, 2:36 p.m. | Yes | A7714139 | 2026-09-17 06:00 | 17 | No call needed. | Web browser | Program error (dockGroup) |
| 44 | D | 2026-09-16 | 14:49 | KSTN | 4557707 | New: Sun Sep 20, 5:00 a.m., dock 15 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 16, 3:02 p.m. | Yes | A7714170 | 2026-09-20 05:00 | 15 | No call needed. | Booking software or app (okhttp) | Notice E207: no database connection |
| 45 | D | 2026-09-16 | 15:57 | MRTA | 4470158 | New: Thu Sep 17, 8:00 p.m., dock 20 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The dock office entered it on Sep 17, 5:10 a.m. | Yes | A7714526 | 2026-09-17 20:00 | 20 | No call needed. | Web browser | Notice E207: no database connection |
| 46 | D | 2026-09-16 | 16:14 | MRTA | 4589701 | New: Fri Sep 18, 2:30 p.m., dock 21 | Server error page (500) | Not booked by this request. The carrier booked again on Sep 16, 5:11 p.m. | Yes | A7714291 | 2026-09-18 14:30 | 21 | No call needed. | Web browser | Program error (dockGroup) |
| 47 | D | 2026-09-17 | 08:54 | ROSW | 4436333 | New: Mon Sep 21, 8:00 p.m., dock 1 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 17, 9:09 a.m. | Yes | A7714763 | 2026-09-21 20:00 | 1 | No call needed. | Booking software or app (okhttp) | Notice E207: no database connection |
| 48 | D | 2026-09-17 | 10:04 | KNSW | 4452862 | New: Sun Sep 20, 6:00 p.m., dock 26 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 17, 10:20 a.m. | Yes | A7714833 | 2026-09-20 18:00 | 26 | No call needed. | Web browser | Notice E207: no database connection |
| 49 | D | 2026-09-18 | 05:59 | MPRT | 4587254 | New: Tue Sep 22, 8:00 a.m., dock 8 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 18, 6:05 a.m. | Yes | A7715450 | 2026-09-22 08:00 | 8 | No call needed. | Booking software (LoadPilot-TMS) | Notice E207: no database connection |
| 50 | D | 2026-09-18 | 06:11 | ROSW | 4514130 | New: Mon Sep 21, 11:30 a.m., dock 16 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 18, 7:00 a.m. | Yes | A7715520 | 2026-09-21 11:30 | 16 | No call needed. | Booking software or app (okhttp) | Notice E207: no database connection |
| 51 | D | 2026-09-18 | 10:32 | PNVL | 4541005 | New: Sat Sep 19, 6:00 a.m., dock 30 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 18, 11:51 a.m. | Yes | A7715814 | 2026-09-19 06:00 | 30 | No call needed. | Booking software (LoadPilot-TMS) | Notice E207: no database connection |
| 52 | D | 2026-09-18 | 13:30 | BTFL | 4550636 | New: Mon Sep 21, 4:00 a.m., dock 19 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 18, 2:48 p.m. | Yes | A7715985 | 2026-09-21 04:00 | 19 | No call needed. | Web browser | Notice E207: no database connection |
| 53 | D | 2026-09-18 | 20:53 | MPRT | 4517668 | New: Sat Sep 26, 4:00 p.m., dock 14 | A page carrying “notice E207”, not a confirmation, sent with a success code (200) | Not booked by this request. The carrier booked again on Sep 18, 9:15 p.m. | Yes | A7716197 | 2026-09-26 16:00 | 14 | No call needed. | Booking software (LoadPilot-TMS) | Notice E207: no database connection |
| 54 | D | 2026-09-18 | 21:37 | KNSW | 4420386 | New: Sun Sep 20, 11:30 a.m., dock 7 | Server error (503) | Not booked by this request. The carrier booked again on Sep 19, 5:38 a.m. | Yes | A7716317 | 2026-09-20 11:30 | 7 | No call needed. | Web browser | Database restarting |
| 55 | D | 2026-09-19 | 07:33 | PDMT | 4513159 | New: Sun Sep 20, 5:30 p.m., dock 24 | Server error page (500) | Not booked by this request. The carrier booked again on Sep 19, 8:45 a.m. | Yes | A7716403 | 2026-09-20 17:30 | 24 | No call needed. | iPhone browser | Program error (dockGroup) |

… (34 more rows and more columns in the original file)

**Sheet: Other calls**

| Eight more requests outside the Exhibit C count that may still have left a load without an appointment |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| These are not failures under Exhibit C and are in none of the percentages. They are here because the carrier may still need a call. |   |   |   |   |   |   |   |   |   |
| Status as of midnight, September 30. Times are Eastern. |   |   |   |   |   |   |   |   |   |
| Date | Time | Carrier | PO number | What the carrier asked for | What the carrier was shown or sent | Why it is not in the count | What became of it | What to tell or ask the carrier | Source |
| 2026-09-10 | 04:19 | BTFL | Not in logs | New appointment (slot not recorded) | Maintenance page (503) | Received during the announced maintenance hour, 4:00 to 5:00 a.m., which Exhibit C excludes | Not booked by this request: the portal was closed for maintenance and it was never processed. The logs do not record the PO number, so they cannot show whether the load was booked later. This carrier’s next booking was PO 4549587 on Sep 10, 9:38 a.m. (A7709227); that may or may not be the same load. | Ask which PO they tried to book at Sep 10, 4:19 a.m. and whether it now has an appointment. | edge01 access log, line 22891 |
| 2026-09-10 | 04:33 | CHMB | Not in logs | New appointment (slot not recorded) | Maintenance page (503) | Received during the announced maintenance hour, 4:00 to 5:00 a.m., which Exhibit C excludes | Not booked by this request: the portal was closed for maintenance and it was never processed. The logs do not record the PO number, so they cannot show whether the load was booked later. This carrier’s next booking was PO 4538943 on Sep 10, 5:40 a.m. (A7709006); that may or may not be the same load. | Ask which PO they tried to book at Sep 10, 4:33 a.m. and whether it now has an appointment. | edge01 access log, line 22907 |
| 2026-09-10 | 04:41 | CQTR | Not in logs | New appointment (slot not recorded) | Maintenance page (503) | Received during the announced maintenance hour, 4:00 to 5:00 a.m., which Exhibit C excludes | Not booked by this request: the portal was closed for maintenance and it was never processed. The logs do not record the PO number, so they cannot show whether the load was booked later. This carrier’s next booking was PO 4538825 on Sep 11, 1:55 p.m. (A7710378); that may or may not be the same load. | Ask which PO they tried to book at Sep 10, 4:41 a.m. and whether it now has an appointment. | edge01 access log, line 22916 |
| 2026-09-10 | 04:56 | CHMB | Not in logs | New appointment (slot not recorded) | Maintenance page (503) | Received during the announced maintenance hour, 4:00 to 5:00 a.m., which Exhibit C excludes | Not booked by this request: the portal was closed for maintenance and it was never processed. The logs do not record the PO number, so they cannot show whether the load was booked later. This carrier’s next booking was PO 4538943 on Sep 10, 5:40 a.m. (A7709006); that may or may not be the same load. | Ask which PO they tried to book at Sep 10, 4:56 a.m. and whether it now has an appointment. | edge01 access log, line 22932 |
| 2026-09-28 | 04:32 | DRLN | 4517820 | New: Wed Sep 30, 9:00 a.m., dock 14 | Refusal: purchase order not found | It is a refusal under the booking rules. But only 2,000 of the 3,214 orders in that day’s file had been loaded, so the order may have been a good one | Not booked. No later booking for this PO in the logs. The logs do not show whether this PO was among the 1,214 orders missing until 11:55 a.m. | Your request for Wed Sep 30, 9:00 a.m., dock 14 was refused because the PO was not found, possibly our error. Was the load delivered? If not, try the booking again. | edge01 access log, line 67633 |
| 2026-09-28 | 07:48 | BRKH | 4559121 | New: Thu Oct 1, 12:30 p.m., dock 21 | Refusal: purchase order not found | It is a refusal under the booking rules. But only 2,000 of the 3,214 orders in that day’s file had been loaded, so the order may have been a good one | Not booked. No later booking for this PO in the logs. The logs do not show whether this PO was among the 1,214 orders missing until 11:55 a.m. | Your request for Thu Oct 1, 12:30 p.m., dock 21 was refused because the PO was not found, possibly our error. Was the load delivered? If not, try the booking again. | edge01 access log, line 68043 |
| 2026-09-28 | 08:23 | KSTN | 4543240 | New: Tue Sep 29, 5:30 a.m., dock 25 | Refusal: purchase order not found | It is a refusal under the booking rules. But only 2,000 of the 3,214 orders in that day’s file had been loaded, so the order may have been a good one | Not booked. No later booking for this PO in the logs. The logs do not show whether this PO was among the 1,214 orders missing until 11:55 a.m. | Your request for Tue Sep 29, 5:30 a.m., dock 25 was refused because the PO was not found, possibly our error. Was the load delivered? If not, try the booking again. | edge01 access log, line 68120 |
| 2026-09-28 | 09:16 | VDLA | 4552944 | New: Tue Sep 29, 10:30 a.m., dock 8 | Refusal: purchase order not found | It is a refusal under the booking rules. But only 2,000 of the 3,214 orders in that day’s file had been loaded, so the order may have been a good one | Not booked. No later booking for this PO in the logs. The logs do not show whether this PO was among the 1,214 orders missing until 11:55 a.m. | Your request for Tue Sep 29, 10:30 a.m., dock 8 was refused because the PO was not found, possibly our error. Was the load delivered? If not, try the booking again. | edge01 access log, line 68248 |

**Sheet: SL-1 outages**

| SL-1 Availability: the minutes in which the portal was not answering |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts in column E are live: they count the minute-by-minute list on the next sheet. |   |   |   |   |   |   |
| Event | Date | From | To (last minute) | Minutes not answering | What happened | Evidence |
| Maintenance overran | 2026-09-10 | 05:00 | 05:16 | 17 | The maintenance announced for 4:00 to 5:00 a.m. ran over. The maintenance page came down at 5:16:52 a.m. | syslog: edge01 “maint-page off”, Sep 10 05:16:52. Access log lines 22937 to 22958, all 503; first success line 22959, 5:17:11. |
| Database restarting | 2026-09-18 | 21:36 | 21:38 | 3 | Both application servers were refused by the database, which said it was “in recovery mode”. The database’s own logs are not in the set, so the reason it restarted is not shown. | Access log lines 45238 to 45242, all 503. Application logs, requests d867cda361e6 and b5ef239ea2ee. |
| Web server down | 2026-09-27 | 05:42 | 06:22 | 41 | edge01, the only way in to the portal from outside, stopped without a normal shutdown and came back at 6:22:49 a.m. The logs do not show why. Requests made in this time left no trace. | Access log: last entry line 65835 at 5:41:11, next line 65836 at 6:23:12. syslog: edge01 boot 06:22:34, journal “uncleanly shut down”, nginx started 06:22:49. |
| Counted minutes not answering |   |   |   | 61 |   |   |
| Announced maintenance (left out) | 2026-09-10 | 04:00 | 04:59 | 60 | Release 4.8.0. Announced in writing August 28, seven Business Days ahead (five required; Labor Day not counted). | Maintenance notice, August 28. syslog: edge01 “maint-page on”, Sep 10 04:00:04. |
| Clock minutes in Service Hours (30 days x 18 hours x 60) |   |   |   | 32400 |   |   |
| Less Excluded Maintenance |   |   |   | 60 |   |   |
| Minutes counted |   |   |   | 32340 |   |   |
| Minutes answering |   |   |   | 32279 |   |   |
| SL-1 result |   |   |   | 0.9981 |   |   |
| Sep 16, 1:18 to 4:01 p.m.: the access log was not being written because its disk was full. Those minutes are proved answering from the application servers’ logs instead (Exhibit C.3(d)). |   |   |   |   |   |   |
| Single requests also went unanswered on Sep 23 and 24, but in each of those minutes other requests were answered, so under Exhibit C the portal counts as answering. |   |   |   |   |   |   |

**Sheet: SL-1 minutes**

| SL-1 Availability: every clock minute in Service Hours, September 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One row per minute, 4:00 a.m. to 9:59 p.m. Eastern. Answering = 1 if at least one request in that minute was answered without a server error. |   |   |   |   |   |   |
| The log entry shown is one that proves the answer (normally the once-a-minute outside monitor). For minutes not answering, it is every entry in that minute. All file names end in 202609.log. |   |   |   |   |   |   |
| Date | Minute | Counted under Exhibit C? | Answering? (1/0) | Log file | Line(s) | Entry |
| 2026-09-01 | 04:00 | Counted | 1 | edge01-access | 283 | Outside monitor, answered 200 at 04:00:12 |
| 2026-09-01 | 04:01 | Counted | 1 | edge01-access | 286 | Outside monitor, answered 200 at 04:01:12 |
| 2026-09-01 | 04:02 | Counted | 1 | edge01-access | 287 | Outside monitor, answered 200 at 04:02:11 |
| 2026-09-01 | 04:03 | Counted | 1 | edge01-access | 289 | Outside monitor, answered 200 at 04:03:12 |
| 2026-09-01 | 04:04 | Counted | 1 | edge01-access | 290 | Outside monitor, answered 200 at 04:04:13 |
| 2026-09-01 | 04:05 | Counted | 1 | edge01-access | 292 | Outside monitor, answered 200 at 04:05:12 |
| 2026-09-01 | 04:06 | Counted | 1 | edge01-access | 293 | Outside monitor, answered 200 at 04:06:13 |
| 2026-09-01 | 04:07 | Counted | 1 | edge01-access | 294 | Outside monitor, answered 200 at 04:07:12 |
| 2026-09-01 | 04:08 | Counted | 1 | edge01-access | 295 | Outside monitor, answered 200 at 04:08:12 |
| 2026-09-01 | 04:09 | Counted | 1 | edge01-access | 297 | Outside monitor, answered 200 at 04:09:12 |
| 2026-09-01 | 04:10 | Counted | 1 | edge01-access | 298 | Outside monitor, answered 200 at 04:10:12 |
| 2026-09-01 | 04:11 | Counted | 1 | edge01-access | 299 | Outside monitor, answered 200 at 04:11:11 |
| 2026-09-01 | 04:12 | Counted | 1 | edge01-access | 300 | Outside monitor, answered 200 at 04:12:13 |
| 2026-09-01 | 04:13 | Counted | 1 | edge01-access | 301 | Outside monitor, answered 200 at 04:13:12 |
| 2026-09-01 | 04:14 | Counted | 1 | edge01-access | 303 | Outside monitor, answered 200 at 04:14:11 |
| 2026-09-01 | 04:15 | Counted | 1 | edge01-access | 305 | Outside monitor, answered 200 at 04:15:12 |
| 2026-09-01 | 04:16 | Counted | 1 | edge01-access | 308 | Outside monitor, answered 200 at 04:16:13 |
| 2026-09-01 | 04:17 | Counted | 1 | edge01-access | 309 | Outside monitor, answered 200 at 04:17:12 |
| 2026-09-01 | 04:18 | Counted | 1 | edge01-access | 312 | Outside monitor, answered 200 at 04:18:12 |
| 2026-09-01 | 04:19 | Counted | 1 | edge01-access | 313 | Outside monitor, answered 200 at 04:19:12 |
| 2026-09-01 | 04:20 | Counted | 1 | edge01-access | 314 | Outside monitor, answered 200 at 04:20:13 |
| 2026-09-01 | 04:21 | Counted | 1 | edge01-access | 316 | Outside monitor, answered 200 at 04:21:13 |
| 2026-09-01 | 04:22 | Counted | 1 | edge01-access | 317 | Outside monitor, answered 200 at 04:22:11 |
| 2026-09-01 | 04:23 | Counted | 1 | edge01-access | 319 | Outside monitor, answered 200 at 04:23:10 |
| 2026-09-01 | 04:24 | Counted | 1 | edge01-access | 320 | Outside monitor, answered 200 at 04:24:13 |
| 2026-09-01 | 04:25 | Counted | 1 | edge01-access | 321 | Outside monitor, answered 200 at 04:25:13 |
| 2026-09-01 | 04:26 | Counted | 1 | edge01-access | 322 | Outside monitor, answered 200 at 04:26:12 |
| 2026-09-01 | 04:27 | Counted | 1 | edge01-access | 323 | Outside monitor, answered 200 at 04:27:12 |
| 2026-09-01 | 04:28 | Counted | 1 | edge01-access | 324 | Outside monitor, answered 200 at 04:28:11 |
| 2026-09-01 | 04:29 | Counted | 1 | edge01-access | 325 | Outside monitor, answered 200 at 04:29:11 |
| 2026-09-01 | 04:30 | Counted | 1 | edge01-access | 326 | Outside monitor, answered 200 at 04:30:10 |
| 2026-09-01 | 04:31 | Counted | 1 | edge01-access | 329 | Outside monitor, answered 200 at 04:31:11 |
| 2026-09-01 | 04:32 | Counted | 1 | edge01-access | 330 | Outside monitor, answered 200 at 04:32:13 |
| 2026-09-01 | 04:33 | Counted | 1 | edge01-access | 332 | Outside monitor, answered 200 at 04:33:10 |
| 2026-09-01 | 04:34 | Counted | 1 | edge01-access | 333 | Outside monitor, answered 200 at 04:34:12 |
| 2026-09-01 | 04:35 | Counted | 1 | edge01-access | 334 | Outside monitor, answered 200 at 04:35:12 |
| 2026-09-01 | 04:36 | Counted | 1 | edge01-access | 335 | Outside monitor, answered 200 at 04:36:11 |
| 2026-09-01 | 04:37 | Counted | 1 | edge01-access | 336 | Outside monitor, answered 200 at 04:37:12 |
| 2026-09-01 | 04:38 | Counted | 1 | edge01-access | 337 | Outside monitor, answered 200 at 04:38:12 |
| 2026-09-01 | 04:39 | Counted | 1 | edge01-access | 338 | Outside monitor, answered 200 at 04:39:11 |
| 2026-09-01 | 04:40 | Counted | 1 | edge01-access | 339 | Outside monitor, answered 200 at 04:40:10 |
| 2026-09-01 | 04:41 | Counted | 1 | edge01-access | 340 | Outside monitor, answered 200 at 04:41:12 |
| 2026-09-01 | 04:42 | Counted | 1 | edge01-access | 342 | Outside monitor, answered 200 at 04:42:12 |
| 2026-09-01 | 04:43 | Counted | 1 | edge01-access | 344 | Outside monitor, answered 200 at 04:43:10 |
| 2026-09-01 | 04:44 | Counted | 1 | edge01-access | 345 | Outside monitor, answered 200 at 04:44:12 |
| 2026-09-01 | 04:45 | Counted | 1 | edge01-access | 346 | Outside monitor, answered 200 at 04:45:11 |
| 2026-09-01 | 04:46 | Counted | 1 | edge01-access | 349 | Outside monitor, answered 200 at 04:46:12 |
| 2026-09-01 | 04:47 | Counted | 1 | edge01-access | 350 | Outside monitor, answered 200 at 04:47:10 |
| 2026-09-01 | 04:48 | Counted | 1 | edge01-access | 353 | Outside monitor, answered 200 at 04:48:12 |
| 2026-09-01 | 04:49 | Counted | 1 | edge01-access | 355 | Outside monitor, answered 200 at 04:49:10 |
| 2026-09-01 | 04:50 | Counted | 1 | edge01-access | 356 | Outside monitor, answered 200 at 04:50:12 |
| 2026-09-01 | 04:51 | Counted | 1 | edge01-access | 357 | Outside monitor, answered 200 at 04:51:11 |
| 2026-09-01 | 04:52 | Counted | 1 | edge01-access | 358 | Outside monitor, answered 200 at 04:52:13 |
| 2026-09-01 | 04:53 | Counted | 1 | edge01-access | 359 | Outside monitor, answered 200 at 04:53:13 |
| 2026-09-01 | 04:54 | Counted | 1 | edge01-access | 360 | Outside monitor, answered 200 at 04:54:10 |
| 2026-09-01 | 04:55 | Counted | 1 | edge01-access | 363 | Outside monitor, answered 200 at 04:55:10 |

… (32,344 more rows in the original file)

**Sheet: SL-2 by day**

| SL-2 and SL-3, day by day |   |   |   |   |
|---|---|---|---|---|
| Live counts from the request list. Late = answered, but after more than 2.0 seconds. |   |   |   |   |
| Day | Requests counted | Failed | Late | Answered within 2.0 s, share of the day |
| 2026-09-01 | 223 | 0 | 3 | 0.9865 |
| 2026-09-02 | 239 | 0 | 4 | 0.9833 |
| 2026-09-03 | 221 | 0 | 7 | 0.9683 |
| 2026-09-04 | 206 | 0 | 2 | 0.9903 |
| 2026-09-05 | 122 | 0 | 3 | 0.9754 |
| 2026-09-06 | 79 | 0 | 1 | 0.9873 |
| 2026-09-07 | 68 | 0 | 1 | 0.9853 |
| 2026-09-08 | 233 | 0 | 8 | 0.9657 |
| 2026-09-09 | 241 | 0 | 2 | 0.9917 |
| 2026-09-10 | 220 | 5 | 4 | 0.9591 |
| 2026-09-11 | 242 | 1 | 5 | 0.9752 |
| 2026-09-12 | 131 | 0 | 0 | 1 |
| 2026-09-13 | 67 | 0 | 2 | 0.9701 |
| 2026-09-14 | 210 | 1 | 5 | 0.9714 |
| 2026-09-15 | 239 | 1 | 4 | 0.9791 |
| 2026-09-16 | 261 | 7 | 8 | 0.9425 |
| 2026-09-17 | 243 | 4 | 6 | 0.9588 |
| 2026-09-18 | 256 | 8 | 23 | 0.8789 |
| 2026-09-19 | 124 | 2 | 12 | 0.8871 |
| 2026-09-20 | 78 | 0 | 8 | 0.8974 |
| 2026-09-21 | 205 | 3 | 24 | 0.8683 |
| 2026-09-22 | 226 | 2 | 34 | 0.8407 |
| 2026-09-23 | 294 | 11 | 27 | 0.8707 |
| 2026-09-24 | 277 | 35 | 10 | 0.8375 |
| 2026-09-25 | 244 | 1 | 3 | 0.9836 |
| 2026-09-26 | 146 | 1 | 3 | 0.9726 |
| 2026-09-27 | 60 | 0 | 1 | 0.9833 |
| 2026-09-28 | 240 | 1 | 7 | 0.9667 |
| 2026-09-29 | 268 | 3 | 9 | 0.9552 |
| 2026-09-30 | 207 | 3 | 7 | 0.9517 |
| Month | 5870 | 89 | 233 | 0.9451 |
| Of which Sep 18 to 24 | 1460 | 61 | 138 | 0.8637 |
| All other days | 4410 | 28 | 95 | 0.9721 |

**Sheet: SL-2 SL-3 by cause**

| SL-2 and SL-3: what lies behind the late and failed requests |   |   |   |   |
|---|---|---|---|---|
| All counts are live formulas on the request list and the failed-request list. |   |   |   |   |
| Cause of failure | Failed requests | Share of all requests | When (Eastern) | What the logs show |
| App server 1 out of memory, Sep 24 | 33 | 0.0056 | Sep 24, 8:32 to 10:04 a.m. | Application server 1 (app01) ran out of memory. From 8:31 a.m. it stood still for 7 to 13 seconds at a time, 475 times, about 77 of the next 93 minutes, until it stopped at 10:04:07. All 33 booking requests sent to it failed. The other server answered all 25 it was sent. |
| Notice E207: no database connection | 32 | 0.0055 | Sep 10 to 30, on 14 days | The program could not get a database connection within a quarter of a second, undid the booking and sent notice E207 with a success code (200). None appears before release 4.8.0 went in on Sep 10. The logs do not record the wording of the notice. |
| App server 1 out of memory, Sep 23 | 10 | 0.0017 | Sep 23, 1:52, 2:37 and 3:26 p.m. | The same server, short of memory, stood still three times for 13 to 16 seconds. Ten carriers’ systems gave up after 10 seconds. All ten requests were in fact carried out afterward. |
| Program error (dockGroup) | 9 | 0.0015 | Sep 10 to 29, on 7 days | “NullPointerException: dockGroup”. This error was in the program before release 4.8.0, but before Sep 10 it had not hit a Harvest Row booking request in September. |
| Maintenance overran | 3 | 0.0005 | Sep 10, 5:03, 5:08 and 5:13 a.m. | Maintenance page still up after the announced hour. |
| Database restarting | 2 | 0.0003 | Sep 18, 9:36 and 9:37 p.m. | Database “in recovery mode”. |
| All failed requests | 89 | 0.0152 |   |   |
| Without the Sep 23 and 24 memory failures | 46 | 0.0078 |   |   |

**Sheet: SL-2 SL-3 requests**

| SL-2 and SL-3: every Harvest Row booking request received at the public address, September 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Create, change and cancel requests from carriers. Our test script and the dock-office kiosks are not Carriers and are not listed. Times are Eastern. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seconds: from the access log (\$request\_time). For the 64 requests of Sep 16, 1:18 to 4:01 p.m., it is the application server’s own time, an estimate that runs about 0.02 seconds short. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Received | Carrier | Request | PO number | Appt. no. | Status code | Seconds | Outcome | Refusal reason | Counted? | Answered within 2.0 s? | Seconds measured or estimated | Log file | Line | Request id | Carrier address |
| 2026-09-01 00:13 | DRLN | Create | 4460062 | A7702123 | 201 | 1.004 | Confirmed |   | Outside Service Hours | Yes | Measured | edge01-access | 17 | 56bc5efa0035 | 203.0.113.241 |
| 2026-09-01 04:02 | RBTH | Create | 4547059 | A7702166 | 201 | 0.368 | Confirmed |   | Counted | Yes | Measured | edge01-access | 288 | 901afd685f3f | 198.51.100.173 |
| 2026-09-01 04:09 | HKRD | Create | 4510629 | A7702167 | 201 | 0.17 | Confirmed |   | Counted | Yes | Measured | edge01-access | 296 | f79737872e9b | 198.51.100.103 |
| 2026-09-01 04:47 | KSTN | Create | 4441799 | A7702185 | 201 | 2.621 | Confirmed |   | Counted | No | Measured | edge01-access | 351 | 2a267f333e7d | 198.51.100.118 |
| 2026-09-01 04:47 | VDLA | Create | 4569421 | A7702186 | 201 | 0.218 | Confirmed |   | Counted | Yes | Measured | edge01-access | 352 | 75046cffcbb2 | 192.0.2.69 |
| 2026-09-01 04:56 | DRLN | Create | 4423347 | A7702189 | 201 | 0.6 | Confirmed |   | Counted | Yes | Measured | edge01-access | 365 | 4d0e6f18e586 | 203.0.113.241 |
| 2026-09-01 05:27 | PDMT | Create | 4422640 | A7702208 | 201 | 0.295 | Confirmed |   | Counted | Yes | Measured | edge01-access | 422 | b6d793f792f6 | 198.51.100.202 |
| 2026-09-01 05:28 | GRNB | Create | 4467928 |   | 409 | 0.238 | Refused | SLOT\_TAKEN | Counted | Yes | Measured | edge01-access | 424 | 42d5e420c602 | 198.51.100.197 |
| 2026-09-01 05:31 | GRNB | Create | 4467928 | A7702212 | 201 | 0.356 | Confirmed |   | Counted | Yes | Measured | edge01-access | 429 | 9f63fb5d9ce4 | 198.51.100.197 |
| 2026-09-01 05:48 | KNSW | Create | 4413034 | A7702216 | 201 | 0.295 | Confirmed |   | Counted | Yes | Measured | edge01-access | 457 | b8a08be2973b | 198.51.100.47 |
| 2026-09-01 05:49 | GWEX | Create | 4562450 | A7702219 | 201 | 0.232 | Confirmed |   | Counted | Yes | Measured | edge01-access | 459 | 21b48962a38b | 192.0.2.72 |
| 2026-09-01 05:50 | CQTR | Create | 4546106 | A7702224 | 201 | 0.446 | Confirmed |   | Counted | Yes | Measured | edge01-access | 462 | d5925b6e0057 | 203.0.113.225 |
| 2026-09-01 05:51 | DRLN | Create | 4411690 | A7702227 | 201 | 0.419 | Confirmed |   | Counted | Yes | Measured | edge01-access | 465 | 2b8270bb4ca7 | 203.0.113.241 |
| 2026-09-01 05:52 | CHMB | Create | 4586311 | A7702230 | 201 | 0.239 | Confirmed |   | Counted | Yes | Measured | edge01-access | 468 | 384d4b494c24 | 192.0.2.88 |
| 2026-09-01 05:54 | CQTR | Create | 4415464 | A7702231 | 201 | 0.221 | Confirmed |   | Counted | Yes | Measured | edge01-access | 473 | 6bcef3c85f31 | 203.0.113.225 |
| 2026-09-01 06:02 | MRTA | Create | 4549171 | A7702242 | 201 | 0.246 | Confirmed |   | Counted | Yes | Measured | edge01-access | 493 | b2576f003577 | 192.0.2.165 |
| 2026-09-01 06:20 | HKRD | Create | 4438015 | A7702250 | 201 | 0.18 | Confirmed |   | Counted | Yes | Measured | edge01-access | 521 | b46b300e98ec | 198.51.100.103 |
| 2026-09-01 06:22 | BTFL | Create | 4498183 | A7702252 | 201 | 0.2 | Confirmed |   | Counted | Yes | Measured | edge01-access | 524 | 6078441eb896 | 198.51.100.39 |
| 2026-09-01 06:22 | PDMT | Create | 4415777 | A7702253 | 201 | 0.38 | Confirmed |   | Counted | Yes | Measured | edge01-access | 525 | 10574a4a2412 | 198.51.100.202 |
| 2026-09-01 06:24 | DRLN | Create | 4567525 | A7702257 | 201 | 0.231 | Confirmed |   | Counted | Yes | Measured | edge01-access | 529 | cd879e0a169d | 203.0.113.241 |
| 2026-09-01 06:29 | KNSW | Create | 4579730 | A7702262 | 201 | 0.519 | Confirmed |   | Counted | Yes | Measured | edge01-access | 539 | 4d1c592b5306 | 198.51.100.47 |
| 2026-09-01 06:31 | DRLN | Create | 4518200 | A7702269 | 201 | 0.217 | Confirmed |   | Counted | Yes | Measured | edge01-access | 548 | 6fcbd9d263af | 203.0.113.241 |
| 2026-09-01 06:45 | KNSW | Create | 4551454 | A7702278 | 201 | 0.457 | Confirmed |   | Counted | Yes | Measured | edge01-access | 586 | 153fd9b57b4f | 198.51.100.47 |
| 2026-09-01 06:52 | DRLN | Create | 4499739 | A7702281 | 201 | 0.195 | Confirmed |   | Counted | Yes | Measured | edge01-access | 604 | 1f52f71b4b59 | 203.0.113.241 |
| 2026-09-01 06:53 | TUCK | Create | 4426051 | A7702282 | 201 | 0.366 | Confirmed |   | Counted | Yes | Measured | edge01-access | 606 | f1eeb2db8ee2 | 198.51.100.171 |
| 2026-09-01 06:56 | HSCH | Create | 4551654 | A7702284 | 201 | 0.594 | Confirmed |   | Counted | Yes | Measured | edge01-access | 610 | dfa11f4cdcdb | 203.0.113.56 |
| 2026-09-01 06:58 | OCMG | Create | 4543386 | A7702287 | 201 | 0.256 | Confirmed |   | Counted | Yes | Measured | edge01-access | 616 | bf9613a7d785 | 192.0.2.75 |
| 2026-09-01 07:02 | HKRD | Create | 4577203 | A7702292 | 201 | 0.137 | Confirmed |   | Counted | Yes | Measured | edge01-access | 632 | 5af452b0d71a | 198.51.100.103 |
| 2026-09-01 07:04 | KSTN | Create | 4584534 | A7702293 | 201 | 0.315 | Confirmed |   | Counted | Yes | Measured | edge01-access | 637 | daeb73accd39 | 198.51.100.118 |
| 2026-09-01 07:05 | DRLN | Create | 4514987 | A7702294 | 201 | 0.437 | Confirmed |   | Counted | Yes | Measured | edge01-access | 640 | c88b97a8aa63 | 203.0.113.241 |
| 2026-09-01 07:15 | RBTH | Create | 4472278 | A7702303 | 201 | 0.353 | Confirmed |   | Counted | Yes | Measured | edge01-access | 662 | 4a516e8646d6 | 198.51.100.173 |
| 2026-09-01 07:16 | HKRD | Create | 4427210 | A7702304 | 201 | 0.19 | Confirmed |   | Counted | Yes | Measured | edge01-access | 666 | 5d955216c1aa | 198.51.100.103 |
| 2026-09-01 07:16 | RBTH | Create | 4591212 | A7702307 | 201 | 0.198 | Confirmed |   | Counted | Yes | Measured | edge01-access | 671 | 0da158c96133 | 198.51.100.173 |
| 2026-09-01 07:18 | OCMG | Create | 4559340 | A7702312 | 201 | 0.457 | Confirmed |   | Counted | Yes | Measured | edge01-access | 676 | 24513423727b | 192.0.2.75 |
| 2026-09-01 07:21 | BTFL | Create | 4557252 | A7702315 | 201 | 0.679 | Confirmed |   | Counted | Yes | Measured | edge01-access | 683 | 01984c87d5b9 | 198.51.100.39 |
| 2026-09-01 07:22 | VDLA | Create | 4497862 | A7702317 | 201 | 0.885 | Confirmed |   | Counted | Yes | Measured | edge01-access | 685 | bad2226dbf03 | 192.0.2.69 |
| 2026-09-01 07:23 | KNSW | Create | 4439126 | A7702320 | 201 | 0.506 | Confirmed |   | Counted | Yes | Measured | edge01-access | 688 | fb3abaabe2da | 198.51.100.47 |
| 2026-09-01 07:26 | PNVL | Create | 4453511 | A7702321 | 201 | 0.179 | Confirmed |   | Counted | Yes | Measured | edge01-access | 693 | e893a6eb751f | 203.0.113.22 |
| 2026-09-01 07:36 | BRKH | Create | 4414293 | A7702329 | 201 | 0.259 | Confirmed |   | Counted | Yes | Measured | edge01-access | 711 | ae4ea0b72c02 | 192.0.2.15 |
| 2026-09-01 07:36 | SWNE | Create | 4461907 | A7702334 | 201 | 0.307 | Confirmed |   | Counted | Yes | Measured | edge01-access | 715 | a79b288886fb | 192.0.2.216 |
| 2026-09-01 07:44 | HKRD | Create | 4437123 |   | 409 | 0.384 | Refused | SLOT\_TAKEN | Counted | Yes | Measured | edge01-access | 735 | 8e4a7fd1fb7b | 198.51.100.103 |
| 2026-09-01 07:47 | HKRD | Create | 4437123 | A7702343 | 201 | 0.32 | Confirmed |   | Counted | Yes | Measured | edge01-access | 744 | 1a9e08a5c110 | 198.51.100.103 |
| 2026-09-01 07:51 | CHMB | Create | 4482859 | A7702349 | 201 | 0.484 | Confirmed |   | Counted | Yes | Measured | edge01-access | 753 | 3d577f9dfec6 | 192.0.2.88 |
| 2026-09-01 07:56 | MPRT | Create | 4485054 | A7702354 | 201 | 0.56 | Confirmed |   | Counted | Yes | Measured | edge01-access | 768 | f3ea98c4771d | 198.51.100.8 |
| 2026-09-01 07:57 | KSTN | Create | 4489033 | A7702357 | 201 | 0.422 | Confirmed |   | Counted | Yes | Measured | edge01-access | 772 | 160e3e4c97dd | 198.51.100.118 |
| 2026-09-01 07:58 | LTHN | Create | 4596318 | A7702361 | 201 | 0.62 | Confirmed |   | Counted | Yes | Measured | edge01-access | 776 | 8d046502de37 | 192.0.2.195 |
| 2026-09-01 08:02 | RBTH | Create | 4512114 | A7702372 | 201 | 0.147 | Confirmed |   | Counted | Yes | Measured | edge01-access | 788 | 02be7d1c5a75 | 198.51.100.173 |
| 2026-09-01 08:04 | ROSW | Create | 4431683 | A7702376 | 201 | 1.079 | Confirmed |   | Counted | Yes | Measured | edge01-access | 795 | 60bd951ee88e | 198.51.100.23 |
| 2026-09-01 08:04 | DRLN | Create | 4526105 | A7702377 | 201 | 0.273 | Confirmed |   | Counted | Yes | Measured | edge01-access | 797 | 6e9b3b4c6a3a | 203.0.113.241 |
| 2026-09-01 08:05 | CHMB | Create | 4592088 | A7702378 | 201 | 0.284 | Confirmed |   | Counted | Yes | Measured | edge01-access | 799 | f6585a8920c2 | 192.0.2.88 |
| 2026-09-01 08:05 | BRKH | Create | 4516584 | A7702379 | 201 | 0.598 | Confirmed |   | Counted | Yes | Measured | edge01-access | 801 | 38f439b121a8 | 192.0.2.15 |
| 2026-09-01 08:17 | BTFL | Create | 4545587 | A7702390 | 201 | 0.514 | Confirmed |   | Counted | Yes | Measured | edge01-access | 823 | a0f447f73b51 | 198.51.100.39 |
| 2026-09-01 08:18 | MRTA | Create | 4593437 | A7702393 | 201 | 0.422 | Confirmed |   | Counted | Yes | Measured | edge01-access | 825 | 9f21edbfbf04 | 192.0.2.165 |
| 2026-09-01 08:28 | HKRD | Create | 4515371 | A7702410 | 201 | 0.283 | Confirmed |   | Counted | Yes | Measured | edge01-access | 848 | 2f94a4734a08 | 198.51.100.103 |
| 2026-09-01 08:45 | GWEX | Create | 4566839 | A7702429 | 201 | 0.277 | Confirmed |   | Counted | Yes | Measured | edge01-access | 891 | b8af845d31d9 | 192.0.2.72 |
| 2026-09-01 08:45 | LNOX | Create | 4411906 | A7702431 | 201 | 0.469 | Confirmed |   | Counted | Yes | Measured | edge01-access | 892 | 0d1d793dc3e6 | 192.0.2.220 |

… (5,906 more rows in the original file)

**Sheet: SL-4 PO file**

| SL-4 Purchase order file: was the full file loaded by 4:30 a.m. Eastern? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The load runs on application server 2 (app02), whose clock ran slow from Sep 4 to Sep 23. The finish time it wrote is corrected here using the next sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Check: application server 1, whose clock was right, logged the moment it was told each load had finished. The two agree within two seconds every day. |   |   |   |   |   |   |   |   |   |   |   |
| Finish times are for the first load of that day’s file that was complete. |   |   |   |   |   |   |   |   |   |   |   |
| Day | Orders in file | Orders loaded by that load | Finish, as written by app02 | app02 clock slow by (seconds) | Finish, true Eastern time | Check: app01 told at | Full file by 4:30 a.m.? | Minutes past 4:30 | Import log lines | app01 log line | Note |
| 2026-09-01 | 2716 | 2716 | 04:17 | 0 | 04:17 | 04:17 | Yes |   | 1-10 | 206 |   |
| 2026-09-02 | 3151 | 3151 | 05:12 | 0 | 05:12 | 05:12 | No | 42.3333 | 18-28 | 2315 | The 3:30 a.m. load failed at 3:52 (“staging table lock not granted”). Restarted by hand at 4:21. |
| 2026-09-03 | 3365 | 3365 | 04:11 | 0 | 04:11 | 04:11 | Yes |   | 29-39 | 4325 |   |
| 2026-09-04 | 2703 | 2703 | 04:11 | 3 | 04:11 | 04:11 | Yes |   | 40-49 | 6399 |   |
| 2026-09-05 | 2667 | 2667 | 04:11 | 24 | 04:11 | 04:11 | Yes |   | 50-59 | 8391 |   |
| 2026-09-06 | 2803 | 2803 | 04:11 | 46 | 04:11 | 04:11 | Yes |   | 60-69 | 9955 |   |
| 2026-09-07 | 1904 | 1904 | 04:12 | 67 | 04:14 | 04:14 | Yes |   | 70-77 | 11283 |   |
| 2026-09-08 | 3040 | 3040 | 04:26 | 88 | 04:27 | 04:27 | Yes |   | 78-88 | 12701 |   |
| 2026-09-09 | 2701 | 2701 | 04:14 | 109 | 04:15 | 04:15 | Yes |   | 89-98 | 14760 |   |
| 2026-09-10 | 3233 | 3233 | 03:38 | 129 | 03:40 | 03:40 | Yes |   | 99-109 | 16836 | Run early, at 2:45 a.m., because of the maintenance. |
| 2026-09-11 | 3210 | 3210 | 04:17 | 152 | 04:19 | 04:19 | Yes |   | 110-120 | 18836 |   |
| 2026-09-12 | 3464 | 3464 | 04:25 | 172 | 04:28 | 04:28 | Yes |   | 121-131 | 20901 |   |
| 2026-09-13 | 2964 | 2964 | 04:12 | 193 | 04:16 | 04:16 | Yes |   | 132-141 | 22479 |   |
| 2026-09-14 | 2714 | 2714 | 04:28 | 215 | 04:31 | 04:31 | No | 1.6167 | 142-151 | 23864 | By app02’s own slow clock this finished before 4:30. |
| 2026-09-15 | 3190 | 3190 | 04:24 | 236 | 04:28 | 04:28 | Yes |   | 152-162 | 25846 |   |
| 2026-09-16 | 2882 | 2882 | 04:17 | 257 | 04:21 | 04:21 | Yes |   | 163-172 | 27948 |   |
| 2026-09-17 | 2876 | 2876 | 04:26 | 278 | 04:31 | 04:31 | No | 1.45 | 173-182 | 30062 | By app02’s own slow clock this finished before 4:30. |
| 2026-09-18 | 3468 | 3468 | 04:13 | 300 | 04:18 | 04:18 | Yes |   | 183-193 | 32158 |   |
| 2026-09-19 | 2768 | 2768 | 04:27 | 321 | 04:32 | 04:32 | No | 2.9 | 194-203 | 34201 | By app02’s own slow clock this finished before 4:30. |
| 2026-09-20 | 2718 | 2718 | 04:15 | 342 | 04:20 | 04:20 | Yes |   | 204-213 | 35707 |   |
| 2026-09-21 | 3405 | 3405 | 04:25 | 363 | 04:31 | 04:31 | No | 1.5667 | 214-224 | 37100 | By app02’s own slow clock this finished before 4:30. |
| 2026-09-22 | 3410 | 3410 | 04:25 | 385 | 04:31 | 04:31 | No | 1.45 | 225-235 | 39105 | By app02’s own slow clock this finished before 4:30. |
| 2026-09-23 | 2672 | 2672 | 04:16 | 405 | 04:23 | 04:23 | Yes |   | 236-245 | 41140 |   |
| 2026-09-24 | 3440 | 3440 | 04:17 | 0 | 04:17 | 04:17 | Yes |   | 246-256 | 43343 |   |
| 2026-09-25 | 3297 | 3297 | 04:12 | 0 | 04:12 | 04:12 | Yes |   | 257-267 | 45433 |   |
| 2026-09-26 | 3053 | 3053 | 04:16 | 0 | 04:16 | 04:16 | Yes |   | 268-278 | 47438 |   |
| 2026-09-27 | 2804 | 2804 | 04:20 | 0 | 04:20 | 04:20 | Yes |   | 279-288 | 49014 |   |
| 2026-09-28 | 3214 | 3214 | 11:55 | 0 | 11:55 | 11:55 | No | 445.817 | 297-307 | 51102 | The 3:30 a.m. load stopped at 2,000 of 3,214 orders and reported “OK” at 4:06. The full file was loaded by hand from 11:02 a.m. |
| 2026-09-29 | 2901 | 2901 | 04:13 | 0 | 04:13 | 04:13 | Yes |   | 308-317 | 52337 |   |
| 2026-09-30 | 2959 | 2959 | 04:14 | 0 | 04:14 | 04:14 | Yes |   | 318-327 | 54466 |   |
| Days missed |   |   |   |   |   |   | 7 |   |   |   |   |

**Sheet: app02 clock**

| How slow app02’s clock was, day by day |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One request a day, seen by both edge01 (right clock) and app02, taken as near as possible to the end of the purchase order load. Slow by = edge01 time less app02 time, zero if under 2 seconds (edge01 logs whole seconds). |   |   |   |   |   |   |
| syslog: app02 lost its time source on Sep 4 (“no selectable sources”). On Sep 23 it reported its clock “wrong by 406.457203 seconds” and put it right at 5:02 a.m. |   |   |   |   |   |   |
| Day | Request id | edge01 access log line | edge01 time | app02 log line | app02 time (as written, Eastern) | app02 slow by (seconds) |
| 2026-09-01 | 899208dd185d | 309 | 2026-09-01 04:17 | 201 | 2026-09-01 04:17 | 0 |
| 2026-09-02 | c43609eb9ca8 | 3142 | 2026-09-02 05:13 | 2345 | 2026-09-02 05:13 | 0 |
| 2026-09-03 | 5374daed7c4d | 5810 | 2026-09-03 04:11 | 4323 | 2026-09-03 04:11 | 0 |
| 2026-09-04 | be79dc0c6909 | 8524 | 2026-09-04 04:11 | 6336 | 2026-09-04 04:11 | 3 |
| 2026-09-05 | bc4a6bda3902 | 11176 | 2026-09-05 04:12 | 8308 | 2026-09-05 04:11 | 24 |
| 2026-09-06 | 4a648a200908 | 13388 | 2026-09-06 04:12 | 9873 | 2026-09-06 04:11 | 46 |
| 2026-09-07 | 557158f0a916 | 15318 | 2026-09-07 04:14 | 11217 | 2026-09-07 04:13 | 67 |
| 2026-09-08 | 8278e24cade5 | 17366 | 2026-09-08 04:28 | 12625 | 2026-09-08 04:26 | 88 |
| 2026-09-09 | 6cb11f1ad132 | 20095 | 2026-09-09 04:14 | 14660 | 2026-09-09 04:12 | 109 |
| 2026-09-10 | df0a38882228 | 22848 | 2026-09-10 03:41 | 16744 | 2026-09-10 03:39 | 129 |
| 2026-09-11 | 360ecfe79088 | 25560 | 2026-09-11 04:20 | 18681 | 2026-09-11 04:17 | 152 |
| 2026-09-12 | 4057ca152a64 | 28298 | 2026-09-12 04:29 | 20752 | 2026-09-12 04:26 | 172 |
| 2026-09-13 | 29199adde99e | 30484 | 2026-09-13 04:16 | 22334 | 2026-09-13 04:12 | 193 |
| 2026-09-14 | 3da73cd79bcd | 32473 | 2026-09-14 04:31 | 23709 | 2026-09-14 04:27 | 215 |
| 2026-09-15 | b4c4a5e67a02 | 35163 | 2026-09-15 04:28 | 25701 | 2026-09-15 04:24 | 236 |
| 2026-09-16 | 50d79e2fe4ed | 37921 | 2026-09-16 04:22 | 27800 | 2026-09-16 04:17 | 257 |
| 2026-09-17 | b31d1a0d7e16 | 40291 | 2026-09-17 04:32 | 29955 | 2026-09-17 04:27 | 278 |
| 2026-09-18 | 15707af4ac26 | 43039 | 2026-09-18 04:19 | 32013 | 2026-09-18 04:14 | 300 |
| 2026-09-19 | 1ae9454e3f2d | 45739 | 2026-09-19 04:33 | 34077 | 2026-09-19 04:27 | 321 |
| 2026-09-20 | 13a7a68bf32a | 47881 | 2026-09-20 04:20 | 35610 | 2026-09-20 04:14 | 342 |
| 2026-09-21 | d23d9eff661d | 49884 | 2026-09-21 04:32 | 36977 | 2026-09-21 04:26 | 363 |
| 2026-09-22 | 9619a9849e20 | 52537 | 2026-09-22 04:30 | 38918 | 2026-09-22 04:23 | 385 |
| 2026-09-23 | 4fd320ebd0ad | 55298 | 2026-09-23 04:24 | 40978 | 2026-09-23 04:17 | 405 |
| 2026-09-24 | 30042dd961e2 | 58132 | 2026-09-24 04:17 | 43162 | 2026-09-24 04:17 | 0 |
| 2026-09-25 | 4f11cd0a3bc8 | 60885 | 2026-09-25 04:13 | 45332 | 2026-09-25 04:13 | 0 |
| 2026-09-26 | 7332102a730e | 63527 | 2026-09-26 04:18 | 47313 | 2026-09-26 04:18 | 0 |
| 2026-09-27 | 5c0a5371b888 | 65731 | 2026-09-27 04:21 | 48939 | 2026-09-27 04:21 | 0 |
| 2026-09-28 | 95ba35efd8ee | 68632 | 2026-09-28 11:56 | 51042 | 2026-09-28 11:56 | 0 |
| 2026-09-29 | ed77b6934eae | 70308 | 2026-09-29 04:14 | 52296 | 2026-09-29 04:14 | 0 |
| 2026-09-30 | 2a9d5aa485d9 | 73111 | 2026-09-30 04:14 | 54456 | 2026-09-30 04:14 | 0 |

**Sheet: Memory**

| Memory held by each application server after clean-up, since release 4.8.0 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each server may use 4,096 MB. Reading = memory still held after the day’s last full round of clean-up (“Pause Young (Mixed)”) in its garbage collector log. |   |   |   |   |   |   |   |   |   |
| Harvest Row requests = creates, changes and cancels handled by that server that day, including the dock-office kiosks. R-squared near 1 means memory has risen in step with bookings, not with time. |   |   |   |   |   |   |   |   |   |
| Before release 4.8.0 (Sep 1 to 9) the same readings stayed between 938 and 1,103 MB on both servers. |   |   |   |   |   |   |   |   |   |
| Server | Started | Day | Reading at | MB held | Growth over the day | Harvest Row requests that day | Harvest Row requests since start | GC log line | Used in average? |
| app01 | 2026-09-10 05:16 | 2026-09-10 | 21:23 | 1162 |   | 123 | 123 | 1078 | No |
| app01 | 2026-09-10 05:16 | 2026-09-11 | 16:01 | 1343 | 181 | 136 | 259 | 1185 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-12 | 17:06 | 1523 | 180 | 75 | 334 | 1285 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-13 | 12:23 | 1574 | 51 | 39 | 373 | 1333 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-14 | 18:05 | 1808 | 234 | 122 | 495 | 1510 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-15 | 21:58 | 2026 | 218 | 146 | 641 | 1733 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-16 | 21:35 | 2238 | 212 | 135 | 776 | 1956 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-17 | 21:22 | 2479 | 241 | 143 | 919 | 2226 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-18 | 22:05 | 2719 | 240 | 133 | 1052 | 2522 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-19 | 23:13 | 2812 | 93 | 61 | 1113 | 2717 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-20 | 21:53 | 2873 | 61 | 53 | 1166 | 2855 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-21 | 23:39 | 3126 | 253 | 125 | 1291 | 3281 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-22 | 22:24 | 3370 | 244 | 125 | 1416 | 3831 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-23 | 22:20 | 3584 | 214 | 168 | 1584 | 4594 | Yes |
| app01 | 2026-09-10 05:16 | 2026-09-24 | 08:24 | 3643 | 59 | 61 | 1645 | 4877 | No |
| app01 | 2026-09-24 10:06 | 2026-09-24 | 17:21 | 1055 |   | 98 | 98 | 5419 | No |
| app01 | 2026-09-24 10:06 | 2026-09-25 | 14:18 | 1286 | 231 | 137 | 235 | 5525 | Yes |
| app01 | 2026-09-24 10:06 | 2026-09-26 | 12:02 | 1405 | 119 | 73 | 308 | 5617 | Yes |
| app01 | 2026-09-24 10:06 | 2026-09-27 | 21:40 | 1520 | 115 | 40 | 348 | 5716 | Yes |
| app01 | 2026-09-24 10:06 | 2026-09-28 | 16:42 | 1666 | 146 | 138 | 486 | 5852 | Yes |
| app01 | 2026-09-24 10:06 | 2026-09-29 | 19:55 | 1917 | 251 | 139 | 625 | 6067 | Yes |
| app01 | 2026-09-24 10:06 | 2026-09-30 | 21:49 | 2171 | 254 | 112 | 737 | 6294 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-10 | 18:50 | 1282 |   | 115 | 115 | 1070 | No |
| app02 | 2026-09-10 05:16 | 2026-09-11 | 18:15 | 1360 | 78 | 130 | 245 | 1207 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-12 | 11:03 | 1467 | 107 | 70 | 315 | 1260 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-13 | 17:33 | 1545 | 78 | 40 | 355 | 1357 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-14 | 18:58 | 1878 | 333 | 118 | 473 | 1525 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-15 | 20:56 | 2008 | 130 | 139 | 612 | 1741 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-16 | 22:49 | 2232 | 224 | 170 | 782 | 1979 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-17 | 20:24 | 2463 | 231 | 126 | 908 | 2233 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-18 | 22:48 | 2673 | 210 | 149 | 1057 | 2525 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-19 | 22:31 | 2786 | 113 | 79 | 1136 | 2710 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-20 | 22:35 | 2843 | 57 | 34 | 1170 | 2848 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-21 | 22:41 | 3102 | 259 | 113 | 1283 | 3258 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-22 | 22:07 | 3310 | 208 | 131 | 1414 | 3793 | Yes |
| app02 | 2026-09-10 05:16 | 2026-09-23 | 05:02 | 3330 | 20 | 3 | 1417 | 3841 | No |
| app02 | 2026-09-23 05:05 | 2026-09-23 | 19:05 | 1282 |   | 157 | 157 | 3955 | No |
| app02 | 2026-09-23 05:05 | 2026-09-24 | 16:48 | 1371 | 89 | 140 | 297 | 4088 | Yes |
| app02 | 2026-09-23 05:05 | 2026-09-25 | 19:47 | 1718 | 347 | 132 | 429 | 4259 | Yes |
| app02 | 2026-09-23 05:05 | 2026-09-26 | 16:23 | 1690 | -28 | 88 | 517 | 4344 | Yes |
| app02 | 2026-09-23 05:05 | 2026-09-27 | 10:09 | 1743 | 53 | 39 | 556 | 4392 | Yes |
| app02 | 2026-09-23 05:05 | 2026-09-28 | 23:22 | 1987 | 244 | 131 | 687 | 4629 | Yes |
| app02 | 2026-09-23 05:05 | 2026-09-29 | 20:46 | 2242 | 255 | 162 | 849 | 4855 | Yes |
| app02 | 2026-09-23 05:05 | 2026-09-30 | 21:09 | 2457 | 215 | 128 | 977 | 5115 | Yes |
| Average growth per server per day, MB |   |   |   |   |   |   |   |   |   |
| Monday to Friday |   |   |   | 220.846 |   |   |   |   |   |
| Saturday |   |   |   | 97.3333 |   |   |   |   |   |
| Sunday |   |   |   | 69.1667 |   |   |   |   |   |
| R-squared, memory held against Harvest Row requests since start |   |   |   |   |   |   |   |   |   |
| app01, from Sep 10 |   |   |   | 0.9989 |   |   |   |   |   |
| app01, from Sep 24 |   |   |   | 0.9931 |   |   |   |   |   |
| app02, from Sep 10 |   |   |   | 0.9948 |   |   |   |   |   |
| app02, from Sep 23 |   |   |   | 0.9779 |   |   |   |   |   |
| What happened at each level in September |   |   |   |   |   |   |   |   |   |
| 2480 | Level on both servers as Sep 18 began. From that day late answers rose from about 4 a day to about 20 (see SL-2 by day). |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Forecast**

| Forecast: when each server runs out of memory again |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| An estimate, worked from the Memory sheet. It assumes nobody restarts either server or changes the program, that memory goes on rising in step with bookings, and that a server which stops restarts itself, as on Sep 24. |   |   |   |   |   |   |   |   |   |
| Yellow cells can be changed. If a server is restarted on purpose, enter 970 in its level for that day and the dates below move. |   |   |   |   |   |   |   |   |   |
| Read dates as good to about one day for October 7 to 9, two days for October 20 to 22, and roughly for anything later. |   |   |   |   |   |   |   |   |   |
| Level at the end of Sep 30, app01 (MB) |   |   |   | 2171 |   |   |   |   |   |
| Level at the end of Sep 30, app02 (MB) |   |   |   | 2457 |   |   |   |   |   |
| Growth per server, Monday to Friday (MB a day) |   |   |   | 220.846 |   |   |   |   |   |
| Growth per server, Saturday |   |   |   | 97.3333 |   |   |   |   |   |
| Growth per server, Sunday |   |   |   | 69.1667 |   |   |   |   |   |
| Level shortly after a restart (MB) |   |   |   | 970 |   |   |   |   |   |
| Answers begin to slow at (MB) |   |   |   | 2480 |   |   |   |   |   |
| Standstills begin at (MB) |   |   |   | 3470 |   |   |   |   |   |
| Server stops at about (MB) |   |   |   | 3650 |   |   |   |   |   |
| Build starts |   |   |   | 2026-10-19 |   |   |   |   |   |
| Build traffic, times September (case 1) |   |   |   | 1.6 |   |   |   |   |   |
| Traffic, times September (case 2, no build) |   |   |   | 1 |   |   |   |   |   |
|   |   | Case 1: build at 1.6 times September |   |   |   | Case 2: traffic stays at September’s level |   |   |   |
| Date | Growth at September’s rate | app01 level (MB) | app01 | app02 level (MB) | app02 | app01 level (MB) | app01 | app02 level (MB) | app02 |
| 2026-10-01 | 220.846 | 2391.85 |   | 2677.85 | Slow | 2391.85 |   | 2677.85 | Slow |
| 2026-10-02 | 220.846 | 2612.69 | Slow | 2898.69 | Slow | 2612.69 | Slow | 2898.69 | Slow |
| 2026-10-03 | 97.3333 | 2710.03 | Slow | 2996.03 | Slow | 2710.03 | Slow | 2996.03 | Slow |
| 2026-10-04 | 69.1667 | 2779.19 | Slow | 3065.19 | Slow | 2779.19 | Slow | 3065.19 | Slow |
| 2026-10-05 | 220.846 | 3000.04 | Slow | 3286.04 | Slow | 3000.04 | Slow | 3286.04 | Slow |
| 2026-10-06 | 220.846 | 3220.88 | Slow | 3506.88 | Standstills | 3220.88 | Slow | 3506.88 | Standstills |
| 2026-10-07 | 220.846 | 3441.73 | Slow | 3727.73 | STOPS | 3441.73 | Slow | 3727.73 | STOPS |
| 2026-10-08 | 220.846 | 3662.58 | STOPS | 1268.58 |   | 3662.58 | STOPS | 1268.58 |   |
| 2026-10-09 | 220.846 | 1203.42 |   | 1489.42 |   | 1203.42 |   | 1489.42 |   |
| 2026-10-10 | 97.3333 | 1300.76 |   | 1586.76 |   | 1300.76 |   | 1586.76 |   |
| 2026-10-11 | 69.1667 | 1369.92 |   | 1655.92 |   | 1369.92 |   | 1655.92 |   |
| 2026-10-12 | 220.846 | 1590.77 |   | 1876.77 |   | 1590.77 |   | 1876.77 |   |
| 2026-10-13 | 220.846 | 1811.62 |   | 2097.62 |   | 1811.62 |   | 2097.62 |   |
| 2026-10-14 | 220.846 | 2032.46 |   | 2318.46 |   | 2032.46 |   | 2318.46 |   |
| 2026-10-15 | 220.846 | 2253.31 |   | 2539.31 | Slow | 2253.31 |   | 2539.31 | Slow |
| 2026-10-16 | 220.846 | 2474.15 |   | 2760.15 | Slow | 2474.15 |   | 2760.15 | Slow |
| 2026-10-17 | 97.3333 | 2571.49 | Slow | 2857.49 | Slow | 2571.49 | Slow | 2857.49 | Slow |
| 2026-10-18 | 69.1667 | 2640.65 | Slow | 2926.65 | Slow | 2640.65 | Slow | 2926.65 | Slow |
| 2026-10-19 | 220.846 | 2994.01 | Slow | 3280.01 | Slow | 2861.5 | Slow | 3147.5 | Slow |
| 2026-10-20 | 220.846 | 3347.36 | Slow | 3633.36 | Standstills | 3082.35 | Slow | 3368.35 | Slow |
| 2026-10-21 | 220.846 | 3700.72 | STOPS | 3986.72 | STOPS | 3303.19 | Slow | 3589.19 | Standstills |
| 2026-10-22 | 220.846 | 1374.07 |   | 1660.07 |   | 3524.04 | Standstills | 3810.04 | STOPS |
| 2026-10-23 | 220.846 | 1727.42 |   | 2013.42 |   | 3744.88 | STOPS | 1350.88 |   |
| 2026-10-24 | 97.3333 | 1883.16 |   | 2169.16 |   | 1162.22 |   | 1448.22 |   |
| 2026-10-25 | 69.1667 | 1993.82 |   | 2279.82 |   | 1231.38 |   | 1517.38 |   |
| 2026-10-26 | 220.846 | 2347.18 |   | 2633.18 | Slow | 1452.23 |   | 1738.23 |   |
| 2026-10-27 | 220.846 | 2700.53 | Slow | 2986.53 | Slow | 1673.08 |   | 1959.08 |   |
| 2026-10-28 | 220.846 | 3053.88 | Slow | 3339.88 | Slow | 1893.92 |   | 2179.92 |   |
| 2026-10-29 | 220.846 | 3407.24 | Slow | 3693.24 | STOPS | 2114.77 |   | 2400.77 |   |
| 2026-10-30 | 220.846 | 3760.59 | STOPS | 1366.59 |   | 2335.62 |   | 2621.62 | Slow |
| 2026-10-31 | 97.3333 | 1236.33 |   | 1522.33 |   | 2432.95 |   | 2718.95 | Slow |
| 2026-11-01 | 69.1667 | 1346.99 |   | 1632.99 |   | 2502.12 | Slow | 2788.12 | Slow |
| 2026-11-02 | 220.846 | 1700.35 |   | 1986.35 |   | 2722.96 | Slow | 3008.96 | Slow |
| 2026-11-03 | 220.846 | 2053.7 |   | 2339.7 |   | 2943.81 | Slow | 3229.81 | Slow |
| 2026-11-04 | 220.846 | 2407.05 |   | 2693.05 | Slow | 3164.65 | Slow | 3450.65 | Slow |
| 2026-11-05 | 220.846 | 2760.41 | Slow | 3046.41 | Slow | 3385.5 | Slow | 3671.5 | STOPS |
| 2026-11-06 | 220.846 | 3113.76 | Slow | 3399.76 | Slow | 3606.35 | Standstills | 1212.35 |   |
| 2026-11-07 | 97.3333 | 3269.49 | Slow | 3555.49 | Standstills | 3703.68 | STOPS | 1309.68 |   |
| 2026-11-08 | 69.1667 | 3380.16 | Slow | 3666.16 | STOPS | 1092.85 |   | 1378.85 |   |
| 2026-11-09 | 220.846 | 3733.52 | STOPS | 1339.52 |   | 1313.69 |   | 1599.69 |   |
| 2026-11-10 | 220.846 | 1406.87 |   | 1692.87 |   | 1534.54 |   | 1820.54 |   |
| 2026-11-11 | 220.846 | 1760.22 |   | 2046.22 |   | 1755.38 |   | 2041.38 |   |

… (22 more rows in the original file)

… (2 more sheets in the original file: Failure log lines, Basis)
