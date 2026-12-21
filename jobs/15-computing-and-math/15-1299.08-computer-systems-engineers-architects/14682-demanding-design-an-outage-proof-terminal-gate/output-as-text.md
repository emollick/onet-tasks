# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Gate\_continuity\_architecture.docx

[Open the file](output/Gate_continuity_architecture.docx) · Word document, 878 KB

For the steering committee, Tuesday 27 January 2026

We want to put a small gate system at each of our three sites, so the gates keep working when the terminal operating system (TOS), the Westway data center or a site's lines fail. It costs **\$314,755 once and \$3,590 a month**, both inside the budget. It can be in service on **Monday 1 June**, the first day of hurricane season, if orders go out on 2 February. We ask the committee to approve it.

##### What we get

- **Gates that run on their own for 8 hours.** All the kinds of move we handle today carry on at Cedar Bayou, Red Bluff and the Wallisville Road depot. Our gates shut six times in the past two years, for 23 hours in all. Every one of those outages was shorter than 8 hours.

- **Cranes that keep working too.** The trucks we let in get loaded and unloaded. This needs an upgrade to the Red Bluff yard system.

- **Correct records within the hour.** When TOS comes back, every move goes in once, with the time it really happened. On our busiest day, with the new Mediterranean service added, this takes about 48 minutes.

- **A customs check as each import leaves, every day.** Today we check at the way in, and the truck is then inside for close to an hour. The new gate checks again before the barrier lifts.

- **No empties released over a booking,** even when the sites cannot see each other.

- **A real second way out of Red Bluff.** Its three lines all run through one cable in Red Bluff Road, the one that was cut on 18 September. The repairs since then did not change that. We add a satellite line.

- **Nothing for staff to switch.** The gate changes over by itself. The supervisor sees one colored banner that says which way it is running.

##### What it costs

|                                                                 | **One-off**   | **A month** |
|-----------------------------------------------------------------|---------------|-------------|
| Servers, clocks and licenses at the three sites                 | \$156,600     | \$1,710     |
| Red Bluff yard system upgrade                                   | \$88,000      | none        |
| Satellite lines at Cedar Bayou and Red Bluff                    | \$13,600      | \$1,080     |
| Harborline permission to enter past moves with their true times | \$12,000      | none        |
| Second customs feed, received at Carrollton                     | \$3,500       | \$800       |
| Contingency, 15%                                                | \$41,055      | none        |
| **Total we ask for**                                            | **\$314,755** | **\$3,590** |
| Budget set by Robert Evans                                      | \$340,000     | \$5,500     |
| **Left in the budget**                                          | **\$25,245**  | **\$1,910** |

Staff time is not included. The workbook has the detail.

##### What we need you to decide

1.  **Approve \$314,755 and \$3,590 a month,** with orders out on 2 February. One order cannot wait past **13 February**: Harborline makes no changes for us from 9 March to 17 April, and its permission takes three weeks.

2.  **Agree two weekends of yard work at Red Bluff,** 1 to 3 May and 8 to 10 May, Friday 19:00 to Sunday 19:00. The gate opens on both Saturday mornings and the cranes work by radio.

3.  **Agree to share each empties booking among the three sites.** Each site gets a number based on its appointments, and truckers see it when they book. Our carrier agreements allow this. We tested it on a week of real traffic, with the sites cut off from each other for 8 hours each day. It turned away 1 to 6 more trucks a day. With no sharing, up to 7 containers a day went out over booking, at \$1,400 each.

4.  **Stand behind the customs rule when the queue is long.** If we cannot show a container was clear in the last 30 minutes, it stays. No manager may waive that (procedure TC-014).

5.  **Agree one 8-hour practice at each site on a working day:** the depot on 29 April, Cedar Bayou on 6 May, Red Bluff on 20 May.

##### What could still go wrong

- **Red Bluff is last and tight.** Nothing may be changed there from 6 to 26 April. Its practice is on 20 May, with one spare day on 27 May. If the yard upgrade slips, the Red Bluff gate still runs on its own by 1 June, but its cranes work by radio.

- **We do not yet know how fast Harborline accepts moves in bulk.** We need a batch of 50 done in about 3 minutes. We will measure it before 9 March, while there is time to react.

- **Imports depend on the satellite dish if Westway is down.** If the dish is broken as well, staff look containers up by hand, at most 30 an hour. Exports and empties are not affected.

**For next year's budget (FY27):** a second fiber entrance at Red Bluff costs \$186,000 and \$2,350 a month. It takes about seven months and is not needed to meet these requirements. Robert has asked for the number for the summer round.

#### About the rest of this document

The pages from here on are for the people who build, run and test the system. The requirements are in Gate continuity requirements v1.3 (GC-01 to GC-12). The sizing and the costs are in the workbook Gate_continuity_sizing_and_cost.xlsx.

