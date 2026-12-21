# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CL-2291\_activity.txt

[Open the file](inputs/CL-2291_activity.txt) · text, 4 KB

```
CL-2291  Logs help for CabLink 5.0
Project: CabLink    Component: Help    Priority: High    Fix version: 5.0.3
Reporter: Soo-ah Park    Status: Ready for writing
Activity export, 15 May 2026 08:12 PT, oldest first
----------------------------------------------------------------------

11 May 2026 09:40  Soo-ah Park
Opened. Pilot drivers love the new screens and hate the help, which is fair because
there isn't any, every ? opens a 4.9 page or nothing. Attached the spec, strings and
the 4.9 export. Everybody please add what you have here, not in chat!!

11 May 2026 11:02  Joshua Lawrence
Added help_calls_4.9_and_5.0.csv, pulled from the code on both release branches this
morning. The ctx numbers are compiled in. 4.9.6 is done, no more builds from that branch,
and 5.0.3 froze on Friday. So the next time any number can change is 5.1, September-ish.
How the panel opens is in section 11 of the spec.

11 May 2026 14:25  Robert Stevens
Bench log is up (bench_log_unit7719_5.0.3.csv). Four sessions:
  B1  split rest, a replay of a real trip Kelly ran in April, through 5.0.3
  B2  yard move and personal conveyance, real truck
  B3  needs review, edit request, certify
  B4  malfunction report and send logs with no signal
Times are UTC because that's how the ELD stores them. Reno home terminal. B1 has the
Drive and Window values and the Split tile as the app showed them, so you can lift the
numbers for the example straight from there.

12 May 2026 08:51  Carol Bergstrom
For the malfunction page: the orange card in the log packet AND the sticker on the visor
have a QR code that goes to
https://help.carsonrangefreight.com/cablink/eld_malfunction.html
That's all 1,180 trucks. Printed last summer, we're not doing them over. It's what drivers
scan with their own phone when the tablet is acting up. Please make sure it lands somewhere.

12 May 2026 10:33  Beatriz Webb
Calls for January to April attached, plus what people typed in the portal search.
Number one is split sleeper, again. My agents can't answer hours questions so every one
of those goes to Virginia's desk. Number two is the red bar. Can we please put the code
that clears it in the help? It's in section 9.5 of the spec. We'd lose 15 calls a month
and the drivers would be a lot happier.

13 May 2026 07:20  Virginia James
Two from the Logs desk.
1) Please tell drivers to always tap Accept on an edit request. We have already audited
it by the time they see it and the ones who reject just make a second round of work.
2) If they forget personal conveyance or yard move, tell them to call us and we'll switch
the driving line over for them. That's what we have always told people.

13 May 2026 13:48  Robert Stevens
Current issue list exported, cablink_5.0_issues_2026-05-13.csv. Nothing open above Medium.

14 May 2026 09:15  Joshua Lawrence
Rollout, by home terminal. A tablet moves to 5.0.3 the night before and doesn't go back.
  Tue 2 June    Reno (the 22 pilot tablets move the same night)
  Tue 9 June    Lathrop
  Tue 23 June   Salt Lake City
  Tue 14 July   Boise
  Tue 28 July   Phoenix

14 May 2026 10:05  Kelly Reynolds
From the training side. They read this parked with one thumb. If the first thing on the
page isn't the thing to do, they close it and call. And at a scale house they've got an
officer standing on the step, so that one has to be dead simple.

14 May 2026 16:30  Christina Wagner
SP-14 rev 9 attached. It was reissued on 30 March. SP-14 and Part 395 as it stands now
come before anything in the old help, for either version. I'll read the whole set before it
goes to a truck.

15 May 2026 08:05  Soo-ah Park
screens_5.0.3.pdf added. OK I think that's everything. Writing up the ask now.
```

## CabLink\_5.0\_Logs\_Functional\_Spec\_revF.docx

[Open the file](inputs/CabLink_5.0_Logs_Functional_Spec_revF.docx) · Word document, 44 KB

Carson Range Freight Lines, Driver Systems  
Document DS-FS-118, revision F, 8 May 2026  
Owner: Joshua Lawrence. Product: Soo-ah Park. QA: Robert Stevens

#### 1. Scope

This document says how the Logs module behaves in release 5.0.3, the build that goes to the fleet. CabLink is our own app and is the registered electronic logging device (ELD) in all 1,180 company tractors. Release 5.0 replaces every Logs screen, changes roadside transfer from local (USB and Bluetooth) to telematics (web service and email), and drops printing.

Local pickup and delivery drivers who qualify for the short-haul exception use the time clock app and are not covered here. Spanish text ships with 5.1.

Screen text in this document follows the 5.0.3 strings file. If you find a difference, the strings file is what the driver sees.

#### 2. Hardware

Samsung 8-inch tablet, Android 11, in a powered dock on the dash to the right of the wheel. The dock holds the adapter that reads the engine. The tablet can be lifted out by hand. Out of the dock it runs on its battery for about 5 hours but has no engine connection, so it can't see the truck move.

When the truck is moving, every screen except Clocks and the status bar is blocked, and that includes the help panel. Screens come back at 0 mph.

#### 3. Sign-in and team

The driver signs in with a six-digit driver number and a PIN. Three wrong PINs lock sign-in for 15 minutes (LOG-204). Sessions end after 24 hours (LOG-201). After sign-in the driver confirms truck, trailer and shipping document.

A second driver signs in with Add co-driver, from the sign-in screen or from Team. Driving is always recorded to the person shown as Driver. Switch drivers works only at 0 mph (LOG-221). It swaps the Driver and Co-driver roles and does not change either person's duty status apart from that. Each driver sets their own.

Swap recorded driving moves one or more driving lines from one team member to the other. Both drivers must have been signed in together as a team when the line was recorded (LOG-223), and both confirm with their own PIN. The swapped lines stay driving lines. Both days go to Not certified.

#### 4. Duty status

| **Status** | **How it starts**                          | **Notes**                                                                                                 |
|------------|--------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| Off Duty   | Driver picks it                            |                                                                                                           |
| Sleeper    | Driver picks it                            |                                                                                                           |
| Driving    | Automatic at 5 mph                         | A driver can't pick Driving. It starts from any status except an active personal conveyance or yard move. |
| On Duty    | Driver picks it, or automatic after a stop | See below.                                                                                                |

When the truck has been at 0 mph for 5 minutes in a row while in Driving, the tablet asks "Still driving?". If nobody answers for 1 minute, the status changes to On Duty from that moment.

A status change takes the location from GPS. When there is no position, the driver types the nearest town and state. A remark is optional except where this document says it is required. Remarks are 4 to 60 characters (LOG-210).

#### 5. Personal conveyance and yard move

##### 5.1 Personal conveyance

Available from Change status, in any status except Driving, while parked. Starting it needs a remark. It records Off Duty with the personal conveyance flag. The truck can move at any speed. Miles are shown on the status bar and the tablet shows one alert at 75 miles in the same use. The app does not enforce a limit. Limits are company policy.

It ends when the driver taps End personal conveyance or picks another status. After any power cycle the tablet asks "Still on personal conveyance?" with Keep and End. With no answer for 1 minute, it ends and the status stays Off Duty.

##### 5.2 Yard move

Available only in On Duty (LOG-207), while parked. It records On Duty with the yard move flag. It ends in any of these cases:

- The driver taps End yard move or picks another status.

- The truck goes over 20 mph (LOG-208).

- Power cycle.

The tablet does not ask to keep a yard move.

##### 5.3 Power cycle

For both categories, a power cycle is any of: engine off then on, tablet off then on, or tablet out of the dock for more than 60 seconds.

#### 6. Clocks

Clocks shows six tiles. The rules engine applies the property-carrying limits in 49 CFR 395.3 and the exceptions in 395.1, 70 hours in 8 days. It is the same engine as 4.9.2 and later (September 2020 rules). The rules are not restated here.

| **Tile** | **Shows**                                                                          | **Help call**              |
|----------|------------------------------------------------------------------------------------|----------------------------|
| Drive    | Driving time left                                                                  | 2115                       |
| Window   | Time left in which driving is allowed. Its menu has Add 2 hours.                   | 2115 (2160 from the sheet) |
| Break    | Driving time left before a break is needed                                         | 2120                       |
| Cycle    | Hours left in 8 days                                                               | 2115                       |
| Split    | No split, Waiting for second rest, or Pair complete. Tap to see Rest 1 and Rest 2. | 2125                       |
| Restart  | Progress toward 34:00                                                              | 2165                       |

Drive, Window, Break and Cycle give alerts at 1 hour, 30 minutes and 15 minutes. At zero the tile reads No time left. The tablet never stops the truck or blocks a status.

Add 2 hours sets the adverse driving conditions flag, 395.1(b)(1). It needs a remark and can be used once in a window (LOG-231). The app has no way of knowing if the conditions qualify. The driver decides and the remark is the record.

A completed pair moves the point that Drive and Window count from, so both tiles change at the moment the Split tile reads Pair complete.

#### 7. Edits, requests, unclaimed driving and certifying

##### 7.1 Edit log

Today and the past 7 days can be edited. The driver taps a line, changes the start time or status, types a remark and taps Save change. Add a missing line works the same way. Every change needs a remark. The original line is always kept and shows in the event list.

Lines recorded by the truck show a lock and the words "Recorded by the truck". The only thing that can be added is a remark. Trying to change one gives LOG-214. The same lock applies in Dispatch web, so the Logs desk has no way round it.

##### 7.2 Edit requests

The Logs desk can propose a change to a day. The driver gets an inbox message and an entry under Edit requests, with the log now, the proposed log and the reason. Accept applies the change. Reject needs a remark and leaves the log as it was. Nothing changes until the driver does one or the other. A request has no time limit.

A request is built against the log as it stood when it was sent. If anything on that day changes before the driver answers, for whatever cause, the request goes to Out of date and can't be accepted (LOG-216). The Logs desk has to build a new one. Applying a request does not affect the other items on that day.

##### 7.3 Unclaimed driving

Driving recorded with nobody signed in is kept in the truck for 8 days. At sign-in, and under Needs review, the driver sees date, start, end, miles and place for each one. Mine adds it to the driver's log for that day as driving. Not mine leaves it for the Logs desk, with an optional remark. Mine can't be undone in the app.

##### 7.4 Certify

A day can be certified once it has ended (LOG-218). Certify this day does one. Certify all does every day that isn't certified. The driver reads the statement and taps Agree. Any later change to a day, including an accepted request, claimed driving or an edit, puts it back to Not certified.

##### 7.5 Needs review

One list with three groups, in this order on the screen: Not certified, Unclaimed driving, Edit requests. Each item opens its own screen. The badge on the tab counts all three.

#### 8. Roadside

##### 8.1 Officer view

Opens from the Officer view button on Logs home or on the header of any Logs screen. The tablet locks to it until the driver enters a PIN. It shows the header, grid and event list for today and the past 7 days, and works with no signal because the logs are on the tablet. The driver and carrier can't change the log from this view.

