# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GTX\_customs\_feed\_subscriber\_notes\_v3.2.pdf

[Open the file](inputs/GTX_customs_feed_subscriber_notes_v3.2.pdf) · PDF, 4 KB

```
GTX customs status feed   v3.2   1 April 2025
Page 1
Gulf Trade Exchange
Customs status feed. Notes for terminal subscribers, version 3.2, 1 April 2025
1. What the feed carries
The feed passes on holds placed and removed by U.S. Customs and Border Protection and by partner
agencies on containers manifested to the subscriber's FIRMS codes. GTX does not interpret the messages.
Field
Meaning
endpoint_seq
Number given by GTX to each message it sends to an endpoint. No gaps. Each endpoint has its
own series.
message_id
Given once to each agency message. The same on every endpoint and on every repeat.
firms
Facility code of the terminal
action
PLACE, REMOVE or SNAPSHOT. SNAPSHOT is a hold that was in force when a snapshot was
asked for.
hold_code
The agency program: CBP-DOC documents, CBP-NII scan or exam, AGR agriculture, FDA food
and drug, CPS consumer products
event_ts_utc
When the agency acted. UTC.
received_ts_utc
When GTX handed the message to the endpoint. UTC.
A container can have several holds at once. A REMOVE ends the hold with the same hold_code and no other.
2. Delivery
Delivery is at least once. Most messages are delivered within two minutes of the agency action. Repeats are
normal. After a delay upstream, messages can be delivered in a different order from the agency actions.
An endpoint is either a mailbox, which the subscriber empties, or a push to a URL over HTTPS. Either may be
used on any endpoint at no extra charge, and may be changed with five working days' notice.
An account may have two endpoints in production. Each gets every message for every FIRMS code on the
account.
3. Options on request
Heartbeat. A message of type HB every 60 seconds with the current time and the last endpoint_seq issued.
Off unless asked for. No charge.
Replay. Messages from a given endpoint_seq, up to seven days back.
Snapshot. Every hold in force for a FIRMS code, on request, up to 12 a day.
4. Service
GTX runs from two data centers outside the Gulf Coast. Target availability is 99.9% a month. Planned work is
Sundays 02:00 to 04:00 Central. Subscribers must accept TLS 1.2 or later and must list the public addresses
their endpoints answer on.
```

## Gate\_continuity\_requirements\_v1.3.docx

[Open the file](inputs/Gate_continuity_requirements_v1.3.docx) · Word document, 136 KB

Version 1.3, 17 December 2025. Yolanda Porter, VP Terminal Operations. Agreed with Anita Marshall, Kelly Foster and Robert Evans.

#### Why

We have 1,300 people at three sites, and everything they do starts at the gate. Our gates stop when TOS stops or when a terminal loses its line to Westway. That has happened six times in two years. On 18 September it shut Red Bluff for most of a day and put 140 trucks on the public road. With the Mediterranean service starting in April we cannot have another day like that. I want gates that keep working.

#### What we have now

(picture)

*Figure 1. Gate systems, January 2026. Interface numbers are those in the systems workbook.*

#### Requirements

| Ref   | Requirement                                                                                                                                                    |
|-------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| GC-01 | Gates at CBT, RBT and WRD keep handling all four move types for up to 8 hours when TOS is down, when Westway is down, or when a site is cut off.               |
| GC-02 | The driver gets an answer at the kiosk within 6 seconds for 95% of transactions on a normal day, and within 10 seconds in an outage.                           |
| GC-03 | Within 60 minutes of TOS coming back, every move made during the outage is in TOS and correct. The gates carry on working during that hour.                    |
| GC-04 | No gate transaction is lost or entered twice. The time on the record is the time it happened. This is what the carriers pay and bill on.                       |
| GC-05 | Procedure TC-014 is kept at all times.                                                                                                                         |
| GC-06 | No empties are released over a carrier's booking.                                                                                                              |
| GC-07 | One broken piece of equipment at a site does not stop the lanes, in an outage or out of one.                                                                   |
| GC-08 | The gate supervisor can see at a glance whether the gate is running connected or on its own, and nobody from IT has to come to site to change over either way. |
| GC-09 | Trucks admitted in an outage get worked. The cranes need jobs, not just the lanes.                                                                             |
| GC-10 | Size it for the busiest 8 hours in a row that the three sites together had in the second half of 2025, with the new service added on.                          |
| GC-11 | In service at all three sites by Monday 1 June 2026, the first day of hurricane season, with at least one full practice at each site before then.              |
| GC-12 | Kiosks, OCR, scales and lane controllers stay as they are.                                                                                                     |

#### Not part of this

Vessel and rail operations, the customer portal, payroll, and any replacement of TOS.

#### How the gate day runs

- Trucks come in from 06:00 to 17:00 Monday to Friday and 06:00 to 12:00 on Saturday. The out-gate stays open until the last truck has gone.

- An import truck is in the terminal about 50 minutes on an average day. We check it at the in-gate kiosk. At the out-gate the portal reads the container number and the barrier lifts if there is an open visit for it.

- A trucker collecting empties may have an appointment at any of the three sites for the same booking. About nine in ten trucks have an appointment.

- Each import container is at one terminal and leaves from there. We do not move imports between CBT and RBT.

- Gate supervisors work 05:30 to 18:30. A supervisor and at least two clerks are on site whenever the gate is open.

#### Versions

1.0, 14 October 2025, first draft. 1.1, 5 November, GC-07 and GC-09 added. 1.2, 26 November, GC-10 reworded with Kelly Foster. 1.3, 17 December, agreed.

## Harborline\_TOS\_7.4\_Integration\_Guide\_excerpt.pdf

