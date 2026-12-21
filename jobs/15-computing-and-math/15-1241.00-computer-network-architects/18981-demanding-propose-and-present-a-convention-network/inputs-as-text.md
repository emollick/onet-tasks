# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CRSP25\_Ridgeway\_post-show\_report.pdf

[Open the file](inputs/CRSP25_Ridgeway_post-show_report.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Ridgeway Event IT  |  RE-25-1187
Page 1
Ridgeway Event IT
CRSP25 Post-Show Network Report
Front Range Exposition Center, Denver, Colorado  |  October 19 to 22, 2025
Prepared for the Congress of Respiratory and Sleep Professionals. Report RE-25-1187, November 12,
2025.
1. Summary
The network operated within design limits for the whole event. There was no loss of Internet service and
no access point failed during show hours. Peak use on opening day was 4,051 concurrent clients. We
thank the CRSP team for a smooth event.
Measure
Result
Internet availability
100 percent
Access points in service
212 of 212
Peak concurrent clients, opening day
4,051
Distinct device addresses seen, four days
31,460
Peak Internet use (Tuesday, 09:15)
1.37 Gbps
Help desk tickets
418
2. Client devices
Band and generation are taken from association records for the general session hall, all four days.
Client capability
Share of devices
Wi-Fi 4 and older
3%
Wi-Fi 5
22%
Wi-Fi 6 (2.4 and 5 GHz)
41%
Wi-Fi 6E or Wi-Fi 7 (able to use 6 GHz)
34%
The house system in Denver did not offer 6 GHz, so these devices used 5 GHz.
3. General session
General session wireless used 46 overhead access points. Channel use was moderate and no radio
carried more than 105 clients. The provider's statistics export lists clients holding an address, by zone, at
15-minute intervals.

--- page 2 of 2 ---
Ridgeway Event IT  |  RE-25-1187
Page 2
4. Help desk
Category
Sun
Mon
Tue
Wed
Connected but no Internet, or no IP address (169.254.x.x)
138
79
4
2
Welcome page did not open
31
22
9
5
Forgotten exhibitor password
14
17
11
6
Printer or wired port
19
12
8
5
Slow speed
12
13
7
4
Total
214
143
39
22
The largest category was attributed to personal device settings. Attendees were advised to restart their
devices.
Appendix A. Configuration as run
Item
Setting
Attendee network name
CRSP25
Security
Open, welcome page
Attendee address range
10.40.0.0/20, 40 addresses reserved for infrastructure
Address lease time
60 minutes
Exhibitor wireless
CRSP25-EXH, 10.41.0.0/22
Lead retrieval
CRSP25-LR, 10.41.8.0/23
Channel width
20 MHz at 5 GHz
Per-device limit
10 Mbps down, 5 Mbps up
Internet
2 x 5 Gbps, active and standby
Appendix B. Changes made during the event
Time
Change
By
Sat Oct 18, 16:20
Exhibitor wireless: transmit power lowered in aisle 1400
JT
Sun Oct 19, 07:05
Welcome page artwork replaced at sponsor's request
JT
Sun Oct 19, 13:40
Two access points in Hall 2 restarted
MK
Mon Oct 20, 11:10
Welcome page time-out raised from 4 to 12 hours
JT
Mon Oct 20, 21:35
Attendee range changed to 10.40.0.0/19
MK
Tue Oct 21, 06:50
Printer VLAN added at registration counter 9
JT
Wed Oct 22, 12:30
General session access points powered down for strike
MK
```

## CRSP25\_network\_stats\_15min.csv

[Open the file](inputs/CRSP25_network_stats_15min.csv) · CSV table, 39 KB

| date | interval\_start | zone | clients | down\_mbps | up\_mbps |
|---|---|---|---|---|---|
| 2025-10-19 | 06:00 | GENSESSION | 56 | 10.0 | 1.8 |
| 2025-10-19 | 06:00 | EXPO | 45 | 6.3 | 1.1 |
| 2025-10-19 | 06:00 | BREAKOUT | 16 | 2.7 | 0.5 |
| 2025-10-19 | 06:00 | CONCOURSE | 65 | 13.5 | 2.4 |
| 2025-10-19 | 06:00 | REGISTRATION | 61 | 8.8 | 1.6 |
| 2025-10-19 | 06:15 | GENSESSION | 79 | 14.1 | 2.5 |
| 2025-10-19 | 06:15 | EXPO | 57 | 8.1 | 1.4 |
| 2025-10-19 | 06:15 | BREAKOUT | 34 | 5.8 | 1.0 |
| 2025-10-19 | 06:15 | CONCOURSE | 152 | 32.4 | 5.7 |
| 2025-10-19 | 06:15 | REGISTRATION | 132 | 18.5 | 3.3 |
| 2025-10-19 | 06:30 | GENSESSION | 102 | 18.3 | 3.2 |
| 2025-10-19 | 06:30 | EXPO | 68 | 8.8 | 1.6 |
| 2025-10-19 | 06:30 | BREAKOUT | 52 | 9.7 | 1.7 |
| 2025-10-19 | 06:30 | CONCOURSE | 241 | 48.1 | 8.5 |
| 2025-10-19 | 06:30 | REGISTRATION | 200 | 29.0 | 5.1 |
| 2025-10-19 | 06:45 | GENSESSION | 124 | 22.2 | 3.9 |
| 2025-10-19 | 06:45 | EXPO | 78 | 11.0 | 1.9 |
| 2025-10-19 | 06:45 | BREAKOUT | 68 | 12.0 | 2.1 |
| 2025-10-19 | 06:45 | CONCOURSE | 326 | 68.8 | 12.1 |
| 2025-10-19 | 06:45 | REGISTRATION | 271 | 38.0 | 6.7 |
| 2025-10-19 | 07:00 | GENSESSION | 146 | 25.4 | 4.5 |
| 2025-10-19 | 07:00 | EXPO | 90 | 11.7 | 2.1 |
| 2025-10-19 | 07:00 | BREAKOUT | 88 | 15.0 | 2.7 |
| 2025-10-19 | 07:00 | CONCOURSE | 411 | 84.2 | 14.9 |
| 2025-10-19 | 07:00 | REGISTRATION | 339 | 50.0 | 8.8 |
| 2025-10-19 | 07:15 | GENSESSION | 170 | 28.3 | 5.0 |
| 2025-10-19 | 07:15 | EXPO | 101 | 13.8 | 2.4 |
| 2025-10-19 | 07:15 | BREAKOUT | 104 | 17.8 | 3.1 |
| 2025-10-19 | 07:15 | CONCOURSE | 502 | 105.3 | 18.6 |
| 2025-10-19 | 07:15 | REGISTRATION | 414 | 62.5 | 11.0 |
| 2025-10-19 | 07:30 | GENSESSION | 701 | 116.5 | 20.6 |
| 2025-10-19 | 07:30 | EXPO | 113 | 14.8 | 2.6 |
| 2025-10-19 | 07:30 | BREAKOUT | 121 | 22.6 | 4.0 |
| 2025-10-19 | 07:30 | CONCOURSE | 580 | 116.5 | 20.6 |
| 2025-10-19 | 07:30 | REGISTRATION | 391 | 58.8 | 10.4 |
| 2025-10-19 | 07:45 | GENSESSION | 1233 | 213.2 | 37.6 |
| 2025-10-19 | 07:45 | EXPO | 125 | 16.8 | 3.0 |
| 2025-10-19 | 07:45 | BREAKOUT | 141 | 24.0 | 4.2 |
| 2025-10-19 | 07:45 | CONCOURSE | 600 | 116.8 | 20.6 |
| 2025-10-19 | 07:45 | REGISTRATION | 375 | 54.6 | 9.6 |
| 2025-10-19 | 08:00 | GENSESSION | 2807 | 471.3 | 83.2 |
| 2025-10-19 | 08:00 | EXPO | 134 | 18.4 | 3.3 |
| 2025-10-19 | 08:00 | BREAKOUT | 155 | 28.2 | 5.0 |
| 2025-10-19 | 08:00 | CONCOURSE | 599 | 126.0 | 22.2 |
| 2025-10-19 | 08:00 | REGISTRATION | 353 | 48.7 | 8.6 |
| 2025-10-19 | 08:15 | GENSESSION | 3150 | 694.3 | 122.5 |
| 2025-10-19 | 08:15 | EXPO | 97 | 12.6 | 2.2 |
| 2025-10-19 | 08:15 | BREAKOUT | 116 | 21.1 | 3.7 |
| 2025-10-19 | 08:15 | CONCOURSE | 440 | 89.1 | 15.7 |
| 2025-10-19 | 08:15 | REGISTRATION | 240 | 33.0 | 5.8 |
| 2025-10-19 | 08:30 | GENSESSION | 3321 | 731.6 | 129.1 |
| 2025-10-19 | 08:30 | EXPO | 89 | 11.6 | 2.1 |
| 2025-10-19 | 08:30 | BREAKOUT | 110 | 19.1 | 3.4 |
| 2025-10-19 | 08:30 | CONCOURSE | 325 | 64.6 | 11.4 |
| 2025-10-19 | 08:30 | REGISTRATION | 204 | 28.7 | 5.1 |
| 2025-10-19 | 08:45 | GENSESSION | 3397 | 786.6 | 138.8 |
| 2025-10-19 | 08:45 | EXPO | 92 | 12.7 | 2.2 |
| 2025-10-19 | 08:45 | BREAKOUT | 115 | 21.0 | 3.7 |
| 2025-10-19 | 08:45 | CONCOURSE | 265 | 56.4 | 9.9 |

… (921 more rows in the original file)

## CRSP26\_RFP\_Addendum\_2.pdf

[Open the file](inputs/CRSP26_RFP_Addendum_2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
CRSP-26-NET-04  |  Addendum 2  |  March 11, 2026
Page 1
Congress of Respiratory and Sleep Professionals
Addendum 2 to RFP CRSP-26-NET-04
Issued Wednesday, March 11, 2026, to the three finalist firms. This addendum replaces Addendum 1 in
full. Where it differs from the RFP, this addendum governs.
1. Changes
RFP section
Change
2, Hall D
The opening keynote speaker has been confirmed and we have added seats. The general
session plan is now 6,200 seats, in ten blocks of 620: two ranks of five blocks, front and
back of a 20-foot cross aisle. Plan for a full house on Sunday.
3, Budget
The not-to-exceed amount is raised to $322,000, excluding tax. The rest of Section 3
stands.
Attachment A, Table A-2
Registration counters increase from 44 to 52. Other quantities are unchanged.
2, Exhibition
No change to hours. Expected exhibitor count is now 418.
2. Finalist presentations
Thursday, March 26, 2026, at CRSP's meeting suite, Orlando. Each firm has 20 minutes to present and 15
minutes for questions. Please bring no more than 12 slides; a title slide and backup slides for questions do
not count. The panel will have read your executive summary and looked at your price form. Two of the four
panelists are not technical. Send the file to Priya Wheeler by noon the day before.
Please use the time to show us what you recommend, what it will be like for our members, where you
cannot do what we asked and what you offer in its place, and what you need us to decide.
3. Questions from finalists
Q. Are the CRSP25 statistics corrected or adjusted in any way?
A. No. They are exactly what last year's provider sent us. We do not have the staff to interpret them.
Q. Does the 5 Mbps figure in R-03 come from an application need?
A. It came from a member of our technology committee. The polling app and slides need far less. We want
members in the hall to feel that the Wi-Fi works.
Q. Will the polling app work if attendees are using mobile data?
A. Yes, but past experience is that cellular service in a full hall is poor.
Q. May a proposer use the venue's existing Internet circuits?
A. Yes, if they meet Section 5.
Q. May the second Internet path be slower than the first?
A. Yes, as long as it meets R-17.
Q. Is the date for contract signature firm?
A. Yes. Our board meets April 30. We cannot sign or authorize any spending before then.

--- page 2 of 2 ---
CRSP-26-NET-04  |  Addendum 2  |  March 11, 2026
Page 2
Q. Are exhibitors told about the wireless rules?
A. The exhibitor service manual goes out on July 6. We are glad to include wording from the selected
provider.
Q. Would CRSP accept a lower overnight staffing level?
A. R-22 is Desired. Roy Abebe would want to see what it costs by itself.
Priya Wheeler
Director of Meetings and Exhibits
```

## CRSP26\_RFP\_Network\_Services.pdf

[Open the file](inputs/CRSP26_RFP_Network_Services.pdf) · PDF, 18 KB

```
--- page 1 of 7 ---
CRSP-26-NET-04  |  Request for Proposals, Network Services
Page 1
Congress of Respiratory and Sleep Professionals
Request for Proposals
Network Services for CRSP26
CRSP26 Annual Congress  |  October 18 to 21, 2026
Sand Lake Convention Center, Orlando, Florida
RFP reference
CRSP-26-NET-04
Issued
Monday, February 9, 2026
Issued by
Priya Wheeler, Director of Meetings and Exhibits, pwheeler@crspcongress.org
Commercial contact
Roy Abebe, Chief Financial Officer, rabebe@crspcongress.org
Written proposals due
Friday, March 20, 2026, 5:00 p.m. Eastern, by email to the Director of Meetings
Finalist presentations
Thursday, March 26, 2026
Award
Friday, April 17, 2026
Contract executed
No later than Friday, May 1, 2026
This document is released to firms invited to propose. It remains the property of CRSP.

--- page 2 of 7 ---
CRSP-26-NET-04  |  Request for Proposals, Network Services
Page 2
1. About CRSP and the Congress
The Congress of Respiratory and Sleep Professionals is a membership society of about 21,000
physicians, therapists, nurses and sleep technologists. Our Annual Congress is the year's main
educational and commercial event. CRSP25, in Denver, drew 7,900 registered attendees. For CRSP26 we
are planning on 11,800 registered attendees and about 410 exhibiting companies.
The Congress depends on its network. Delegates earn continuing education credit through a web app that
records answers to live polls. Exhibitors pay for lead retrieval. Two general session webcasts go to
members who cannot travel, and those viewers have paid.
We were not happy with the network at CRSP25. In the post-event survey 41 percent of respondents rated
general session Wi-Fi "poor" or "very poor", and the most common written comment was some version of
"my phone would not connect". Our board has asked us to choose a partner who will tell us plainly what
will work.
2. Where and when
Space
Use
Notes
Hall D
General session
One keynote each morning, 8:30 to 10:00. 5,400
seats, theater style
Halls A, B, C
Exhibition
Open 10:00 to 16:00 Sunday to Wednesday
Level 2 meeting rooms
(28)
Breakouts, posters, speaker ready
10:30 to 16:30 daily
North Concourse
Registration, session check-in, CME
kiosks
From 7:00 daily
Show offices S310 to S318
CRSP staff, press, production
From Wednesday, October 14
Network services are required from Wednesday, October 14 (first move-in day) through the close of the
Congress at 18:00 on Wednesday, October 21. The Hall D production schedule is in Attachment C.
3. Budget
CRSP has approved a not-to-exceed amount of $310,000 for network services, excluding tax. It applies to
the total of every service the proposer includes in its offer, whether the underlying requirement is
Mandatory or Desired. Anything offered as an optional extra must be priced separately, below the total. An
offer whose total is above the not-to-exceed amount will not be scored.
4. What to submit
4.1  The written proposal shall contain, in this order:
• a cover letter signed by an officer or account lead;
• an executive summary of no more than one page;
• the proposed design, with at least one diagram, in language a meetings professional can follow and a
technical reviewer can check;
• the alternatives considered for general session wireless and for Internet resilience, and why each was
not chosen;
• the operating plan and schedule, including Hall D;

--- page 3 of 7 ---
CRSP-26-NET-04  |  Request for Proposals, Network Services
Page 3
• a compliance matrix answering every requirement in Section 5 by number with Comply, Comply with
clarification, or Exception, and one or two sentences saying how;
• the price form (Attachment A);
• the exceptions schedule (Attachment B).
4.2  The body of the proposal, leaving out the cover, compliance matrix and attachments, shall not exceed
15 pages.
4.3  An exception to a Mandatory requirement does not disqualify a proposer. It must be listed in
Attachment B with the reason and an alternative commitment that CRSP can measure.
4.4  Silence counts as agreement. Any requirement answered Comply, or not answered, becomes a
contractual commitment. Each such commitment not met during the Congress carries a credit to CRSP of
five percent of the contract price.
5. Requirements
M = Mandatory. D = Desired.
General session (Hall D)
No.
M/D
Requirement
R-01
M
Wi-Fi coverage at every seat in the general session seating plan.
R-02
M
State the number of devices that the Hall D design will support at the same time, and show how that
number was reached.
R-03
M
Every seated attendee shall be able to sustain a 5 Mbps download at the same time as every other
seated attendee.
R-04
M
Live-polling traffic shall have priority over general browsing.
R-05
M
Any equipment or cable on the Hall D floor shall keep aisles and exits clear, be covered by accessible
ramps where it crosses a walkway, and be ready for the Fire Marshal's walk (Attachment C).
R-06
M
Test Hall D wireless in its final seating layout before the opening keynote and give CRSP written results
before doors open.
Attendee network
No.
M/D
Requirement
R-07
M
One attendee network name throughout the venue. It shall be open: no password and no app. In Hall D
it shall be offered in both the 5 GHz and the 6 GHz band, because a growing share of our members
carry newer phones.
R-08
M
A welcome page with CRSP terms of use and the sponsor's artwork.
R-09
M
Attendees at CRSP25 reported on Sunday and Monday that they could not get connected. Explain
what caused this, as far as the data in Attachment D and the CRSP25 files allows, and what in your
design will be different.
R-10
M
Attendee devices shall not be able to reach one another or any CRSP system.

--- page 4 of 7 ---
CRSP-26-NET-04  |  Request for Proposals, Network Services
Page 4
Exhibition
No.
M/D
Requirement
R-11
M
Wired connections in the quantities given in Attachment A, Table A-2.
R-12
M
A separate secured wireless network for 640 lead-retrieval handhelds (dual-band 2.4/5 GHz, WPA2) in
Halls A to C.
R-13
M
Detect and disable unauthorized wireless networks, including exhibitor access points and personal
hotspots, in Halls A to D during show hours, so that they do not interfere with the official network.
Webcast
No.
M/D
Requirement
R-14
M
Wired, dedicated network for webcasting: two general session streams at 12 Mbps each, each sent
twice, plus four breakout streams at 6 Mbps.
R-15
M
Webcast traffic shall be kept apart from attendee traffic and shall have first priority at all times, including
during a failover.
Internet and resilience
No.
M/D
Requirement
R-16
M
Primary Internet service of at least 8 Gbps.
R-17
M
Two physically diverse Internet paths. The paths shall not share a carrier cable, conduit, manhole or
building entrance between the street and the venue's equipment rooms. Either path alone shall be able
to carry webcast, registration, session check-in, CME kiosks, lead retrieval and live polling. Attendee
browsing may be slowed while on one path.
R-18
M
Automatic failover between the paths, with service restored within 60 seconds.
R-19
M
The failure of any single core switch or firewall shall not stop the services listed in R-17.
Operations
No.
M/D
Requirement
R-20
M
On-site staff: one network engineer and two technicians each day October 14 to 17; two network
engineers and four technicians each day October 18 to 21.
R-21
M
Round-the-clock monitoring from October 14 through October 21.
R-22
D
Staffed overnight presence on site for the seven nights of October 14 to 20.
R-23
M
Fifteen-minute on-site response during show hours to any fault affecting a service listed in R-17.
R-24
M
Written post-event report within 15 business days, including device counts by area and by quarter hour.
Data
No.
M/D
Requirement
R-25
D
Booth-level visitor analytics: unique visitors and time spent at each booth, gathered passively from
every phone that has Wi-Fi switched on, whether or not it joins the network. Our exhibit sales team
would like to share this with exhibitors.
R-26
M
Attendee connection records kept no more than 30 days after the Congress and never sold or shared.

--- page 5 of 7 ---
CRSP-26-NET-04  |  Request for Proposals, Network Services
Page 5
6. How proposals will be scored
Criterion
Weight
General session experience
30
Resilience of paid and credit-bearing services
20
Realism and clarity of commitments
15
Operating plan
10
Price and value within the not-to-exceed amount
15
Finalist presentation
10
The review panel is Ann Chapman, Executive Director; Roy Abebe, Chief Financial Officer; Priya Wheeler,
Director of Meetings and Exhibits; and a technical reviewer from our webcast production partner.

--- page 6 of 7 ---
CRSP-26-NET-04  |  Request for Proposals, Network Services
Page 6
Attachment A. Price form
Table A-1. Price summary. Excluding tax. Show the quantity, unit price and extended price behind each
line.
Line
Description
Price (USD)
1
Base network and venue-wide wireless
2
General session (Hall D) wireless, installed and tested
3
Internet paths (list each one)
4
Wired connections (Table A-2)
5
Webcast network
6
On-site staff
7
Round-the-clock monitoring
8
Welcome page
9
Desired items included in this offer (list each one)
Total offer, compared with the not-to-exceed amount
10
Optional extras, not in the total (list each one)
Table A-2. Wired connections
Location
Purpose
Quantity
North Concourse
Registration counters
44
North Concourse
CME kiosks and badge printers
22
Halls A to C
Lead-retrieval service desk
8
Level 2
Speaker ready room
16
Level 2 and Hall D
Session check-in gates
28
Hall D and four breakout rooms
Webcast encoders and production
12
S310 to S318
Show offices and press
10
Total
140
Attachment B. Exceptions schedule
Req. no.
Nature of exception
Reason
Alternative commitment and how
CRSP can measure it

--- page 7 of 7 ---
CRSP-26-NET-04  |  Request for Proposals, Network Services
Page 7
Attachment C. Hall D production schedule
Prepared with our production partner and general services contractor. Revision 3, January 30, 2026.
Day
Time
Activity
Hall D floor
Thu Oct 15
06:00 to 22:00
Previous show moves out; hall handed over at
22:00
Closed to us
Fri Oct 16
06:00 to 23:00
Rigging, lighting, flown audio. Ceiling lifts in use
throughout
Hard-hat area, overhead
work only
Sat Oct 17
06:00 to 12:00
Stage, screens, control positions
Production only
Sat Oct 17
12:00 to 20:00
Carpet and chair set. General services contractor
has exclusive use of the floor
Closed to other trades
Sat Oct 17
20:00 to 23:00
Keynote rehearsal and camera blocking
Quiet, closed to trades
Sat Oct 17 to Sun
Oct 18
23:00 to 05:30
Floor open for other trades
Available
Sun Oct 18
05:30 to 06:00
Final clean and chair dress
Closed to trades
Sun Oct 18
06:00
Fire Marshal's walk
Floor complete
Sun Oct 18
06:30 to 07:30
Security sweep. No one on the floor
Closed
Sun Oct 18
07:30
Doors
Sun Oct 18
08:30 to 10:00
Opening keynote, webcast live
Mon to Wed
08:30 to 10:00
Daily keynote. Hall D is dark after 12:00 each day
Wed Oct 21
12:00 to 24:00
Strike Hall D
Attachment D. CRSP25 general session attendance
From badge scans at the Hall D equivalent in Denver. Network statistics for the same four days, as
exported by last year's provider, and that provider's post-show report are supplied to finalists as separate
files, as received.
Session
Date
Seats set
Badge scans inside at 09:15
Opening keynote
Sun Oct 19, 2025
4,200
4,100
Second keynote
Mon Oct 20, 2025
4,200
3,350
Third keynote
Tue Oct 21, 2025
4,200
2,870
Closing keynote
Wed Oct 22, 2025
4,200
2,210
```

## FW\_SLCC\_October\_third-path\_quotes.eml

[Open the file](inputs/FW_SLCC_October_third-path_quotes.eml) · email, 3 KB

```
From: Wayne Bell <wbell@callowayexpotech.com>
To: Graciela Alvarado <galvarado@callowayexpotech.com>
Cc: Ronald Hicks <rhicks@callowayexpotech.com>
Date: Thu, 12 Mar 2026 15:42:10 -0400
Subject: FW: SLCC October: third-path quotes

Hi Graciela,

Eric's quotes for SLCC are below, for the Internet part of the CRSP answer. These are our buying terms, and the sell prices are on the rate card (FBR-EAST, MW-ROOF, CELL-BND).

My own view is that we may not need any of them. The house already has two 10-gig circuits from two different carriers, they land in two different equipment rooms at opposite ends of the building, and failover tested at 11 seconds in September. The Lumenor circuit is INET-A on the card and the Gulfline one is INET-B. But you know the RFP better than I do.

The as-built set is rev 7, the current one. One reminder from finance: we do not place carrier orders for an event until the customer's contract is signed. No exceptions this year.

Let me know if you want to walk the roof or the rooms. Always happy to.

Wayne Bell
Venue Operations Manager, Sand Lake Convention Center
Calloway Exposition Technologies


-------- Forwarded message --------
From: Eric McDonald <emcdonald@interlachencarrier.com>
Date: Wed, 11 Mar 2026 10:18
To: Wayne Bell <wbell@callowayexpotech.com>
Subject: SLCC October: third-path quotes

Wayne,

Good to hear from you, and thanks for the photos of the roof. Three quotes as you asked. All are good for 60 days.

1) TRI-COUNTY FIBERLINK. New fiber to MPOE-East
   Quote ICS-26-0388
   10 Gbps Internet, handoff on single mode, BGP.
   Route: new lateral from their Convention Way ring to your MH-E1, then your
   empty conduit. Tri-County's ring does not touch Universal Blvd.
   One-time construction plus October service.
   Interval: 120 business days for construction. This starts when the Orange County
   right-of-way permit is issued. Permits are running about 25 business days
   from a signed order. Tri-County will not commit to anything faster and has no
   expedite fee to offer.

2) CITRUS RIDGE WIRELESS. Licensed microwave to the East tower roof
   Quote ICS-26-0391
   1.5 Gbps each way, 18 GHz licensed, 4.3 miles to their hub on
   N. Orange Ave. Their hub buys transit from two carriers. Neither is Lumenor
   or Gulfline.
   BGP and BFD supported. Handoff at the roof, onto your riser.
   Predicted availability 99.99 percent over a year. In very heavy rain the link
   steps down to about 600 Mbps before it would drop.
   Interval: 60 calendar days from a signed order, including frequency
   coordination and FCC filing. They can mast and test any time after that.

3) BONDED CELLULAR
   Quote ICS-26-0392
   Four-modem 5G/LTE bonding unit, antennas at MPOE-East or the dock.
   150 to 300 Mbps when the towers are quiet. No service guarantee: it
   shares the same towers as everyone's phones.
   Interval: 10 calendar days.

Happy to get on a call with your customer if it would help.

Best,
Eric McDonald
Interlachen Carrier Services
```

## Hall\_D\_wireless\_options\_DH.docx

[Open the file](inputs/Hall_D_wireless_options_DH.docx) · Word document, 38 KB

From: Dakota Henry, RF Design, Portland office  
To: CRSP26 pursuit team  
Date: Friday, March 13, 2026  
Status: working paper, internal

Here are three ways to cover general session in Hall D. I have set them out using the planning values in WPS-07. I have not been in the hall yet, so this is from drawings. Prices are the rate card sell prices. All three assume 25 channels of 20 MHz at 5 GHz (36 to 165, DFS on) and one open attendee network on every band, as the RFP asks.

#### Option A: turn on the house overhead system

24 house access points on the catwalk, each with two 5 GHz radios, so 48 cells. No 6 GHz. Nothing on the floor, nothing to install, and we can test it whenever the lifts are out of the way.

| **Measure**                    | **5 GHz**         | **6 GHz** |
|--------------------------------|-------------------|-----------|
| Cells                          | 48                | None      |
| Devices at once (120 per cell) | 5,760             | 0         |
| Throughput                     | 3,600 Mbps        | 0         |
| Price                          | \$11,200 (GS-OVH) |           |

#### Option B: in-seat pods

Tarnholm AP-835I in vented floor enclosures under the chairs. One radio at 5 GHz and one at 6 GHz in each pod. People and chairs soak up the signal, so we can reuse channels more often. Pods come in kits of 12 with a switch, 10G uplink, cabling and low-profile ramps. A kit connects to a floor pocket. I have given figures per kit because the count depends on the device number we settle on. The RFP asks us to state that number.

| **Measure, per kit of 12**     | **5 GHz**                                                         | **6 GHz**  |
|--------------------------------|-------------------------------------------------------------------|------------|
| Cells                          | 12                                                                | 12         |
| Devices at once (120 per cell) | 1,440                                                             | 1,440      |
| Throughput                     | 900 Mbps                                                          | 1,560 Mbps |
| Price                          | \$9,850 rental (GS-POD) plus \$3,400 install and strike (GS-PODL) |            |

The reuse rule in WPS-07 tops out at 75 cells with 25 channels, so six kits is the most we could run. Pods go in after the chairs are set and have to be out before the chairs are struck.

#### Option C: new overhead system

48 Tarnholm AP-835E with ANT-30D panels on the catwalk, in place of the house units. One 5 GHz and one 6 GHz radio each. 6 GHz overhead is limited to 29 cells by WPS-07.

| **Measure**                    | **5 GHz**                                                 | **6 GHz**  |
|--------------------------------|-----------------------------------------------------------|------------|
| Cells                          | 48                                                        | 29         |
| Devices at once (120 per cell) | 5,760                                                     | 3,480      |
| Throughput                     | 3,600 Mbps                                                | 3,770 Mbps |
| Price                          | \$88,600 (GS-OVR), including rental, lift time and strike |            |

#### Where I come out

C is the one I would like to build. It has the biggest numbers of any option that keeps the floor clear, and the 6 GHz makes a good story. If the budget will not stretch, A looks workable on last year's opening day: 3,476 devices in the hall for 4,100 people is 0.85 per person, so about 5,270 for a full house of 6,200. B gives us the most to carry in and the shortest night to do it.

Happy to turn whichever one you pick into a channel plan once we have the award.

## SLCC\_2026\_rate\_card.xlsx

[Open the file](inputs/SLCC_2026_rate_card.xlsx) · Excel workbook, 10 KB

**Sheet: SLCC 2026 rates**

| Calloway Exposition Technologies: Sand Lake Convention Center |   |   |   |   |
|---|---|---|---|---|
| Event rate card, sell prices in US dollars, excluding tax. Effective January 1 to December 31, 2026. |   |   |   |   |
| Code | Description | Unit | Sell price | Notes |
| Base network |   |   |   |   |
| NET-BASE | Base network: house wireless in Halls A-C, Level 2 and concourses; exhibitor, lead-retrieval and registration networks; network engineering before the show; post-event report within 10 business days | event | 92500 | Required for every full-building event. Hall D is not included |
| WLC-PAGE | Welcome page with sponsor artwork | event | 3900 |   |
| Hall D wireless |   |   |   |   |
| GS-OVH | Activate house overhead system (24 access points) | event | 11200 |   |
| GS-POD | In-seat pod kit, 12 pods with switch, cabling and ramps: rental | kit | 9850 |   |
| GS-PODL | In-seat pod kit: overnight install and daytime strike | kit | 3400 | Any number of crews |
| GS-OVR | Replacement overhead system, 48 access points with panels: rental, lifts, install, strike | event | 88600 |   |
| GS-TEST | Hall D capacity model, walk test in final layout and written acceptance report | event | 7400 | Required with any Hall D wireless |
| Internet |   |   |   |   |
| INET-A | Lumenor circuit, 10 Gbps, handoff MDF-West | event | 21000 | Primary |
| INET-B | Gulfline circuit, 10 Gbps, handoff MDF-East | event | 14500 |   |
| FBR-EAST | Tri-County Fiberlink, 10 Gbps, new lateral to MPOE-East | event | 71400 | See quote ICS-26-0388 |
| MW-ROOF | Citrus Ridge microwave, 1.5 Gbps, East tower roof, installed and removed | event | 27800 | See quote ICS-26-0391 |
| CELL-BND | Bonded cellular unit | event | 6900 | See quote ICS-26-0392 |
| Wired and webcast |   |   |   |   |
| DROP-W | Wired connection, up to 1 Gbps, installed and removed | each | 295 | Includes patch cable and labeled port |
| WEBC-NET | Webcast network: separate VLAN, two switches, priority queue, engineer at rehearsal | event | 6500 |   |
| People and monitoring |   |   |   |   |
| ENG-DAY | Network engineer on site, up to 12 hours | person-day | 1450 | 15-minute response inside the building |
| TECH-DAY | Network technician on site, up to 12 hours | person-day | 980 | 15-minute response inside the building |
| NOC-REM | Remote operations center, 24 hours, for the whole event | event | 4200 | Orlando operations center. Calls out on-call engineer |
| NOC-OVN | Overnight engineer and technician on site, 19:00 to 07:00 | night | 2600 |   |
| Data services |   |   |   |   |
| ANL-ZONE | Area occupancy report: associated devices by hall and concourse, by quarter hour | event | 5800 | Counts only, no device identifiers |
| ANL-BOOTH | Booth-level analytics, wireless location engine, unassociated devices included | event | 36500 |   |
| Rates are the same for every customer and are not discounted on events under \$500,000. |   |   |   |   |
| Add sales tax on the invoice, not in the proposal. |   |   |   |   |
| Codes not listed here need a written quote from Venue Operations. |   |   |   |   |

**Sheet: Cost and margin**

| Calloway Exposition Technologies: Sand Lake Convention Center |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| INTERNAL. Cost and margin. Not for customers or partners. |   |   |   |   |   |   |
| Code | Description | Unit | Sell price | Our cost | Margin | Margin % |
| NET-BASE | Base network: house wireless in Halls A-C, Level 2 and concourses; exhibitor, lead-retrieval and registration networks; network engineering before the show; post-event report within 10 business days | event | 92500 | 51800 | 40700 | 0.44 |
| WLC-PAGE | Welcome page with sponsor artwork | event | 3900 | 900 | 3000 | 0.7692 |
| GS-OVH | Activate house overhead system (24 access points) | event | 11200 | 2100 | 9100 | 0.8125 |
| GS-POD | In-seat pod kit, 12 pods with switch, cabling and ramps: rental | kit | 9850 | 5300 | 4550 | 0.4619 |
| GS-PODL | In-seat pod kit: overnight install and daytime strike | kit | 3400 | 2750 | 650 | 0.1912 |
| GS-OVR | Replacement overhead system, 48 access points with panels: rental, lifts, install, strike | event | 88600 | 63900 | 24700 | 0.2788 |
| GS-TEST | Hall D capacity model, walk test in final layout and written acceptance report | event | 7400 | 3100 | 4300 | 0.5811 |
| INET-A | Lumenor circuit, 10 Gbps, handoff MDF-West | event | 21000 | 9400 | 11600 | 0.5524 |
| INET-B | Gulfline circuit, 10 Gbps, handoff MDF-East | event | 14500 | 6200 | 8300 | 0.5724 |
| FBR-EAST | Tri-County Fiberlink, 10 Gbps, new lateral to MPOE-East | event | 71400 | 60200 | 11200 | 0.1569 |
| MW-ROOF | Citrus Ridge microwave, 1.5 Gbps, East tower roof, installed and removed | event | 27800 | 19900 | 7900 | 0.2842 |
| CELL-BND | Bonded cellular unit | event | 6900 | 3800 | 3100 | 0.4493 |
| DROP-W | Wired connection, up to 1 Gbps, installed and removed | each | 295 | 118 | 177 | 0.6 |
| WEBC-NET | Webcast network: separate VLAN, two switches, priority queue, engineer at rehearsal | event | 6500 | 2700 | 3800 | 0.5846 |
| ENG-DAY | Network engineer on site, up to 12 hours | person-day | 1450 | 890 | 560 | 0.3862 |
| TECH-DAY | Network technician on site, up to 12 hours | person-day | 980 | 560 | 420 | 0.4286 |
| NOC-REM | Remote operations center, 24 hours, for the whole event | event | 4200 | 1500 | 2700 | 0.6429 |
| NOC-OVN | Overnight engineer and technician on site, 19:00 to 07:00 | night | 2600 | 1780 | 820 | 0.3154 |
| ANL-ZONE | Area occupancy report: associated devices by hall and concourse, by quarter hour | event | 5800 | 900 | 4900 | 0.8448 |
| ANL-BOOTH | Booth-level analytics, wireless location engine, unassociated devices included | event | 36500 | 21400 | 15100 | 0.4137 |
| Floor for events under \$500,000 is 35 percent margin on the whole event. Below that, Virginia Maldonado and the CFO must both sign. |   |   |   |   |   |   |

## SLCC\_dfs\_events\_Mar25-Feb26.csv

[Open the file](inputs/SLCC_dfs_events_Mar25-Feb26.csv) · CSV table, 11 KB

| local\_time | ap\_name | channel | center\_mhz | event | moved\_to\_channel |
|---|---|---|---|---|---|
| 2025-03-02 02:31:00 | SLCC-BR2-AP09 | 124 | 5620 | RADAR\_DETECTED | 161 |
| 2025-03-02 10:41:00 | SLCC-HA-AP20 | 128 | 5640 | RADAR\_DETECTED | 108 |
| 2025-03-04 06:55:00 | SLCC-BR2-AP13 | 128 | 5640 | RADAR\_DETECTED | 108 |
| 2025-03-04 15:55:00 | SLCC-HD-AP03 | 124 | 5620 | RADAR\_DETECTED | 112 |
| 2025-03-06 11:12:00 | SLCC-BR2-AP10 | 128 | 5640 | RADAR\_DETECTED | 157 |
| 2025-03-07 06:25:00 | SLCC-HC-AP14 | 128 | 5640 | RADAR\_DETECTED | 108 |
| 2025-03-07 22:20:00 | SLCC-HD-AP07 | 124 | 5620 | RADAR\_DETECTED | 149 |
| 2025-03-08 13:28:00 | SLCC-HC-AP05 | 124 | 5620 | RADAR\_DETECTED | 40 |
| 2025-03-11 03:13:00 | SLCC-CON-AP24 | 120 | 5600 | RADAR\_DETECTED | 52 |
| 2025-03-13 15:42:00 | SLCC-HD-AP02 | 124 | 5620 | RADAR\_DETECTED | 161 |
| 2025-03-16 06:44:00 | SLCC-HA-AP12 | 124 | 5620 | RADAR\_DETECTED | 44 |
| 2025-03-16 16:53:00 | SLCC-BR2-AP12 | 120 | 5600 | RADAR\_DETECTED | 149 |
| 2025-03-29 19:31:00 | SLCC-HC-AP18 | 124 | 5620 | RADAR\_DETECTED | 157 |
| 2025-03-29 22:36:00 | SLCC-HB-AP05 | 124 | 5620 | RADAR\_DETECTED | 112 |
| 2025-03-30 05:06:00 | SLCC-BR2-AP12 | 60 | 5300 | RADAR\_DETECTED | 153 |
| 2025-04-01 11:18:00 | SLCC-BR2-AP13 | 124 | 5620 | RADAR\_DETECTED | 52 |
| 2025-04-03 14:13:00 | SLCC-HD-AP16 | 124 | 5620 | RADAR\_DETECTED | 44 |
| 2025-04-07 16:12:00 | SLCC-HC-AP14 | 128 | 5640 | RADAR\_DETECTED | 149 |
| 2025-04-12 11:57:00 | SLCC-HC-AP22 | 120 | 5600 | RADAR\_DETECTED | 48 |
| 2025-04-13 13:18:00 | SLCC-HD-AP19 | 120 | 5600 | RADAR\_DETECTED | 112 |
| 2025-04-14 04:59:00 | SLCC-HD-AP23 | 128 | 5640 | RADAR\_DETECTED | 161 |
| 2025-04-17 21:29:00 | SLCC-HA-AP14 | 128 | 5640 | RADAR\_DETECTED | 52 |
| 2025-04-24 10:37:00 | SLCC-HB-AP02 | 128 | 5640 | RADAR\_DETECTED | 149 |
| 2025-04-24 12:47:00 | SLCC-HB-AP23 | 124 | 5620 | RADAR\_DETECTED | 52 |
| 2025-04-29 02:08:00 | SLCC-BR2-AP02 | 128 | 5640 | RADAR\_DETECTED | 157 |
| 2025-05-02 22:43:00 | SLCC-HD-AP13 | 124 | 5620 | RADAR\_DETECTED | 108 |
| 2025-05-04 14:23:00 | SLCC-HB-AP19 | 124 | 5620 | RADAR\_DETECTED | 136 |
| 2025-05-09 08:27:00 | SLCC-BR2-AP01 | 120 | 5600 | RADAR\_DETECTED | 36 |
| 2025-05-10 06:19:00 | SLCC-HB-AP03 | 104 | 5520 | RADAR\_DETECTED | 108 |
| 2025-05-10 19:54:00 | SLCC-HC-AP19 | 120 | 5600 | RADAR\_DETECTED | 149 |
| 2025-05-12 10:41:00 | SLCC-HC-AP09 | 124 | 5620 | RADAR\_DETECTED | 136 |
| 2025-05-12 12:05:00 | SLCC-HD-AP14 | 120 | 5600 | RADAR\_DETECTED | 44 |
| 2025-05-14 21:09:00 | SLCC-HD-AP21 | 120 | 5600 | RADAR\_DETECTED | 136 |
| 2025-05-15 17:02:00 | SLCC-HA-AP15 | 124 | 5620 | RADAR\_DETECTED | 112 |
| 2025-05-18 05:45:00 | SLCC-CON-AP08 | 120 | 5600 | RADAR\_DETECTED | 108 |
| 2025-05-18 14:00:00 | SLCC-HD-AP15 | 124 | 5620 | RADAR\_DETECTED | 36 |
| 2025-05-22 23:44:00 | SLCC-HD-AP15 | 128 | 5640 | RADAR\_DETECTED | 48 |
| 2025-05-23 16:08:00 | SLCC-BR2-AP03 | 140 | 5700 | RADAR\_DETECTED | 52 |
| 2025-05-23 23:09:00 | SLCC-CON-AP01 | 128 | 5640 | RADAR\_DETECTED | 161 |
| 2025-05-30 23:32:00 | SLCC-BR2-AP03 | 120 | 5600 | RADAR\_DETECTED | 48 |
| 2025-05-31 03:50:00 | SLCC-HB-AP10 | 120 | 5600 | RADAR\_DETECTED | 108 |
| 2025-06-02 11:51:00 | SLCC-HD-AP06 | 128 | 5640 | RADAR\_DETECTED | 112 |
| 2025-06-03 16:22:00 | SLCC-HC-AP18 | 128 | 5640 | RADAR\_DETECTED | 40 |
| 2025-06-03 20:48:00 | SLCC-HA-AP21 | 120 | 5600 | RADAR\_DETECTED | 108 |
| 2025-06-06 10:59:00 | SLCC-HA-AP10 | 120 | 5600 | RADAR\_DETECTED | 44 |
| 2025-06-06 16:55:00 | SLCC-BR2-AP07 | 120 | 5600 | RADAR\_DETECTED | 48 |
| 2025-06-07 06:52:00 | SLCC-HD-AP12 | 124 | 5620 | RADAR\_DETECTED | 48 |
| 2025-06-08 11:27:00 | SLCC-HA-AP19 | 128 | 5640 | RADAR\_DETECTED | 161 |
| 2025-06-08 15:37:00 | SLCC-HC-AP03 | 128 | 5640 | RADAR\_DETECTED | 36 |
| 2025-06-11 12:24:00 | SLCC-HD-AP06 | 124 | 5620 | RADAR\_DETECTED | 157 |
| 2025-06-12 17:03:00 | SLCC-CON-AP15 | 124 | 5620 | RADAR\_DETECTED | 157 |
| 2025-06-14 00:14:00 | SLCC-HD-AP03 | 128 | 5640 | RADAR\_DETECTED | 52 |
| 2025-06-17 10:40:00 | SLCC-HC-AP18 | 124 | 5620 | RADAR\_DETECTED | 153 |
| 2025-06-18 10:36:00 | SLCC-HD-AP19 | 120 | 5600 | RADAR\_DETECTED | 108 |
| 2025-06-22 07:09:00 | SLCC-BR2-AP08 | 120 | 5600 | RADAR\_DETECTED | 136 |
| 2025-06-24 04:17:00 | SLCC-HC-AP23 | 124 | 5620 | RADAR\_DETECTED | 52 |
| 2025-06-27 14:53:00 | SLCC-CON-AP16 | 56 | 5280 | RADAR\_DETECTED | 136 |
| 2025-06-28 23:50:00 | SLCC-HA-AP06 | 128 | 5640 | RADAR\_DETECTED | 136 |
| 2025-06-30 09:49:00 | SLCC-HB-AP12 | 128 | 5640 | RADAR\_DETECTED | 44 |

… (119 more rows in the original file)

## SLCC\_network\_as-built\_rev7.pdf

[Open the file](inputs/SLCC_network_as-built_rev7.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
SAND LAKE CONVENTION CENTER
House network as-built, operated by Calloway Exposition Technologies
Logical network
Rev 7, 2025-11-21   Drawn: RC   Checked: W. Bell
T-01
Logical network
Internet edge, core and distribution. Not to scale.
Lumenor Fiber
Internet circuit LF-40771, 10 Gbps
Gulfline Business Networks
Internet circuit GB-10-2216, 10 Gbps
Edge router ER-1 and firewall FW-1
MDF-West, 40 Gbps
Edge router ER-2 and firewall FW-2
MDF-East, 40 Gbps
Core switch CS-1
MDF-West
Core switch CS-2
MDF-East
4 x 100G, house ring HF-01 / HF-02 (north and south routes)
Firewall state sync. eBGP with both carriers, BFD on
IDF-A
Hall A
IDF-B
Hall B
IDF-C
Hall C
IDF-D1
Hall D west
IDF-D2
Hall D east
IDF-L2N
Level 2 north
IDF-L2S
Level 2 south
IDF-CON
Concourse
NOTES
1. Every IDF is dual-homed, 2 x 25G to each core. Either core carries the building.
2. Failover between carriers is automatic. Last tested 2025-09-03: 11 seconds.
3. Both edge positions have a spare 10G port for a third carrier handoff.
4. Outside plant is on T-02. Rooms and risers are on T-03. Wireless and addressing are on T-04.

--- page 2 of 4 ---
SAND LAKE CONVENTION CENTER
House network as-built, operated by Calloway Exposition Technologies
Outside plant and entrances
Rev 7, 2025-11-21   Drawn: RC   Checked: W. Bell
T-02
Outside plant and entrance schedule
Cables and conduit between the property line and the equipment rooms
Ref
Owner
Route from street
Enters at
Cable
Use and remarks
EF-01
Lumenor Fiber
Universal Blvd, MH-W1, MH-W3, duct bank DB-2
(4 x 4 in)
MPOE-West, wall A
96-strand single mode, installed 2011
Strands 1-2 to ER-1 (LF-40771). Strands 41-42: see EF-02. Strands 3-40 and 43-96
Lumenor, in use or reserved
EF-02
Gulfline Business
Networks
See EF-01
MPOE-West, rack 4
No cable of its own
Type II local loop on EF-01 strands 41-42 (order GB-L-0917, 2019). Cross-connect at
MPOE-West rack 4 to house fiber HF-07, to ER-2
EF-03
Telephone utility
Universal Blvd, MH-W1, DB-2
MPOE-West, wall B
600-pair copper, 1996
Two elevator lines remain. Retire when the elevator contract is renewed
EF-04
Cable television
Universal Blvd, MH-W2, DB-1
MPOE-West, wall B
Coaxial and 12-strand
Video only. No data service at this address
EF-05
Venue
Convention Way, MH-E1 to building
MPOE-East
Conduit, 2 x 4 in, empty, pull string in
place
Stops at MH-E1 at the property line. No carrier in MH-E1 as of 2025-11
RF-01
Venue
Rooftop, East tower
East riser ER-5
Conduit, 2 in, spare. Mast base and
grounding in place
Used by broadcast trucks in 2024. Line of sight north to downtown. 24-strand riser to
MDF-East
NOTES
1. MH = manhole. DB = duct bank. MPOE = carrier entrance room.
2. DB-2 was last opened in June 2023 for a conduit repair. Work order SL-23-061.
3. MPOE-West to MDF-West is 60 ft in the same corridor. MPOE-East to MDF-East is 45 ft.

--- page 3 of 4 ---
SAND LAKE CONVENTION CENTER
House network as-built, operated by Calloway Exposition Technologies
Equipment rooms and risers
Rev 7, 2025-11-21   Drawn: RC   Checked: W. Bell
T-03
Equipment rooms, risers and house fiber
Room or cable
Location
Contents
Power and remarks
MPOE-West
Level 1, southwest service corridor
Carrier terminations EF-01 to EF-04
UPS 30 min, generator
MDF-West
Level 1, southwest
CS-1, ER-1, FW-1, wireless controller 1
UPS 45 min, generator
MPOE-East
Level 1, northeast
Empty wall field, one rack
House power. UPS on request
MDF-East
Level 1, northeast
CS-2, ER-2, FW-2, wireless controller 2
UPS 45 min, generator
HF-01, HF-02
North and south service corridors
144 strands each, core ring
Separate routes for the whole length
HF-07
North service corridor
24 strands, MPOE-West to MDF-East
Strands 1-2 in use (see T-02). 3-24 spare
ER-5
East tower riser
24 strands, roof to MDF-East
12 spare, tested 2025-08
IDF-D1, IDF-D2
Hall D, west and east walls
Two 48-port bt switches each, 10G ports free: 8 each
Feeds catwalk and ten floor pockets. Floor pockets FP-D01 to FP-D10 each have fiber
to the IDF and 2 x 20 A power
NOTES
1. Hall D is 240 ft by 330 ft. Catwalk is at 52 ft. Floor pockets are in two rows of five.

--- page 4 of 4 ---
SAND LAKE CONVENTION CENTER
House network as-built, operated by Calloway Exposition Technologies
House wireless and addressing
Rev 7, 2025-11-21   Drawn: RC   Checked: W. Bell
T-04
House wireless and addressing
Area
House access points
Mounting
Commissioned capacity (devices at once)
Remarks
Halls A, B, C
132, Wi-Fi 6, 2.4 and 5 GHz
Overhead and column
10,500
Lead-retrieval profile on 2.4 and 5 GHz
Level 2 rooms
64, Wi-Fi 6, 2.4 and 5 GHz
Ceiling
4,400
Concourses and lobbies
41, Wi-Fi 6, 2.4 and 5 GHz
Ceiling and column
3,000
Hall D
24, Wi-Fi 6, two 5 GHz radios each, 60 degree antennas
Catwalk, 52 ft
Sized for each event
Licensed for activation by event (rate code GS-OVH)
Network
Default range
Lease
Remarks
Attendee
10.64.0.0/19
60 min
Can be set per event, up to /16
Exhibitor
10.72.0.0/21
8 h
Wired and wireless
Lead retrieval
10.73.0.0/22
24 h
Separate name and key
Webcast and production
10.74.0.0/24
Fixed
Wired only. Top queue on LAN and WAN
Registration and check-in
10.75.0.0/23
24 h
Wired
Public address pool
One /24
Shared by attendee and exhibitor networks
NOTES
1. 5 GHz house radios run automatic channel selection across U-NII-1, 2A, 2C and 3, 20 MHz. Radar events are logged by the controller (12-month export available).
2. Device-to-device blocking is on for the attendee network in every event profile. Connection logs are purged after 30 days.
3. Network priority queues: 1 webcast, 2 registration, check-in and polling, 3 lead retrieval, 4 everything else.
```

## Tarnholm\_AP-835\_datasheet.pdf

[Open the file](inputs/Tarnholm_AP-835_datasheet.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
TN-DS-835 rev F
Page 1
Tarnholm Networks
AP-835 Series
Wi-Fi 7 tri-radio indoor access points
The AP-835 Series serves dense indoor spaces such as lecture halls, arenas and exhibition floors. It is
offered with built-in antennas (AP-835I) or with connectors for external directional antennas (AP-835E).
Specification
AP-835I
AP-835E
Radios
2.4 GHz 2x2, 5 GHz 4x4, 6 GHz 4x4
2.4 GHz 2x2, 5 GHz 4x4, 6 GHz 4x4
Antennas
Integrated, down-tilt omni, 4 dBi at 5 and
6 GHz
Six RP-TNC connectors. Tested with
ANT-30D (30 degree, 11 dBi) and ANT-60D
(60 degree, 8 dBi)
Channel width, 5 GHz
20, 40, 80, 160 MHz
20, 40, 80, 160 MHz
Channel width, 6 GHz
20 to 320 MHz
20 to 320 MHz
Clients per radio (maximum)
512
512
FCC equipment class, 2.4 and
5 GHz
DTS / NII
DTS / NII
FCC equipment class, 6 GHz
6ID
6SD
Power
802.3bt Class 6, 41 W maximum
802.3bt Class 6, 44 W maximum
Uplink
1 x 10GBASE-T, 1 x 1GBASE-T
1 x 10GBASE-T, 1 x 1GBASE-T
Operating range
0 to 45 C
0 to 50 C
Dimensions, weight
9.4 x 9.4 x 2.0 in, 3.1 lb
9.9 x 9.9 x 2.2 in, 3.6 lb
Wireless security and services
• Open, Enhanced Open (OWE and OWE transition), WPA2-Personal and Enterprise, WPA3-Personal
and Enterprise
• Captive portal with external welcome page
• Dynamic frequency selection on U-NII-2A and U-NII-2C channels
• Application visibility and eight-queue QoS
• Wireless intrusion protection: rogue detection, classification, location and containment
• Location analytics for associated and unassociated devices (RSSI, 5 to 10 m typical)

--- page 2 of 2 ---
TN-DS-835 rev F
Page 2
Software support
Function
AP-835I
AP-835E
Minimum release
10.6
10.6
Current recommended release
11.0 (December 2025)
11.0 (December 2025)
Multi-link operation
11.0
11.0
Zero-touch provisioning
10.6
10.6
AFC client and antenna gain registration
Not applicable
12.1 (planned, Q1 2027)
320 MHz channels
11.0
12.1 (planned, Q1 2027)
BLE beaconing
10.6
10.6
Planned releases are given for information and may change.
Ordering
Part
Description
AP-835I-US
Access point, integrated antennas, United States
AP-835E-US
Access point, antenna connectors, United States
ANT-30D
Panel antenna, 30 degree, 5 and 6 GHz
ANT-60D
Panel antenna, 60 degree, 5 and 6 GHz
MNT-TRUSS-8
Truss and catwalk clamp
ENC-FLR-12
Vented low-profile floor enclosure, for AP-835I only, indoor use
Document TN-DS-835 revision F, January 2026. © Tarnholm Networks, Inc.
```

## WPS-07\_Wireless\_planning\_standard\_r4.docx

[Open the file](inputs/WPS-07_Wireless_planning_standard_r4.docx) · Word document, 38 KB

High-density seated spaces (more than 1,500 seats)  
Revision 4, September 8, 2025. Owner: Network Engineering. Internal use.

#### 1. Purpose

This standard gives the values to use when sizing temporary and house wireless for keynote halls, arenas and large ballrooms. The values come from our own measurements at 31 events from 2022 to 2025. They are planning values for mixed personal devices. They are not laboratory rates and should not be quoted to a customer as a speed for one device.

#### 2. How many devices

- Work from devices associated at the same time in the hall, divided by people counted in the hall at the same time. Use the same customer's last event when figures exist. Do not use registration totals or counts of distinct device addresses.

- Size for every seat filled.

- Round the planning number up to the next 10.

#### 3. How much traffic

- Take the average traffic per associated device, down and up together, in the busiest 15 minutes of the general session at the customer's last event.

- Add 25 percent for a year of growth.

#### 4. Cells and capacity

A cell is one radio on one channel. Count only as many cells as the hall can use at once, which is the number of usable channels times the reuse figure below. Radios beyond that limit share airtime and add nothing.

| **Planning value**                           | **5 GHz, 20 MHz** | **6 GHz, 40 MHz** |
|----------------------------------------------|-------------------|-------------------|
| Associated devices per cell, seated audience | 120               | 120               |
| Usable throughput per cell, down and up      | 75 Mbps           | 130 Mbps          |
| Reuse, overhead mounting at 40 ft or more    | 2                 | 1                 |
| Reuse, in-seat mounting                      | 3                 | 2                 |
| Channels in the band, United States          | 25                | 29                |

- Check both limits, devices and throughput, in each band. The larger cell count governs.

- Put a device in the 6 GHz count only if it can use 6 GHz and the customer's network will be there for it. Everything else counts at 5 GHz.

- 2.4 GHz is not counted for seated audiences. Leave it off in the hall.

- Use 20 MHz channels at 5 GHz. Do not bond.

- Do not run overhead and in-seat 5 GHz radios together in one hall. They hear each other.

#### 5. Spares and kits

For in-seat systems, add 10 percent to the governing cell count for pods that are kicked, unplugged or moved, then round up to whole kits of 12. The result must stay within the reuse limit. A pod over the limit is a spare on the shelf and is not installed.

#### 6. Installing in-seat kits

- Pods go in only after chairs are set and aligned.

- One three-person crew places, cables, ramps and lights one kit in two hours. Crews do not share a kit.

- After the last kit is lit, allow 90 minutes for the walk test and channel corrections. The floor must be clear of other work.

- Crew numbers do not change the price. Kit labor is priced by the kit, and Orlando can field up to five crews on one night with three weeks' notice.

- Cable crossing an aisle goes under the kit's low-profile ramp (1:12, yellow edge).

#### 7. What we put in writing

State the number of devices supported, the basis for it and the test that will show it. Any capacity figure in a proposal must be one that this standard supports with all seats filled.

##### Revision history

| **Rev** | **Date**   | **Change**                                                        |
|---------|------------|-------------------------------------------------------------------|
| 1       | 2022-11-14 | First issue                                                       |
| 2       | 2023-10-02 | In-seat reuse added after three arena events                      |
| 3       | 2024-09-19 | 6 GHz values added                                                |
| 4       | 2025-09-08 | Devices per cell lowered from 150 to 120; kit labor times updated |

## calloway\_logo.png

[Open the file](inputs/calloway_logo.png) · picture, 27 KB

Picture, 1500 x 380 pixels (27 KB).