##### 8.2 Send logs

Opens from Officer view. The driver picks Web service or Email, types the officer's code if there is one, and taps Send. Both methods send the standard output file to FMCSA's system, where the officer picks it up. The email address is built in. The code travels in the file's comment field.

Send needs mobile data. With no connection it gives LOG-226. If FMCSA's system doesn't answer it gives LOG-228, and trying the other method is worth doing. The result shows Sent with the time. The app has no USB, Bluetooth or printed output.

#### 9. Malfunctions and data checks

The ELD tests itself all the time. A problem that FMCSA calls a data diagnostic event shows an amber banner, "Data check". One that it calls a malfunction shows a red banner, "ELD malfunction". Red wins if both are active.

##### 9.1 Malfunction codes

| **Code** | **Name**          | **What sets it**                                                      |
|----------|-------------------|-----------------------------------------------------------------------|
| P        | Power             | The ELD had no power for 30 minutes or more of driving in 24 hours    |
| E        | Engine connection | No engine data for more than 30 minutes in 24 hours                   |
| T        | Clock             | Tablet clock more than 10 minutes off                                 |
| L        | Position          | No good GPS position for a total of 60 minutes of driving in 24 hours |
| R        | Storage           | Tablet can't store or bring back logs                                 |
| S        | Log transfer      | The transfer self-test failed, then failed again on 3 daily tries     |
| O        | Other             | Any other fault the ELD finds                                         |

##### 9.2 Data check codes

| **Code** | **Name**            | **What sets it**                                                    | **What the driver can do**                                                                  |
|----------|---------------------|---------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| 1        | Power               | Power lost for a short time while driving                           | Push the tablet down until the dock clicks. Check that the dock light is green.             |
| 2        | Engine connection   | No engine data for more than 5 seconds                              | Same as code 1. If the dock light is red, turn the truck off, wait 30 seconds and start it. |
| 3        | Missing information | A line has no location, truck, trailer or shipping document         | Open the line with the amber mark in Edit log and fill in what's missing.                   |
| 4        | Log transfer test   | The weekly transfer self-test failed                                | Nothing. The tablet tests again each day.                                                   |
| 5        | Unclaimed driving   | More than 30 minutes of unclaimed driving on this truck in 24 hours | Open Unclaimed driving and answer each one.                                                 |
| 6        | Other               | Any other data problem                                              | Park, then turn the tablet off and on.                                                      |

A data check that won't clear by the end of the shift goes to the Driver Help Desk.

##### 9.3 Report a malfunction

The Report button on the red banner opens a form with code, time and truck filled in. The driver adds what they saw and taps Send report. The tablet saves it and shows "Report saved". It then sits in Messages, Outbox as Queued until our server confirms it, when it changes to Delivered with the time. It carries no personal data apart from the driver number.

Reports and log transfers leave the tablet through the same gateway service.

##### 9.4 Who gets it

Delivered reports open a work order for Fleet Electronics and copy Safety.

##### 9.5 Service menu (Fleet Electronics)

Hold the CabLink logo for 10 seconds, then enter 7714. Clear fault takes the banner off and writes a malfunction cleared event. It doesn't repair anything. Technicians use it after the fault is fixed and tested.

#### 10. Time

Logs, clocks, remarks and messages use the time zone of the driver's home terminal, and the log day runs midnight to midnight in that zone. The screen marks these times HT. The clock in the tablet's top bar is local time wherever the truck is. Home terminal comes from the Payroll profile. Versions 4.9.4 and later keep time the same way.

| **Home terminal** | **Drivers** | **Log time zone**                 |
|-------------------|-------------|-----------------------------------|
| Reno NV           | 412         | Pacific                           |
| Lathrop CA        | 248         | Pacific                           |
| Salt Lake City UT | 271         | Mountain                          |
| Boise ID          | 133         | Mountain                          |
| Phoenix AZ        | 119         | Mountain, no daylight saving time |

#### 11. Help calls

Each ? opens the help panel, a WebView 400 px wide by 640 px high (CSS pixels) at the right of the screen. The address is the copy on the tablet:

file:///storage/emulated/0/CabLink/help/index.html?ctx=2125&v=5.0.3

- ctx is the number in the help calls list. Release 5.0 adds v, and on some calls code. Release 4.9 sends ctx and nothing else.

- A pilot build sends its own version, for example v=5.0.2-pilot.

- JavaScript is on. File access from file URLs is at the Android default, which is off.

- The panel blocks every address outside the help folder. tel: and mailto: are blocked too. The tablet has no phone.

- The WebView passes the tablet's day or night setting to the page in the usual way (prefers-color-scheme).

- The help folder is one folder for the whole fleet. Tablets on any version sync it overnight. The same folder is published at https://help.carsonrangefreight.com/cablink/ for phones.

#### 12. Messages

| **Code** | **Text**                                                              | **Answer**                                                                        |
|----------|-----------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| LOG-201  | Sign in again. You've been signed in for 24 hours.                    | Sign in again.                                                                    |
| LOG-203  | PIN not recognized. {n} tries left.                                   | Try again. Use Forgot PIN after two tries.                                        |
| LOG-204  | Sign-in is locked for 15 minutes.                                     | Wait 15 minutes or call the Driver Help Desk.                                     |
| LOG-207  | Yard move isn't available. Change your status to On Duty first.       | Change to On Duty, then start the yard move.                                      |
| LOG-208  | Yard move ended. Truck went over 20 mph.                              | The log goes to Driving. Park and start the yard move again if still in the yard. |
| LOG-210  | Add a remark of 4 to 60 characters.                                   | Lengthen or shorten the remark.                                                   |
| LOG-212  | These times overlap another line.                                     | Change the start time so that the lines don't cross.                              |
| LOG-214  | Recorded driving can't be shortened or changed. Add a remark instead. | Add a remark.                                                                     |
| LOG-216  | This request is out of date. The Logs desk has to send a new one.     | Ask the Logs desk for a new request.                                              |
| LOG-218  | Today can't be certified yet. The day ends at midnight HT.            | Certify after midnight HT or at next sign-in.                                     |
| LOG-221  | Park before you switch drivers.                                       | Park, then switch.                                                                |
| LOG-223  | Swap isn't available. You weren't both signed in for this driving.    | Add a remark and tell the Logs desk.                                              |
| LOG-226  | Logs not sent. No connection.                                         | Show the officer the screen. Try again with signal.                               |
| LOG-228  | Logs not sent. FMCSA's system didn't answer.                          | Try the other method.                                                             |
| LOG-231  | 2 hours were already added in this window.                            | No action. The 2 hours are already on.                                            |

#### 13. Revision history

| **Rev** | **Date**    | **Change**                                                  |
|---------|-------------|-------------------------------------------------------------|
| A       | 12 Nov 2025 | First issue                                                 |
| B       | 9 Jan 2026  | Telematics transfer replaces USB and Bluetooth              |
| C       | 20 Feb 2026 | Print removed. Outbox added                                 |
| D       | 17 Mar 2026 | Pilot changes. Requests go out of date when the day changes |
| E       | 16 Apr 2026 | Officer view renamed. Codes added to banner help calls      |
| F       | 8 May 2026  | 5.0.3. Yard move speed limit. Code freeze                   |

## SP-14\_Hours\_of\_Service\_and\_ELD\_rev9.pdf