1\. The design and why we chose it [4](#the-design-and-why-we-chose-it)

2\. What runs where [5](#what-runs-where)

3\. Which system is in charge of which data [7](#which-system-is-in-charge-of-which-data)

4\. How messages move [9](#how-messages-move)

5\. What each gate does with each move in each failure [11](#what-each-gate-does-with-each-move-in-each-failure)

6\. Going on our own and coming back [15](#going-on-our-own-and-coming-back)

7\. Bringing TOS up to date [16](#bringing-tos-up-to-date)

8\. Message definitions [18](#message-definitions)

9\. Tables in the site record [21](#tables-in-the-site-record)

10\. Settings [21](#settings)

11\. Order of work to June 1 [22](#order-of-work-to-june-1)

12\. How each requirement is met [25](#how-each-requirement-is-met)

13\. Assumptions, open questions and corrections [25](#assumptions-open-questions-and-corrections)

##### Names used

| **Name**                               | **What it is**                                                                                                                                 |
|----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **Gate Service**                       | New Java service at each site. It takes the calls the gate system (GOS) makes to TOS today, and answers them from TOS or from its own records. |
| **Site record**                        | PostgreSQL database at each site. Every step of every visit is saved here first.                                                               |
| **TOS Connector**                      | New Java service at Westway. The only thing of ours that talks to TOS for the gates.                                                           |
| **Customs relays A and B**             | Two copies of one new Java service. A at Westway, B at Carrollton. Each reads its own GTX endpoint and passes every message to CBT and RBT.    |
| **Hold register**                      | Table in the site record at CBT and RBT that says which containers have which customs holds.                                                   |
| **Allotment**                          | The number of empties one site may release against one booking.                                                                                |
| Visit number (clientRef)               | The number the site gives each truck visit. TOS uses it to refuse a second copy.                                                               |
| **Connected, on its own, catching up** | The three ways a site can run. In code: CONNECTED, ON_OWN, CATCHING_UP.                                                                        |

#### 1. The design and why we chose it

Each site gets its own gate system, its own records and everything the gate needs to start up and run: logons, printing and time. When TOS can be reached, TOS answers in step with the driver, as it does now. When it cannot, the site answers from its own copy. Finished moves wait in order at the site and are posted to TOS afterward with their true times.

##### Seven rules the whole design rests on

1.  **One number per visit.** The site gives each visit its clientRef before anything else happens. It never changes.

2.  **Save first, then act.** The barrier, the ticket and the yard job wait until the step is saved on both site servers.

3.  **A live call to TOS is tried once.** If the answer is not clean and in time, the visit becomes a local visit and stays one. We never send a live call a second time. This is what stops the double entries of 18 September.

4.  **Local visits are posted only after the truck has left,** as finished visits. They are never replayed as live calls.

5.  **No import passes the out-gate without a fresh customs check,** in every way of running.

6.  **A site releases empties only from its own allotment,** in every way of running, because another site may be on its own without knowing it.

7.  **Nothing is cleared from the site record until TOS holds it once and the times agree.**

##### Why not something else

| **Other way**                                                      | **Why not**                                                                                                                                                                       |
|--------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Better lines only**                                              | Of the six shutdowns, three were TOS itself and two were Westway. Better lines would have helped once.                                                                            |
| **A separate TOS at each site (P-11)**                             | \$1,155,000 and 40 weeks. Each copy would also hold its own booking balance, so GC-06 would still need solving.                                                                   |
| **Keep GOS at Westway and add a copy at Carrollton or in a cloud** | A site that is cut off still stops. Kiosks, logons and printers stop with it.                                                                                                     |
| **Replay the missed calls to TOS afterward**                       | About 22,100 units, over 2.5 hours. TOS drops the true time of anything older than 240 minutes, re-checks against today's data, and raises a yard job for each box already moved. |
| **Post every visit one at a time**                                 | 15,900 units, close to 2 hours at our present limit. Doubling the limit costs \$4,900 a month, which would put running cost at \$8,490 against \$5,500.                           |
| **One server a site (P-01)**                                       | One failure stops the lanes (GC-07).                                                                                                                                              |

#### 2. What runs where

(picture: Three sites each with two servers and a vote machine, connected to Westway by the present lines and, at CBT and RBT, by satellite to Carrollton and Westway.)

Figure 1. What runs where from 1 June 2026

##### At each site

CBT, RBT and WRD get the same set. The sizes are in the workbook, sheet Site sizing.

| **Part**                       | **How it is set up**                                                                                                                                                                                         | **If one server fails**                                                     |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| **Two servers (P-02)**         | One of each machine below on each server                                                                                                                                                                     | The other already runs a full set                                           |
| **Vote machine (P-04)**        | Small PC on site. Holds the deciding vote for the pair and no gate work. It must be on site: a vote kept at Westway is lost in an outage                                                                     | Site runs on. Alarm                                                         |
| **GOS 6.1**                    | Two, both working. PostgreSQL. Our license covers any number of installs                                                                                                                                     | Kiosks move to the other by themselves                                      |
| **Gate Service**               | Two, both working                                                                                                                                                                                            | Calls go to the other                                                       |
| **Site record, PostgreSQL 16** | Main and standby. A step counts as saved when both have it. Takeover by Patroni, with etcd on the two servers and the vote machine. If the standby is missing, the main carries on alone and raises an alarm | Standby takes over within 30 seconds. Kiosks show "One moment"              |
| **Logons, DNS, DHCP**          | Two full domain controllers for our domain (P-05). Kiosks and printers use these first, Westway second                                                                                                       | The other answers                                                           |
| **Printing**                   | Two print servers with the EIR and clerk queues                                                                                                                                                              | Kiosk uses the second queue                                                 |
| **Time**                       | GPS clock (P-06) feeds both domain controllers. Servers, kiosks and lane controllers take time from them                                                                                                     | If the GPS clock fails, time comes from Westway. Alarm at 1 second of drift |

Kiosks, OCR, scales and lane controllers are not changed (GC-12). Only the addresses they use for GOS, time, logon and printing change.

##### At Westway and Carrollton

| **Part**                 | **Where**                    | **How it is set up**                                                                                                                                     |
|--------------------------|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **TOS Connector**        | WWY-INT01 and 02             | Both take live calls. One at a time does the posting and the reading of changes. The lock is a row in PostgreSQL, renewed every 5 seconds, free after 15 |
| **Customs relay A**      | WWY-INT01 and 02             | One at a time, same lock method. Replaces script IF-03. Also sets the hold flag in TOS                                                                   |
| **Allotment service**    | WWY-INT01 and 02             | One at a time, same lock method                                                                                                                          |
| **RabbitMQ**             | WWY-MQ01 to 03               | Present cluster, new virtual host /gate                                                                                                                  |
| **Central record store** | PostgreSQL 16, Westway       | All visits and customs checks from all sites. Copied to Carrollton as it changes                                                                         |
| **Customs relay B**      | Carrollton, new VM CAR-RLY01 | Reads GTX endpoint B over Carrollton's own internet line. Has its own single RabbitMQ. Sites connect to it by VPN                                        |
| **Copy of records**      | Carrollton, new VM CAR-REC01 | Standby of the central record store, and nightly backups of the site records                                                                             |

There is no message broker at the sites. The waiting list in PostgreSQL does that job.

##### Lines

(picture: RBT-P, RBT-S and RBT-L all pass through cable PAS-144-07. The satellite does not.)

Figure 2. Red Bluff's three lines share one cable

The September report puts the failure of RBT-S down to its router and RBT-L down to its SIM. The carrier's own list in Attachment A shows a different cause. The cut cable carried our primary (BAF-ETH-20417), the Lone Star service under RBT-S (W-55190), and the line feeding the cellular tower RBT-L uses (HX-4417). All three came back within three minutes of each other. The October test pulled the plug at our router, so it could not have shown this. A second cellular carrier (P-09) would not fix it, because the carrier will not say what feeds its tower.

- **Satellite at RBT and CBT (P-08).** VPN to Westway and to Carrollton, always up, used every day by the customs feed from relay B.

- **Order of use to Westway:** primary, secondary, cellular, satellite. Gate traffic is small and runs well over satellite.

- **Photos never go over the satellite or cellular lines.** The photos from 8 hours at RBT would take about an hour of the whole satellite line. They wait on the OCR server, which has room for 72 hours.

- **CBT needs its satellite for a different reason.** Its fibers are separate, but CBT and RBT reach the internet only through Westway. With Westway down they would have no customs feed, and no import could leave.

- **WRD needs no satellite.** It handles no imports, and its line and its cellular backup are separate.

- **The dish must stand hurricane wind,** or be taken down before a storm and put back by site staff. Mark Ross gets the rating from the installer.

##### One broken thing at a site

| **What breaks**                      | **What happens at the lanes**                                                                    |
|--------------------------------------|--------------------------------------------------------------------------------------------------|
| **One server, or one machine on it** | Nothing stops. Up to 30 seconds of "One moment" if it held the main database                     |
| **Vote machine or GPS clock**        | Nothing stops. Alarm                                                                             |
| **One core switch**                  | Nothing stops. Present stacked pair; each server is wired to both                                |
| **OCR server**                       | Clerk keys the numbers, as WRD does today. Check digit is tested                                 |
| **One kiosk, barrier or scale**      | That lane closes. The others carry on                                                            |
| **One printer**                      | Ticket prints at the next lane or the clerk desk                                                 |
| **Satellite dish**                   | Nothing stops while any other line is up. If Westway is also down, imports go to look-up by hand |
| **Site power**                       | Present UPS and generator                                                                        |

#### 3. Which system is in charge of which data

| **Data**                                            | **In charge**                              | **Who holds a copy**            | **How the copy is kept fresh**                                                    |
|-----------------------------------------------------|--------------------------------------------|---------------------------------|-----------------------------------------------------------------------------------|
| **Customs holds**                                   | GTX feed, as recorded in the hold register | CBT and RBT registers, TOS flag | Feeds A and B at once. Heartbeat every 60 seconds                                 |
| **Truck visits made locally, and all gate times**   | Site record                                | Central record store, then TOS  | Sent as they finish                                                               |
| **Visits made live**                                | TOS, except the times                      | Site record                     | Saved at the site before each call                                                |
| **Booking quantity and balance**                    | TOS, fed by carrier EDI                    | Allotment service               | Reader, every 60 seconds. In a TOS outage, straight from EDI                      |
| **How many empties each site may release**          | Allotment service                          | Each site holds its own number  | Section 5                                                                         |
| **Container details, line release, demurrage, PIN** | TOS                                        | Site record                     | Reader, every 60 seconds                                                          |
| **Yard position, CBT and RBT**                      | YCS                                        | TOS                             | IF-05                                                                             |
| **Yard position, WRD**                              | TOS, plus local moves since                | Site record                     | Reader, then local moves on top                                                   |
| **Appointments**                                    | DockSlot                                   | TOS, then site record           | Reader. Appointments are made 1 to 5 days ahead, so today's are complete at 05:00 |
| **Cancelled TWIC cards**                            | TWIC list                                  | Readers at each site            | Nightly, unchanged                                                                |
| **EIR ticket**                                      | Site record                                | Driver's paper                  | Printed from the same fields that are posted to TOS                               |
| **Photos**                                          | OCR server, then photo store               |                                 | Unchanged                                                                         |

##### Who wins when two records disagree

| **Records**                                                                      | **Winner**                                                                                                                               | **What the code does**                                                                                                          |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| **Hold register and TOS hold flag**                                              | At the out-gate, the register decides. At the in-gate, a hold in either one stops the truck                                              | Relay A sets the TOS flag again from the register: Y if any hold is open, N if none                                             |
| **Two messages for the same container and hold code**                            | The later event_ts_utc. If equal, PLACE or SNAPSHOT beats REMOVE                                                                         | Never use the order of arrival. A late message is kept on file and changes nothing                                              |
| Same message_id seen again                                                       | The first copy                                                                                                                           | Count its sequence number, then ignore it                                                                                       |
| **Relay A and relay B**                                                          | Both. The register is the union of their messages                                                                                        | Freshness is the later of the two confirmed times                                                                               |
| **Look-up by hand and register**                                                 | If the register is fresh, a hold in either one stops the truck. If the register is not fresh, the look-up decides for that one container | Look-up is good for 28 minutes and one delivery                                                                                 |
| **Site record and TOS, gate times**                                              | Site record. It matches the EIR, and the EIR prevails under TSA 9.4                                                                      | Exception to the clerk. TOS is corrected, never the site record                                                                 |
| **Two copies of a TOS object**                                                   | Higher rowVersion                                                                                                                        | Never compare changedTs. Different servers set it                                                                               |
| **TOS copy and unposted local moves**                                            | Local moves, until TOS has them                                                                                                          | Show the TOS copy with local moves on top. Drop the local layer when the visit is DONE and the object has been read again since |
| **Site allotment and TOS booking balance**                                       | For a release, the allotment. Both must allow it when connected                                                                          | Mismatch raises an alarm (section 5)                                                                                            |
| **TOS booking and EDI change not yet in TOS**                                    | EDI change while TOS is down. TOS once its EDI queue is empty                                                                            | Drop the provisional change and work out the cap again from TOS                                                                 |
| **YCS and TOS position**                                                         | YCS                                                                                                                                      | TOS gets the current state after catch-up                                                                                       |
| **OCR and clerk**                                                                | Clerk, if the check digit is right                                                                                                       | Both values are kept                                                                                                            |
| **TOS answers "unit in yard" or "not in yard" while another site is on its own** | Neither yet                                                                                                                              | Take the truck by local rules. Hold the post until the other site has caught up (section 7)                                     |

#### 4. How messages move

(picture: Connected: kiosk asks Gate Service, which saves, calls TOS through the Connector. On its own: Gate Service decides, sends the yard job itself and queues the finished visit.)

Figure 3. One truck at the in-gate, connected and on its own

The Gate Service offers GOS the same six calls that TOS does (guide section 4.1). GOS is pointed at the Gate Service and needs no other change. This is an assumption to prove in the first week (section 13, A1).

##### A visit while connected

1.  The driver reaches the kiosk. GOS calls openVisit. The Gate Service makes the clientRef, saves the visit as OPENING, and calls TOS through the Connector.

2.  GOS asks for the checks the move needs. The Gate Service asks TOS, and also applies its own: the hold register for imports, the allotment for empties out.

3.  GOS calls postMove. The Gate Service saves, then calls TOS with effectiveTs set to the site clock. TOS raises the yard job.

4.  The ticket prints and the barrier lifts. The visit is INSIDE.

5.  At the out-gate GOS calls closeVisit. For an import the Gate Service makes the customs check first (section 5). It saves gateOutTs, lets the barrier lift, then calls TOS with that time.

effectiveTs is sent on every postMove and closeVisit, always. It must never be left out.

##### When a live call goes wrong

| **What we get**                                               | **What happens to this visit**                                                                                            |
|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **No answer in 1.5 seconds, a broken connection, or any 5xx** | Visit becomes LOCAL. The local rules finish the transaction. Nothing is sent again                                        |
| **429**                                                       | Same. The Connector also slows its other work                                                                             |
| 409 HOLD_ACTIVE                                               | Refuse. If the register shows no hold, the clerk sees "TOS and the customs feed disagree" and relay A sets the flag again |
| 409 BOOKING_EXHAUSTED                                         | Refuse. Give the allotment back. Alarm to the allotment service                                                           |
| 409 UNIT_NOT_IN_YARD or UNIT_ALREADY_IN_YARD                  | If any site is not CONNECTED: local rules, visit becomes LOCAL. Otherwise to the clerk                                    |
| 409 VISIT_CLOSED, or any 422                                  | To the clerk. No automatic second try                                                                                     |

The gateway may finish a call after we have stopped waiting. That does no harm. The visit is later posted with the same clientRef, and TOS either closes the visit it already has or tells us it has it.

##### Time allowed at the kiosk

| **Step**                                | **Connected**           | **On its own** |
|-----------------------------------------|-------------------------|----------------|
| OCR result and kiosk screen             | 0.5 s                   | 0.5 s          |
| Local checks and saving on both servers | 0.5 s                   | 0.5 s          |
| Calls to TOS, all together              | up to 4.0 s, then local | none           |
| Ticket and barrier                      | 0.5 s                   | 0.5 s          |
| **Longest wait**                        | **5.5 s**               | **1.5 s**      |
| Requirement (GC-02)                     | 6 s for 95%             | 10 s           |

The figures other than the TOS limit are targets. We were given no measured response times for TOS, so Jamal Rojas measures them in the first week. For a wait caused by a failed call, the same limits hold, so the truck in the lane when TOS fails also gets its answer in under 6 seconds. One exception: during the 3-second wait for an allotment from another site the kiosk says "Checking with the other sites".

##### Queues

RabbitMQ virtual host /gate at Westway. All queues are durable quorum queues, all messages persistent, with publisher confirms and manual acknowledgement. {S} is CBT, RBT or WRD.

[TABLE]

##### Delivery rules

- **Site to Westway.** The message is written to table outbox in the same database transaction as the step it reports. A sender publishes in siteSeq order and marks a row sent only on the broker's confirm. If no confirm in 5 seconds, it tries again after 1, 2, 4, 8, 16 and then every 30 seconds, without limit.

- **Every reader must expect repeats.** It stores eventId in the same transaction as its own change. A known eventId is acknowledged and ignored.

- **Gaps.** siteSeq has no gaps. If the Connector sees one, it waits 60 seconds, then asks the site for the missing numbers (GET /outbox?from=&to=).

- **Reading changes from TOS.** The Connector calls GET /changes once a minute per facility, 2 units a page, starting from the highest version it has stored. It does not use Harborline change notices, because they can be dropped after 15 minutes. A full GET /snapshot runs at 03:00, spread over 15 minutes.

#### 5. What each gate does with each move in each failure

**TOS down** means Westway and the lines are working. All three sites run on their own. **Westway down** takes TOS with it, and the EDI gateway and allotment service too. All three sites run on their own. **Site cut off** means one site loses all its present lines. The other two stay connected.

[TABLE]

WRD has no imports, no OCR and no yard system. Its clerk keys the number in every case, and its jobs go by radio from a list the Gate Service prints.

Section 6 says how a site changes over. The tables below give the rule for each step when a site is on its own.

###### Import pickup (IMP_OUT), CBT and RBT

| **Step**         | **TOS down**                                                                                                                                | **Westway down**                                                        | **Site cut off, satellite down too**                                                                                                     |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| **In-gate**      | Container is in our copy and in YCS. PIN matches. No line hold and no demurrage due at last reading. No customs hold, and the feed is fresh | Same. The last reading of TOS may be hours old; the clerk sees its time | Same, but the feed is not fresh. Admit only as many as look-ups can cover. Default 24 an hour per site. Others wait or rebook, no charge |
| **Yard**         | Job to YCS from the site                                                                                                                    | Same                                                                    | Same                                                                                                                                     |
| **While inside** | If a hold arrives, YCS job is stopped if not started, and the clerk is told                                                                 | Same                                                                    | When the crane finishes, the clerk is prompted to ask for the look-up                                                                    |
| **Out-gate**     | Customs check (below)                                                                                                                       | Same                                                                    | Look-up by hand, under 28 minutes old                                                                                                    |
| **Afterward**    | Historical post, one at a time                                                                                                              | Same                                                                    | Same                                                                                                                                     |

###### Export in (EXP_IN), CBT and RBT

| **Step**      | **TOS down**                                                                                                                                          | **Westway down, or site cut off with satellite down**                                                                                                                      |
|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **In-gate**   | Booking is in our copy or came from EDI. VGM is there, cut-off is not past, container is not already in the yard, check digit and size type are valid | Same from our copy. Booking not found: clerk may accept on the line's written booking confirmation. VGM not found: clerk keys it from the driver's paper. Both are flagged |
| **Yard**      | Job to YCS from the site                                                                                                                              | Same                                                                                                                                                                       |
| **Out-gate**  | Truck leaves. Time saved                                                                                                                              | Same                                                                                                                                                                       |
| **Afterward** | Batch post                                                                                                                                            | Same. Flagged visits appear on the clerk's list                                                                                                                            |

###### Empty out (MTY_OUT), CBT, RBT and WRD

| **Step**      | **TOS down**                                                                                             | **Westway down, or site cut off**                                                               |
|---------------|----------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|

… (the rest is in the original file)

## Gate\_continuity\_sizing\_and\_cost.xlsx

[Open the file](output/Gate_continuity_sizing_and_cost.xlsx) · Excel workbook, 266 KB

**Sheet: Summary**

| Gate continuity: sizing and cost |   |   |   |   |
|---|---|---|---|---|
| Every figure on this sheet is worked out from the other sheets. Change the yellow cells on Assumptions, Prices and Cost; everything else follows. |   |   |   |   |
| What it costs | One-off | Monthly |   |   |
| Orders | 273700 | 3590 |   | Detail on Cost. Prices are Mark Ross's, 9 January, held to 31 March. |
| Contingency | 41055 |   |   |   |
| Total | 314755 | 3590 |   |   |
| Budget | 340000 | 5500 |   |   |
| Left in the budget | 25245 | 1910 |   |   |
| Running cost this fiscal year, from delivery to 30 September | 23986.8 |   |   |   |
| Does it hold? | Result | Limit | Holds? | What it means |
| One-off cost within budget | 314755 | 340000 | YES | Robert's figure, contingency included |
| Monthly cost within budget | 3590 | 5500 | YES | At tier 1. Tier 2 would break it |
| Moves in the busiest 8 hours, with the new service | 3980.25 |   | sizing basis | 22 October 2025, 07:00 to 15:00, growth added |
| Minutes to bring TOS up to date | 47.8933 | 60 | YES | GC-03. Rests on TOS working a batch in 2 minutes, which must be measured |
| Units a minute on a busy connected hour | 188.583 | 270 | YES | Tier 1 less the part we leave unused |
| vCPU used if one server fails | 14 | 16 | YES | Each server carries the whole site alone, with 2 left for the host itself |
| Memory GB used if one server fails | 76 | 128 | YES | Same |
| Developer-weeks planned | 57 | 68 | YES | Four developers, February to May |
| Least days to spare on any delivery | 1 | 0 | YES | Servers for CBT and WRD arrive the day before they are needed |
| For the FY27 summer round |   |   |   |   |
| Second fiber entrance at Red Bluff (P-07) | 186000 | 2350 |   | Not needed to meet the requirements. Offered because Robert asked for a number. |
| Try it: set "Minutes TOS takes to work one batch" to 4 on Assumptions and watch the catch-up line turn to NO. |   |   |   |   |

**Sheet: Assumptions**

| Assumptions you can change |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs. "Given" comes from a document in the folder. "Assumed" is my judgment and needs the named person to confirm it. |   |   |   |   |
| Traffic |   |   |   |   |
| Assumption | Value | Unit | Where it comes from | Status |
| Growth in full containers at RBT, imports and exports | 0.35 | % | Kelly Foster, 9 January email | Given |
| Growth in empties at RBT, out and in | 0.2 | % | Kelly Foster, 9 January email | Given |
| Growth at CBT and WRD | 0 | % | Kelly Foster: CBT and the depot do not change | Given |
| Length of outage to size for | 8 | hours | GC-01, GC-10. The rolling window on Hourly data is fixed at 8 hours, so change this only to scale the traffic | Given |
| Money |   |   |   |   |
| Assumption | Value | Unit | Where it comes from | Status |
| Budget, one-off | 340000 | \$ | Robert Evans, 9 January email. Includes contingency | Given |
| Budget, new running cost | 5500 | \$ a month | Robert Evans, 9 January email | Given |
| Contingency on one-off cost | 0.15 | % | My judgment. Covers racking, cabling, masts and a second visit from the YCS vendor | Assumed, Emeka |
| Date orders go out | 2026-02-02 | date | Emeka Black, 12 January email | Given |
| End of this fiscal year | 2026-09-30 | date | Robert Evans, 9 January email | Given |
| Harborline TOS limits and call costs |   |   |   |   |
| Assumption | Value | Unit | Where it comes from | Status |
| Allowance, tier 1 | 300 | units/min | Integration Guide s.2 | Given |
| Allowance, tier 2 (not bought) | 600 | units/min | Integration Guide s.2 | Given |
| Share of the allowance we leave unused | 0.1 | % | Keeps us clear of refused calls (HTTP 429) | Assumed |
| One visit by historical posting | 4 | units | Integration Guide s.5 | Given |
| One batch request | 10 | units | Integration Guide s.6 | Given |
| Visits in one batch | 50 | visits | Integration Guide s.6 | Given |
| Batches worked at the same time | 4 | batches | Integration Guide s.6 | Given |
| Minutes TOS takes to work one batch | 2 | minutes | The guide does not say. Must be measured before 9 March | Assumed, Jamal Rojas |
| Look-ups for the result of each batch | 3 | units | GET /batches/{id}, 1 unit each: first at 60 s, then every 30 s | Assumed |
| Extra batches, because moves of one container must go in order | 0.15 | % | On 22 October 47 containers moved more than once in the 8 hours | Assumed |
| Live calls for a full container move | 6 | units | Integration Guide s.4.2 | Given |
| Live calls for an empty move | 5 | units | Integration Guide s.4.2 | Given |
| Minutes TOS must answer steadily before we start | 2 | minutes | Design setting. 8 good checks, 15 seconds apart | Design |
| Time allowed to bring TOS up to date | 60 | minutes | GC-03 | Given |
| Other systems using TOS, weekday daytime |   |   |   |   |
| Assumption | Value | Unit | Where it comes from | Status |
| IF-03 customs holds | 1 | units/min | Systems workbook, Interfaces | Given |
| IF-05 yard position updates | 54 | units/min | Systems workbook. Held to this rate during catch-up | Given |
| IF-06 BillRight | 8 | units/min | Systems workbook | Given |
| IF-09 DockSlot | 22 | units/min | Systems workbook | Given |
| IF-10 EDI gateway | 17 | units/min | Systems workbook. Held to this rate during catch-up | Given |
| IF-12 customer portal | 19 | units/min | Systems workbook. Paused during catch-up, portal shows last known data | Given |
| IF-14 reporting database | 7 | units/min | Systems workbook. Paused during catch-up | Given |
| Pause the portal and reporting pulls during catch-up? (1 = yes) | 1 | 1 or 0 | Design rule | Design |
| New: our own reading of changes and health checks | 10 | units/min | 3 facilities x 2 units a minute, plus 4 checks a minute | Design |
| Sites and look-ups |   |   |   |   |
| Assumption | Value | Unit | Where it comes from | Status |
| Minutes for one customs look-up by hand | 4 | minutes | TC-014 s.4 | Given |
| People licensed to look up on one shift | 2 | people | TC-014 s.4. I read it as two people for CBT and RBT together | Assumed, Anita Marshall |
| Photos per truck (8 at about 420 KB) | 3360 | KB | Systems workbook, S-12 | Given |
| Satellite upload speed | 15 | Mbps | Prices, P-08 | Given |
| Space for one visit in the site record, with its messages | 30 | KB | Visit, checks, messages and index. High on purpose | Assumed |
| Space for the local copy of TOS data at one site | 2000 | MB | 12,000 containers at RBT or CBT plus bookings and appointments | Assumed |
| Days of visits kept on the site servers | 60 | days | Longer than the 30 days TOS compares clientRef | Design |

**Sheet: Cost**

| What we buy, what it costs and when it arrives |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prices look up from the Prices sheet. Change a quantity or an order date here. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. What we buy |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Item | Where | Qty | One-off each | Monthly each | One-off total | Monthly total | Order date | Lead, weeks | Arrives | Running cost starts | Cost to FY end | Why we need it |
| P-02 | Edge cluster, two nodes | CBT, RBT, WRD | 3 | 44000 | 480 | 132000 | 1440 | 2026-02-02 | 9 | 2026-04-06 | 2026-04-06 | 8426.96 | Two servers a site, so one can fail (GC-07) |
| P-04 | Mini host | CBT, RBT, WRD | 3 | 2100 | 0 | 6300 | 0 | 2026-02-02 | 2 | 2026-02-16 | 2026-02-16 | 0 | Deciding vote on site. P-02 says the customer supplies it. If it sat at Westway, an outage would remove it |
| P-05 | Windows Server and CAL pack for site infrastructure roles | CBT, RBT, WRD | 3 | 3200 | 90 | 9600 | 270 | 2026-02-02 | 1 | 2026-02-09 | 2026-02-09 | 2077.15 | Logon, names, addresses and printing on site. All of these failed at RBT on 18 September |
| P-06 | GPS time server | CBT, RBT, WRD | 3 | 2900 | 0 | 8700 | 0 | 2026-02-02 | 3 | 2026-02-23 | 2026-02-23 | 0 | Right time on every record without Westway (GC-04) |
| P-08 | Satellite internet, business | CBT, RBT | 2 | 6800 | 540 | 13600 | 1080 | 2026-02-02 | 3 | 2026-02-23 | 2026-02-23 | 7811.51 | The only way out of RBT not in the Red Bluff Rd cable, and the customs feed path when Westway is down |
| P-10 | GTX second delivery endpoint | GTX account | 1 | 3500 | 650 | 3500 | 650 | 2026-02-02 | 4 | 2026-03-02 | 2026-03-02 | 4551.78 | Second copy of the customs feed, delivered to Carrollton |
| P-16 | Host at Carrollton | Carrollton | 1 | 0 | 150 | 0 | 150 | 2026-02-02 | 2 | 2026-02-16 | 2026-02-16 | 1119.45 | Runs the second customs relay and the record copy |
| P-13 | Harborline historical posting role | TOS tenant | 1 | 12000 | 0 | 12000 | 0 | 2026-02-02 | 3 | 2026-02-23 | 2026-02-23 | 0 | Permission to post past moves with their true times. Without it GC-03 and GC-04 cannot be met |
| P-14 | YCS upgrade 4.8 to 5.2 | RBT | 1 | 88000 | 0 | 88000 | 0 | 2026-02-02 | 10 | 2026-04-13 | 2026-04-13 | 0 | YCS 4.8 cannot take jobs from a local system. 5.2 can (GC-09) |
|   | Total to order |   |   |   |   | 273700 | 3590 |   |   |   |   | 23986.8 |   |
| 2. Against the budget |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | One-off | Monthly |   |   |   |   |   |   |
|   | Orders |   |   |   |   | 273700 | 3590 |   |   |   |   |   |   |
|   | Contingency |   |   |   |   | 41055 | 0 |   |   |   |   |   |   |
|   | Total we ask for |   |   |   |   | 314755 | 3590 |   |   |   |   |   |   |
|   | Budget |   |   |   |   | 340000 | 5500 |   |   |   |   |   |   |
|   | Left in the budget |   |   |   |   | 25245 | 1910 |   |   |   |   |   |   |
| 3. By fiscal year |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | One-off | Running |   |   |   |   |   |   |
|   | This year, to 30 September 2026 |   |   |   |   | 314755 | 23986.8 |   |   |   |   |   |   |
|   | FY27, full year |   |   |   |   | 0 | 43080 |   |   |   |   |   |   |
|   | Staff time is not charged to the project (Robert Evans). Harborline tier 2 would add \$4,900 a month and is not needed. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Dates**

| Do the lead times fit the freezes? |   |   |   |   |   |
|---|---|---|---|---|---|
| Latest safe order date = date needed less the supplier lead time. |   |   |   |   |   |
| Item | Ordered | Arrives | Needed by | Days to spare | What it is needed for and what happens if it is late |
| P-13  Harborline historical posting role | 2026-02-02 | 2026-02-23 | 2026-03-06 | 11 | Harborline will not grant roles from 9 March to 17 April. Miss this and the role comes after 17 April, too late to test properly. |
| P-08  Satellite at CBT and RBT | 2026-02-02 | 2026-02-23 | 2026-04-03 | 39 | RBT is closed to changes from 6 to 26 April. Fitted in March, it protects RBT before the first vessel on 13 April. |
| P-10  Second customs endpoint | 2026-02-02 | 2026-03-02 | 2026-03-17 | 15 | Customs check goes live at RBT on 17 March and needs both feeds. |
| P-16  Host at Carrollton | 2026-02-02 | 2026-02-16 | 2026-03-02 | 14 | Must be ready when the second endpoint is. |
| P-06  GPS time servers | 2026-02-02 | 2026-02-23 | 2026-04-03 | 39 | Fitted at RBT before the closed period. |
| P-05  Windows pack | 2026-02-02 | 2026-02-09 | 2026-04-07 | 57 | Goes on the site servers. |
| P-04  Vote machine | 2026-02-02 | 2026-02-16 | 2026-04-07 | 50 | Goes in with the site servers. |
| P-02  Site servers, CBT and WRD | 2026-02-02 | 2026-04-06 | 2026-04-07 | 1 | No slack. Each week late moves WRD and CBT a week; three weeks late uses up the reserve. |
| P-02  Site servers, RBT | 2026-02-02 | 2026-04-06 | 2026-04-27 | 21 | First working day after the closed period at RBT. |
| P-14  YCS upgrade at RBT, first weekend | 2026-02-02 | 2026-04-13 | 2026-05-01 | 18 | 10 weeks from 2 February falls inside the closed period, so the weekends are 1 to 3 May and 8 to 10 May. |
| Fixed dates |   |   |   |   |   |
| Event | From | To |   |   | Source |
| Steering committee | 2026-01-27 |   |   |   | Emeka Black |
| Harborline freeze | 2026-03-09 | 2026-04-17 |   |   | Jamal Rojas. No change to roles, tiers or settings |
| TOS goes to 7.5 | 2026-03-21 | 2026-03-22 |   |   | Jamal Rojas |
| No changes on RBT systems | 2026-04-06 | 2026-04-26 |   |   | Kelly Foster |
| First Mediterranean vessel at RBT | 2026-04-13 |   |   |   | Kelly Foster |
| Prices held until | 2026-03-31 |   |   |   | Mark Ross |
| Memorial Day | 2026-05-25 |   |   |   | No practice that week except the spare day |
| In service at all three sites | 2026-06-01 |   |   |   | GC-11 |

**Sheet: Busiest 8 hours**

| Busiest 8 hours in a row, three sites together |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Taken from the hourly counts for July to December 2025, with the new service added at Red Bluff. |   |   |   |   |   |   |
| Which 8 hours |   |   |   |   |   |   |
|   | As counted | With new service |   |   |   |   |
| Most moves in 8 hours in a row | 3602 | 3980.25 |   |   |   | GC-10 can be read two ways. Counted as it was, 11 December is the busiest. Once the Red Bluff growth is added, 22 October is busier, because more of its trucks were at Red Bluff. I size for the larger one, which covers both. |
| Row on Hourly data | 1394 | 967 |   |   |   |   |
| Date | 2025-12-11 | 2025-10-22 |   |   |   |   |
| First hour | 7 | 7 |   |   |   |   |
| The same hours with the new service | 3899.9 | 3980.25 |   |   |   |   |
| Moves in those 8 hours, with the new service (used for all sizing) |   |   |   |   |   |   |
| Site | IMP\_OUT | EXP\_IN | MTY\_OUT | MTY\_IN | Total |   |
| CBT | 532 | 381 | 223 | 249 | 1385 |   |
| RBT | 769.5 | 541.35 | 276 | 344.4 | 1931.25 |   |
| WRD | 0 | 0 | 344 | 320 | 664 |   |
| All sites | 1301.5 | 922.35 | 843 | 913.4 | 3980.25 |   |
| The same 8 hours as counted in 2025 |   |   |   |   |   |   |
| Site | IMP\_OUT | EXP\_IN | MTY\_OUT | MTY\_IN | Total |   |
| CBT | 532 | 381 | 223 | 249 | 1385 |   |
| RBT | 570 | 401 | 230 | 287 | 1488 |   |
| WRD | 0 | 0 | 344 | 320 | 664 |   |
| All sites | 1102 | 782 | 797 | 856 | 3537 |   |
| Busiest single hour, with the new service |   |   |   |   |   |   |
| All sites, moves in the hour | 546.4 | 968 | 2025-10-22 | 8 |   | This is the traffic the gates must carry while TOS is being brought up to date. |
| Moves in that hour | IMP\_OUT | EXP\_IN | MTY\_OUT | MTY\_IN | Total |   |
| All sites | 180.7 | 122.3 | 113.8 | 129.6 | 546.4 |   |
| RBT, busiest hour of any day | 110.7 | 79.65 | 46.8 | 51.6 | by type, not all in one hour |   |

**Sheet: Catch-up**

| Bringing TOS up to date within 60 minutes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Harborline meters our calls in units. This sheet checks that the backlog fits in what is left. |   |   |   |   |   |   |   |
| 1. What is left for catching up, units a minute |   |   |   |   |   |   |   |
| Allowance | 300 |   |   |   |   |   |   |
| Kept unused | -30 |   |   |   |   |   |   |
| Systems that keep running (IF-03, 05, 06, 09, 10) | -102 |   |   |   |   |   |   |
| Portal and reporting, if not paused | 0 |   |   |   |   |   |   |
| Our reading of changes and health checks | -10 |   |   |   |   |   |   |
| Left for posting visits | 158 |   |   |   |   |   |   |
| Taken by trucks leaving during the hour (they stay on local running) | -19.8467 |   |   |   |   |   | Imports at 4 units each; everything else in one batch per site every 5 minutes. |
| Left for the backlog | 138.153 |   |   |   |   |   |   |
| 2. The backlog |   |   |   |   |   |   |   |
|   | CBT | RBT | WRD | Total |   |   |   |
| Import pickups, posted one at a time | 532 | 769.5 | 0 | 1301.5 |   |   |   |
| Exports and empties, posted in batches | 853 | 1161.75 | 664 | 2678.75 |   |   |   |
| Batches needed | 18 | 24 | 14 | 56 |   |   |   |
| Batches, allowing for moves that must go in order | 21 | 28 | 17 | 66 |   |   |   |
| Units: imports | 2128 | 3078 | 0 | 5206 |   |   |   |
| Units: batches and their look-ups | 273 | 364 | 221 | 858 |   |   |   |
| Units: total | 2401 | 3442 | 221 | 6064 |   |   |   |
| 3. How long it takes |   |   |   |   |   |   |   |
| Minutes of steady answers before we start | 2 |   |   |   |   |   |   |
| Minutes to post, limited by units | 43.8933 |   |   |   |   |   |   |
| Minutes to post, limited by how fast TOS works batches | 34 |   |   |   |   |   |   |
| Last batch finishing | 2 |   |   |   |   |   |   |
| Minutes from TOS coming back to TOS up to date | 47.8933 |   |   |   |   |   | A run of the actual moves of 22 October, with the Red Bluff growth added, finished at about 40 minutes. This sheet counts every truck admitted in the 8 hours, so it is the more careful figure. |
| Inside the 60 minutes? | YES |   |   |   |   |   |   |
| Minutes to spare | 12.1067 |   |   |   |   |   |   |
| Slowest batch time that still fits, minutes | 3.2222 |   |   |   |   |   | If Harborline takes longer than this to work a batch, the plan fails. This is the first thing to measure. |
| 4. Why this way of posting and not another |   |   |   |   |   |   |   |
| Way of posting | Units | Minutes, tier 1 | Minutes, tier 2 | Added \$ a month for tier 2 | Times kept? | Fits 60 min on tier 1? | Verdict |
| Replay the live calls (guide s.4) | 22125.1 | 162.149 | 56.2078 | 4900 | Only the last 4 hours | No | Rejected. Moves older than 240 minutes lose their time, and each replay raises a yard job for a box already moved. |
| Historical posting for every visit (guide s.5) | 15921 | 117.242 | 41.0074 | 4900 | Yes | No | Rejected. Too slow on tier 1. Tier 2 fits the hour but breaks the monthly budget. |
| Chosen: historical for imports, batches for the rest | 6064 | 47.8933 | 38 | 4900 | Yes | Yes | Chosen. |
| 5. Minute by minute (what the recovery screen should show on the worst day) |   |   |   |   |   |   |   |
| Minutes after TOS is back | Units left, batches | Units left, imports | Units left, all | Visits still to post (about) |   |   |   |
| 0 | 858 | 5206 | 6064 | 3980 |   |   |   |
| 5 | 782.294 | 4867.25 | 5649.54 | 3659 |   |   |   |
| 10 | 656.118 | 4302.66 | 4958.77 | 3124 |   |   |   |
| 15 | 529.941 | 3738.07 | 4268.01 | 2589 |   |   |   |
| 20 | 403.765 | 3173.48 | 3577.24 | 2054 |   |   |   |
| 25 | 277.588 | 2608.89 | 2886.47 | 1519 |   |   |   |
| 30 | 151.412 | 2044.29 | 2195.71 | 984 |   |   |   |
| 35 | 25.2353 | 1479.7 | 1504.94 | 449 |   |   |   |
| 40 | 0 | 814.173 | 814.173 | 204 |   |   |   |
| 45 | 0 | 123.407 | 123.407 | 31 |   |   |   |
| 50 | 0 | 0 | 0 | 0 |   |   |   |
| 55 | 0 | 0 | 0 | 0 |   |   |   |
| 60 | 0 | 0 | 0 | 0 |   |   |   |

(1 chart on this sheet)

**Sheet: Connected day**

| TOS units used on a normal busy hour |   |   |   |   |
|---|---|---|---|---|
| Checks that tier 1 (300 units a minute) is enough when the gates are connected. |   |   |   |   |
| Busiest hour with the new service | Moves in the hour | Units each | Units a minute |   |
| IMP\_OUT | 180.7 | 6 | 18.07 |   |
| EXP\_IN | 122.3 | 6 | 12.23 |   |
| MTY\_OUT | 113.8 | 5 | 9.4833 |   |
| MTY\_IN | 129.6 | 5 | 10.8 |   |
| Gates | 546.4 |   | 50.5833 |   |
| All other systems (IF-03 to IF-14) |   |   | 128 |   |
| Our reading of changes and health checks |   |   | 10 |   |
| Total, units a minute |   |   | 188.583 | This is the average over the busiest hour. Short peaks are handled by the units counter in the TOS Connector, which lets live gate calls go first. |
| Allowance, tier 1 |   |   | 300 |   |
| Share of the allowance used |   |   | 0.6286 |   |
| Enough? |   |   | YES |   |

**Sheet: Site sizing**

| Servers, storage, satellite and look-ups by hand |   |   |   |   |   |
|---|---|---|---|---|---|
| 1. Each server at a site (two per site; each one alone can carry the site) |   |   |   |   |   |
| Virtual machine, one on each server | vCPU | Memory GB | Disk GB | Windows license | What it does |
| GOS (GateHouse 6.1), both active | 4 | 16 | 120 | 1 | Kiosk screens, clerk desks, lane logic, EIR ticket |
| Gate Service, both active | 3 | 16 | 80 | 0 | Our Java service. Decisions, record of visits, messages |
| PostgreSQL 16, main and standby | 4 | 32 | 500 | 0 | Site record and GOS database |
| Site logon and network (AD, DNS, DHCP, time) | 2 | 8 | 80 | 1 | Logons, names, addresses, clock |
| Print queues | 1 | 4 | 80 | 1 | EIR and clerk printers |
| Total on one server | 14 | 76 | 860 | 3 |   |
| What one server has (P-02) | 16 | 128 |   | 3 | Windows pack P-05 covers 6 machines a site, so 3 on each server. Disk size of P-02 is not in the price list; ask for 2 TB usable. |
| Fits on one server alone? | YES | YES |   | YES | A third small machine (P-04) holds only the deciding vote. No gate work runs on it. |
| 2. Site record |   |   |   |   |   |
|   | CBT | RBT | WRD |   |   |
| Visits in the 8 hours | 1385 | 1931.25 | 664 |   |   |
| Average visits on a day open, with growth | 1479.34 | 1478.86 | 682.649 |   |   |
| Visits kept | 88760.3 | 88731.9 | 40959 |   |   |
| Disk for visits, GB | 2.5395 | 2.5386 | 1.1718 |   |   |
| Disk with the local copy of TOS data, GB | 4.4926 | 4.4918 | 3.125 |   | Far below the 500 GB given. Photos stay on the OCR server, which has room for 72 hours. |
| 3. Photos and the satellite line |   |   |   |   |   |
| Photos from the 8 hours, GB | 4.438 | 6.1884 |   |   | Photos would fill the satellite line for most of an hour or more, so they wait on the OCR server until a fiber line is back. |
| Hours to send them by satellite, whole line | 0.6733 | 0.9388 |   |   |   |
| 4. Customs look-ups by hand |   |   |   |   |   |
| Look-ups an hour, all licensed people | 30 |   |   |   |   |
| Import pickups an hour in the busiest 8 hours, CBT and RBT | 162.688 |   |   |   |   |
| Share that look-ups by hand could cover | 0.1844 |   |   |   | This is why the customs feed has to reach CBT and RBT without passing through Westway. Look-ups by hand are the last resort, not the plan. |
| RBT alone: import pickups an hour | 96.1875 |   |   |   |   |
| RBT alone: share covered if everyone works on RBT | 0.3119 |   |   |   |   |

**Sheet: Developer effort**

| Developer effort, February to May |   |   |   |   |
|---|---|---|---|---|
| Developer-weeks are my estimate for Dylan to check. |   |   |   |   |
| No. | Work package | Developer-weeks | Finished by | Notes |
| 1 | TOS stand-in and test rig, loaded with the sample week | 3 | 2026-02-20 | Harborline gives one production tenant, so most testing runs against our own stand-in |
| 2 | Customs: hold register, two relays, out-gate check | 8 | 2026-03-17 | Live at CBT 10 March and RBT 17 March, on the present GOS servers |
| 3 | Gate Service: visit record, local decisions, ways of running | 13 | 2026-04-10 | Largest piece. Two developers throughout |
| 4 | TOS Connector: live calls, units counter, posting, reading changes | 9 | 2026-04-10 | Tested against real TOS before 9 March and again after 23 March |
| 5 | Booking allotments | 5 | 2026-04-17 | Central service and site side |
| 6 | Supervisor screen, clerk screens for look-ups and exceptions | 4 | 2026-04-17 | Plain web pages on the clerk desks |
| 7 | Yard jobs to YCS | 3 | 2026-04-24 | CBT first; RBT after the upgrade |
| 8 | Checking totals, alarms, record archive | 4 | 2026-04-24 |   |
| 9 | Shadow running, practices, fixes, runbooks | 8 | 2026-05-29 |   |
|   | Total needed | 57 |   |   |
|   | Developers | 4 |   | Dylan Tucker, 8 January email |
|   | Weeks, 2 February to 29 May | 17 |   |   |
|   | Developer-weeks available | 68 |   |   |
|   | Left for leave, sickness and surprises | 11 |   |   |
|   | Share of time planned | 0.8382 |   |   |

**Sheet: Prices**

| Prices and lead times |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied from prices\_and\_lead\_times\_2026-01-09.xlsx (Mark Ross, 9 January 2026, held to 31 March 2026). Prices include tax and installation. |   |   |   |   |   |   |   |
| Ref | Item | What you get | Unit | One-off \$ | Monthly \$ | Lead time, weeks | Notes |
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

**Sheet: Not bought**

| What we looked at and did not buy |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Same price list. The FY27 line is the number Robert asked for. |   |   |   |   |   |   |   |
| Ref | Item | Qty | One-off total | Monthly total | Lead, weeks | Arrives | Why not |
| P-07 | RBT second fiber entrance | 1 | 186000 | 2350 | 28 | 2026-08-17 | FY27 candidate. Good to have, but it arrives in August at the earliest and takes more than half the budget. The satellite gives RBT its own way out now. Number for the summer round: the one-off and monthly figures on this line. |
| P-01 | Edge server, single | 3 | 58500 | 720 | 7 | 2026-03-23 | One server. If it breaks, the lanes stop (GC-07). |
| P-03 | Edge cluster, three nodes | 3 | 205500 | 2070 | 9 | 2026-04-06 | Three servers a site do what two servers and the small vote machine do, for more money. |
| P-09 | Second cellular carrier | 2 | 4800 | 360 | 2 | 2026-02-16 | The carrier will not say who feeds its tower. At RBT that is the same fault that took all three lines in September. It is the fallback if a satellite dish cannot be sited. |
| P-11 | Harborline Site Autonomy | 3 | 1155000 | 15600 | 40 | 2026-11-09 | A separate TOS at each site. Over three times the whole budget, and 40 weeks. |
| P-12 | Harborline throughput tier 2 | 1 | 0 | 4900 | 4 | 2026-03-02 | Not needed with batch posting. Alone it would use nearly all the monthly budget. |
| P-15 | Cloud hosting, small | 1 | 0 | 780 | 1 | 2026-02-09 | Carrollton does the same job for less, on servers we already run. |
| P-17 | Extra UPS battery | 3 | 12300 | 0 | 6 | 2026-03-16 | All three comms rooms have UPS and a generator tested monthly. |

**Sheet: Sample week**

| What the sample week shows (20 to 25 October 2025) |   |   |   |   |
|---|---|---|---|---|
| Counts worked out from the gate moves file and the booking list. These are results, not formulas. |   |   |   |   |
| Empties: what happens to bookings if sites are cut off from each other for 8 hours (07:00 to 15:00) | Empty pickups asked for | Released over booking, no split | Trucks turned away that need not be, split by appointments | Split three equal ways: turned away that need not be |
| Mon 20 October | 714 | 1 | 1 | 146 |
| Tue 21 October | 702 | 7 | 6 | 148 |
| Wed 22 October | 806 | 4 | 1 | 190 |
| Thu 23 October | 734 | 2 | 4 | 199 |
| Fri 24 October | 747 | 2 | 6 | 167 |
| "No split" means each site releases against its own full copy of the booking. Splitting by that day's appointments stops every over-release and turns away 1 to 6 extra trucks in 8 hours. |   |   |   |   |
| Other facts used in the design | Value |   |   |   |
| Completed moves, 20 to 25 October | 20839 |   |   |   |
| Agrees with the hourly counts for the same days? (difference) | 0 |   |   |   |
| Minutes an import truck is inside, average | 54.2 |   |   |   |
| Share of import trucks inside for more than 30 minutes | 0.967 |   |   |   |
| Containers moving more than once in the 8 hours, Wed 22 October | 47 |   |   |   |
| Containers moving more than once in the 8 hours, Mon 20 October | 211 |   |   |   |
| Same-day repeat containers whose moves were at different sites, whole week | 111 |   |   |   |
| Trucks inside at 07:00 on Wed 22 October | 213 |   |   |   |
| Trucks still inside 60 minutes after an outage ending 15:00 on 22 October, with growth | 14 |   |   |   |
| Customs messages in the feed, repeats included | 1984 |   |   |   |
| Repeats of a message already sent | 37 |   |   |   |
| Customs messages handed over more than 5 minutes after the agency acted | 4 |   |   |   |

… (1 more sheets in the original file: Hourly data)

## RESTRICTED\_for\_Anita\_Marshall\_TC-014\_section\_6.docx

[Open the file](output/RESTRICTED_for_Anita_Marshall_TC-014_section_6.docx) · Word document, 38 KB

**Possible deliveries against a customs hold, 20 to 25 October 2025**

**For Anita Marshall, Trade Compliance Manager, only. Sent under TC-014 section 6. Please do not forward.**

While working on the gate design, I compared the gate moves for this week with the customs feed for the same week. 16 of the 6,197 import deliveries left while the feed file shows a hold open. For 14 of them, our mailbox had the hold before the truck left. For the other 2, GTX passed the hold on after the truck had gone.

These are suspected cases, worked out from two files. I have not checked them against TOS, the government portal or the agencies, and I have told no one outside the company. The container numbers in both files fail the standard check digit test, so I think they were masked. The visit numbers should still find the trucks.

| **Visit**     | **Site** | **Container** | **Truck in** | **Truck out (delivery)** | **Hold open** | **Agency placed it** | **We received it** | **Agency removed it** | **Cause** |
|---------------|----------|---------------|--------------|--------------------------|---------------|----------------------|--------------------|-----------------------|-----------|
| C251020-00365 | CBT      | OMQU5614592   | 20 Oct 08:20 | 20 Oct 09:21             | FDA           | 20 Oct 09:01         | 20 Oct 09:02       | not in file           | A         |
| R251020-00411 | RBT      | SZWU4513302   | 20 Oct 09:19 | 20 Oct 09:53             | CBP-NII       | 18 Oct 20:14         | 19 Oct 19:00       | not in file           | C         |
| R251021-01365 | RBT      | SZWU2095651   | 21 Oct 06:34 | 21 Oct 07:54             | CBP-NII       | 21 Oct 07:44         | 21 Oct 08:08       | not in file           | E         |
| R251021-02640 | RBT      | ATQU2082685   | 21 Oct 16:14 | 21 Oct 16:46             | CBP-DOC       | 21 Oct 12:40         | 21 Oct 12:41       | not in file           | D         |
| R251021-02654 | RBT      | KSJU3081444   | 21 Oct 16:23 | 21 Oct 17:07             | CBP-NII       | 21 Oct 16:09         | 21 Oct 16:09       | 22 Oct 23:23          | B         |
| C251021-03446 | CBT      | KSJU6398392   | 21 Oct 16:24 | 21 Oct 17:17             | CBP-NII       | 21 Oct 16:53         | 21 Oct 16:53       | not in file           | A         |
| C251022-03883 | CBT      | NVPU9313285   | 22 Oct 08:21 | 22 Oct 09:10             | CBP-DOC       | 22 Oct 08:08         | 22 Oct 08:09       | 23 Oct 18:45          | B         |
| C251022-04483 | CBT      | SZWU8546900   | 22 Oct 11:42 | 22 Oct 12:41             | CBP-NII       | 21 Oct 02:19         | 21 Oct 02:20       | not in file           | C         |
| R251022-03852 | RBT      | NVPU4652856   | 22 Oct 12:14 | 22 Oct 13:11             | CBP-NII       | 22 Oct 12:46         | 22 Oct 12:46       | not in file           | A         |
| R251022-04054 | RBT      | HVRU5188951   | 22 Oct 13:20 | 22 Oct 14:10             | AGR           | 22 Oct 13:37         | 22 Oct 13:37       | not in file           | A         |
| C251023-06364 | CBT      | NVPU7532577   | 23 Oct 12:54 | 23 Oct 13:50             | FDA           | 23 Oct 13:14         | 23 Oct 13:14       | not in file           | A         |
| C251023-06711 | CBT      | HVLU8732359   | 23 Oct 15:07 | 23 Oct 15:36             | CBP-DOC       | 23 Oct 11:29         | 23 Oct 11:29       | not in file           | D         |
| R251023-05830 | RBT      | HVLU4048137   | 23 Oct 15:19 | 23 Oct 16:23             | CBP-NII       | 22 Oct 16:39         | 22 Oct 16:41       | not in file           | C         |
| R251024-06333 | RBT      | NVKU2103958   | 24 Oct 08:53 | 24 Oct 09:47             | AGR           | 24 Oct 08:44         | 24 Oct 08:45       | not in file           | B         |
| R251024-06461 | RBT      | ATQU8087811   | 24 Oct 09:50 | 24 Oct 10:34             | CBP-NII       | 24 Oct 10:23         | 24 Oct 10:46       | not in file           | E         |
| C251024-07575 | CBT      | HVLU6125551   | 24 Oct 10:11 | 24 Oct 11:34             | CBP-NII       | 23 Oct 13:30         | 23 Oct 13:30       | not in file           | C         |

All times are local. "Not in file" means the feed file, which ends on 25 October, shows no removal.

**Causes**

> **A** (5) The hold came while the truck was inside. The out-gate does not check holds.
>
> **B** (3) The hold reached us a few minutes before the truck came in, but script IF-03 reads the mailbox only every half hour.
>
> **C** (4) The container had two holds. When one was removed, the script cleared the flag for both.
>
> **D** (2) An older removal arrived late, after a newer hold. The script went by order of arrival and cleared the flag.
>
> **E** (2) GTX passed the hold on 23 or 24 minutes after it was placed. The truck had already left.

**For you to decide**

- What is reported, and to whom.

- Whether to check other weeks. The same script and the same out-gate rule were in use before and after this one, so there are likely to be more. Please ask Dylan Tucker to keep the IF-03 logs and mailbox history, and Jamal Rojas to keep the TOS visit records.

- Whether the out-gates need a check by hand until the new one is live (planned for CBT on 10 March and RBT on 17 March). Dylan can correct causes B, C and D in the present script sooner. That does not fix A.

The design document says only that the present script and out-gate have these faults. It does not mention these deliveries.