[Open the file](inputs/Harborline_TOS_7.4_Integration_Guide_excerpt.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
HL-ISG-74 rev 9   Harborline Systems   Licensed to Cedar Bayou Marine Terminals LP
Page 1
Harborline TOS 7.4
Integration Services Guide, customer excerpt. Document HL-ISG-74, revision 9, August 2025
1. Tenancy and access
A customer has one production tenant. All facilities of the customer sit in that tenant, and every container,
booking and visit exists once. Facility codes separate the yards.
Each calling system has its own credential. A credential carries one or more roles. ROLE_GATE allows the live
calls in section 4. ROLE_HIST_POST allows section 5. ROLE_READ allows section 8. Roles are granted by
Harborline Customer Operations.
2. Throughput
Work is metered in units. Each call has a unit cost, given with the call. Tier 1 tenants may use 300 units in any
rolling minute. Tier 2 tenants may use 600. The allowance belongs to the tenant, so calls from every credential
count against it.
A call that would take the tenant over its allowance is refused with HTTP 429 and a Retry-After header.
Refused calls cost nothing. Unused units are not carried forward.
3. Object versions
Every container, booking and visit carries an integer rowVersion. It goes up by at least one each time the
object changes and is never reused. Two copies of the same object can be compared by rowVersion. The field
changedTs is for display. It is set by whichever application server handled the change.
4. Live gate calls
4.1 Calls
Call
Units
What it does
openVisit
1
Opens a truck visit at a facility. Takes clientRef, a string of up to 64 characters chosen by the
caller.
checkUnit
1
Returns container status, position and size type.
checkRelease
1
Import full only. Returns PIN match, line release, demurrage paid and the customs hold flag.
checkBooking
1
Returns the booking balance.
postMove
2
Records the move. Raises the yard job. For MTY_OUT, takes one from the booking balance.
closeVisit
1
Records the truck leaving and sets the gate-out time. No checks are made.
4.2 Usual sequence
Move type
Calls
Units per move
IMP_OUT
openVisit, checkUnit, checkRelease, postMove, closeVisit
6
EXP_IN
openVisit, checkUnit, checkBooking, postMove, closeVisit
6
MTY_OUT
openVisit, checkBooking, postMove, closeVisit
5
MTY_IN
openVisit, checkUnit, postMove, closeVisit
5

--- page 2 of 3 ---
HL-ISG-74 rev 9   Harborline Systems   Licensed to Cedar Bayou Marine Terminals LP
Page 2
4.3 What postMove checks
postMove is judged against the tenant as it stands when the call is processed. It returns 409 with one of these
codes: HOLD_ACTIVE (import full, customs hold flag is set), BOOKING_EXHAUSTED, UNIT_NOT_IN_YARD,
UNIT_ALREADY_IN_YARD, VISIT_CLOSED.
4.4 Time of the move
postMove and closeVisit accept effectiveTs, an ISO 8601 time with offset. If it is up to 240 minutes before the
call is processed, it is stored as the time of the move. If it is older, the call succeeds, the server time is stored
instead, and the response carries warning W-112. If effectiveTs is left out, the server time is stored.
4.5 Time-outs
The gateway closes a call after 30 seconds. The work behind it may still complete. A caller that gets no answer
should look before calling again. GET /visits?clientRef=... costs 1 unit. openVisit does not test clientRef for
repeats, so calling it twice opens two visits.
5. Historical posting
POST /moves/historical records a visit that has already happened. One visit per request, with open, move
and close together. Cost 4 units. All four move types are accepted. Needs ROLE_HIST_POST.
{ "clientRef": "...", "facility": "CBT", "moveType": "IMP_OUT",
  "container": "....", "booking": null,
  "gateInTs": "2025-06-03T10:14:22-05:00",
  "gateOutTs": "2025-06-03T11:02:09-05:00",
  "assertion": { "checkedAt": "...", "checkedBy": "...", "basis": "..." } }
gateInTs and gateOutTs are stored as given if they are no more than 1,440 minutes old. Customs hold, PIN
and booking balance are not tested. The caller states in assertion what it checked, when and against what.
The text is kept with the visit and shown to auditors. A booking balance may go below zero, and is then shown
on the Booking Exceptions screen.
clientRef is required and is compared with every visit of the last 30 days, however that visit was opened. A
repeat returns 409 DUPLICATE_REF with the number of the visit already held, and changes nothing. If the visit
already held is still open, a historical post with its clientRef closes it using the times given and returns 200.
6. Batch posting
POST /moves/batch takes up to 50 completed visits for one facility in one request. Cost 10 units per request,
whatever the number of lines. Same body, same clientRef rule and same 1,440-minute limit as section 5.
Needs ROLE_HIST_POST.
EXP_IN, MTY_OUT and MTY_IN only. A line with IMP_OUT is rejected with 422 CUSTOMS_CONTROLLED.
The request returns 202 and a batch number. Lines are worked in no set order, and up to four batches from a
tenant are worked at the same time. GET /batches/{id} (1 unit) gives a result for each line. Good lines are kept
when others fail.
7. Change notices
Harborline can send a notice to a customer URL when a container, booking or visit changes. Delivery is at least
once. Notices can arrive late, twice or out of order. A notice that gets no 2xx answer is tried again five times
over 15 minutes and then dropped. The notice carries the object, its rowVersion and changedTs.

--- page 3 of 3 ---
HL-ISG-74 rev 9   Harborline Systems   Licensed to Cedar Bayou Marine Terminals LP
Page 3
8. Reading in bulk
GET /changes?facility=&sinceVersion= returns changed objects, 200 to a page, 2 units per page. Changes
are kept for 14 days. GET /snapshot?facility=&type= returns every live container, booking or appointment at
a facility, 500 to a page, 5 units per page. A snapshot carries the highest version it contains.
CBT and RBT each hold roughly 9,000 to 12,000 live containers in the tenant. This note was added for Cedar
Bayou Marine Terminals, August 2025.
9. Errors a caller should plan for
HTTP
Code
Retry?
409
HOLD_ACTIVE, BOOKING_EXHAUSTED, UNIT_*
No. The answer will not change until the data
does.
409
DUPLICATE_REF
No. Treat as already done.
422
CUSTOMS_CONTROLLED, BAD_SIZE_TYPE,
BAD_CHECK_DIGIT
No. Correct the line.
429
OVER_ALLOWANCE
Yes, after Retry-After.
5xx / none
Look first, see 4.5.
```

## INC-2025-0918\_post-incident\_report.pdf

[Open the file](inputs/INC-2025-0918_post-incident_report.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
INC-2025-0918   Final   3 November 2025
Page 1
INC-2025-0918
RBT gate outage, Thursday 18 September 2025. Post-incident report, final
Prepared by Mark Ross, Network and Infrastructure, with Jordan Aguilar. Issued 3 November 2025.
1. Summary
A contractor cut a fiber cable near Red Bluff Rd and Fairmont Pkwy at 09:36. RBT lost its link to Westway until
16:16. The gate was down for 6 hours 40 minutes. About 140 trucks were standing on Red Bluff Rd by late
morning and the gate was closed to arrivals at 12:00. CBT and WRD worked normally.
2. Timeline, local time
Time
Event
09:36
Monitoring shows RBT-P down.
09:38
All seven lanes show "Server not available". Trucks in lanes are stopped part way through a transaction.
09:44
RBT-S also shows down at Westway. Cellular router RBT-L is powered on and shows no service.
09:52
Lanes 3 and 5 restarted by clerks. Windows will not accept their log-ons. Clerks who stayed logged on keep
their desktop but have no GOS.
10:05
Paper tickets started for exports and empty returns. Jordan Aguilar prints blank forms from a laptop over USB
because the site printers show offline.
10:25
Yard supervisor reports crane screens are up and show the stacks correctly. No new jobs arrive. Trucks with
paper tickets are worked by radio.
11:15
Queue reaches Red Bluff Rd. Pasadena police on site.
12:00
Gate closed to arrivals. 212 paper tickets written.
14:20
Bay Area Fiber gives a splice time of 16:00.
16:16
RBT-P and RBT-S come back together. RBT-L back at 16:19.
16:24
All lanes working. Clerks begin keying paper tickets into TOS.
21:50
Keying finished.
3. Afterwards
Nine visits from the paper tickets were found in TOS twice. They belonged to trucks that were in the lanes at
09:38. TOS had recorded them although the kiosk showed an error.
Keyed tickets carry the time of keying. Billing corrected 61 demurrage and per diem lines by hand over the next
two weeks. Two carriers are still disputing times.
Two lane controllers were 4 and 7 minutes out when service returned. They were reset by hand.
No import containers were delivered at RBT between 09:38 and 16:24.
4. Cause
The cable cut took down RBT-P. RBT-S did not take over. The secondary router was found on old firmware
and its failover settings are believed to be at fault. RBT-L had no service, put down to a bad SIM.

--- page 2 of 3 ---
INC-2025-0918   Final   3 November 2025
Page 2
5. Actions
No.
Action
Owner
Status
1
Replace SIM in RBT-L
Mark Ross
Closed 2 Oct 2025. Shows
full signal.
2
Replace RBT-S router and retest failover by pulling RBT-P at
the router
Mark Ross
Closed 30 Oct 2025.
Passed.
3
Laminated paper ticket pads at all gates
Yolanda Porter
Closed 10 Oct 2025
4
Plan for gates to run through an outage
Emeka Black
Open

--- page 3 of 3 ---
INC-2025-0918   Final   3 November 2025
Page 3
Attachment A. Carrier report
Bay Area Fiber, Network Operations. Reason for outage, ticket BAF-0918-3371. Issued 22
September 2025
Event. A third party boring for a water line struck a 144-count cable at 09:36 CDT on 18 September 2025. All
144 fibers were severed.
Location. Cable PAS-144-07, between handholes RB-31 and RB-32, Red Bluff Rd, 220 ft north of Fairmont
Pkwy, Pasadena, TX.
Repair. Conduit exposed 12:50. Splicing began 13:35. First services back 15:58, last services back 16:41.
Services carried by the cable section at the time.
Service
Type
Customer of record
Restored
BAF-ETH-20388
Ethernet 100M
Pasadena industrial customer
15:58
BAF-ETH-20402
Ethernet 1G
Private chemical customer
16:02
BAF-ETH-20417
Ethernet 500M
Cedar Bayou Marine Terminals
16:16
BAF-ETH-20418
Ethernet 100M
Private customer
16:16
W-55172
Wholesale Ethernet
Ridgeline Transport
16:09
W-55181
Wholesale Ethernet
Lone Star Metro Ethernet
16:41
W-55190
Wholesale Ethernet
Lone Star Metro Ethernet
16:16
W-55204
Wholesale wavelength
Plano Networks
16:22
MBH-0612
Mobile backhaul, site HX-4417
Gulfwave Wireless
16:19
MBH-0613
Mobile backhaul, site HX-4420
Gulfwave Wireless
16:19
MBH-0640
Mobile backhaul, site HX-5102
Gulfwave Wireless
16:20
DF-118
Dark fiber, 2 strands
School district
16:41
Prevention. The contractor did not wait for a locate. Cable markers were replaced on 24 September. The route
is unchanged.
```

## RE\_Gate\_continuity\_money\_and\_dates.eml

[Open the file](inputs/RE_Gate_continuity_money_and_dates.eml) · email, 3 KB

```
From: Emeka Black <eblack@cedarbayoumt.com>
To: Dylan Tucker <dtucker@cedarbayoumt.com>
Cc: Yolanda Porter <yporter@cedarbayoumt.com>, Robert Evans <revans@cedarbayoumt.com>
Date: Mon, 12 Jan 2026 08:41:17 -0600
Subject: Re: Gate continuity, money and dates

Keeping everything in one place. This thread is the reference for money and dates.

Steering is Tuesday 27 January. If they approve, orders go out Monday 2 February.

Emeka

-----
From: Robert Evans
Sent: Friday, January 9, 2026 4:52 PM
To: Emeka Black
Subject: RE: Gate continuity, money and dates

Emeka,

What I have put in the budget for gate continuity is $340,000 one-off and $5,500 a month in new running cost. The one-off figure includes whatever contingency you want to carry. Staff time is not charged to it. There is nothing more this fiscal year, which ends 30 September. If something has to wait for FY27, put a number on it and I will take it into the summer round.

Robert

-----
From: Jamal Rojas
Sent: Friday, January 9, 2026 2:15 PM
To: Emeka Black; Dylan Tucker
Subject: RE: Gate continuity, money and dates

TOS goes to 7.5 on the weekend of 21 and 22 March. Harborline freeze our tenant from Monday 9 March to Friday 17 April. In that time they will not change roles, tiers or settings. The calls in the 7.4 guide stay the same in 7.5.

Jamal

-----
From: Kelly Foster
Sent: Friday, January 9, 2026 11:30 AM
To: Emeka Black; Yolanda Porter
Subject: RE: Gate continuity, money and dates

The new Mediterranean service is signed. First vessel is at RBT on Monday 13 April. On the gate I am planning for 35% more full containers at RBT, both imports and exports, and 20% more empties there, out and in. CBT and the depot do not change.

Nothing may be changed on RBT systems from 6 to 26 April. I promised the line that.

Our six carrier agreements all have the same empties and interchange terms as Norvik.

Kelly

-----
From: Mark Ross
Sent: Thursday, January 8, 2026 5:20 PM
To: Emeka Black
Subject: RE: Gate continuity, money and dates

Prices are in the workbook. Lead times are from the suppliers last week.

On the network I would not spend much. RBT has three ways out now, two carriers and cellular, and the failover test passed in October. Same at CBT.

Mark

-----
From: Dylan Tucker
Sent: Thursday, January 8, 2026 3:04 PM
To: Emeka Black
Subject: RE: Gate continuity, money and dates

I can give this four developers from February to the end of May. We write Java and run RabbitMQ and PostgreSQL. I would rather not bring in another platform for this.

Dylan
```

## TC-014\_holds\_and\_delivery\_issue5.pdf

[Open the file](inputs/TC-014_holds_and_delivery_issue5.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
TC-014 issue 5   Controlled copy on the intranet
Page 1
Cedar Bayou Marine Terminals, LP
Trade Compliance Procedure TC-014
Holds and delivery of import containers
Issue 5, effective 1 July 2025. Owner: Anita Marshall, Trade Compliance Manager. Applies at CBT (FIRMS SK41) and
RBT (FIRMS SK77).
1. Why this exists
The company holds imported goods under its custodial bond. Delivering a container while a government agency has it on
hold is a misdelivery. Each one exposes the company to liquidated damages and puts the FIRMS codes at risk. There is no
commercial reason that justifies one.
2. Terms
Delivery is the moment the truck passes the out-gate with the container.
Hold means a hold by any agency in the customs status feed. Each hold stands by itself until the agency that placed it
removes it.
3. Rules
3.1 No import container is delivered while it has a hold.
3.2 Hold status may be relied on only if it was confirmed current with the customs status feed, or by look-up under section
4, no more than 30 minutes before delivery.
3.3 If that cannot be shown, the container stays. The driver may wait or rebook. No gate fee or demurrage is charged for
the wait.
3.4 These rules apply in a system outage as they do at any other time. No manager at the terminals may waive them.
4. Look-up by hand
When the feed is not available, a licensed user may look up a container in the government portal from any internet
connection and tell the gate by phone or radio. The duty compliance officer and one named deputy hold licenses on each
gate shift. A look-up with its log entry takes about four minutes.
5. Records
For every import delivery the company keeps the container number, the time of delivery, the hold status relied on, its
source, when it was confirmed, and who or what made the check. Records are kept five years and must be produced on
request.
6. Suspected misdelivery
Anyone who finds or suspects a delivery against a hold tells the Trade Compliance Manager the same working day, with
the container number and times. Trade Compliance decides what is reported and to whom. Nobody else contacts the
agency, the carrier or the importer about it.

--- page 2 of 2 ---
TC-014 issue 5   Controlled copy on the intranet
Page 2
7. Issue record
Issue
Date
Change
3
14 Feb 2023
RBT added
4
3 Mar 2025
Records moved from paper to TOS visit notes
5
1 Jul 2025
3.2 shortened from 60 to 30 minutes after the outage of 14 May
```

## TSA-2023-118\_Norvik\_extract.pdf

[Open the file](inputs/TSA-2023-118_Norvik_extract.pdf) · PDF, 3 KB

```
TSA-2023-118   Extract for internal use
Page 1
Terminal Services Agreement TSA-2023-118
between Cedar Bayou Marine Terminals, LP ("Terminal") and Norvik Pacific Line ("Carrier"). Extract: sections 7, 9 and
Schedule C. Term 1 May 2023 to 30 April 2028.
7. Empty equipment
7.1 The Terminal shall release the Carrier's empty containers only against a booking number issued by the Carrier and then
in force.
7.2 The Terminal shall not release more containers against a booking than the quantity booked, counted over all of its
facilities.
7.3 The Terminal may decide at which of its facilities, and in what numbers at each, the containers on a booking are made
available, and shall show this to truckers when they make an appointment.
7.4 For each container released over the booked quantity the Terminal shall pay the Carrier the charge in Schedule C, and
shall bear per diem on the container until it is returned.
7.5 The Terminal shall accept the Carrier's empty containers at any facility the Carrier has opened for returns on that day.
9. Interchange
9.1 The Terminal shall issue an equipment interchange receipt (EIR) to the driver for every container received or released.
9.2 The date and time on the EIR are those at which the container passed the gate. Free time, per diem and demurrage are
counted from them.
9.3 The Terminal shall send the Carrier a gate message for each interchange within two hours. In a system failure the
Terminal shall send it within two hours of the end of the failure, with the original date and time.
9.4 If the Terminal's records and the EIR differ, the EIR prevails.
Schedule C. Charges payable by the Terminal
Ref
Event
Charge
C-1
Empty released over booked quantity
$1,400 per container
C-2
Wrong container released
$2,250 per container plus recovery cost
C-3
Gate message late by more than 24 hours
$85 per message
C-4
EIR missing
$150 per container
```

## customs\_feed\_2025-10-20\_to\_10-25.csv

[Open the file](inputs/customs_feed_2025-10-20_to_10-25.csv) · CSV table, 184 KB

| endpoint\_seq | message\_id | firms | container | action | hold\_code | event\_ts\_utc | received\_ts\_utc |
|---|---|---|---|---|---|---|---|
| 4410273 | CSF862165896 | SK77 | ATQU2132549 | SNAPSHOT | CPS | 2025-10-18T05:54:43Z | 2025-10-20T00:00:00Z |
| 4410274 | CSF546990655 | SK77 | ATQU2243732 | SNAPSHOT | CBP-NII | 2025-10-17T07:03:10Z | 2025-10-20T00:00:00Z |
| 4410275 | CSF551085859 | SK41 | ATQU2373551 | SNAPSHOT | CBP-NII | 2025-10-18T09:26:53Z | 2025-10-20T00:00:00Z |
| 4410276 | CSF867459504 | SK41 | ATQU2663714 | SNAPSHOT | CBP-DOC | 2025-10-17T22:28:59Z | 2025-10-20T00:00:00Z |
| 4410277 | CSF303837990 | SK41 | ATQU2775817 | SNAPSHOT | CBP-DOC | 2025-10-17T08:05:44Z | 2025-10-20T00:00:00Z |
| 4410278 | CSF732202716 | SK77 | ATQU2822924 | SNAPSHOT | AGR | 2025-10-16T21:24:39Z | 2025-10-20T00:00:00Z |
| 4410279 | CSF497853753 | SK41 | ATQU2966855 | SNAPSHOT | CBP-DOC | 2025-10-16T21:52:30Z | 2025-10-20T00:00:00Z |
| 4410280 | CSF554813978 | SK41 | ATQU2967527 | SNAPSHOT | CBP-DOC | 2025-10-18T13:07:41Z | 2025-10-20T00:00:00Z |
| 4410281 | CSF890914504 | SK41 | ATQU3066708 | SNAPSHOT | CBP-DOC | 2025-10-18T11:57:49Z | 2025-10-20T00:00:00Z |
| 4410282 | CSF749640049 | SK41 | ATQU3083541 | SNAPSHOT | CBP-DOC | 2025-10-19T08:11:12Z | 2025-10-20T00:00:00Z |
| 4410283 | CSF749406396 | SK41 | ATQU3139384 | SNAPSHOT | CBP-NII | 2025-10-19T02:16:33Z | 2025-10-20T00:00:00Z |
| 4410284 | CSF713106097 | SK77 | ATQU3172818 | SNAPSHOT | CBP-DOC | 2025-10-18T17:31:04Z | 2025-10-20T00:00:00Z |
| 4410285 | CSF729612767 | SK77 | ATQU3212063 | SNAPSHOT | CBP-DOC | 2025-10-16T22:33:03Z | 2025-10-20T00:00:00Z |
| 4410286 | CSF220406053 | SK41 | ATQU3265530 | SNAPSHOT | CBP-NII | 2025-10-18T14:55:15Z | 2025-10-20T00:00:00Z |
| 4410287 | CSF881111164 | SK41 | ATQU3492067 | SNAPSHOT | CBP-DOC | 2025-10-17T12:55:04Z | 2025-10-20T00:00:00Z |
| 4410288 | CSF609482968 | SK41 | ATQU3494943 | SNAPSHOT | CBP-NII | 2025-10-19T02:55:37Z | 2025-10-20T00:00:00Z |
| 4410289 | CSF429173213 | SK41 | ATQU3755121 | SNAPSHOT | CBP-NII | 2025-10-18T07:43:13Z | 2025-10-20T00:00:00Z |
| 4410290 | CSF249022138 | SK77 | ATQU3935735 | SNAPSHOT | CBP-DOC | 2025-10-19T14:28:06Z | 2025-10-20T00:00:00Z |
| 4410291 | CSF406284320 | SK77 | ATQU3960677 | SNAPSHOT | CBP-DOC | 2025-10-18T06:00:24Z | 2025-10-20T00:00:00Z |
| 4410292 | CSF155450947 | SK77 | ATQU4027305 | SNAPSHOT | CBP-DOC | 2025-10-16T19:56:56Z | 2025-10-20T00:00:00Z |
| 4410293 | CSF616281119 | SK77 | ATQU4059597 | SNAPSHOT | CBP-DOC | 2025-10-18T20:57:48Z | 2025-10-20T00:00:00Z |
| 4410294 | CSF106598789 | SK41 | ATQU4097616 | SNAPSHOT | CBP-DOC | 2025-10-18T14:03:50Z | 2025-10-20T00:00:00Z |
| 4410295 | CSF976235749 | SK77 | ATQU4165351 | SNAPSHOT | AGR | 2025-10-19T03:24:18Z | 2025-10-20T00:00:00Z |
| 4410296 | CSF696641556 | SK41 | ATQU4308220 | SNAPSHOT | FDA | 2025-10-19T11:18:30Z | 2025-10-20T00:00:00Z |
| 4410297 | CSF949179157 | SK41 | ATQU4365107 | SNAPSHOT | CBP-DOC | 2025-10-18T20:38:17Z | 2025-10-20T00:00:00Z |
| 4410298 | CSF874335385 | SK41 | ATQU4416694 | SNAPSHOT | CBP-DOC | 2025-10-19T10:34:24Z | 2025-10-20T00:00:00Z |
| 4410299 | CSF769395159 | SK77 | ATQU4436978 | SNAPSHOT | AGR | 2025-10-19T09:41:30Z | 2025-10-20T00:00:00Z |
| 4410300 | CSF387736703 | SK77 | ATQU4491152 | SNAPSHOT | CBP-DOC | 2025-10-19T04:12:32Z | 2025-10-20T00:00:00Z |
| 4410301 | CSF136179302 | SK77 | ATQU4610842 | SNAPSHOT | CBP-NII | 2025-10-19T09:21:54Z | 2025-10-20T00:00:00Z |
| 4410302 | CSF902131479 | SK41 | ATQU4649309 | SNAPSHOT | CBP-DOC | 2025-10-17T21:05:28Z | 2025-10-20T00:00:00Z |
| 4410303 | CSF881705263 | SK41 | ATQU4764508 | SNAPSHOT | CBP-NII | 2025-10-19T22:47:45Z | 2025-10-20T00:00:00Z |
| 4410304 | CSF767273263 | SK41 | ATQU4778651 | SNAPSHOT | CBP-DOC | 2025-10-19T19:09:59Z | 2025-10-20T00:00:00Z |
| 4410305 | CSF996855483 | SK41 | ATQU4779811 | SNAPSHOT | CBP-DOC | 2025-10-18T14:53:19Z | 2025-10-20T00:00:00Z |
| 4410306 | CSF354018834 | SK77 | ATQU4860604 | SNAPSHOT | AGR | 2025-10-19T22:59:09Z | 2025-10-20T00:00:00Z |
| 4410307 | CSF345699371 | SK41 | ATQU4888279 | SNAPSHOT | CBP-DOC | 2025-10-19T09:03:02Z | 2025-10-20T00:00:00Z |
| 4410308 | CSF338780002 | SK41 | ATQU4898322 | SNAPSHOT | FDA | 2025-10-17T08:40:40Z | 2025-10-20T00:00:00Z |
| 4410309 | CSF366535631 | SK41 | ATQU5177188 | SNAPSHOT | CBP-DOC | 2025-10-19T19:20:41Z | 2025-10-20T00:00:00Z |
| 4410310 | CSF795018576 | SK41 | ATQU5190261 | SNAPSHOT | CBP-NII | 2025-10-16T20:45:03Z | 2025-10-20T00:00:00Z |
| 4410311 | CSF240174412 | SK77 | ATQU5319024 | SNAPSHOT | CBP-NII | 2025-10-16T20:08:36Z | 2025-10-20T00:00:00Z |
| 4410312 | CSF856287291 | SK41 | ATQU5622935 | SNAPSHOT | CBP-DOC | 2025-10-18T19:01:00Z | 2025-10-20T00:00:00Z |
| 4410313 | CSF837652146 | SK77 | ATQU5761041 | SNAPSHOT | CBP-DOC | 2025-10-19T06:57:43Z | 2025-10-20T00:00:00Z |
| 4410314 | CSF556671527 | SK77 | ATQU5833394 | SNAPSHOT | CBP-DOC | 2025-10-18T01:06:39Z | 2025-10-20T00:00:00Z |
| 4410315 | CSF421010477 | SK41 | ATQU6001660 | SNAPSHOT | AGR | 2025-10-18T14:48:11Z | 2025-10-20T00:00:00Z |
| 4410316 | CSF526025084 | SK77 | ATQU6420230 | SNAPSHOT | AGR | 2025-10-19T22:12:00Z | 2025-10-20T00:00:00Z |
| 4410317 | CSF777869961 | SK77 | ATQU6425545 | SNAPSHOT | CBP-NII | 2025-10-19T00:43:25Z | 2025-10-20T00:00:00Z |
| 4410318 | CSF381288290 | SK77 | ATQU6425545 | SNAPSHOT | FDA | 2025-10-19T03:09:25Z | 2025-10-20T00:00:00Z |
| 4410319 | CSF404921206 | SK77 | ATQU6581574 | SNAPSHOT | CPS | 2025-10-19T02:52:04Z | 2025-10-20T00:00:00Z |
| 4410320 | CSF703394184 | SK77 | ATQU6613460 | SNAPSHOT | CBP-NII | 2025-10-18T21:19:57Z | 2025-10-20T00:00:00Z |
| 4410321 | CSF600522042 | SK77 | ATQU6683088 | SNAPSHOT | CBP-DOC | 2025-10-18T15:38:44Z | 2025-10-20T00:00:00Z |
| 4410322 | CSF931894258 | SK41 | ATQU6715457 | SNAPSHOT | CBP-DOC | 2025-10-19T02:50:01Z | 2025-10-20T00:00:00Z |
| 4410323 | CSF634984272 | SK77 | ATQU6805458 | SNAPSHOT | AGR | 2025-10-18T05:55:05Z | 2025-10-20T00:00:00Z |
| 4410324 | CSF186820812 | SK77 | ATQU7020048 | SNAPSHOT | CBP-DOC | 2025-10-18T17:13:59Z | 2025-10-20T00:00:00Z |
| 4410325 | CSF392303578 | SK77 | ATQU7305708 | SNAPSHOT | CBP-NII | 2025-10-19T01:04:36Z | 2025-10-20T00:00:00Z |
| 4410326 | CSF434894045 | SK77 | ATQU7352628 | SNAPSHOT | CBP-NII | 2025-10-19T21:09:47Z | 2025-10-20T00:00:00Z |
| 4410327 | CSF177456004 | SK41 | ATQU7441900 | SNAPSHOT | FDA | 2025-10-18T15:57:50Z | 2025-10-20T00:00:00Z |
| 4410328 | CSF674391508 | SK41 | ATQU7450100 | SNAPSHOT | CBP-NII | 2025-10-19T23:42:53Z | 2025-10-20T00:00:00Z |
| 4410329 | CSF251558016 | SK41 | ATQU7519865 | SNAPSHOT | CBP-NII | 2025-10-18T20:18:45Z | 2025-10-20T00:00:00Z |
| 4410330 | CSF251924927 | SK77 | ATQU7579226 | SNAPSHOT | CBP-NII | 2025-10-16T18:09:54Z | 2025-10-20T00:00:00Z |
| 4410331 | CSF920748803 | SK77 | ATQU7597390 | SNAPSHOT | FDA | 2025-10-19T07:40:18Z | 2025-10-20T00:00:00Z |

… (1,925 more rows in the original file)

## gate\_moves\_2025-10-20\_to\_10-25.csv

[Open the file](inputs/gate_moves_2025-10-20_to_10-25.csv) · CSV table, 2.4 MB

| visit\_ref | site | lane | move\_type | container | line | booking | trucker\_scac | appt | in\_local | out\_local | result | reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R251020-00001 | RBT | R05 | IMP\_OUT | OMQU4831567 | ORM |   | WVMP | DS7520863 | 2025-10-20 06:00:43 | 2025-10-20 06:41:26 | COMPLETED |   |
| R251020-00002 | RBT | R03 | MTY\_IN | NVPU5642596 | NVP |   | NETK | DS7550153 | 2025-10-20 06:01:00 | 2025-10-20 06:25:59 | COMPLETED |   |
| R251020-00003 | RBT | R01 | IMP\_OUT | OMQU7693219 | ORM |   | FGCH | DS7577234 | 2025-10-20 06:01:01 | 2025-10-20 07:03:31 | COMPLETED |   |
| C251020-00001 | CBT | C09 | EXP\_IN | OMQU9549480 | ORM | ORMU2547728 | DBCR |   | 2025-10-20 06:01:12 | 2025-10-20 06:37:57 | COMPLETED |   |
| C251020-00002 | CBT | C04 | IMP\_OUT | HVLU5479838 | HLV |   | TSJK | DS7695366 | 2025-10-20 06:01:26 | 2025-10-20 06:51:03 | COMPLETED |   |
| C251020-00003 | CBT | C09 | IMP\_OUT | NVPU5892492 | NVP |   | DFFN | DS7429873 | 2025-10-20 06:01:36 | 2025-10-20 06:35:56 | COMPLETED |   |
| R251020-00004 | RBT | R01 | IMP\_OUT | NVPU2570764 | NVP |   | MAJE |   | 2025-10-20 06:02:04 | 2025-10-20 06:54:11 | COMPLETED |   |
| R251020-00005 | RBT | R02 | IMP\_OUT | NVPU2369683 | NVP |   | TSVP |   | 2025-10-20 06:02:20 | 2025-10-20 07:25:54 | COMPLETED |   |
| C251020-00004 | CBT | C08 | EXP\_IN | ATQU8920574 | ATM | ATMH2596110 | WJRK | DS7437481 | 2025-10-20 06:03:19 | 2025-10-20 06:44:31 | COMPLETED |   |
| C251020-00005 | CBT | C04 | IMP\_OUT | OMQU9191950 | ORM |   | PLGD | DS7482710 | 2025-10-20 06:03:20 | 2025-10-20 06:30:33 | COMPLETED |   |
| C251020-00006 | CBT | C07 | EXP\_IN | NVKU8039270 | NVP | NVPU2585033 | CJJA | DS7535442 | 2025-10-20 06:03:24 | 2025-10-20 06:29:44 | COMPLETED |   |
| W251020-00001 | WRD | W01 | MTY\_OUT | HVLU2244629 | HLV | HLVH2550266 | DBCR | DS7471057 | 2025-10-20 06:03:53 | 2025-10-20 06:44:11 | COMPLETED |   |
| W251020-00002 | WRD | W02 | MTY\_OUT | ATQU6437607 | ATM | ATMU2530436 | MAJE |   | 2025-10-20 06:04:41 | 2025-10-20 06:32:45 | COMPLETED |   |
| W251020-00003 | WRD | W03 | MTY\_OUT | OMQU7344990 | ORM | ORMU2584560 | KJBN | DS7641528 | 2025-10-20 06:05:02 | 2025-10-20 07:11:27 | COMPLETED |   |
| W251020-00004 | WRD | W01 | MTY\_IN | NVKU6729596 | NVP |   | MDLT | DS7696677 | 2025-10-20 06:05:06 | 2025-10-20 06:31:09 | COMPLETED |   |
| W251020-00005 | WRD | W01 | MTY\_OUT | ATQU2556803 | ATM | ATMH2560840 | WFKT | DS7578062 | 2025-10-20 06:05:17 | 2025-10-20 06:29:57 | COMPLETED |   |
| C251020-00007 | CBT | C05 | MTY\_OUT | ATQU6207190 | ATM | ATMH2588988 | HVSR | DS7605557 | 2025-10-20 06:05:52 | 2025-10-20 06:31:56 | COMPLETED |   |
| C251020-00008 | CBT | C01 | IMP\_OUT | NVPU3703861 | NVP |   | VESH | DS7651203 | 2025-10-20 06:05:54 | 2025-10-20 06:49:50 | COMPLETED |   |
| W251020-00006 | WRD | W02 | MTY\_OUT | NVKU3966803 | NVP | NVPH2576913 | HFPK | DS7645222 | 2025-10-20 06:05:54 | 2025-10-20 06:37:33 | COMPLETED |   |
| C251020-00009 | CBT | C06 | MTY\_IN | KSJU4349104 | KSG |   | LERG | DS7549104 | 2025-10-20 06:06:02 | 2025-10-20 07:05:37 | COMPLETED |   |
| C251020-00010 | CBT | C04 | IMP\_OUT | NVKU9117681 | NVP |   | CJJA |   | 2025-10-20 06:06:10 | 2025-10-20 06:55:53 | COMPLETED |   |
| C251020-00011 | CBT | C02 | EXP\_IN | KSJU3418319 | KSG | KSGU2527921 | MHLT | DS7544232 | 2025-10-20 06:06:35 | 2025-10-20 07:04:51 | COMPLETED |   |
| W251020-00007 | WRD | W01 | MTY\_IN | KSJU2123484 | KSG |   | FAMK | DS7577511 | 2025-10-20 06:07:05 | 2025-10-20 06:26:19 | COMPLETED |   |
| R251020-00006 | RBT | R01 | IMP\_OUT | HVRU5129429 | HLV |   | BHHN | DS7496123 | 2025-10-20 06:07:11 | 2025-10-20 06:30:34 | COMPLETED |   |
| C251020-00012 | CBT | C06 | MTY\_IN | OMQU4369546 | ORM |   | MAJG | DS7641182 | 2025-10-20 06:07:25 | 2025-10-20 06:43:45 | COMPLETED |   |
| C251020-00013 | CBT | C02 | MTY\_OUT | SZWU9078743 | SZL | SZLU2503925 | MAJG | DS7698897 | 2025-10-20 06:07:43 | 2025-10-20 07:28:30 | COMPLETED |   |
| R251020-00007 | RBT | R05 | MTY\_IN | HVRU2443225 | HLV |   | DBCR | DS7497372 | 2025-10-20 06:07:50 | 2025-10-20 06:30:13 | COMPLETED |   |
| R251020-00008 | RBT | R07 | EXP\_IN | SZWU5517489 | SZL | SZLH2569582 | LERG | DS7561462 | 2025-10-20 06:07:54 | 2025-10-20 06:47:06 | COMPLETED |   |
| W251020-00008 | WRD | W02 | MTY\_IN | NVPU2685486 | NVP |   | NETK | DS7502209 | 2025-10-20 06:07:55 | 2025-10-20 06:45:27 | COMPLETED |   |
| W251020-00009 | WRD | W01 | MTY\_IN | NVPU7126897 | NVP |   | MSBA | DS7630835 | 2025-10-20 06:07:55 | 2025-10-20 06:34:49 | COMPLETED |   |
| R251020-00009 | RBT | R03 | EXP\_IN | NVKU6553845 | NVP | NVPU2599473 | FGCH | DS7637453 | 2025-10-20 06:08:34 | 2025-10-20 06:48:30 | COMPLETED |   |
| C251020-00014 | CBT | C05 | EXP\_IN | HVLU4110906 | HLV | HLVU2540180 | DRTR | DS7481110 | 2025-10-20 06:08:51 | 2025-10-20 06:55:25 | COMPLETED |   |
| C251020-00015 | CBT | C04 | MTY\_OUT | HVRU4184340 | HLV | HLVU2540180 | BLEG | DS7435590 | 2025-10-20 06:08:51 | 2025-10-20 07:04:41 | COMPLETED |   |
| R251020-00010 | RBT | R07 | EXP\_IN | NVPU9747384 | NVP | NVPH2529257 | THSH | DS7576613 | 2025-10-20 06:09:32 | 2025-10-20 06:50:02 | COMPLETED |   |
| R251020-00011 | RBT | R07 | MTY\_OUT | NVKU8002498 | NVP | NVPH2565733 | MHLT | DS7694714 | 2025-10-20 06:10:44 | 2025-10-20 06:51:19 | COMPLETED |   |
| R251020-00012 | RBT | R06 | IMP\_OUT | KSJU9191346 | KSG |   | BHHN | DS7581459 | 2025-10-20 06:10:52 | 2025-10-20 07:01:18 | COMPLETED |   |
| R251020-00013 | RBT | R07 | EXP\_IN | KSJU5126471 | KSG | KSGH2537201 | FMBA | DS7618948 | 2025-10-20 06:11:16 | 2025-10-20 06:48:55 | COMPLETED |   |
| C251020-00016 | CBT | C02 | IMP\_OUT | NVKU6660587 | NVP |   | MAJG | DS7690720 | 2025-10-20 06:11:17 | 2025-10-20 07:23:24 | COMPLETED |   |
| C251020-00017 | CBT | C06 | MTY\_OUT | NVKU2601797 | NVP | NVPU2545344 | CJJA | DS7515053 | 2025-10-20 06:11:21 | 2025-10-20 06:44:29 | COMPLETED |   |
| R251020-00014 | RBT | R06 | EXP\_IN | NVKU2185107 | NVP | NVPH2555857 | JHRL | DS7455381 | 2025-10-20 06:11:25 | 2025-10-20 06:43:56 | COMPLETED |   |
| W251020-00010 | WRD | W04 | MTY\_IN | SZWU6806871 | SZL |   | KJBN | DS7616101 | 2025-10-20 06:11:35 | 2025-10-20 06:35:20 | COMPLETED |   |
| C251020-00018 | CBT | C08 | IMP\_OUT | ATQU8799185 | ATM |   | TLCW | DS7656558 | 2025-10-20 06:12:12 | 2025-10-20 07:17:18 | COMPLETED |   |
| C251020-00019 | CBT | C06 | IMP\_OUT | OMQU4382759 | ORM |   | MSBA | DS7516018 | 2025-10-20 06:12:15 | 2025-10-20 07:09:36 | COMPLETED |   |
| C251020-00020 | CBT | C07 | IMP\_OUT | HVLU3897818 | HLV |   | JHRL | DS7604527 | 2025-10-20 06:12:20 | 2025-10-20 06:49:22 | COMPLETED |   |
| W251020-00011 | WRD | W01 | MTY\_IN | NVKU8189630 | NVP |   | GKBB | DS7653546 | 2025-10-20 06:12:31 | 2025-10-20 06:46:47 | COMPLETED |   |
| C251020-00021 | CBT | C06 | EXP\_IN | SZWU2009308 | SZL | SZLU2557854 | HLLL | DS7466848 | 2025-10-20 06:13:03 | 2025-10-20 07:33:31 | COMPLETED |   |
| R251020-00015 | RBT | R06 | EXP\_IN | NVPU4224605 | NVP | NVPH2559271 | GLAL | DS7559802 | 2025-10-20 06:13:16 | 2025-10-20 06:53:40 | COMPLETED |   |
| C251020-00022 | CBT | C09 | IMP\_OUT | HVLU2836206 | HLV |   | NJGG | DS7623386 | 2025-10-20 06:13:47 | 2025-10-20 07:06:26 | COMPLETED |   |
| R251020-00016 | RBT | R02 | IMP\_OUT | SZWU2312994 | SZL |   | KJBN | DS7588601 | 2025-10-20 06:13:55 | 2025-10-20 06:46:33 | COMPLETED |   |
| W251020-00012 | WRD | W02 | MTY\_IN | SZWU4646202 | SZL |   | FGRS | DS7593485 | 2025-10-20 06:13:56 | 2025-10-20 06:33:29 | COMPLETED |   |
| R251020-00017 | RBT | R07 | EXP\_IN | NVKU4948152 | NVP | NVPU2545344 | WJRK | DS7471363 | 2025-10-20 06:13:59 | 2025-10-20 07:05:33 | COMPLETED |   |
| W251020-00013 | WRD | W01 | MTY\_OUT | KSJU9775458 | KSG | KSGH2570996 | JJFR | DS7605058 | 2025-10-20 06:14:06 | 2025-10-20 06:49:31 | COMPLETED |   |
| C251020-00023 | CBT | C06 | IMP\_OUT | SZWU5141529 | SZL |   | VESH | DS7493703 | 2025-10-20 06:14:08 | 2025-10-20 07:13:05 | COMPLETED |   |
| R251020-00018 | RBT | R06 | IMP\_OUT | NVPU7488010 | NVP |   | MAJE | DS7693154 | 2025-10-20 06:14:29 | 2025-10-20 06:57:51 | COMPLETED |   |
| C251020-00024 | CBT | C09 | IMP\_OUT | KSJU9701521 | KSG |   | WFKT | DS7546602 | 2025-10-20 06:14:30 | 2025-10-20 06:18:18 | REFUSED | CUSTOMS\_HOLD |
| C251020-00025 | CBT | C04 | EXP\_IN | NVPU9845713 | NVP | NVPH2571201 | DBCR |   | 2025-10-20 06:14:40 | 2025-10-20 06:52:43 | COMPLETED |   |
| C251020-00026 | CBT | C01 | MTY\_OUT | NVKU8646382 | NVP | NVPU2591320 | FGCH | DS7534573 | 2025-10-20 06:14:55 | 2025-10-20 07:00:34 | COMPLETED |   |
| C251020-00027 | CBT | C06 | IMP\_OUT | HVRU2546666 | HLV |   | NJGG | DS7654543 | 2025-10-20 06:15:08 | 2025-10-20 07:20:25 | COMPLETED |   |
| W251020-00014 | WRD | W03 | MTY\_IN | KSJU2685671 | KSG |   | DKLH | DS7575761 | 2025-10-20 06:15:17 | 2025-10-20 06:37:48 | COMPLETED |   |

… (21,016 more rows in the original file)

## gate\_volumes\_2025H2.xlsx

[Open the file](inputs/gate_volumes_2025H2.xlsx) · Excel workbook, 165 KB

**Sheet: Hourly moves**

| date | hour | site | IMP\_OUT | EXP\_IN | MTY\_OUT | MTY\_IN |
|---|---|---|---|---|---|---|
| 2025-07-01 | 6 | CBT | 38 | 30 | 21 | 17 |
| 2025-07-01 | 6 | RBT | 33 | 28 | 16 | 25 |
| 2025-07-01 | 6 | WRD | 0 | 0 | 21 | 21 |
| 2025-07-01 | 7 | CBT | 55 | 44 | 24 | 29 |
| 2025-07-01 | 7 | RBT | 58 | 37 | 19 | 25 |
| 2025-07-01 | 7 | WRD | 0 | 0 | 28 | 34 |
| 2025-07-01 | 8 | CBT | 62 | 38 | 29 | 24 |
| 2025-07-01 | 8 | RBT | 53 | 36 | 18 | 30 |
| 2025-07-01 | 8 | WRD | 0 | 0 | 40 | 46 |
| 2025-07-01 | 9 | CBT | 67 | 50 | 26 | 42 |
| 2025-07-01 | 9 | RBT | 57 | 44 | 28 | 25 |
| 2025-07-01 | 9 | WRD | 0 | 0 | 42 | 29 |
| 2025-07-01 | 10 | CBT | 73 | 41 | 33 | 19 |
| 2025-07-01 | 10 | RBT | 56 | 42 | 18 | 30 |
| 2025-07-01 | 10 | WRD | 0 | 0 | 47 | 43 |
| 2025-07-01 | 11 | CBT | 59 | 57 | 23 | 28 |
| 2025-07-01 | 11 | RBT | 56 | 42 | 23 | 30 |
| 2025-07-01 | 11 | WRD | 0 | 0 | 30 | 37 |
| 2025-07-01 | 12 | CBT | 54 | 44 | 27 | 27 |
| 2025-07-01 | 12 | RBT | 41 | 37 | 19 | 19 |
| 2025-07-01 | 12 | WRD | 0 | 0 | 41 | 45 |
| 2025-07-01 | 13 | CBT | 56 | 45 | 26 | 33 |
| 2025-07-01 | 13 | RBT | 49 | 31 | 21 | 22 |
| 2025-07-01 | 13 | WRD | 0 | 0 | 37 | 27 |
| 2025-07-01 | 14 | CBT | 63 | 46 | 22 | 40 |
| 2025-07-01 | 14 | RBT | 50 | 43 | 24 | 22 |
| 2025-07-01 | 14 | WRD | 0 | 0 | 48 | 37 |
| 2025-07-01 | 15 | CBT | 43 | 31 | 25 | 26 |
| 2025-07-01 | 15 | RBT | 43 | 29 | 13 | 11 |
| 2025-07-01 | 15 | WRD | 0 | 0 | 26 | 38 |
| 2025-07-01 | 16 | CBT | 36 | 18 | 19 | 22 |
| 2025-07-01 | 16 | RBT | 22 | 17 | 13 | 10 |
| 2025-07-01 | 16 | WRD | 0 | 0 | 17 | 24 |
| 2025-07-02 | 6 | CBT | 38 | 35 | 19 | 26 |
| 2025-07-02 | 6 | RBT | 31 | 31 | 19 | 13 |
| 2025-07-02 | 6 | WRD | 0 | 0 | 15 | 22 |
| 2025-07-02 | 7 | CBT | 58 | 45 | 27 | 29 |
| 2025-07-02 | 7 | RBT | 38 | 29 | 23 | 19 |
| 2025-07-02 | 7 | WRD | 0 | 0 | 41 | 26 |
| 2025-07-02 | 8 | CBT | 64 | 52 | 29 | 30 |
| 2025-07-02 | 8 | RBT | 54 | 42 | 24 | 21 |
| 2025-07-02 | 8 | WRD | 0 | 0 | 37 | 42 |
| 2025-07-02 | 9 | CBT | 64 | 43 | 30 | 45 |
| 2025-07-02 | 9 | RBT | 43 | 49 | 21 | 27 |
| 2025-07-02 | 9 | WRD | 0 | 0 | 40 | 44 |
| 2025-07-02 | 10 | CBT | 55 | 35 | 35 | 29 |
| 2025-07-02 | 10 | RBT | 48 | 42 | 15 | 27 |
| 2025-07-02 | 10 | WRD | 0 | 0 | 40 | 37 |
| 2025-07-02 | 11 | CBT | 45 | 48 | 23 | 25 |
| 2025-07-02 | 11 | RBT | 42 | 32 | 19 | 21 |
| 2025-07-02 | 11 | WRD | 0 | 0 | 33 | 35 |
| 2025-07-02 | 12 | CBT | 53 | 38 | 29 | 18 |
| 2025-07-02 | 12 | RBT | 48 | 39 | 17 | 8 |
| 2025-07-02 | 12 | WRD | 0 | 0 | 32 | 35 |
| 2025-07-02 | 13 | CBT | 53 | 52 | 26 | 18 |
| 2025-07-02 | 13 | RBT | 51 | 23 | 22 | 23 |
| 2025-07-02 | 13 | WRD | 0 | 0 | 36 | 43 |
| 2025-07-02 | 14 | CBT | 62 | 38 | 22 | 23 |
| 2025-07-02 | 14 | RBT | 54 | 38 | 14 | 31 |

… (4,633 more rows in the original file)

**Sheet: Open bookings 20 Oct**

| booking | line | equipment | qty\_booked | released\_before\_20\_oct | balance\_20\_oct |
|---|---|---|---|---|---|
| HLVU2507781 | HLV | 20DC | 5 | 0 | 5 |
| NVPH2597520 | NVP | 20DC | 49 | 9 | 40 |
| ORMH2586935 | ORM | 20DC | 73 | 49 | 24 |
| KSGU2556029 | KSG | 40HC | 1 | 0 | 1 |
| SZLH2569843 | SZL | 20DC | 49 | 40 | 9 |
| NVPU2507978 | NVP | 40HC | 34 | 0 | 34 |
| NVPU2561192 | NVP | 40HC | 29 | 0 | 29 |
| ORMH2514794 | ORM | 40HC | 4 | 0 | 4 |
| NVPH2555462 | NVP | 40DC | 29 | 18 | 11 |
| NVPH2517944 | NVP | 20DC | 61 | 57 | 4 |
| KSGU2582537 | KSG | 20DC | 1 | 0 | 1 |
| KSGU2554963 | KSG | 20DC | 6 | 0 | 6 |
| ORMH2550618 | ORM | 40HC | 4 | 0 | 4 |
| KSGH2581700 | KSG | 40HC | 39 | 18 | 21 |
| ORMH2562753 | ORM | 40RH | 54 | 45 | 9 |
| KSGU2597856 | KSG | 40RH | 64 | 44 | 20 |
| NVPH2592978 | NVP | 40HC | 25 | 0 | 25 |
| HLVH2579579 | HLV | 40HC | 35 | 0 | 35 |
| ORMH2552868 | ORM | 40RH | 1 | 0 | 1 |
| ORMU2542214 | ORM | 40HC | 76 | 57 | 19 |
| NVPH2502224 | NVP | 20TK | 16 | 10 | 6 |
| KSGH2598763 | KSG | 40HC | 18 | 9 | 9 |
| NVPH2599762 | NVP | 40HC | 15 | 3 | 12 |
| NVPH2593435 | NVP | 40HC | 39 | 5 | 34 |
| KSGH2524747 | KSG | 40HC | 3 | 0 | 3 |
| HLVH2595693 | HLV | 20DC | 14 | 10 | 4 |
| NVPH2535652 | NVP | 20DC | 15 | 0 | 15 |
| ATMH2576463 | ATM | 40HC | 14 | 12 | 2 |
| NVPU2513198 | NVP | 40DC | 16 | 0 | 16 |
| ATMH2515257 | ATM | 20DC | 5 | 0 | 5 |
| KSGH2523865 | KSG | 40HC | 16 | 0 | 16 |
| KSGU2584435 | KSG | 40HC | 10 | 0 | 10 |
| SZLU2536714 | SZL | 40RH | 23 | 0 | 23 |
| NVPU2593154 | NVP | 40HC | 16 | 0 | 16 |
| HLVU2542957 | HLV | 40HC | 19 | 0 | 19 |
| NVPH2529786 | NVP | 40HC | 8 | 0 | 8 |
| HLVU2508663 | HLV | 40HC | 32 | 0 | 32 |
| NVPU2547448 | NVP | 40HC | 40 | 10 | 30 |
| NVPU2559678 | NVP | 40HC | 11 | 4 | 7 |
| HLVU2593397 | HLV | 40HC | 13 | 9 | 4 |
| ORMU2555227 | ORM | 40HC | 66 | 47 | 19 |
| ATMU2501709 | ATM | 40HC | 9 | 5 | 4 |
| NVPU2538349 | NVP | 40HC | 4 | 0 | 4 |
| NVPH2531701 | NVP | 40HC | 27 | 0 | 27 |
| KSGU2538514 | KSG | 40RH | 8 | 0 | 8 |
| ATMU2513336 | ATM | 40HC | 22 | 0 | 22 |
| ATMH2552636 | ATM | 40RH | 10 | 0 | 10 |
| KSGH2570996 | KSG | 20DC | 79 | 54 | 25 |
| ORMH2525416 | ORM | 40HC | 9 | 4 | 5 |
| SZLH2533242 | SZL | 40HC | 54 | 0 | 54 |
| SZLH2504919 | SZL | 40HC | 19 | 0 | 19 |
| HLVU2540180 | HLV | 20TK | 25 | 0 | 25 |
| NVPH2539300 | NVP | 40HC | 30 | 7 | 23 |
| KSGU2566274 | KSG | 20DC | 65 | 59 | 6 |
| KSGH2597435 | KSG | 20DC | 4 | 0 | 4 |
| NVPU2598584 | NVP | 20DC | 32 | 27 | 5 |
| HLVU2540913 | HLV | 20DC | 36 | 0 | 36 |
| SZLU2585105 | SZL | 40HC | 11 | 0 | 11 |
| ATMH2526401 | ATM | 40HC | 10 | 0 | 10 |

… (566 more rows in the original file)

**Sheet: Notes**

| Field | Meaning |
|---|---|
| hour | Hour of the in-gate, local time, 24 h clock. 6 means 06:00 to 06:59. Gates take trucks in 06:00 to 17:00 Mon to Fri, 06:00 to 12:00 Sat. |
| IMP\_OUT | Full import container collected from the terminal |
| EXP\_IN | Full export container delivered to the terminal |
| MTY\_OUT | Empty container released against a carrier booking |
| MTY\_IN | Empty container returned |
| Counts | Completed moves only. Moves written on paper tickets in an outage are not counted. |
| Sites | CBT Cedar Bayou Terminal, RBT Red Bluff Terminal, WRD Wallisville Road Depot (empties only) |
| Open bookings | Position at start of business 20 October 2025, the first day of the gate moves file. Balance is the number of empties still to be released. Any of the three sites may release against a booking. |

## prices\_and\_lead\_times\_2026-01-09.xlsx

[Open the file](inputs/prices_and_lead_times_2026-01-09.xlsx) · Excel workbook, 7 KB

**Sheet: Prices**

| Prices and lead times, gate continuity, collected 5 to 9 January 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ref | Item | What you get | Unit | One-off \$ | Monthly \$ | Lead time, weeks from order | Notes |
| P-01 | Edge server, single | One ruggedized host, 16 cores, 128 GB, 3-yr support | per site | 19500 | 240 | 7 |   |
| P-02 | Edge cluster, two nodes | Two hosts, mirrored storage, 3-yr support | per site | 44000 | 480 | 9 | Witness by customer |
| P-03 | Edge cluster, three nodes | Three hosts, shared-nothing storage, 3-yr support | per site | 68500 | 690 | 9 |   |
| P-04 | Mini host | Fanless PC, 8 GB, DIN rail | each | 2100 | 0 | 2 |   |
| P-05 | Windows Server and CAL pack for site infrastructure roles | Licenses for up to 6 small VMs | per site | 3200 | 90 | 1 |   |
| P-06 | GPS time server | Rack unit and roof antenna | per site | 2900 | 0 | 3 |   |
| P-07 | RBT second fiber entrance | New lateral from Fairmont Pkwy, east side, Lone Star own fiber to Westway | RBT | 186000 | 2350 | 28 | Carrier estimate 26 to 30 weeks. Pipeline crossing permit |
| P-08 | Satellite internet, business | Low-orbit terminal, 150/15 Mbps, public IP | per site | 6800 | 540 | 3 | Needs clear sky, gatehouse roof is fine |
| P-09 | Second cellular carrier | Router and SIM, public internet | per site | 2400 | 180 | 2 | Carrier will not say who feeds the local tower |
| P-10 | GTX second delivery endpoint | Set-up and monthly | per account | 3500 | 650 | 4 | See GTX notes |
| P-11 | Harborline Site Autonomy | A separate TOS instance at a site, kept in step with the main tenant | per site | 385000 | 5200 | 40 | Vendor quote HQ-25-1187 |
| P-12 | Harborline throughput tier 2 | 600 units/min in place of 300 | tenant | 0 | 4900 | 4 |   |
| P-13 | Harborline historical posting role | Set-up, vendor review and training | tenant | 12000 | 0 | 3 | See guide s.5 |
| P-14 | YCS upgrade 4.8 to 5.2 | RBT. Two weekends in a row, Fri 19:00 to Sun 19:00, yard on radio | RBT | 88000 | 0 | 10 | Vendor needs 10 weeks from order to first weekend |
| P-15 | Cloud hosting, small | Two VMs in separate zones plus storage, US South region | account | 0 | 780 | 1 |   |
| P-16 | Host at Carrollton | Four small VMs on the recovery cluster | - | 0 | 150 | 2 | Internal recharge |
| P-17 | Extra UPS battery | 2 h at full load | per site | 4100 | 0 | 6 |   |
| One-off and monthly prices include tax and installation. Monthly starts on delivery. |   |   |   |   |   |   |   |
| Prices held to 31 March 2026. Mark Ross, 9 January 2026 |   |   |   |   |   |   |   |

## systems\_and\_interfaces\_2026-01.xlsx

[Open the file](inputs/systems_and_interfaces_2026-01.xlsx) · Excel workbook, 13 KB

**Sheet: Systems**

| Ref | System | What it does | Where it runs | Owner | Notes |
|---|---|---|---|---|---|
| S-01 | Harborline TOS 7.4 | Terminal operating system. One tenant for CBT, RBT and WRD. Containers, visits, bookings, yard plan, vessel plan. | Westway (VM cluster, Oracle 19c) | Jamal Rojas | Async copy to Carrollton. Recovery there is a manual restore, last tested at 11 h. |
| S-02 | GateHouse GOS 6.1 | Gate operating system. Kiosk screens, clerk desk, lane logic, EIR ticket. | Westway (4 VMs). Lane clients only at the sites | Jordan Aguilar | Java. License covers any number of server installs. Runs on SQL Server or PostgreSQL. |
| S-03 | Lane controllers | Barrier arms, loops, RFID readers, scales. 9 lanes CBT, 7 RBT, 4 WRD | On site | Jordan Aguilar | Take commands from GOS over the site LAN. |
| S-04 | OCR portals | Container, chassis and plate numbers plus 8 photos per truck | On site, one server per terminal | Jordan Aguilar | WRD has no portal. Clerk keys the number. |
| S-05 | YCS (yard control) | Crane and top-handler job screens. Holds the live position of every container in the stacks. | On site at CBT (v5.2) and RBT (v4.8). WRD has none, jobs go by radio | Jordan Aguilar | v5.0 and later accept jobs from another on-site system through the local job port (HTTPS 8443). Earlier versions take jobs from TOS only. |
| S-06 | DockSlot | Truck appointments. Import pickups book against a container, empty pickups against a booking and a site. | Vendor cloud | Jordan Aguilar | Bookable 1 to 5 days ahead. |
| S-07 | GTX customs status feed | Agency holds and removals for our two FIRMS codes, SK41 (CBT) and SK77 (RBT) | Gulf Trade Exchange, hosted by them | Dylan Tucker | One endpoint in use, mailbox at Westway. |
| S-08 | EDI gateway | Carrier messages: 301, 315, 322, COPARN, CODECO, VERMAS | Westway | Dylan Tucker |   |
| S-09 | BillRight | Demurrage, storage and gate fees | Westway | Robert Evans | Reads gate-out time from the TOS visit record. |
| S-10 | RabbitMQ 3.13 | Message broker, 3 nodes | Westway | Dylan Tucker | Used by the EDI gateway and the portal today. |
| S-11 | Customer portal | Availability, holds and appointments view for brokers and truckers | Westway DMZ | Dylan Tucker |   |
| S-12 | Photo store | OCR photos, 8 per truck, about 420 KB each | Westway NAS | Mark Ross | Kept 24 months. |
| S-13 | TWIC readers | Port worker card check at truck lanes | On site | Jordan Aguilar | Cancelled-card list loaded nightly. |

**Sheet: Interfaces**

| Ref | From | To | Carries | How | Detail | TOS units/min, weekday daytime | When TOS is down |
|---|---|---|---|---|---|---|---|
| IF-01 | GOS | TOS | Gate visit | REST, in step with the driver at the kiosk | openVisit through postMove at the in-gate kiosk. closeVisit at the out-gate. | per move, see Harborline guide s.4 | Lanes stop |
| IF-02 | GOS | S-03 lane controllers | Barrier, scale, RFID | TCP on site LAN |   | - | Not affected |
| IF-03 | GTX | TOS | Customs holds | Mailbox poll at :00 and :30, script on Westway integration server | Applies messages in mailbox order. PLACE or SNAPSHOT sets CUSTOMS\_HOLD = Y on the container, REMOVE sets N. | 1 | Resumes from mailbox |
| IF-04 | OCR | GOS | Numbers and photo links | REST |   | - | Not affected |
| IF-05 | YCS | TOS | Position updates | REST, every crane move |   | 54 | Drops. Sends current state when TOS returns |
| IF-06 | TOS | BillRight | Completed visits | Pull every 15 min |   | 8 | Resumes |
| IF-07 | TOS | YCS | Yard jobs | TOS push, one job per gate move | Raised by postMove | - | No jobs reach the cranes |
| IF-08 | OCR | Photo store | Photos | SFTP to Westway |   | - | Queues on OCR server, 72 h of disk |
| IF-09 | DockSlot | TOS | Appointments | REST both ways, through Westway internet |   | 22 | Resumes |
| IF-10 | EDI gateway | TOS | Bookings in, gate and vessel moves out | REST | Booking changes arrive all day | 17 | Resumes from queue |
| IF-11 | GOS | DockSlot | Appointment check at kiosk | REST, through Westway internet |   | - | - |
| IF-12 | Customer portal | TOS | Availability queries | REST |   | 19 | Resumes |
| IF-13 | TWIC list | S-13 readers | Cancelled cards | Nightly file via Westway |   | - | - |
| IF-14 | TOS | Reporting database | Hourly counts | Pull |   | 7 | Resumes |

**Sheet: Circuits**

| Ref | Site | Role | Carrier | Circuit ID | Underlying | Speed | Entrance | Terminates at | Diverse from primary? | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| CBT-P | CBT | Primary | Lone Star Metro Ethernet | LSM-70412 | own fiber | 500 Mbps | East MPOE, Cedar Bayou Rd | Westway | - |   |
| CBT-S | CBT | Secondary | Bay Area Fiber | BAF-ETH-20391 | own fiber | 200 Mbps | North MPOE, Tri-City Beach Rd | Westway | Yes, different carrier |   |
| CBT-L | CBT | Cellular | Gulfwave Wireless | SIM 8901-…-2266 | serving site HX-2208 | 15 Mbps typical | - | Westway, private APN | Yes, wireless |   |
| RBT-P | RBT | Primary | Bay Area Fiber | BAF-ETH-20417 | own fiber | 500 Mbps | West MPOE, Red Bluff Rd | Westway | - |   |
| RBT-S | RBT | Secondary | Lone Star Metro Ethernet | LSM-88213 | type II, ref W-55190 | 200 Mbps | West MPOE, Red Bluff Rd | Westway | Yes, different carrier | Router replaced 30 Oct 2025 |
| RBT-L | RBT | Cellular | Gulfwave Wireless | SIM 8901-…-2274 | serving site HX-4417 | 12 Mbps typical | - | Westway, private APN | Yes, wireless | SIM replaced 2 Oct 2025 |
| WRD-P | WRD | Primary | Metro Cable Business | MCB-331907 | coax | 300/35 Mbps | Office | Local internet, VPN to Westway | - |   |
| WRD-L | WRD | Cellular | Gulfwave Wireless | SIM 8901-…-2281 | serving site HX-3120 | 15 Mbps typical | - | Westway, private APN | Yes, wireless |   |
| DC-X | Westway | Inter-site | Ridgeline Transport | RT-WL-0093 | wavelength | 1 Gbps | - | Carrollton | - | Replication only |
| WWY-I1 | Westway | Internet | Ridgeline Transport | RT-IP-5521 | - | 1 Gbps | - | Internet | - | CBT and RBT reach the internet through here |
| CAR-I1 | Carrollton | Internet | Plano Networks | PN-77120 | - | 500 Mbps | - | Internet | - |   |

**Sheet: Servers and services**

| Name | Use | Where | Owner | Notes |
|---|---|---|---|---|
| WWY-DC01, WWY-DC02 | Active Directory, DNS, DHCP for all sites | Westway | Mark Ross | Third controller CAR-DC01 at Carrollton |
| WWY-NTP01 | Time source for servers, kiosks and lane controllers | Westway | Mark Ross |   |
| WWY-PRT01 | Print queues, all sites, incl. EIR ticket printers in the lanes | Westway | Mark Ross |   |
| WWY-GOS01 to 04 | GOS application servers and SQL Server | Westway | Jordan Aguilar |   |
| WWY-INT01, WWY-INT02 | Integration servers, scripts for IF-03 and IF-13 | Westway | Dylan Tucker | Java 17, PostgreSQL 16 |
| WWY-MQ01 to 03 | RabbitMQ | Westway | Dylan Tucker |   |
| CAR-ESX01 to 04 | Recovery host cluster | Carrollton | Mark Ross | About 60% free. Own internet circuit CAR-I1 |
| CBT-SW / RBT-SW / WRD-SW | Site core switches, stacked pair at each site | On site | Mark Ross |   |
| CBT-OCR01, RBT-OCR01 | OCR servers | On site | Jordan Aguilar | RTX cards, not for other workloads |
| CBT-YCS01, RBT-YCS01 | YCS servers, clustered pair per terminal | On site | Jordan Aguilar | Supplied and locked by the YCS vendor |
| Gatehouse comms rooms | UPS and generator at all three sites | On site | Mark Ross | Generator tested monthly. Rack space 12U or more |
| Kiosks | Windows IoT thin clients, domain joined. 20 lanes plus 11 clerk desks | On site | Jordan Aguilar |   |

**Sheet: Outages 2024-25**

| Date | What failed | Sites | How long | Effect at the gates |
|---|---|---|---|---|
| 2024-03-12 | TOS 7.4 upgrade ran over and was rolled back | CBT, RBT, WRD | 4 h 15 min | Gates shut |
| 2024-07-09 | Westway cooling and power, day after Hurricane Beryl | CBT, RBT, WRD | 4 h 50 min after planned 06:00 reopening | Gates shut. Sites had power and phones. |
| 2024-10-22 | CBT-P down, carrier equipment | CBT | 3 h 05 min | None. CBT-S carried the traffic |
| 2025-02-18 | Westway core switch | CBT, RBT, WRD | 2 h 10 min | Gates shut |
| 2025-05-14 | GTX mailbox stopped delivering. Westway script saw an empty mailbox and reported OK | CBT, RBT | 5 h 20 min | None seen. Found when Anita Marshall called about a missing hold |
| 2025-08-05 | TOS patch overran, 05:00 to 07:50 | CBT, RBT, WRD | 1 h 50 min of gate time | Gates opened late |
| 2025-09-18 | Fiber cut near Fairmont Pkwy. See INC-2025-0918 | RBT | 6 h 40 min | RBT shut, part on paper |
| 2025-11-12 | TOS database storage fault | CBT, RBT, WRD | 3 h 28 min | Gates shut |
| 2025-12-16 | WRD-P down | WRD | 1 h 30 min | None. WRD-L carried the traffic |