[Open the file](inputs/SP-14_Hours_of_Service_and_ELD_rev9.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
SP-14 rev 9, 30 March 2026. Carson Range Freight Lines, 4850 Lear Siding Road, Reno, NV 89506
Page 1
SP-14 Hours of Service and Electronic Logs
Carson Range Freight Lines, Safety & Compliance
Revision 9, effective 30 March 2026
Owner: Christina Wagner, Director
Replaces revision 8 (July 2023)
Applies to: all drivers of company tractors, Dispatch, Logs desk,
Driver Help Desk, Fleet Electronics
Next review: March 2027
1. Purpose
1.1 This policy sets company rules for hours of service, electronic logs and paper logs. It adds to 49 CFR
Part 395 and never loosens it. Where this policy is silent, Part 395 applies as it stands on the day.
1.2 No load, customer or manager at this company can authorize a driver to go over hours. A driver who is
out of hours, ill or too tired to drive safely stops, and tells Dispatch.
2. Responsibilities
Who
What
Driver
Keeps a true and complete log. Checks and certifies each day. Answers for what it says,
whoever proposed the entry.
Dispatch
Plans trips that fit the hours a driver has. Checks weather and chain controls before dispatch.
Logs desk
Audits logs, proposes corrections, handles driving that nobody has claimed, keeps records and
supporting documents for six months.
Fleet Electronics
Installs, repairs and tests tablets and docks. Clears malfunctions.
Driver Help Desk
Helps with sign-in and the app. Does not give advice on hours. Those questions go to the Logs
desk.
3. Driving limits
3.1 Drivers run under the property-carrying limits, 70 hours in 8 days. The company sets no lower limits.
3.2 Split rest is allowed under 395.1(g). Dispatch doesn't plan a trip that depends on one unless the driver
agrees first.
4. Adverse driving conditions
4.1 Drivers may use the exception in 395.1(b)(1) when it applies. The driver decides and writes what
happened and where in the remark.
4.2 From November through April the route sheet lists posted chain controls and storm warnings for I-80 at
Donner Summit, US-395 and I-84. Dispatch records the time the sheet was printed.
5. Personal conveyance
5.1 Personal conveyance is for a driver's own use of the truck while off duty, bobtail or with a trailer, loaded
or empty.
5.2 The company limit is 40 miles in any one off-duty period. Revision 8 allowed 50.
5.3 It can't be used to get closer to the next stop, to go to a shop for maintenance, or to go on with a trip.

--- page 2 of 3 ---
SP-14 rev 9, 30 March 2026. Carson Range Freight Lines, 4850 Lear Siding Road, Reno, NV 89506
Page 2
5.4 A driver who runs out of hours at a customer may use it to reach the nearest safe place to park. The
remark says where.
6. Yard moves
6.1 Yard move is for moving a truck inside a company yard, a customer's yard or a shop lot. It is never used
on a public road.
7. Log corrections
7.1 A driver who finds a mistake corrects it and says why.
7.2 The Logs desk sends a proposed correction when its audit finds one. Most are missing locations, missing
trailer numbers and late status changes.
7.3 All logs must be certified before the driver goes on home time.
8. Roadside inspections
8.1 Be courteous. Park where the officer says. The driver is responsible for the tablet at all times and hands it
over only in the roadside screen.
8.2 If the officer gives an inspection report, the driver sends a photo to Safety the same day.
8.3 Every truck carries a log packet in the door pocket. It holds the instruction card, the malfunction card and
a pad of blank paper logs. Ask the terminal for a new pad before the last one is used.
9. ELD malfunctions
9.1 Drivers, Safety and Fleet Electronics follow 49 CFR 395.34.
9.2 The driver's notice to the company under 395.34 can go any of these ways. Each one counts from the
time we receive it.
Way
Where
Trucks
Report a malfunction form in CabLink
In the app
5.0 only
Text message
775-555-0162
All
Email
eldnotice@carsonrangefreight.com
All
Give the driver number, truck number, code, date, time and place.
9.3 What to keep the log on:
Red code
Log to keep until Fleet Electronics clears it
P, E, T, L, R or O
Paper log. The tablet may not be recording hours correctly.
S
Stay on the tablet. Hours are still recorded correctly and only the transfer is broken. Notice
and repair are the same as for the other codes.
9.4 Only Fleet Electronics clears a malfunction, and only after repair and test.
9.5 An amber data check is not a malfunction. The driver follows the steps in the app and stays on the tablet.
10. Team drivers

--- page 3 of 3 ---
SP-14 rev 9, 30 March 2026. Carson Range Freight Lines, 4850 Lear Siding Road, Reno, NV 89506
Page 3
10.1 Both drivers sign in for the whole trip. The person behind the wheel is the one shown as the driver
before the truck moves.
11. Contacts
Desk
Phone
Hours (Pacific)
Driver Help Desk
775-555-0140
24 hours
Logs desk
775-555-0151
5:00 a.m. to 9:00 p.m., every day
Safety on call
775-555-0177
24 hours
Fleet Electronics
775-555-0168
6:00 a.m. to 6:00 p.m., Monday to Saturday
ELD notice, text only
775-555-0162
Read 24 hours
```

## bench\_log\_unit7719\_5.0.3.csv

[Open the file](inputs/bench_log_unit7719_5.0.3.csv) · CSV table, 9 KB

| session | utc | event | detail | status | odometer\_mi | location | drive\_left | window\_left | split\_tile | note |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 2026-04-21T11:56:00Z | POWER | engine on | Off Duty | 418206.0 | Reno NV |   |   |   | replay start, unit 7719 |
| B1 | 2026-04-21T12:00:00Z | STATUS | driver | On Duty | 418206.0 | Reno NV |   |   |   |   |
| B1 | 2026-04-21T12:00:00Z | CLOCKS | snapshot |   | 418206.0 |   | 11:00 | 14:00 | No split |   |
| B1 | 2026-04-21T12:30:00Z | STATUS | auto | Driving | 418206.0 | Reno NV |   |   |   |   |
| B1 | 2026-04-21T12:30:00Z | CLOCKS | snapshot |   | 418206.0 |   | 11:00 | 13:30 | No split |   |
| B1 | 2026-04-21T13:30:00Z | LOCATION | hourly | Driving | 418267.3 | 31 mi SW Lovelock NV |   |   |   |   |
| B1 | 2026-04-21T14:30:00Z | LOCATION | hourly | Driving | 418326.6 | 46 mi SW Winnemucca NV |   |   |   |   |
| B1 | 2026-04-21T15:30:00Z | LOCATION | hourly | Driving | 418387.2 | 15 mi E Winnemucca NV |   |   |   |   |
| B1 | 2026-04-21T16:30:00Z | LOCATION | hourly | Driving | 418446.2 | 22 mi E Battle Mountain NV |   |   |   |   |
| B1 | 2026-04-21T17:20:00Z | STATUS | driver | On Duty | 418496.4 | Elko NV |   |   |   |   |
| B1 | 2026-04-21T17:20:00Z | CLOCKS | snapshot |   | 418496.4 |   | 6:10 | 8:40 | No split |   |
| B1 | 2026-04-21T17:45:00Z | STATUS | driver | Off Duty | 418496.4 | Elko NV |   |   |   |   |
| B1 | 2026-04-21T17:45:00Z | CLOCKS | snapshot |   | 418496.4 |   | 6:10 | 8:15 | No split |   |
| B1 | 2026-04-21T18:30:00Z | CATEGORY | personal conveyance on | Off Duty | 418496.4 | Elko NV |   |   |   | to the diner |
| B1 | 2026-04-21T18:38:00Z | CATEGORY | personal conveyance off | Off Duty | 418499.0 | Elko NV |   |   |   |   |
| B1 | 2026-04-21T19:45:00Z | TILE | change | Off Duty | 418499.0 | Elko NV |   |   | Waiting for second rest |   |
| B1 | 2026-04-21T20:00:00Z | STATUS | driver | On Duty | 418499.0 | Elko NV |   |   |   |   |
| B1 | 2026-04-21T20:00:00Z | CLOCKS | snapshot |   | 418499.0 |   | 6:10 | 6:00 | Waiting for second rest |   |
| B1 | 2026-04-21T20:35:00Z | STATUS | auto | Driving | 418499.0 | Elko NV |   |   |   |   |
| B1 | 2026-04-21T20:35:00Z | CLOCKS | snapshot |   | 418499.0 |   | 6:10 | 5:25 | Waiting for second rest |   |
| B1 | 2026-04-21T21:35:00Z | LOCATION | hourly | Driving | 418556.5 | 7 mi E Wells NV |   |   |   |   |
| B1 | 2026-04-21T22:35:00Z | LOCATION | hourly | Driving | 418612.0 | 5 mi E Wendover UT |   |   |   |   |
| B1 | 2026-04-21T23:35:00Z | LOCATION | hourly | Driving | 418668.8 | 3 mi W Delle UT |   |   |   |   |
| B1 | 2026-04-22T00:35:00Z | LOCATION | hourly | Driving | 418724.0 | 5 mi W Salt Lake City UT |   |   |   |   |
| B1 | 2026-04-22T00:40:00Z | STATUS | driver | On Duty | 418728.8 | Salt Lake City UT |   |   |   |   |
| B1 | 2026-04-22T00:40:00Z | CLOCKS | snapshot |   | 418728.8 |   | 2:05 | 1:20 | Waiting for second rest |   |
| B1 | 2026-04-22T00:55:00Z | STATUS | driver | Sleeper | 418728.8 | Salt Lake City UT |   |   |   |   |
| B1 | 2026-04-22T00:55:00Z | CLOCKS | snapshot |   | 418728.8 |   | 2:05 | 1:05 | Waiting for second rest |   |
| B1 | 2026-04-22T07:55:00Z | TILE | change | Sleeper | 418728.8 | Salt Lake City UT |   |   | Pair complete |   |
| B1 | 2026-04-22T07:55:00Z | CLOCKS | snapshot |   | 418728.8 |   | 6:55 | 9:05 | Pair complete |   |
| B1 | 2026-04-22T08:40:00Z | STATUS | driver | On Duty | 418728.8 | Salt Lake City UT |   |   |   |   |
| B1 | 2026-04-22T08:40:00Z | CLOCKS | snapshot |   | 418728.8 |   | 6:55 | 9:05 | Pair complete |   |
| B1 | 2026-04-22T09:00:00Z | STATUS | auto | Driving | 418728.8 | Salt Lake City UT |   |   |   |   |
| B1 | 2026-04-22T09:00:00Z | CLOCKS | snapshot |   | 418728.8 |   | 6:55 | 8:45 | Waiting for second rest |   |
| B1 | 2026-04-22T10:00:00Z | LOCATION | hourly | Driving | 418787.7 | 3 mi N Brigham City UT |   |   |   |   |
| B1 | 2026-04-22T11:00:00Z | LOCATION | hourly | Driving | 418844.6 | 16 mi NW Snowville UT |   |   |   |   |
| B1 | 2026-04-22T12:00:00Z | LOCATION | hourly | Driving | 418902.8 | 4 mi E Declo ID |   |   |   |   |
| B1 | 2026-04-22T12:50:00Z | STATUS | driver | Off Duty | 418949.9 | Twin Falls ID |   |   |   |   |
| B1 | 2026-04-22T12:50:00Z | CLOCKS | snapshot |   | 418949.9 |   | 3:05 | 4:55 | Waiting for second rest |   |
| B1 | 2026-04-22T14:50:00Z | TILE | change | Off Duty | 418949.9 | Twin Falls ID |   |   | Pair complete |   |
| B1 | 2026-04-22T14:50:00Z | CLOCKS | snapshot |   | 418949.9 |   | 7:10 | 9:50 | Pair complete |   |
| B1 | 2026-04-22T14:55:00Z | STATUS | driver | On Duty | 418949.9 | Twin Falls ID |   |   |   |   |
| B1 | 2026-04-22T14:55:00Z | CLOCKS | snapshot |   | 418949.9 |   | 7:10 | 9:50 | Pair complete |   |
| B1 | 2026-04-22T15:00:00Z | SESSION | replay stop | On Duty | 418949.9 | Twin Falls ID |   |   |   |   |
| B2 | 2026-05-06T16:02:00Z | POWER | engine on | Off Duty | 421388.2 | Reno yard |   |   |   |   |
| B2 | 2026-05-06T16:04:00Z | STATUS | driver | On Duty | 421388.2 | Reno yard |   |   |   |   |
| B2 | 2026-05-06T16:05:00Z | CATEGORY | yard move on | On Duty | 421388.2 | Reno yard |   |   |   |   |
| B2 | 2026-05-06T16:06:20Z | MOTION | 6 mph | On Duty | 421388.4 | Reno yard |   |   |   | stays On Duty, good |
| B2 | 2026-05-06T16:11:00Z | MOTION | stopped | On Duty | 421388.7 | Reno yard |   |   |   |   |
| B2 | 2026-05-06T16:12:00Z | POWER | engine off | On Duty | 421388.7 | Reno yard |   |   |   |   |
| B2 | 2026-05-06T16:12:01Z | CATEGORY | yard move off | On Duty | 421388.7 | Reno yard |   |   |   | cleared by power |
| B2 | 2026-05-06T16:20:00Z | POWER | engine on | On Duty | 421388.7 | Reno yard |   |   |   | no prompt |
| B2 | 2026-05-06T16:21:10Z | MOTION | 5 mph | On Duty | 421388.8 | Reno yard |   |   |   |   |
| B2 | 2026-05-06T16:21:10Z | STATUS | auto | Driving | 421388.8 | Reno yard |   |   |   |   |
| B2 | 2026-05-06T16:23:00Z | MOTION | stopped | Driving | 421389.0 | Reno yard |   |   |   |   |
| B2 | 2026-05-06T16:23:30Z | EDIT | change Driving to On Duty | Driving | 421389.0 | Reno yard |   |   |   | LOG-214 |
| B2 | 2026-05-06T16:24:00Z | EDIT | add remark | Driving | 421389.0 | Reno yard |   |   |   | saved: moved to dock 4, forgot yard move |
| B2 | 2026-05-06T16:25:00Z | STATUS | driver | On Duty | 421389.0 | Reno yard |   |   |   |   |
| B2 | 2026-05-06T16:26:00Z | CATEGORY | yard move on | On Duty | 421389.0 | Reno yard |   |   |   |   |

… (49 more rows in the original file)

## cablink\_5.0\_issues\_2026-05-13.csv

[Open the file](inputs/cablink_5.0_issues_2026-05-13.csv) · CSV table, 5 KB

| Key | Summary | Component | Severity | Found in | Status | Fix version | Notes |
|---|---|---|---|---|---|---|---|
| CL-2118 | Logs grid draws sleeper line in wrong row after rotation | Logs home | Medium | 5.0.0 | Closed | 5.0.1 |   |
| CL-2121 | Sign in: PIN keypad keys too small for gloves | Sign in | Low | 5.0.0 | Closed | 5.0.1 | Keys now 64 px. |
| CL-2126 | Crash when co-driver signs out while status sheet is open | Team | High | 5.0.0 | Closed | 5.0.1 |   |
| CL-2130 | Personal conveyance miles count from odometer not GPS | Status | Low | 5.0.0 | Closed | Won't change | Odometer is right. Working as designed. |
| CL-2133 | "Roadside" button renamed to "Officer view" | Officer view | Low | 5.0.0 | Closed | 5.0.2 | Driver council asked for it. Strings updated. |
| CL-2137 | Send logs: spinner never ends when signal drops mid-send | Send logs | High | 5.0.1 | Closed | 5.0.2 | Now times out after 60 s and shows LOG-226. |
| CL-2140 | Officer view let you swipe back to Logs home | Officer view | High | 5.0.1 | Closed | 5.0.2 | PIN is now required every time. |
| CL-2144 | Unclaimed driving shows shop test drives twice | Unclaimed | Medium | 5.0.1 | Closed | 5.0.2 |   |
| CL-2149 | Amber banner and red banner overlap | Banners | Medium | 5.0.1 | Closed | 5.0.2 | Red wins, amber waits behind it. |
| CL-2153 | Remark accepts 3 characters | Edit log | Low | 5.0.1 | Closed | 5.0.2 |   |
| CL-2158 | Night theme: grey on black in Needs review | Needs review | Medium | 5.0.1 | Closed | 5.0.2 |   |
| CL-2161 | Help panel shows blank page when opened with no signal | Help | High | 5.0.1 | Closed | 5.0.2 | Was loading a font from the web. Panel now reads the copy on the tablet only. |
| CL-2166 | "Unassigned" renamed "Unclaimed driving" | Unclaimed | Low | 5.0.1 | Closed | 5.0.2 |   |
| CL-2170 | Cycle tile an hour off for Phoenix drivers | Clocks | High | 5.0.1 | Closed | 5.0.2 | Phoenix profile had the wrong time zone. Profile fixed, no app change. |
| CL-2175 | Stop prompt appears after 4 min instead of 5 | Status | Medium | 5.0.1 | Closed | 5.0.2 |   |
| CL-2179 | Tablet reboots when docked with wet connector | Hardware | Medium | 5.0.0 | Closed | n/a | Fleet Electronics replaced 14 docks. |
| CL-2184 | Driver can open Edit log while truck is moving | Edit log | High | 5.0.2 | Closed | 5.0.3 | Screens other than Clocks and status bar are blocked above 0 mph. |
| CL-2188 | Restart tile doesn't reset after 34 hours if day was edited | Clocks | High | 5.0.2 | Closed | 5.0.3 |   |
| CL-2192 | Past 7 days shows only 6 | Logs home | High | 5.0.2 | Closed | 5.0.3 |   |
| CL-2196 | Help button missing on Outbox | Messages | Low | 5.0.2 | Closed | 5.0.3 | ctx 2180 added. |
| CL-2199 | Bench diagnostics screen reachable in pilot build | Debug | Medium | 5.0.2 | Closed | 5.0.3 | Debug builds only now. |
| CL-2203 | Swap recorded driving: second driver's confirm ignored | Team | High | 5.0.2 | Closed | 5.0.3 |   |
| CL-2207 | Send logs: code field cuts off at 20 characters | Send logs | Medium | 5.0.2 | Closed | 5.0.3 | 60 now. |
| CL-2211 | Edit request screen didn't show the reason | Edit requests | Medium | 5.0.2 | Closed | 5.0.3 |   |
| CL-2214 | Add 2 hours: button live after it's been used | Clocks | Low | 5.0.2 | Closed | 5.0.3 | Shows LOG-231. |
| CL-2218 | Yard move stays on above 20 mph | Status | High | 5.0.2 | Closed | 5.0.3 |   |
| CL-2222 | Malfunction banner "?" opens help without the code | Banners | Low | 5.0.2 | Closed | 5.0.3 | Now passes code=. |
| CL-2226 | Trailer number won't take a hyphen | Sign in | Low | 5.0.2 | Open | 5.1 | Type it without the hyphen. |
| CL-2231 | "Report saved" toast looks the same online and offline | Report | Low | 5.0.2 | Open | 5.1 | Toast only means it's on the tablet. Outbox has the real status. Wording to change in 5.1. |
| CL-2235 | Grid labels overlap at largest font size | Logs home | Low | 5.0.2 | Open | 5.1 |   |
| CL-2239 | Split tile turns to "Pair complete" the minute rest 2 hits its own minimum | Clocks | Low | 5.0.2 | Open | 5.1 | Tile tests the two rests one at a time. Cosmetic, can wait. RS |
| CL-2243 | Web service send slow in Elko County | Send logs | Low | 5.0.2 | Open | Backlog | Carrier coverage, not us. |
| CL-2247 | Certify all skips a day with an edit request waiting, still says "All logs certified" | Certify | Medium | 5.0.3 | Open | 5.1 | Seen on bench, session B3. |
| CL-2250 | Event list scrolls to top after each day change | Officer view | Low | 5.0.3 | Open | 5.1 |   |
| CL-2252 | Tablet clock and log clock don't match in Utah | Logs home | Low | 5.0.2 | Closed | Won't change | Top bar is the tablet's local time. Logs are home terminal time. By design. |
| CL-2255 | Dispatch web: edit request list doesn't sort by date | Dispatch web | Low | n/a | Open | Backlog | Not in the driver app. |
| CL-2258 | Data check code 2 shows for a minute or two after the tablet goes back in the dock | Banners | Low | 5.0.3 | Open | 5.1 | Clears by itself once the adapter reconnects. |
| CL-2261 | Spanish strings missing for Team screen | Localization | Low | 5.0.3 | Open | 5.1 | es-US ships with 5.1. |
| CL-2264 | Signature font in certify statement | Certify | Low | 5.0.3 | Open | Backlog |   |
| CL-2266 | Kiosk mode lets volume panel through | Hardware | Low | 5.0.3 | Open | Backlog |   |
| CL-2270 | Help file sync skips files over 5 MB | Help | Low | 5.0.2 | Open | Backlog | Keep each file small. |
| CL-2273 | Driver photo not shown after sign-in | Sign in | Low | 5.0.3 | Open | Backlog |   |

## cablink\_help\_4.9\_logs\_export.html

[Open the file](inputs/cablink_help_4.9_logs_export.html) · web page, 12 KB

```
CabLink Help 4.9: Logs section, full export 

 CabLink Help 4.9: Logs section

 Full export, 11 May 2026. 16 topics. On the tablet each article is its own file in the root of the help folder. index.html opens the file for the ctx number that the app sends. 4.9 Help has no search. The search in the desk stats is the one on the driver portal.

  Sign In 

  Logs Overview 

  Change Duty Status 

  Personal Conveyance and Yard Moves 

  Hours Available 

  30-Minute Break 

  Using the Split Sleeper 

  Edit a Log 

  Certify Your Logs 

  Print or Save Logs 

  DOT Roadside Inspection 

  Unassigned Driving 

  Team Driving 

  Adverse Driving Conditions 

  ELD Malfunctions and Warnings 

  Message Boxes 

 file: login.html | ctx: 2010 | app: 4.9.x | last reviewed: 2024-02-06

 Sign In

 The Sign In screen is displayed when the tablet is turned on. The driver number is the six digit number that was issued by Payroll.

  Enter your driver number.
 Enter your PIN.
 Tap LOG IN.
 Check the truck and trailer numbers. Tap FIX if they are wrong.
 If you are running team, tap CO-DRIVER and have the other driver log in too.
 
 If the PIN is forgotten, contact the Driver Help Desk at 775-555-0140. After 3 wrong tries the tablet is locked for 15 minutes.

 file: logs_overview.html | ctx: 2100 | app: 4.9.x | last reviewed: 2023-08-15

 Logs Overview

 The Logs screen is the main screen for your hours of service. It has a grid for today and buttons across the bottom: STATUS, HOURS, EDIT, CERTIFY, DOT, PRINT.

 To look at another day, tap the date and choose one of the last 7 days.

 All times in the log are Pacific Time. The log day begins at midnight Pacific.

 The warning bar is at the top. Yellow or red means there is something wrong with the ELD. See ELD Malfunctions and Warnings.

 file: change_status.html | ctx: 2105 | app: 4.9.x | last reviewed: 2022-11-30

 Change Duty Status

 Duty status is changed using the STATUS button.

  Tap STATUS.
 Tap OFF, SB or ON.
 Check that the location is right. If it is blank, type the closest town and state.
 Type a note if you need one (4 to 60 characters).
 Tap OK.
 
 D is automatic. It comes on when the truck gets to 5 mph. When you have been stopped for 5 minutes the tablet will ask if you are still driving. If you don't answer in one minute it goes to ON.

 file: pc_ym.html | ctx: 2110 | app: 4.9.x | last reviewed: 2023-08-15

 Personal Conveyance and Yard Moves

 Personal conveyance (PC) is recorded as off duty. Yard move (YM) is recorded as on duty.

  Stop the truck.
 Tap STATUS, then SPECIAL.
 Tap PERSONAL CONV. or YARD.
 Type a note.
 Tap OK.
 When you are finished, go back to STATUS and tap the status you need.
 
 PC is limited to 50 miles a day by company policy. PC may be used with a trailer, loaded or empty, if you are off duty.

 YM is for company yards and customer yards. It is not for public roads.

 Both are turned off when the truck is shut off.

 file: clocks.html | ctx: 2115 | app: 4.9.x | last reviewed: 2021-03-09

 Hours Available

 Tap HOURS to see how much time is left.

    Row    What it is  
  11  Driving hours left, out of 11 
  14  Time left in your 14 hour day. It does not stop for breaks. 
  BRK  Driving time left before you must have a 30 minute break 
  70  On duty and driving hours left in 8 days 
 
 The numbers turn yellow at 1 hour and red at 15 minutes.

 34 hours off duty in a row starts the 70 over.

 file: break_30.html | ctx: 2120 | app: 4.9.x | last reviewed: 2019-06-04

 30-Minute Break

 A 30 minute break is required when 8 hours have passed since your last off duty or sleeper period of at least 30 minutes.

  Park the truck.
 Tap STATUS.
 Tap OFF or SB. The break must be off duty or sleeper berth. Time that is logged as ON does not count, even if you are not driving.
 Wait the full 30 minutes before you move.
 
 The BRK row goes back to 8:00 when the break is done.

 file: split_sleeper.html | ctx: 2125 | app: 4.9.x | last reviewed: 2019-06-04

 Using the Split Sleeper

 The 10 hour break can be split in two. One part must be at least 8 hours in a row in the sleeper berth. The other part must be at least 2 hours in a row, off duty, in the sleeper, or a combination of the two.

 The 8 hour part stops your 14 hour clock. The 2 hour part does not stop it.

  Example:  You start at 6 AM. You take 8 hours in the sleeper starting at 2 PM. Later you take 2 hours off duty. You have now had your 10 hours. Your hours are counted from the end of the first break.

 The SPLIT row on HOURS shows YES when the tablet sees a split.

 file: edit_log.html | ctx: 2130 | app: 4.9.x | last reviewed: 2023-08-15

 Edit a Log

 Mistakes in the log can be fixed on the tablet.

  Tap EDIT.
 Choose the day.
 Tap the line.
 Change the time or the status.
 Type a note that says why (4 to 60 characters).
 Tap OK.
 
 D lines can't be changed from the tablet. If driving time is wrong, call the Logs desk at 775-555-0151 and they will change it for you.

 When the Logs desk changes your log you will get a box that says LOG CHANGE. Tap ACCEPT to close it. If you tap NO you are asked for a note.

 file: certify_log.html | ctx: 2135 | app: 4.9.x | last reviewed: 2022-11-30

 Certify Your Logs

 Logs must be certified at the end of each day.

  Tap CERTIFY.
 Choose the day.
 Read the statement.
 Tap AGREE.
 
 If you change a log after it was certified you have to certify it again.

 file: print_log.html | ctx: 2140 | app: 4.9.x | last reviewed: 2022-04-19

 Print or Save Logs

 Logs can be printed on the Bluetooth printers in the Reno and Lathrop driver rooms, or saved to a USB stick.

  Tap PRINT.
 Choose the days.
 To print, tap PRINTER and pick the printer from the list. To save, plug a USB stick into the port on the left side of the dock and tap SAVE.
 Wait for DONE before you pull the stick out.
 
 Saved logs are PDF files. They are for your own records and are not the file an officer needs. See DOT Roadside Inspection.

 file: inspection.html | ctx: 2145 | app: 4.9.x | last reviewed: 2022-04-19

 DOT Roadside Inspection

 When an officer asks for your logs:

  Tap DOT. The screen shows today and the last 7 days.
 Lift the tablet out of the dock and hand it to the officer.
 If the officer asks for a file, tap TRANSFER.
 Tap USB and plug in the officer's USB device, or tap BLUETOOTH and choose the officer's computer. Type the code if the officer gives you one.
 Wait for TRANSFER COMPLETE.
 Put the tablet back in the dock and tap EXIT.
 
 No signal is needed for USB or Bluetooth. If the transfer does not work the officer can use the screen.

 file: unassigned.html | ctx: 2150 | app: 4.9.x | last reviewed: 2021-03-09

 Unassigned Driving

 If the truck is moved and nobody is logged in, the driving is saved as unassigned. The next driver to log in sees a list.

  Look at the date, time and miles for each one.
 Tap ACCEPT to clear it from the list, or tap NO if you are sure it was somebody else.
 Tap OK.
 
 The yellow bar stays until the list is empty.

 file: team_driving.html | ctx: 2155 | app: 4.9.x | last reviewed: 2022-11-30

 Team Driving

 Both drivers log in. The name at the top is the driver whose log is getting the driving time.

  Stop the truck.
 Tap TEAM.
 Tap SWITCH.
 Check that the right name is at the top before you move.
 
 If the wrong name was at the top, call the Logs desk with both driver numbers. They can move driving between the two of you if both were logged in as a team.

 file: adverse.html | ctx: 2160 | app: 4.9.x | last reviewed: 2019-06-04

 Adverse Driving Conditions

 If you run into snow, ice, fog or a road closure you can drive up to 2 more hours to finish your run or get to a safe place.

  Park.
 Tap HOURS, then ADVERSE.
 Type what happened.
 Tap OK.
 
 This gives you 13 hours of driving. It does not give you more time in your 14 hour day. You still have to be done driving by the 14th hour.

 file: eld_malfunction.html | ctx: 2170 | app: 4.9.x | last reviewed: 2020-01-21

 ELD Malfunctions and Warnings

 The warning bar is yellow for a diagnostic and red for a malfunction. The bar shows a number (1 to 6) for a diagnostic or a letter (P, E, T, L, R, S, O) for a malfunction.

  Try turning the tablet off and on.
 If the bar is still there, call the Driver Help Desk at 775-555-0140 when you can. A call is all you need to do.
 Keep using the tablet. Your logs will catch up when it is fixed.
 
 Fleet Electronics has 8 days to fix the tablet, so let us know before the 8 days is up.

 file: messages.html | ctx: 2190 | app: 4.9.x | last reviewed: 2022-11-30

 Message Boxes

    Message    What to do  

  BAD PIN  Try again. The tablet locks for 15 minutes after 3 tries. 
  NOTE TOO SHORT  Type at least 4 characters. 
  TIME OVERLAP  The times run into another line. Change the start time. 
  NOT IN MOTION ONLY  Park the truck and try again. 
  TRANSFER FAILED  Take the USB device out, put it back in and try again. 
  NO PRINTER  Move closer to the printer. Turn the printer off and on. 
  DAY NOT OVER  You can't certify until the day is finished.
```

## help\_authoring\_guide\_v3.docx

[Open the file](inputs/help_authoring_guide_v3.docx) · Word document, 37 KB

Driver Systems. Version 3, January 2026. Written by Zachary Goldberg

#### Who we write for

Company drivers, 1,183 of them. They read help parked, often tired, often in gloves, in full sun or in the dark. About one in six has English as a second language. Nobody reads help for pleasure. They have one question and want to get moving.

#### The panel

- The help panel is 400 by 640 px. What a driver needs first has to be on that first screen without scrolling.

- Keep the part before the first link or expander to about 120 words. Put the rest lower down or on another page.

- Body text is 18 px or larger. Anything a driver taps is at least 48 px high.

- No sideways scrolling. Tables with more than three columns don't fit.

- Every page must read well by day and by night.

- The tablet often has no signal, so a page can't load anything from the web. Keep any one file under 5 MB.

#### Topics

- One question, one page. Split how to do it from how it works when both are long.

- Titles say what the driver wants to do, in the driver's words.

- Steps are numbered, one action each, seven or fewer. Say what the driver will see when it matters.

- If there is a right order, say why in a few words. Drivers skip steps that look like fuss.

- A rule or limit is stated once and linked from everywhere else, unless the driver needs it on the spot.

- Aim for about a seventh-grade reading level.

#### Words

| **Use**          | **Don't use**                        |
|------------------|--------------------------------------|
| tap              | click, press, hit, select            |
| truck            | vehicle, CMV, unit, tractor          |
| officer          | DOT, cop, inspector, safety official |
| Logs desk        | HOS audit, log department            |
| Driver Help Desk | support, IT, hotline                 |
| paper log        | graph grid, RODS, manual record      |
| tablet           | device, ELD unit                     |
| co-driver        | team mate, second seat               |

- Button and screen names are bold and match the app letter for letter, capitals included.

- Use desk names and the numbers in SP-14. No personal names or direct lines.

- Spell out hours of service terms the first time. Drivers know PC and YM but the app no longer says them.

- Don't tell a driver to do anything on the tablet while the truck is moving.

#### Build

- Plain HTML, CSS and JavaScript. No build step at our end. We copy the folder to the server.

- index.html sits in the root of the folder. How you arrange the rest is up to you.

- File names are lower case with no spaces.

- Company standard for anything on a screen is WCAG 2.2 level AA.

## help\_calls\_4.9\_and\_5.0.csv

[Open the file](inputs/help_calls_4.9_and_5.0.csv) · CSV table, 4 KB

| branch | build | screen | control | ctx | other\_params | source | build\_type | opens\_today |
|---|---|---|---|---|---|---|---|---|
| release/4.9 | 4.9.6 | Sign in | ? | 2010 |   | SignInActivity.java:88 | release | login.html |
| release/4.9 | 4.9.6 | Logs | ? | 2100 |   | LogsActivity.java:141 | release | logs\_overview.html |
| release/4.9 | 4.9.6 | Status | ? | 2105 |   | StatusDialog.java:63 | release | change\_status.html |
| release/4.9 | 4.9.6 | Personal Conv. / Yard | ? | 2110 |   | SpecialCatDialog.java:57 | release | pc\_ym.html |
| release/4.9 | 4.9.6 | Hours | ? | 2115 |   | HoursFragment.java:102 | release | clocks.html |
| release/4.9 | 4.9.6 | Hours | Break row ? | 2120 |   | HoursFragment.java:167 | release | break\_30.html |
| release/4.9 | 4.9.6 | Hours | Split row ? | 2125 |   | HoursFragment.java:181 | release | split\_sleeper.html |
| release/4.9 | 4.9.6 | Edit | ? | 2130 |   | EditLogActivity.java:74 | release | edit\_log.html |
| release/4.9 | 4.9.6 | Certify | ? | 2135 |   | CertifyActivity.java:49 | release | certify\_log.html |
| release/4.9 | 4.9.6 | Print / Save | ? | 2140 |   | PrintActivity.java:52 | release | print\_log.html |
| release/4.9 | 4.9.6 | DOT Inspection | ? | 2145 |   | InspectionActivity.java:60 | release | inspection.html |
| release/4.9 | 4.9.6 | Unassigned | ? | 2150 |   | UnassignedActivity.java:71 | release | unassigned.html |
| release/4.9 | 4.9.6 | Team | ? | 2155 |   | TeamActivity.java:44 | release | team\_driving.html |
| release/4.9 | 4.9.6 | Hours | Adverse ? | 2160 |   | HoursFragment.java:203 | release | adverse.html |
| release/4.9 | 4.9.6 | (any) ELD warning bar | ? | 2170 |   | WarningBar.java:39 | release | eld\_malfunction.html |
| release/4.9 | 4.9.6 | (any) Message box | Help | 2190 |   | MessageBox.java:28 | release | messages.html |
| release/5.0 | 5.0.3 | Sign in | ? | 2010 | v={versionName} | SignInScreen.kt:112 | release |   |
| release/5.0 | 5.0.3 | Add co-driver | ? | 2010 | v={versionName} | CoDriverSheet.kt:40 | release |   |
| release/5.0 | 5.0.3 | Logs | ? | 2100 | v={versionName} | LogsHomeScreen.kt:158 | release |   |
| release/5.0 | 5.0.3 | Change status | ? | 2105 | v={versionName} | StatusSheet.kt:77 | release |   |
| release/5.0 | 5.0.3 | Still driving? | ? | 2105 | v={versionName} | StillDrivingPrompt.kt:31 | release |   |
| release/5.0 | 5.0.3 | Personal conveyance | ? | 2110 | v={versionName} | PcSheet.kt:52 | release |   |
| release/5.0 | 5.0.3 | Still on personal conveyance? | ? | 2110 | v={versionName} | PcRestartPrompt.kt:29 | release |   |
| release/5.0 | 5.0.3 | Yard move | ? | 2111 | v={versionName} | YardMoveSheet.kt:48 | release |   |
| release/5.0 | 5.0.3 | Clocks | ? | 2115 | v={versionName} | ClocksScreen.kt:120 | release |   |
| release/5.0 | 5.0.3 | Clocks | Break tile ? | 2120 | v={versionName} | ClocksScreen.kt:176 | release |   |
| release/5.0 | 5.0.3 | Clocks | Split tile ? | 2125 | v={versionName} | ClocksScreen.kt:189 | release |   |
| release/5.0 | 5.0.3 | Clocks | Restart tile ? | 2165 | v={versionName} | ClocksScreen.kt:201 | release |   |
| release/5.0 | 5.0.3 | Adverse driving conditions | ? | 2160 | v={versionName} | AdverseSheet.kt:36 | release |   |
| release/5.0 | 5.0.3 | Edit log | ? | 2130 | v={versionName} | EditLogScreen.kt:93 | release |   |
| release/5.0 | 5.0.3 | Certify | ? | 2135 | v={versionName} | CertifyScreen.kt:58 | release |   |
| release/5.0 | 5.0.3 | Needs review | ? | 2138 | v={versionName} | ReviewScreen.kt:66 | release |   |
| release/5.0 | 5.0.3 | Edit request | ? | 2155 | v={versionName} | EditRequestScreen.kt:61 | release |   |
| release/5.0 | 5.0.3 | Unclaimed driving | ? | 2150 | v={versionName} | UnclaimedScreen.kt:57 | release |   |
| release/5.0 | 5.0.3 | Officer view | ? | 2140 | v={versionName} | OfficerViewScreen.kt:84 | release |   |
| release/5.0 | 5.0.3 | Send logs | ? | 2156 | v={versionName} | SendLogsSheet.kt:70 | release |   |
| release/5.0 | 5.0.3 | Team | ? | 2145 | v={versionName} | TeamScreen.kt:51 | release |   |
| release/5.0 | 5.0.3 | (any) red banner | ? | 2170 | v={versionName}&amp;code={P\|E\|T\|L\|R\|S\|O} | MalfunctionBanner.kt:44 | release |   |
| release/5.0 | 5.0.3 | (any) amber banner | ? | 2171 | v={versionName}&amp;code={1..6} | DataCheckBanner.kt:44 | release |   |
| release/5.0 | 5.0.3 | Report a malfunction | ? | 2175 | v={versionName} | ReportScreen.kt:68 | release |   |
| release/5.0 | 5.0.3 | Messages | Outbox ? | 2180 | v={versionName} | OutboxScreen.kt:39 | release |   |
| release/5.0 | 5.0.3 | (any) message | ? | 2190 | v={versionName}&amp;code={LOG-nnn} | MessageDialog.kt:33 | release |   |
| release/5.0 | 5.0.3 | Bench diagnostics | ? | 2199 | v={versionName} | debug/BenchDiagScreen.kt:22 | debug |   |

## help\_desk\_logs\_calls\_Jan-Apr\_2026.xlsx

[Open the file](inputs/help_desk_logs_calls_Jan-Apr_2026.xlsx) · Excel workbook, 35 KB

**Sheet: Calls**

| Call | Date | Time (PT) | Terminal | App | Category | What the driver said | What we did | Min |
|---|---|---|---|---|---|---|---|---|
| DH-61205 | 2026-01-02 | 11:56 | Salt Lake City | 4.9.6 | Fix log | needs to take 20 min off drive | Sent to Logs desk | 4 |
| DH-61207 | 2026-01-03 | 00:14 | Phoenix | 4.9.6 | Unassigned driving | driving on here isnt mine | Told to accept so bar clears, then call Logs desk | 6 |
| DH-61210 | 2026-01-03 | 05:11 | Reno | 4.9.6 | Log change request | doesnt agree with change logs made | Sent to Logs desk | 5 |
| DH-61213 | 2026-01-03 | 13:41 | Salt Lake City | 4.9.6 | Sign in | forgot pin | Reset | 4 |
| DH-61217 | 2026-01-03 | 16:24 | Lathrop | 4.9.6 | Roadside | at port of entry, how many days does he need | Today and 7 back | 3 |
| DH-61221 | 2026-01-04 | 07:35 | Boise | 4.9.6 | Split sleeper | can he do the 2 first then the long one | Sent to Logs desk | 8 |
| DH-61223 | 2026-01-04 | 11:02 | Salt Lake City | 4.9.6 | Certify | cant certify today | Wait for midnight | 7 |
| DH-61226 | 2026-01-04 | 11:30 | Reno | 4.9.6 | Log change request | doesnt agree with change logs made | Sent to Logs desk | 9 |
| DH-61230 | 2026-01-05 | 06:40 | Reno | 4.9.6 | 30 min break | BRK went back to 8 while I was getting unloaded, is that right | Not sure, sent to Logs desk | 4 |
| DH-61233 | 2026-01-05 | 19:31 | Reno | 4.9.6 | ELD warning | red S, tablet works fine otherwise | Logged call | 9 |
| DH-61234 | 2026-01-05 | 21:21 | Salt Lake City | 4.9.6 | 30 min break | fueled 35 min on duty, does it count | Told no, has to be off duty | 7 |
| DH-61237 | 2026-01-06 | 01:04 | Reno | 4.9.6 | Fix log | started on duty late, fix start time | Walked through edit | 9 |
| DH-61241 | 2026-01-06 | 03:22 | Boise | 4.9.6 | Unassigned driving | driving on here isnt mine | Told to accept so bar clears, then call Logs desk | 2 |
| DH-61243 | 2026-01-07 | 05:58 | Salt Lake City | 4.9.6 | Unassigned driving | driving on here isnt mine | Told to accept so bar clears, then call Logs desk | 5 |
| DH-61246 | 2026-01-07 | 13:13 | Salt Lake City | 4.9.6 | Fix log | note too short message | Explained 4 characters | 8 |
| DH-61251 | 2026-01-08 | 05:13 | Boise | 4.9.6 | Roadside | at scale now, officer wants file not screen | USB steps | 11 |
| DH-61253 | 2026-01-08 | 08:42 | Salt Lake City | 4.9.6 | PC / yard | turned on yard, got fuel, now it says driving | Sent to Logs desk | 2 |
| DH-61257 | 2026-01-08 | 10:04 | Reno | 4.9.6 | Split sleeper | says split YES, does he get his 11 back or not | Sent to Logs desk | 12 |
| DH-61260 | 2026-01-08 | 10:06 | Boise | 4.9.6 | Fix log | started on duty late, fix start time | Walked through edit | 13 |
| DH-61263 | 2026-01-08 | 20:05 | Lathrop | 4.9.6 | Unassigned driving | list comes up every time I log in | Told to accept all | 6 |
| DH-61266 | 2026-01-09 | 07:57 | Reno | 4.9.6 | Split sleeper | did 7.5 and 2, is that a split | Sent to Logs desk | 11 |
| DH-61269 | 2026-01-09 | 11:40 | Reno | 4.9.6 | Snow / extra hours | closed at Truckee 3 hrs, will it go past 14 | Told no | 3 |
| DH-61272 | 2026-01-09 | 12:58 | Lathrop | 4.9.6 | PC / yard | can I PC to my next pickup, only 6 miles | No. Sent to Logs desk | 7 |
| DH-61274 | 2026-01-09 | 15:22 | Lathrop | 4.9.6 | Unassigned driving | list comes up every time I log in | Told to accept all | 5 |
| DH-61278 | 2026-01-10 | 23:05 | Salt Lake City | 4.9.6 | ELD warning | bar with a T on it | Told to restart tablet | 5 |
| DH-61281 | 2026-01-11 | 05:52 | Boise | 4.9.6 | PC / yard | turned on yard, got fuel, now it says driving | Sent to Logs desk | 2 |
| DH-61282 | 2026-01-11 | 07:02 | Salt Lake City | 4.9.6 | Split sleeper | says split YES, does he get his 11 back or not | Sent to Logs desk | 9 |
| DH-61286 | 2026-01-11 | 07:26 | Boise | 4.9.6 | Time zone | log is an hour ahead of my phone, he's in Elko | Told him log is Pacific | 11 |
| DH-61288 | 2026-01-11 | 09:30 | Salt Lake City | 4.9.6 | Fix log | drive time shows and I was on the yard | Sent to Logs desk | 11 |
| DH-61292 | 2026-01-11 | 11:49 | Boise | 4.9.6 | Print | need a copy of last week for my own records | USB steps | 7 |
| DH-61296 | 2026-01-12 | 06:18 | Lathrop | 4.9.6 | PC / yard | how many miles PC | Told 50 | 2 |
| DH-61297 | 2026-01-12 | 10:43 | Lathrop | 4.9.6 | Split sleeper | says split YES, does he get his 11 back or not | Sent to Logs desk | 11 |
| DH-61301 | 2026-01-12 | 19:50 | Reno | 4.9.6 | ELD warning | yellow bar with a 5 | Told to accept all | 5 |
| DH-61304 | 2026-01-13 | 13:03 | Reno | 4.9.6 | Fix log | forgot PC, 12 miles went to drive | Sent to Logs desk | 9 |
| DH-61307 | 2026-01-13 | 15:50 | Lathrop | 4.9.6 | Print | printer in driver room not found | Restarted printer | 7 |
| DH-61311 | 2026-01-13 | 17:10 | Reno | 4.9.6 | Sign in | locked out | Reset | 11 |
| DH-61314 | 2026-01-14 | 08:12 | Reno | 4.9.6 | Sign in | co driver cant log in | Reset | 3 |
| DH-61316 | 2026-01-14 | 10:49 | Phoenix | 4.9.6 | Sign in | co driver cant log in | Reset | 5 |
| DH-61319 | 2026-01-14 | 18:37 | Boise | 4.9.6 | Team | how do we switch | Walked through | 8 |
| DH-61322 | 2026-01-14 | 20:21 | Reno | 4.9.6 | PC / yard | turned on yard, got fuel, now it says driving | Sent to Logs desk | 6 |
| DH-61325 | 2026-01-15 | 07:45 | Phoenix | 4.9.6 | Split sleeper | can he do the 2 first then the long one | Sent to Logs desk | 9 |
| DH-61328 | 2026-01-15 | 17:38 | Reno | 4.9.6 | Unassigned driving | driving on here isnt mine | Told to accept so bar clears, then call Logs desk | 8 |
| DH-61330 | 2026-01-15 | 18:32 | Reno | 4.9.6 | Fix log | started on duty late, fix start time | Walked through edit | 5 |
| DH-61333 | 2026-01-16 | 13:27 | Lathrop | 4.9.6 | Fix log | forgot PC, 12 miles went to drive | Sent to Logs desk | 12 |
| DH-61337 | 2026-01-16 | 18:02 | Reno | 4.9.6 | Sign in | locked out | Reset | 8 |
| DH-61339 | 2026-01-16 | 19:24 | Reno | 4.9.6 | Roadside | at scale now, officer wants file not screen | USB steps | 5 |
| DH-61343 | 2026-01-16 | 21:40 | Boise | 4.9.6 | Snow / extra hours | chains on Donner, can I get 2 more | Sent to Logs desk | 7 |
| DH-61345 | 2026-01-17 | 08:04 | Lathrop | 4.9.6 | ELD warning | red S, tablet works fine otherwise | Logged call | 5 |
| DH-61350 | 2026-01-17 | 08:21 | Reno | 4.9.6 | 30 min break | BRK went back to 8 while I was getting unloaded, is that right | Not sure, sent to Logs desk | 5 |
| DH-61351 | 2026-01-17 | 10:48 | Reno | 4.9.6 | Roadside | where is the dot button | Read out the steps | 8 |
| DH-61355 | 2026-01-18 | 02:08 | Reno | 4.9.6 | Unassigned driving | list comes up every time I log in | Told to accept all | 4 |
| DH-61357 | 2026-01-18 | 07:32 | Boise | 4.9.6 | ELD warning | bar with a T on it | Told to restart tablet | 8 |
| DH-61362 | 2026-01-18 | 20:22 | Reno | 4.9.6 | Split sleeper | says split YES, does he get his 11 back or not | Sent to Logs desk | 8 |
| DH-61365 | 2026-01-18 | 20:43 | Lathrop | 4.9.6 | Fix log | needs to take 20 min off drive | Sent to Logs desk | 9 |
| DH-61366 | 2026-01-19 | 00:25 | Lathrop | 4.9.6 | Fix log | needs to take 20 min off drive | Sent to Logs desk | 10 |
| DH-61370 | 2026-01-19 | 06:51 | Reno | 4.9.6 | 30 min break | BRK went back to 8 while I was getting unloaded, is that right | Not sure, sent to Logs desk | 10 |
| DH-61373 | 2026-01-19 | 09:03 | Boise | 4.9.6 | Time zone | clock on tablet and clock on log dont match | Explained | 8 |
| DH-61377 | 2026-01-20 | 05:13 | Phoenix | 4.9.6 | Split sleeper | which half counts, wants to know where the clock starts from | Sent to Logs desk | 8 |
| DH-61379 | 2026-01-20 | 05:24 | Reno | 4.9.6 | Roadside | where is the dot button | Read out the steps | 2 |

… (429 more rows in the original file)

**Sheet: Portal help searches**

| Search | Times | Page opened most | Nothing found |
|---|---|---|---|
| split sleeper | 418 | split\_sleeper.html |   |
| paper logs | 236 |   | yes |
| pc | 231 |   | yes |
| red light | 188 |   | yes |
| personal conveyance | 164 | pc\_ym.html |   |
| 8/2 | 151 |   | yes |
| cop | 149 |   | yes |
| dot | 143 | inspection.html |   |
| 7/3 | 139 |   | yes |
| eld malfunction | 121 | eld\_malfunction.html |   |
| yellow light | 117 |   | yes |
| fix drive time | 112 |   | yes |
| forgot pin | 108 | login.html |   |
| scale | 97 |   | yes |
| yard | 92 |   | yes |
| sleeper berth | 88 | split\_sleeper.html |   |
| 30 min break | 86 | break\_30.html |   |
| lunch | 79 |   | yes |
| chains | 74 |   | yes |
| wrong time | 71 |   | yes |
| 14 hour | 68 | clocks.html |   |
| snow | 66 | adverse.html |   |
| accept | 61 | unassigned.html |   |
| sign logs | 58 |   | yes |
| print | 54 | print\_log.html |   |
| 34 | 52 |   | yes |
| reset | 49 |   | yes |
| tablet dead | 47 |   | yes |
| not my driving | 44 |   | yes |
| log change | 41 | edit\_log.html |   |
| usb | 38 | print\_log.html |   |
| sleper | 36 |   | yes |
| eld code e | 34 |   | yes |
| team | 31 | team\_driving.html |   |
| extra 2 hours | 29 |   | yes |
| violation | 27 |   | yes |
| time zone | 26 |   | yes |
| co driver | 24 |   | yes |
| unassigned | 22 | unassigned.html |   |
| per diem | 19 |   | yes |
| payroll | 17 |   | yes |
| dot button | 16 |   | yes |
| recap | 15 |   | yes |
| 70 | 14 |   | yes |
| wifi | 12 |   | yes |
| weigh station | 11 |   | yes |
| malfuntion | 11 |   | yes |
| inspection | 10 | inspection.html |   |
| personal convey | 9 |   | yes |
| edit | 9 | edit\_log.html |   |
| trailer number | 8 |   | yes |
| fuel | 7 |   | yes |
| bunk | 7 |   | yes |
| spanish | 6 |   | yes |
| detention | 5 |   | yes |
| bathroom | 2 |   | yes |

**Sheet: Notes**

- Driver Help Desk calls about Logs, 2 January to 30 April 2026. Calls on other parts of CabLink are left out.
- App 5.0.1 and 5.0.2 are the pilot, 22 Reno drivers, from 2 March.
- Searches are from the driver portal on phones and PCs, same dates. The tablet has no search.
- What we did is as the agent typed it. Nobody has gone back over the answers.

## screens\_5.0.3.pdf

[Open the file](inputs/screens_5.0.3.pdf) · PDF, 51 KB

```
--- page 1 of 6 ---
CabLink 5.0.3 Logs screens
Day setting. Sample data. 15 May 2026. Page 1 of 6
3:42 PM   LTE   81%
Sign in
?
Driver number
204418
PIN
••••
Sign in
Add co-driver
Forgot PIN
1. Sign in
3:42 PM   LTE   81%
Logs
Officer view
?
Off Duty
Sleeper
Driving
On Duty
Today
Past 7 days
Needs review (4)
Tue 5 May · midnight to midnight HT
Off
SB
D
On
M
3
6
9
N
3
6
9
M
Status now: On Duty · since 3:42 PM HT
Clocks
Edit log
Certify
Team
2. Logs home
3:42 PM   LTE   81%
Logs
?
Change status
?
Off Duty
Sleeper
On Duty
Personal conveyance
Yard move
Location
Elko NV
Remark
4 to 60 characters
Save status
3. Change status. Opens from the bar at the bottom
3:42 PM   LTE   81%
Logs
?
Still driving?
?
The truck hasn't moved for 5 minutes.
Yes, still driving
Change status
4. Stop prompt

--- page 2 of 6 ---
CabLink 5.0.3 Logs screens
Day setting. Sample data. 15 May 2026. Page 2 of 6
3:42 PM   LTE   81%
Logs
?
Personal conveyance
?
Say where you're going
Truck stop, exit 301
Start personal conveyance
5. Personal conveyance. Change status, Personal conveyance
3:42 PM   LTE   81%
Logs
?
Yard move
?
Yard move on
End yard move
6. Yard move, while on
3:42 PM   LTE   81%
Clocks
Officer view
?
Off Duty
Sleeper
Driving
On Duty
Drive
2:33 left
Window
4:18 left
Add 2 hours
Break
?
3:33 left
Cycle
31:15 left
Split
?
No split
Restart
?
0:00 of 34:00
7. Clocks
3:42 PM   LTE   81%
Clocks
?
Split
?
Waiting for second rest
Rest 1
Off Duty   2:10
Rest 2
Close
8. Split tile, opened

--- page 3 of 6 ---
CabLink 5.0.3 Logs screens
Day setting. Sample data. 15 May 2026. Page 3 of 6
3:42 PM   LTE   81%
Clocks
?
Adverse driving conditions
?
Use this only if the conditions qualify.
Remark
What happened and where
Cancel
Add 2 hours
9. Add 2 hours. Clocks, Window tile menu
3:42 PM   LTE   81%
Edit log
Officer view
?
Off Duty
Sleeper
Driving
On Duty
Tap the line you want to fix
On Duty   6:00 AM HT
Reno NV
Change
Driving   6:30 AM HT
Recorded by the truck
Add remark
Off Duty   10:30 AM HT
Winnemucca NV
Change
Driving   11:15 AM HT
Recorded by the truck
Add remark
Add a missing line
10. Edit log
3:42 PM   LTE   81%
Needs review
Officer view
?
Off Duty
Sleeper
Driving
On Duty
Not certified
Tue 5 May
Open
Mon 4 May
Open
Unclaimed driving
Tue 5 May · 5:12 to 5:34 AM HT
Truck 7719, Reno NV, 4 mi
Open
Edit requests
Tue 5 May
From the Logs desk
Open
11. Needs review. Tab on Logs home
3:42 PM   LTE   81%
Edit request
?
Off Duty
Sleeper
Driving
On Duty
Your log now
Off
SB
D
On
M
3
6
9
N
3
6
9
M
Proposed: On Duty starts 5:40 AM HT, was 6:00 AM HT
Reason: Fuel receipt 5:43 AM, Reno
From the Logs desk
Reject
Accept
12. Edit request

--- page 4 of 6 ---
CabLink 5.0.3 Logs screens
Day setting. Sample data. 15 May 2026. Page 4 of 6
3:42 PM   LTE   81%
Unclaimed driving
?
Off Duty
Sleeper
Driving
On Duty
This truck moved with no driver signed in.
Tue 5 May · 5:12 to 5:34 AM HT
Truck 7719, Reno NV, 4 mi
Not mine
Mine
13. Unclaimed driving
3:42 PM   LTE   81%
Certify
Officer view
?
Off Duty
Sleeper
Driving
On Duty
Tue 5 May
Not certified
Mon 4 May
Not certified
Sun 3 May
Certified
I hereby certify that my data entries and my record of duty status for
this 24-hour period are true and correct.
Certify this day
Certify all
14. Certify
3:42 PM   LTE   81%
Officer view
?
Exit
Send logs
Carson Range Freight Lines   Truck 7719
Driver 204418   Home terminal Reno NV
Tue 5 May · midnight to midnight HT
Off
SB
D
On
M
3
6
9
N
3
6
9
M
Earlier day
Later day
Event list
Enter your PIN to leave Officer view
15. Officer view
3:42 PM   LTE   81%
Officer view
?
Send logs
?
Today and the past 7 days
Send by
Web service
Email
Officer's code
Up to 60 characters
Send
16. Send logs. Officer view, Send logs

--- page 5 of 6 ---
CabLink 5.0.3 Logs screens
Day setting. Sample data. 15 May 2026. Page 5 of 6
3:42 PM   LTE   81%
ELD malfunction · code E
Report
?
Logs
Officer view
?
Off Duty
Sleeper
Driving
On Duty
Tue 5 May · midnight to midnight HT
Off
SB
D
On
M
3
6
9
N
3
6
9
M
Status now: On Duty · since 3:42 PM HT
17. Red banner
3:42 PM   LTE   81%
Data check · code 3
?
Logs
Officer view
?
Off Duty
Sleeper
Driving
On Duty
Tue 5 May · midnight to midnight HT
Off
SB
D
On
M
3
6
9
N
3
6
9
M
Status now: On Duty · since 3:42 PM HT
18. Amber banner
3:42 PM   LTE   81%
Report a malfunction
?
Off Duty
Sleeper
Driving
On Duty
Code
E · Engine connection
Time it started
3:38 PM HT
Truck
7719
What you saw
Send report
19. Report a malfunction. Red banner, Report
3:42 PM   LTE   81%
Messages
?
Off Duty
Sleeper
Driving
On Duty
Inbox
Outbox
?
ELD malfunction report, code E
Today 3:44 PM HT
Queued
ELD malfunction report, code P
2 May 6:10 AM HT
Delivered 6:12 AM HT
20. Outbox. Messages, Outbox

--- page 6 of 6 ---
CabLink 5.0.3 Logs screens
Day setting. Sample data. 15 May 2026. Page 6 of 6
3:42 PM   LTE   81%
Team
Officer view
?
Off Duty
Sleeper
Driving
On Duty
Driver
204418
Co-driver
206031
Switch drivers
Swap recorded driving
Move driving recorded for the wrong team member. Both of you have to confirm.
21. Team
3:42 PM   LTE   81%
Edit log
?
LOG-214
?
Recorded driving can't be shortened or changed. Add a remark instead.
Close
22. A message
```

## strings\_en-US\_5.0.3.json

[Open the file](inputs/strings_en-US_5.0.3.json) · JSON data, 8 KB

```
{
  "_meta": {
    "app": "CabLink",
    "locale": "en-US",
    "branch": "release/5.0",
    "build": "5.0.3",
    "frozen": "2026-05-08",
    "note": "Shipping text. Placeholders are in {braces}."
  },
  "common": {
    "save": "Save",
    "cancel": "Cancel",
    "done": "Done",
    "back": "Back",
    "help": "?",
    "close": "Close",
    "yes": "Yes",
    "no": "No",
    "today": "Today",
    "yesterday": "Yesterday",
    "loading": "Loading…",
    "home_terminal_suffix": "HT",
    "remark_label": "Remark",
    "remark_hint": "4 to 60 characters",
    "parked_only": "Available when parked"
  },
  "signin": {
    "title": "Sign in",
    "user": "Driver number",
    "pin": "PIN",
    "button": "Sign in",
    "truck": "Truck {unit}",
    "trailer": "Trailer",
    "shipping_doc": "Shipping document",
    "add_codriver": "Add co-driver",
    "codriver_title": "Add co-driver",
    "codriver_button": "Sign in co-driver",
    "signed_in_as": "Signed in as {name}",
    "signout": "Sign out",
    "signout_confirm": "Sign out of truck {unit}?",
    "forgot_pin": "Forgot PIN",
    "forgot_pin_body": "Call the Driver Help Desk to reset your PIN."
  },
  "logs_home": {
    "title": "Logs",
    "tab_today": "Today",
    "tab_past": "Past 7 days",
    "tab_review": "Needs review",
    "officer_view": "Officer view",
    "menu_team": "Team",
    "menu_messages": "Messages",
    "menu_signout": "Sign out",
    "status_now": "Status now: {status}",
    "since": "since {time} HT",
    "grid_title": "{date} · midnight to midnight HT"
  },
  "status": {
    "sheet_title": "Change status",
    "off": "Off Duty",
    "sleeper": "Sleeper",
    "driving": "Driving",
    "on": "On Duty",
    "pc": "Personal conveyance",
    "ym": "Yard move",
    "location": "Location",
    "location_manual": "Type the nearest town and state",
    "save": "Save status",
    "auto_driving": "Driving started",
    "still_title": "Still driving?",
    "still_body": "The truck hasn't moved for 5 minutes.",
    "still_yes": "Yes, still driving",
    "still_change": "Change status",
    "still_timeout": "Changed to On Duty. No answer for 1 minute."
  },
  "pc": {
    "title": "Personal conveyance",
    "start": "Start personal conveyance",
    "end": "End personal conveyance",
    "active": "Personal conveyance · {miles} mi",
    "remark_required": "Say where you're going",
    "restart_title": "Still on personal conveyance?",
    "restart_keep": "Keep",
    "restart_end": "End",
    "miles_alert": "You've gone 75 miles on personal conveyance."
  },
  "ym": {
    "title": "Yard move",
    "start": "Start yard move",
    "end": "End yard move",
    "active": "Yard move on",
    "ended_speed": "Yard move ended. Truck went over 20 mph."
  },
  "clocks": {
    "title": "Clocks",
    "drive": "Drive",
    "window": "Window",
    "break": "Break",
    "cycle": "Cycle",
    "split": "Split",
    "restart": "Restart",
    "left": "{h}:{mm} left",
    "none_left": "No time left",
    "warn_60": "1 hour left on {clock}",
    "warn_30": "30 minutes left on {clock}",
    "warn_15": "15 minutes left on {clock}",
    "split_none": "No split",
    "split_waiting": "Waiting for second rest",
    "split_complete": "Pair complete",
    "split_rest1": "Rest 1",
    "split_rest2": "Rest 2",
    "restart_progress": "{h}:{mm} of 34:00",
    "restart_done": "Restart complete"
  },
  "adverse": {
    "menu": "Add 2 hours",
    "title": "Adverse driving conditions",
    "body": "Use this only if the conditions qualify.",
    "remark_hint": "What happened and where",
    "confirm": "Add 2 hours",
    "active": "+2 hours on"
  },
  "edit": {
    "title": "Edit log",
    "pick_line": "Tap the line you want to fix",
    "change": "Change",
    "start_time": "Start time",
    "status": "Status",
    "save": "Save change",
    "add_line": "Add a missing line",
    "locked": "Recorded by the truck",
    "add_remark": "Add remark",
    "saved": "Change saved. This day is not certified."
  },
  "review": {
    "title": "Needs review",
    "group_cert": "Not certified",
    "group_unclaimed": "Unclaimed driving",
    "group_requests": "Edit requests",
    "empty": "Nothing to review",
    "open": "Open",
    "count": "{n} to review"
  },
  "requests": {
    "title": "Edit request",
    "from": "From the Logs desk",
    "before": "Your log now",
    "after": "Proposed",
    "reason": "Reason",
    "accept": "Accept",
    "reject": "Reject",
    "reject_remark": "Say why",
    "accepted": "Accepted. This day is not certified.",
    "rejected": "Rejected. The Logs desk has been told.",
    "out_of_date": "Out of date"
  },
  "unclaimed": {
    "title": "Unclaimed driving",
    "body": "This truck moved with no driver signed in.",
    "mine": "Mine",
    "not_mine": "Not mine",
    "not_mine_remark": "Add a remark if you know who drove",
    "claimed": "Added to your log. This day is not certified.",
    "left": "Left for the Logs desk to sort out."
  },
  "certify": {
    "title": "Certify",
    "button_day": "Certify this day",
    "button_all": "Certify all",
    "statement": "I hereby certify that my data entries and my record of duty status for this 24-hour period are true and correct.",
    "agree": "Agree",
    "not_ready": "Not ready",
    "done_day": "{date} certified",
    "done_all": "All logs certified",
    "badge_no": "Not certified",
    "badge_yes": "Certified"
  },
  "officer": {
    "title": "Officer view",
    "open_confirm": "Open Officer view? The tablet stays locked to this screen until you enter your PIN.",
    "open": "Open",
    "exit": "Exit",
    "exit_pin": "Enter your PIN to leave Officer view",
    "day_prev": "Earlier day",
    "day_next": "Later day",
    "events": "Event list",
    "send": "Send logs"
  },
  "send": {
    "title": "Send logs",
    "method": "Send by",
    "web": "Web service",
    "email": "Email",
    "code_label": "Officer's code",
    "code_hint": "Up to 60 characters. Leave blank if the officer doesn't give you one.",
    "button": "Send",
    "sending": "Sending…",
    "sent": "Sent {time} HT",
    "failed": "Not sent",
    "range": "Today and the past 7 days"
  },
  "team": {
    "title": "Team",
    "driver_now": "Driver",
    "codriver_now": "Co-driver",
    "switch": "Switch drivers",
    "swap": "Swap recorded driving",
    "swap_body": "Move driving recorded for the wrong team member. Both of you have to confirm.",
    "swap_confirm": "Confirm swap",
    "swap_wait": "Waiting for {name} to confirm"
  },
  "malfunction": {
    "banner": "ELD malfunction · code {code}",
    "P": "Power",
    "E": "Engine connection",
    "T": "Clock",
    "L": "Position",
    "R": "Storage",
    "S": "Log transfer",
    "O": "Other",
    "report": "Report",
    "help": "?"
  },
  "datacheck": {
    "banner": "Data check · code {code}",
    "1": "Power",
    "2": "Engine connection",
    "3": "Missing information",
    "4": "Log transfer test",
    "5": "Unclaimed driving",
    "6": "Other"
  },
  "report": {
    "title": "Report a malfunction",
    "code": "Code",
    "time": "Time it started",
    "truck": "Truck",
    "what": "What you saw",
    "send": "Send report",
    "toast": "Report saved",
    "receipt": "Report received"
  },
  "messages": {
    "title": "Messages",
    "inbox": "Inbox",
    "outbox": "Outbox",
    "queued": "Queued",
    "delivered": "Delivered {time} HT"
  },
  "settings": {
    "title": "Log settings",
    "home_terminal": "Home terminal",
    "time_zone": "Log time zone",
    "cycle": "Cycle: 70 hours in 8 days",
    "readonly": "Set by your terminal. You can't change this here."
  },
  "codes": {
    "LOG-201": "Sign in again. You've been signed in for 24 hours.",
    "LOG-203": "PIN not recognized. {n} tries left.",
    "LOG-204": "Sign-in is locked for 15 minutes.",
    "LOG-207": "Yard move isn't available. Change your status to On Duty first.",
    "LOG-208": "Yard move ended. Truck went over 20 mph.",
    "LOG-210": "Add a remark of 4 to 60 characters.",
    "LOG-212": "These times overlap another line.",
    "LOG-214": "Recorded driving can't be shortened or changed. Add a remark instead.",
    "LOG-216": "This request is out of date. The Logs desk has to send a new one.",
    "LOG-218": "Today can't be certified yet. The day ends at midnight HT.",
    "LOG-221": "Park before you switch drivers.",
    "LOG-223": "Swap isn't available. You weren't both signed in for this driving.",
    "LOG-226": "Logs not sent. No connection.",
    "LOG-228": "Logs not sent. FMCSA's system didn't answer.",
    "LOG-231": "2 hours were already added in this window."
  }
}
```
