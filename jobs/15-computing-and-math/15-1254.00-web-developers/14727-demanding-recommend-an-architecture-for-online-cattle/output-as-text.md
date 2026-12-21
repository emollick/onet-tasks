# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Online\_Bidding\_Recommendation.docx

[Open the file](output/Online_Bidding_Recommendation.docx) · Word document, 258 KB

**To:** the Management Committee, Maumelle Ridge Livestock Video Auction, LLC, for the meeting of April 30, 2026  
**Through:** Michelle Carpenter, Director of Operations  
**From:** Raul Goldberg, Web Developer  
**Date:** April 24, 2026

#### 1. Recommendation

Online buyers and consignors press the button too late because they **hear Mr. Stephens about 21 seconds late**. A faster button or a bigger server does not cure that. The voice has to reach them sooner. I recommend that we adopt these three parts together.

| **Part**       | **What we should adopt**                                                                                         | **What it does**                                                                                                         |
|----------------|------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| Video delivery | **Crosstie Live, Business plan**, for logged-in buyers and consignors. The public keeps today's Bluestem stream. | Voice and picture arrive less than one second behind the auction block, even in offices with strict firewalls.           |
| Bid channel    | **Tidewire, Team plan**, for logged-in buyers, consignors and the clerk                                          | Sends each bid to the clerk and each price to the buyer at once. Today every page has to ask for news every two seconds. |
| Hosting        | **Two servers at Big Rock** with the standby database, plan DB-S                                                 | If one machine fails the other carries on, and no accepted bid is lost.                                                  |

**Cost:** \$84,496 over 36 months by the Committee's method, which is \$5,504 under the \$90,000 limit.

**Dates:** the video and the bid channel go live at the sale of June 18, nearly three weeks before the Summer Classic. **The two servers cannot be ready for the Classic.** They go live at the sale of September 3. I tested 134 combinations, and none meets every condition by July 8.

Table 1. The recommendation against the conditions

| **Condition of April 8**                                        | **Result**                                                               |
|-----------------------------------------------------------------|--------------------------------------------------------------------------|
| \(a\) Response: in time on 95% of lots                          | Met. 98% of lots on an ordinary connection, 96% behind a strict firewall |
| \(b\) Continuity: no stop over 60 seconds, no accepted bid lost | Met from September 3. **Not met at the Summer Classic**                  |
| \(c\) In service for July 8 to 10                               | Video and bid channel: yes. Two servers: **no**                          |
| \(d\) Cost: \$90,000 over 36 months                             | Met. \$84,496                                                            |
| \(e\) Pace of sale unchanged                                    | Met. Nothing is asked of the auctioneer                                  |
| \(f\) Ordinary browser, nothing to install                      | Met                                                                      |
| \(g\) Records stay ours                                         | Met, once Crosstie and Tidewire confirm it in writing (decision 5)       |

#### 2. What the Committee is asked to decide or accept

1.  **Adopt the arrangement** at \$84,496. A further \$1,888 falls outside the comparison: two months of the new services before July 1, hired servers for tests, and the old server kept to the end of September.

2.  **Accept that condition (b) is not met until September 3.** The Classic and the sales of July 23, August 6 and August 20 will run on the present single server. If it breaks, online bidding stops until it is restored, and bidding goes on by phone and in the ring. For the Classic I will have a hired spare copy ready to switch to by hand. That shortens a stoppage but does not meet (b). Doing the servers first would meet (b) in July, but buyers would then go on hearing the sale 21 seconds late through the Classic. I advise against that. Last July's stoppage was an overload, not a broken machine, and I will remove that cause in May (section 3).

3.  **Accept that the button will not be in time on every lot.** On 7 of the 161 lots in March, a buyer or consignor behind a strict firewall who takes the full three seconds would still be late. "Protect" will be far more useful, but it is not a guarantee. A consignor who must be certain should tell our representative beside him, as section 7.1 of the Terms allows.

4.  **Accept that the public stays about 21 seconds behind.** Only people who log in get the live voice. Section 6 of the Terms permits this. Giving it to everyone would take the video alone to \$95,379.

5.  **Authorize the contracts.** Crosstie and Tidewire by Monday, May 4. Big Rock by June 30, when its 36-month price lapses, even though we take the servers in July. Their quotations say nothing about who may use our data, so Ms. Day should have both Crosstie and Tidewire confirm in writing, before we sign, that they will keep no buyer or consignor records and use none.

6.  **Hold Mr. Cooper's 12 hours a week for this work** from May 4 to August 21, apart from the week of the Classic: 138 hours, \$11,730. His time sets the pace of the work.

#### 3. What is wrong today

**The voice is late.** On March 26 buyers and consignors pressed Bid or Protect 380 times. In 155 cases the answer was "lot closed". The log shows why:

- **145 of the 155 reached our server after the hammer**, typically 14 seconds after. No change to the button or the server could have saved them.

- **Only 10 were lost to the two-second wait** described in Mr. Petrov's memorandum. He timed the button, and did not have the record of how far the voice was behind.

- **10 of the 15 Protects came too late**, so consignors need the live voice as much as buyers do.

If the same people had heard the voice within a second and pressed just as quickly, all 155 would have reached the clerk before the hammer. They would not all have won the lot.

**We have about four and a half seconds.** On 95% of the March lots, at least 4.55 seconds passed between the last ask and the hammer. Take off three seconds to decide and 0.2 for the bid to travel, and 1.35 seconds is left for the voice to go out and the bid to show on the console.

Figure 1. From the last ask to the clerk's console. Each delay is the one that 95 readings in 100 stay within

(picture: Bar chart. Today 30.8 seconds, Mr. Petrov's choice 14.0, Bluestem low-latency 8.7, recommended 4.4 behind a firewall and 4.0 on an ordinary connection, against 4.55 seconds available.)

**The stoppage of July 10.** The server was working out the same answer afresh for every open page, about 1,070 times a second, and it can manage 800. This year's Classic is planned at 2,400 people, which would mean 1,200 a second and the same failure. The cure is to work the answer out once a second and give everyone that copy. It is a few hours' work, and I will have it in place before the sale of May 21. It does not need a larger server.

#### 4. Why this arrangement and not the others

Table 2. The main alternatives, priced complete. More are in the workbook

| **Complete arrangement**                                  | **Last ask to console** | **Lots in time** | **(a) Resp.** | **(b) Cont.** | **(c) All by July 8** | **(d) Cost** | **(f) Access** | **(g) Rec.** | **36 months** |
|-----------------------------------------------------------|-------------------------|------------------|---------------|---------------|-----------------------|--------------|----------------|--------------|---------------|
| Today                                                     | 30.8 s                  | 0%               | No            | No            | Yes                   | Yes          | Yes            | Yes          | \$23,726      |
| Mr. Petrov's: Bluestem shorter pieces, Tidewire, Fernbank | 14.0 s                  | 2%               | No            | No            | No                    | Yes          | Yes            | Yes          | \$62,291      |
| Bluestem low-latency, Tidewire, two servers               | 8.7 s                   | 29%              | No            | Yes           | Yes                   | Yes          | Yes            | Yes          | \$71,205      |
| Crosstie for everyone, Tidewire, two servers              | 4.4 s                   | 96%              | Yes           | Yes           | No                    | No           | Yes            | Yes          | \$126,994     |
| Recommended, but with Crosstie's cheaper plan             | 4.0 s                   | 98%              | Yes           | Yes           | No                    | Yes          | No             | Yes          | \$78,101      |
| Recommended, but on one larger server                     | 4.4 s                   | 96%              | Yes           | No            | Yes                   | Yes          | Yes            | Yes          | \$68,440      |
| SaleBarn Connect, complete package                        | 4.1 s                   | 98%              | Yes           | Yes           | Yes                   | No           | Yes            | No           | \$208,181     |
| **Recommended**                                           | 4.4 s                   | 96%              | Yes           | Yes           | No                    | Yes          | Yes            | Yes          | \$84,496      |

None passes every test. The recommended one fails only on the date of its last part, and waiting until September cures that. Each of the others fails on something that waiting does not cure. My scores are in the workbook. Mr. Petrov is right that every page should stop asking the server for news, and right that Crosstie is the fastest. His own combination, though, would be in time on 3 lots of the 161.

##### Video delivery

**Bluestem, in any form,** is too slow. Shorter pieces bring the voice to about 10.5 seconds behind, and the low-latency service to 5.2. The "2 seconds" in its advertising is for good conditions.

**Crosstie for the public as well** costs too much. Mr. Petrov set Crosstie aside partly because he priced it for the whole audience. Buyers and consignors are less than a third of it, and for them alone Crosstie costs \$36,834.

**Crosstie's cheaper plan** would save \$6,395 over 36 months, but it cannot get through a strict office firewall. Twelve of the 137 buyers online on March 26 had such a connection. They include our two largest accounts, and the twelve bought \$153 million of cattle from us in 12 months by all channels, **34% of everything we sold**.

##### Bid channel

**Keeping today's method** takes 6.0 seconds even with Crosstie, in time on 75% of lots. **Running our own push service** costs about the same as Tidewire (\$83,864 in all), but takes 36 more of Mr. Cooper's hours before the Classic, misses the June 18 sale, and leaves us to repair it in the middle of a sale. **Putting the public on Tidewire** needs its larger plan and brings the total to \$94,696.

##### Hosting

**One server, present or larger,** leaves everything on one machine. The larger one, suggested after last July, would carry the crowd but would not meet condition (b). **Big Rock's cheaper database plan** (DB-R) keeps a second copy that runs a second or two behind and is switched by hand, so accepted bids could be lost.

**Fernbank** can take up to 60 seconds to show in one city what was written in another. If two buyers bid the same price in two cities, it keeps the later bid. Section 4.2 of our Terms gives the lot to the first. It also needs the application rewritten: 210 hours of Mr. Cooper's time, against the 108 he has before the Classic.

##### SaleBarn Connect

This is a good product. It scored highest in my ratings for speed and ease, and it could be ready in time. It costs \$208,181, mainly because it charges for every head. It also keeps the buyer registrations, may invite our buyers to other markets' sales, and holds on to them if we leave. That fails conditions (d) and (g).

#### 5. How it works on a sale day

Figure 2. The path of the voice and the path of a bid, once all three parts are in service. The numbers are used in the text below

(picture: Diagram. The auction block feeds Bluestem for the public and Crosstie for buyers and consignors. Bids go to our two servers, through Tidewire to the clerk's console. The clerk's asks and hammer go back through Tidewire to buyers.)

- Buyers and consignors log in from 9:30 as they do now. They see and hear the block under a second behind (1). Anyone on a poor line gets a smaller picture, or can choose **sound only**.

- Mr. Stephens sells at his own pace. When he calls a price, the clerk presses the pedal (5) and the new ask is on every buyer's page in about a third of a second (6).

- A buyer presses Bid (2). Our server writes the bid in both copies of the record, then sends it out (3) to the clerk (4). The first bid to show on the console at a price is the bid, as section 4.2 of the Terms says. The buyer's page says "You have the bid" only then.

- A consignor presses Protect. It comes up on the console by the same road, in a color of its own, and Mr. Stephens announces the lot not sold.

- The public watches the Bluestem stream on the Watch page, which looks as it does today. They cannot bid.

Table 3. When something goes wrong

| **If this fails**                                       | **What happens**                                                                                                          | **What people do**                                                                                   |
|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| One of our servers, the database, or a data-center zone | The other takes over: about 10 seconds for a server, 30 to 45 for the database. Accepted bids are safe. From September 3. | Wait. The page says "Bidding paused, call the bid desk". A bid not yet confirmed must be made again. |
| Crosstie                                                | Pages change to the Bluestem stream with a red notice that it is about 21 seconds behind.                                 | Buyers telephone the bid desk, (501) 555-0146.                                                       |
| Tidewire                                                | Pages and console go back to asking our server for news. Slower, but bidding goes on.                                     | Clerk tells Mr. Stephens that online bids are slow.                                                  |
| The studio's own internet line                          | Everything online stops. No quotation covers this line.                                                                   | Phone and ring only. See section 8.                                                                  |

#### 6. What it costs

Table 4. Cost by the Committee's method (complete from July 1, 2026, no growth)

| **Item**                                                                            | **36 months** |
|-------------------------------------------------------------------------------------|---------------|
| Crosstie Business: monthly fee of \$645                                             | \$23,220      |
| Crosstie: minutes beyond the monthly allowance, mostly in July, October and January | \$13,614      |
| Bluestem for the public, kept: monthly fee of \$140                                 | \$5,040       |
| Bluestem for the public, kept: delivery                                             | \$10,496      |
| Tidewire Team: monthly fee of \$99, and extra messages                              | \$3,692       |
| Big Rock: two servers, load balancer and backup                                     | \$8,136       |
| Big Rock: standby database (DB-S)                                                   | \$8,568       |
| Mr. Cooper, June release: 66 hours at \$85                                          | \$5,610       |
| Mr. Cooper, September release: 72 hours at \$85                                     | \$6,120       |
| **Total**                                                                           | **\$84,496**  |

If the hours held for corrections in June are all used, Mr. Cooper's part rises by up to \$3,060, still within the limit. Today's system costs \$23,726 on the same basis. The margin of \$5,504 would be used up if attendance rose about 17% at every sale. An extra hour connected each sale day, such as a lunch break, adds \$2,954. A 10% rise in Crosstie's prices adds \$3,683. Crosstie is month to month, so its price is not fixed for the three years. Big Rock's is.

#### 7. Order of work and dates

Table 5. Timetable

| **Date**             | **What is done**                                                                                                                              | **Who**                         |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| By May 4             | Crosstie and Tidewire signed, with the assurance on records                                                                                   | Ms. Carpenter, Ms. Day          |
| By May 20            | July overload fixed on the present server, for the May 21 sale                                                                                | Goldberg, Cooper                |
| May 4 to June 12     | Tidewire, then Crosstie, then the choice of picture by login. By May 22: first test of the live voice through a strict firewall               | Goldberg, Cooper                |
| By June 5            | Letter to buyers and consignors: log in, how to use sound only, what the public sees                                                          | Ms. Russell                     |
| Week of June 8       | Load test and full rehearsal                                                                                                                  | Goldberg, Cooper, the clerk     |
| June 15              | Decision whether to go live on June 18                                                                                                        | Ms. Carpenter, Goldberg         |
| **June 18**          | **Live: video and bid channel**, at the last sale before the Classic                                                                          | All                             |
| June 22 to July 2    | Held for corrections. June 30: final decision for the Classic. Big Rock accepted by the same day. Spare copy of the present server made ready | Goldberg, Cooper, Ms. Carpenter |
| July 8 to 10         | Summer Classic. No changes made this week                                                                                                     | All                             |
| July 13 to August 21 | Two servers and standby database built, failure drill, rehearsal                                                                              | Goldberg, Cooper                |
| **September 3**      | **Live: two servers.** Condition (b) met, four weeks before the Fall Roundup                                                                  | All                             |
| September 30         | Present server cancelled                                                                                                                      | Goldberg                        |

The June work needs 126 of my 135 hours and 66 of Mr. Cooper's 72, so there is little slack. If the new pages are not right by June 30, the Classic will run on the present pages with the July fault repaired. All the work together needs 138 of Mr. Cooper's hours, and he has 108 before the Classic. If the hours held for corrections are not needed, the two servers could go live on August 20.

#### 8. What I am not certain of

- **The margin is thin.** Behind a firewall the total is 4.40 seconds against 4.55. It rests on the suppliers' own figures, so we test it in May before relying on it.

- **The Classic sells faster.** It is planned at one lot every 86 seconds, against 106 on March 26. The time before the hammer may be shorter there, and I will measure it. I found nothing faster that meets the other conditions.

- **Two points are outside the quotations.** The papers do not show whether the studio has a second internet line, or whether Big Rock's load balancer is itself duplicated. I will settle both before we accept its proposal.

#### Annex. Technical decisions for Mr. Cooper

Codes are those in Mr. Petrov's memorandum: V-4 with V-1, C-3, H-2 with DB-S. Terms in this annex are not explained, since they are for the builder.

| **Subject**                   | **Decision**                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Time budget (95th percentile) | Voice 0.9 s; travel 0.2 s; our server 0.1 s at most; push 0.3 s. Total 1.5 s of the 1.55 s left after the 3 s to decide.                                                                                                                                                                                                                                                                                        |
| Crosstie (WP-3)               | Business plan. Publish once from the auction block at 720p, **simulcast on** (360p, 180p). Audio is a separate track and is the last thing dropped. Try UDP first, then the TLS relay on TCP 443. Add a "Sound only" button. The server issues short-lived tokens to logged-in buyer and consignor sessions only, carrying an opaque ID, never a name or account number.                                        |
| Bluestem (WP-4)               | Keep 6-second segments. Used by the public Watch page, and by participants only when Crosstie fails.                                                                                                                                                                                                                                                                                                            |
| Tidewire channels (WP-6)      | Team plan. lot: participants. console: clerk only, by private token, with buyer numbers but no names. The public is never connected, because 2,400 people exceed the 1,000-connection limit. Public pages poll.                                                                                                                                                                                                 |
| Messages                      | Each carries the complete current state and a rising sequence number. Ignore any lower number. Repeat the state every 10 s. After 15 s of silence, fetch /bid/state and poll every 2 s until push returns. The Pro plan's replay is therefore not needed.                                                                                                                                                       |
| The 120-minute cut-off        | Tidewire closes every connection at 120 minutes and its library then waits up to 30 s. Do not let this happen: open a second connection at a random 75 to 105 minutes, wait for its first message, then close the old one. The console always holds two connections, opened 45 minutes apart. Stay under 20 new connections a second.                                                                           |
| A bid or Protect              | POST /bid with a browser-generated ID, so that a retry cannot count twice. One transaction, locking the lot row: write the bid and an outbox row, commit, then publish. A worker resends unsent outbox rows. Phone, ring, ask and hammer entries use the same path. The console shows entries in sequence order and confirms each one. Only then is it "accepted", one per lot and price. Keep console_seen_at. |
| GET /bid/state (WP-11, May)   | Cache 1 s in nginx (fastcgi_cache), with fastcgi_cache_lock on and stale served while updating. Remove no-store, Set-Cookie and the session lookup. The console bypasses the cache. Public pages poll every 5 s, not 2.                                                                                                                                                                                         |
| Two servers (WP-7)            | PHP sessions and uploaded files move off the local disk. Scheduled jobs run on one server only. The health check tests PHP, **not** the database, or a database failover would remove both servers. Two failed checks take a server out. Database connect timeout 2 s, with retry. Never show "accepted" before the DB-S commit.                                                                                |
| Tests before June 18          | 3,000 simulated viewers, of them 760 logged in. Voice from a UDP-blocked office at 1.0 s or less; ask to console at 4.55 s or less with a 3 s pause. Cut Crosstie and Tidewire in turn. Hold a connection past two hours.                                                                                                                                                                                       |
| Tests before September 3      | During a mock sale, stop each server, then the database, then a zone. Bidding back within 60 s each time, and every accepted bid present afterward.                                                                                                                                                                                                                                                             |

## Online\_Bidding\_Workbook.xlsx

[Open the file](output/Online_Bidding_Workbook.xlsx) · Excel workbook, 379 KB

**Sheet: Summary**

| Online bidding: result of the calculations |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Everything on this page is calculated. Change a price on "Inputs" or an attendance number on "Calendar" and it updates. |   |   |   |   |   |   |   |
| Recommended arrangement | Result | Condition | Met? |   |   |   |   |
| Last ask to clerk's console, buyer behind a firewall (s) | 4.4 | 4.554 | Yes |   |   |   |   |
| Last ask to clerk's console, ordinary connection (s) | 4 | 4.554 | Yes |   |   |   |   |
| Lots in time, buyer behind a firewall | 0.9565 | 0.95 | Yes |   |   |   |   |
| Lots in time, ordinary connection | 0.9814 | 0.95 | Yes |   |   |   |   |
| Longest stop if one part fails (s), once release 2 is live | 55 | 60 | Yes |   |   |   |   |
| Cost over 36 months | 84495.9 | 90000 | Yes |   |   |   |   |
| Response in service | 2026-06-18 | 2026-07-08 | Yes |   |   |   |   |
| Continuity in service | 2026-09-03 | 2026-07-08 | No |   |   |   |   |
| Alternatives | (a) Response | (b) Continuity | (c) All by July 8 | (d) Cost | (f) Access | (g) Records | 36-month cost |
| A.  Today: V-1, C-1, H-1 | No | No | Yes | Yes | Yes | Yes | 23725.6 |
| B.  Today on the larger server: V-1, C-1, H-1L | No | No | Yes | Yes | Yes | Yes | 27377.6 |
| C.  Mr. Petrov: V-2, C-3 for everyone, H-3 | No | No | No | Yes | Yes | Yes | 62291.1 |
| D.  V-3 for everyone, C-3, H-2 standby | No | Yes | Yes | Yes | Yes | Yes | 71205.1 |
| E.  V-4 for everyone, C-3, H-2 standby | Yes | Yes | No | No | Yes | Yes | 126994 |
| F.  Recommended: V-4 Business for participants, V-1 for the public, C-3 Team, H-2 standby | Yes | Yes | No | Yes | Yes | Yes | 84495.9 |
| G.  As F, with the cheaper Crosstie plan | Yes | Yes | No | Yes | No | Yes | 78101.2 |
| H.  As F, with the public on Tidewire too (Pro) | Yes | Yes | No | No | Yes | Yes | 94695.9 |
| I.  As F, with our own WebSocket service (C-2) | Yes | Yes | No | Yes | Yes | Yes | 83864.4 |
| J.  As F, with polling kept (C-1) | No | Yes | No | Yes | Yes | Yes | 79614.4 |
| K.  As F, with the read-replica database (DB-R) | Yes | No | No | Yes | Yes | Yes | 81147.9 |
| L.  As F, on the larger single server (H-1L) | Yes | No | Yes | Yes | Yes | Yes | 68439.9 |
| M.  SaleBarn Connect (T-1) | Yes | Yes | Yes | No | Yes | No | 208180 |
| Combinations tested | 134 |   |   |   |   |   |   |
| Meeting every condition except the date | 2 |   |   |   |   |   |   |
| Meeting every condition including the date | 0 |   |   |   |   |   |   |
| V = video, C = bid channel, H = hosting, T-1 = SaleBarn Connect. Codes are those in Mr. Petrov's memorandum. "Participants" are logged-in buyers and consignors (Terms of Sale, section 1). |   |   |   |   |   |   |   |
| Where to look: Inputs and Calendar (change figures), Schedule (hours), Measures (March 26), Cost, Combinations, Ratings. Lots, Web actions and the two Data sheets are the evidence. |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: prices, conditions and assumptions |   |   |   |
|---|---|---|---|
| Yellow cells with blue type are the figures to change. Everything else in the workbook follows from them. |   |   |   |
| Recommended arrangement, 36 months (updates as you type) | 84495.9 | Under (over) limit | 5504.15 |
| The Committee's conditions (minutes of April 8, item 3) |   |   |   |
| Item | Value | Unit | Source or reason |
| Share of lots on which the action must arrive in time | 0.95 | of lots offered | (a) Response |
| Time to make up his mind after hearing the last ask | 3 | seconds | (a) Response |
| Travel from the Participant to our server | 0.2 | seconds | (a) Response |
| Longest interruption allowed when one part fails | 60 | seconds | (b) Continuity |
| Cost limit | 90000 | \$ | (d) Cost |
| Months priced | 36 | months | (d) Cost. In service from July 1, 2026; calendar repeated each year |
| Mr. Cooper's rate | 85 | \$ per hour | (d) Cost |
| What-if: attendance (leave at 100% for the Committee's comparison) |   |   |   |
| Item | Value | Unit | Source or reason |
| Buyers and consignors, as a share of the calendar | 1 | of calendar | (d) requires no growth. To change one sale only, change it on "Calendar" |
| Public, as a share of the calendar | 1 | of calendar | As above |
| Video prices |   |   |   |
| Item | Value | Unit | Source or reason |
| Bluestem standard stream, 6 s or 2 s segments (V-1, V-2) | 140 | \$ per month | Bluestem terms, April 7, 2026 |
| Bluestem low-latency add-on (V-3), on top of the standard fee | 310 | \$ per month | Bluestem terms, April 7, 2026 |
| Bluestem delivery | 0.05 | \$ per GB | Bluestem terms. 1 GB = 1,000,000,000 bytes |
| Average delivered rate | 1.8 | Mbps per viewer | Bluestem terms: our account, last 12 months |
| Data per viewer-minute | 0.0135 | GB | Calculated |
| Crosstie Business (V-4) | 645 | \$ per month | Crosstie Q-60418-A, April 10, 2026 |
| minutes included each month | 150000 | participant-minutes | Same. Unused minutes do not carry forward |
| each further minute | 0.0042 | \$ | Same |
| connected at once, up to | 2500 | people | Same |
| Crosstie Growth (V-4) | 149 | \$ per month | Same. No relay: a viewer who cannot use UDP will not connect |
| minutes included each month | 40000 | participant-minutes | Same |
| each further minute | 0.0045 | \$ | Same |
| connected at once, up to | 750 | people | Same |
| Bid channel prices and use |   |   |   |
| Item | Value | Unit | Source or reason |
| Tidewire Team (C-3) | 99 | \$ per month | Tidewire 2026-04-1187, April 9, 2026 |
| messages included each month | 5 | million | Same |
| connections at once, up to | 1000 | connections | Same |
| Tidewire Pro (C-3) | 379 | \$ per month | Same |
| messages included each month | 25 | million | Same |
| connections at once, up to | 10000 | connections | Same |
| each further million messages, both plans | 2.5 | \$ | Same. Part of a million is charged as a whole one (assumption) |
| new connections accepted, both plans | 20 | per second | Same |
| Repeat of the full current state, so a missed message corrects itself | 6 | per minute | Design choice: every 10 seconds during selling |
| Hosting prices |   |   |   |
| Item | Value | Unit | Source or reason |
| H-1, present server | 96 | \$ per month | Big Rock 26-0233, April 8, 2026 |
| H-1L, larger server | 188 | \$ per month | Same |
| Application server (two needed for H-2) | 88 | \$ per month each | Same |
| Load balancer | 28 | \$ per month | Same. Health check every 5 seconds |
| Backup and snapshots for H-2 | 22 | \$ per month | Same |
| Managed database, DB-R (read replica) | 145 | \$ per month | Same. Second copy a second or two behind; promoted by us on request |
| Managed database, DB-S (standby) | 238 | \$ per month | Same. Confirmed only when both copies hold it; automatic failover |
| H-3, Fernbank Edge | 210 | \$ per month | Fernbank estimate, confirmed April 9, 2026 |
| SaleBarn Connect (T-1) |   |   |   |
| Item | Value | Unit | Source or reason |
| Platform fee | 450 | \$ per month | Proposal SBC-882, April 6, 2026 |
| Per head catalogued | 0.27 | \$ per head | Same |
| Set-up, training and data load | 6500 | \$ once | Same |
| Delays at the 95th percentile, seconds |   |   |   |
| Item | Value | Unit | Source or reason |
| V-2, 2-second segments | 10.5 | seconds | Bluestem terms |

… (15 more rows in the original file)

**Sheet: Calendar**

| Sale calendar and planning attendance, July 2026 to June 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: sale\_calendar\_2026-27.xlsx. Yellow cells may be changed. Columns M to R are calculated. "Average" is people connected at one time over the selling minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Total, 36 months | 84495.9 |   | Under (over) limit |   | 5504.15 |   |   |   |   |   |   |   |   |   |
| Start date | Sale | Sale days | Selling min. per day | Lots | Head | Avg buyers | Avg consignors | Avg public | Peak buyers | Peak consignors | Peak public | Participant-minutes | Public minutes | Participant-days | Lots x participants |
| 2026-07-08 | Summer Classic | 3 | 480 | 1010 | 43400 | 348 | 146 | 1290 | 418 | 187 | 1795 | 711360 | 1857600 | 1482 | 498940 |
| 2026-07-23 | Regular sale | 1 | 280 | 128 | 5300 | 108 | 36 | 285 | 121 | 50 | 422 | 40320 | 79800 | 144 | 18432 |
| 2026-08-06 | Regular sale | 1 | 280 | 140 | 5750 | 114 | 39 | 300 | 128 | 55 | 444 | 42840 | 84000 | 153 | 21420 |
| 2026-08-20 | Regular sale | 1 | 280 | 152 | 6200 | 118 | 42 | 310 | 132 | 59 | 459 | 44800 | 86800 | 160 | 24320 |
| 2026-09-03 | Regular sale | 1 | 280 | 158 | 6500 | 121 | 44 | 322 | 136 | 62 | 477 | 46200 | 90160 | 165 | 26070 |
| 2026-09-17 | Regular sale | 1 | 280 | 170 | 7000 | 128 | 48 | 345 | 143 | 67 | 511 | 49280 | 96600 | 176 | 29920 |
| 2026-10-01 | Fall Roundup | 2 | 450 | 560 | 23900 | 262 | 118 | 820 | 312 | 150 | 1140 | 342000 | 738000 | 760 | 212800 |
| 2026-10-15 | Regular sale | 1 | 280 | 182 | 7600 | 134 | 52 | 360 | 150 | 73 | 533 | 52080 | 100800 | 186 | 33852 |
| 2026-10-29 | Regular sale | 1 | 280 | 176 | 7300 | 131 | 50 | 352 | 147 | 70 | 521 | 50680 | 98560 | 181 | 31856 |
| 2026-11-12 | Regular sale | 1 | 280 | 168 | 6900 | 127 | 47 | 340 | 142 | 66 | 503 | 48720 | 95200 | 174 | 29232 |
| 2026-12-03 | Regular sale | 1 | 280 | 150 | 6100 | 119 | 42 | 318 | 133 | 59 | 471 | 45080 | 89040 | 161 | 24150 |
| 2026-12-17 | Regular sale | 1 | 280 | 126 | 5100 | 106 | 35 | 280 | 119 | 49 | 414 | 39480 | 78400 | 141 | 17766 |
| 2027-01-07 | Winter Special | 2 | 420 | 490 | 20800 | 240 | 104 | 760 | 287 | 133 | 1050 | 288960 | 638400 | 688 | 168560 |
| 2027-01-21 | Regular sale | 1 | 280 | 150 | 6150 | 119 | 42 | 315 | 133 | 59 | 466 | 45080 | 88200 | 161 | 24150 |
| 2027-02-04 | Regular sale | 1 | 280 | 156 | 6400 | 121 | 43 | 320 | 136 | 60 | 474 | 45920 | 89600 | 164 | 25584 |
| 2027-02-18 | Regular sale | 1 | 280 | 160 | 6600 | 122 | 44 | 325 | 137 | 62 | 481 | 46480 | 91000 | 166 | 26560 |
| 2027-03-04 | Regular sale | 1 | 280 | 162 | 6650 | 123 | 44 | 326 | 138 | 62 | 482 | 46760 | 91280 | 167 | 27054 |
| 2027-03-18 | Regular sale | 1 | 280 | 165 | 6800 | 124 | 45 | 328 | 139 | 63 | 485 | 47320 | 91840 | 169 | 27885 |
| 2027-04-01 | Regular sale | 1 | 280 | 164 | 6700 | 124 | 44 | 326 | 139 | 62 | 482 | 47040 | 91280 | 168 | 27552 |
| 2027-04-15 | Regular sale | 1 | 280 | 160 | 6550 | 122 | 43 | 322 | 137 | 60 | 477 | 46200 | 90160 | 165 | 26400 |
| 2027-04-29 | Regular sale | 1 | 280 | 155 | 6350 | 120 | 42 | 318 | 134 | 59 | 471 | 45360 | 89040 | 162 | 25110 |
| 2027-05-13 | Regular sale | 1 | 280 | 148 | 6050 | 117 | 41 | 310 | 131 | 57 | 459 | 44240 | 86800 | 158 | 23384 |
| 2027-05-27 | Regular sale | 1 | 280 | 138 | 5600 | 112 | 38 | 296 | 125 | 53 | 438 | 42000 | 82880 | 150 | 20700 |
| 2027-06-10 | Regular sale | 1 | 280 | 130 | 5350 | 109 | 36 | 288 | 122 | 50 | 426 | 40600 | 80640 | 145 | 18850 |
| 2027-06-24 | Regular sale | 1 | 280 | 122 | 5000 | 104 | 34 | 276 | 116 | 48 | 408 | 38640 | 77280 | 138 | 16836 |
| Season |   | 29 |   | 5420 | 226050 |   |   |   |   |   |   | 2337440 | 5183360 | 6484 | 1427383 |

… (more columns in the original file)

**Sheet: Ratings**

| Ratings of the alternatives |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| First the Committee's conditions, pass or fail. Then a score from 1 (poor) to 5 (good). An arrangement that fails a condition is not rescued by a good score. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Conditions of April 8 |   |   |   |   |   |   |   |   |   |   |   |
|   | Arrangement | (a) Response | (b) Continuity | (c) All by July 8 | (d) Cost | (f) Access | (g) Records | 36-month cost | Last ask to console (s) | Lots in time | Conditions failed |
| A | Today: V-1, C-1, H-1 | No | No | Yes | Yes | Yes | Yes | 23725.6 | 30.8243 | 0 | 2 |
| B | Today on the larger server: V-1, C-1, H-1L | No | No | Yes | Yes | Yes | Yes | 27377.6 | 30.8243 | 0 | 2 |
| C | Mr. Petrov: V-2, C-3 for everyone, H-3 | No | No | No | Yes | Yes | Yes | 62291.1 | 14 | 0.0186 | 3 |
| D | V-3 for everyone, C-3, H-2 standby | No | Yes | Yes | Yes | Yes | Yes | 71205.1 | 8.7 | 0.2919 | 1 |
| E | V-4 for everyone, C-3, H-2 standby | Yes | Yes | No | No | Yes | Yes | 126994 | 4.4 | 0.9565 | 2 |
| F | Recommended: V-4 Business for participants, V-1 for the public, C-3 Team, H-2 standby | Yes | Yes | No | Yes | Yes | Yes | 84495.9 | 4.4 | 0.9565 | 1 |
| G | As F, with the cheaper Crosstie plan | Yes | Yes | No | Yes | No | Yes | 78101.2 | 4 | 0.9814 | 2 |
| H | As F, with the public on Tidewire too (Pro) | Yes | Yes | No | No | Yes | Yes | 94695.9 | 4.4 | 0.9565 | 2 |
| I | As F, with our own WebSocket service (C-2) | Yes | Yes | No | Yes | Yes | Yes | 83864.4 | 4.4 | 0.9565 | 1 |
| J | As F, with polling kept (C-1) | No | Yes | No | Yes | Yes | Yes | 79614.4 | 6.0244 | 0.7516 | 2 |
| K | As F, with the read-replica database (DB-R) | Yes | No | No | Yes | Yes | Yes | 81147.9 | 4.4 | 0.9565 | 2 |
| L | As F, on the larger single server (H-1L) | Yes | No | Yes | Yes | Yes | Yes | 68439.9 | 4.4 | 0.9565 | 1 |
| M | SaleBarn Connect (T-1) | Yes | Yes | Yes | No | Yes | No | 208180 | 4.1 | 0.9752 | 2 |
|   | (e) Pace of sale is kept by every arrangement. No arrangement that meets (a) and (b) can be wholly ready by July 8: see "Schedule", part 5. SaleBarn can, but fails (d) and (g). |   |   |   |   |   |   |   |   |   |   |
| 2. Scores |   |   |   |   |   |   |   |   |   |   |   |
|   | Arrangement | Response | Continuity | Effort and date | Cost | Access | Records | Ease of running | Weighted score | Meets all but the date? | Order among those that do |
|   | Weight | 0.3 | 0.2 | 0.1 | 0.15 | 0.1 | 0.05 | 0.1 | 1 |   |   |
| A | Today: V-1, C-1, H-1 | 1 | 1 | 5 | 5 | 5 | 5 | 2 | 2.7 | No | - |
| B | Today on the larger server: V-1, C-1, H-1L | 1 | 1 | 5 | 5 | 5 | 5 | 2 | 2.7 | No | - |
| C | Mr. Petrov: V-2, C-3 for everyone, H-3 | 1 | 1 | 1 | 4 | 5 | 4 | 3 | 2.2 | No | - |
| D | V-3 for everyone, C-3, H-2 standby | 2 | 5 | 3 | 3 | 5 | 4 | 4 | 3.45 | No | - |
| E | V-4 for everyone, C-3, H-2 standby | 4 | 5 | 2 | 1 | 4 | 4 | 4 | 3.55 | No | - |
| F | Recommended: V-4 Business for participants, V-1 for the public, C-3 Team, H-2 standby | 4 | 5 | 2 | 3 | 5 | 4 | 4 | 3.95 | Yes | 1 |
| G | As F, with the cheaper Crosstie plan | 5 | 5 | 2 | 3 | 1 | 4 | 4 | 3.85 | No | - |
| H | As F, with the public on Tidewire too (Pro) | 4 | 5 | 2 | 2 | 5 | 4 | 4 | 3.8 | No | - |
| I | As F, with our own WebSocket service (C-2) | 4 | 4 | 2 | 3 | 5 | 4 | 2 | 3.55 | Yes | 2 |
| J | As F, with polling kept (C-1) | 3 | 5 | 2 | 3 | 5 | 4 | 3 | 3.55 | No | - |
| K | As F, with the read-replica database (DB-R) | 4 | 2 | 2 | 3 | 5 | 4 | 2 | 3.15 | No | - |
| L | As F, on the larger single server (H-1L) | 4 | 1 | 4 | 4 | 5 | 4 | 3 | 3.4 | No | - |
| M | SaleBarn Connect (T-1) | 5 | 5 | 4 | 1 | 5 | 1 | 5 | 4.1 | No | - |
|   | SaleBarn Connect has the best score, and rightly so for its speed and ease. It is out because it costs more than twice the limit and takes the buyer registrations; the score cannot buy those back. |   |   |   |   |   |   |   |   |   |   |
| 3. How the scores were given |   |   |   |   |   |   |   |   |   |   |   |
| Response (calculated): 5 = in time on 97% of lots or more; 4 = 95%; 3 = 70%; 2 = 20%; 1 = less. G is scored for those who can connect; those who cannot are counted under Access. |   |   |   |   |   |   |   |   |   |   |   |
| Continuity (judgment): 5 = automatic recovery inside 60 seconds and no accepted bid at risk; 4 = the same, but many connections must be rebuilt after a failure; 2 = second copy exists but is switched by hand and may be missing the last bids; 1 = a single server, or a store that can overwrite one … |   |   |   |   |   |   |   |   |   |   |   |
| Effort and date (calculated): the larger share, mine or Mr. Cooper's, of the hours available before July 3. 5 = up to 35%; 4 = 70%; 3 = 100%; 2 = 175%; 1 = more. |   |   |   |   |   |   |   |   |   |   |   |
| Cost (calculated): 5 = up to \$30,000; 4 = \$70,000; 3 = the limit; 2 = 20% over; 1 = more. |   |   |   |   |   |   |   |   |   |   |   |
| Access (judgment): 1 = some of our largest buyers cannot connect (G). 4 = the whole audience close to the plan limit of 2,500 (E). |   |   |   |   |   |   |   |   |   |   |   |
| Records (judgment): 5 = nothing leaves our server; 4 = suppliers carry live traffic only, and must sign that they keep and use nothing; 1 = supplier keeps buyer registrations and markets to them (M). |   |   |   |   |   |   |   |   |   |   |   |
| Ease of running (judgment): who must be on hand when something goes wrong on a sale day, and how much of it is ours to repair. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Mr. Petrov's ratings, for comparison |   |   |   |   |   |   |   |   |   |   |   |
| His arithmetic is correct: 2.70, 4.60, 3.60, 3.10 and 3.70. The main differences from my view are these. |   |   |   |   |   |   |   |   |   |   |   |
| Speed of bidding: he gave V-2, C-3, H-3 a 5. With a video delay of 10.5 s the action reaches the console 14 s after the ask, in time on about 1 lot in 50 (arrangement C above). |   |   |   |   |   |   |   |   |   |   |   |
| Scalability, 30%: the July failure came from the server working out the same answer about 1,000 times a second. Keeping that answer for one second removes the load on any of the hosting choices. |   |   |   |   |   |   |   |   |   |   |   |
| He priced V-4 for the whole audience. Given to buyers and consignors alone, the Crosstie charge is \$36,834 against \$95,379. He also has no factor for continuity, for the order of bids, or for the Company's records. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cost**

| Cost over 36 months |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Priced by the Committee's rule: complete and in service from July 1, 2026, the calendar repeated each year, no growth, Mr. Cooper at \$85, employees' time not counted. |   |   |   |   |   |   |   |
| 1. Video |   |   |   |   |   |   |   |
| Choice | Crosstie fee | Crosstie extra minutes | Bluestem fee | Bluestem delivery | Total | Delay to buyer, 95th pct (s) | Within plan limit? |
| V-1 for everyone (today) | 0 | 0 | 5040 | 15229.6 | 20269.6 | 25.7 | Yes |
| V-2 for everyone | 0 | 0 | 5040 | 15229.6 | 20269.6 | 10.5 | Yes |
| V-3 for everyone | 0 | 0 | 16200 | 15229.6 | 31429.6 | 5.2 | Yes |
| V-4 Business for everyone | 23220 | 72158.7 | 0 | 0 | 95378.7 | 0.9 | Yes |
| V-3 for participants, V-1 for the public | 0 | 0 | 21240 | 15229.6 | 36469.6 | 5.2 | Yes |
| V-4 Growth for participants, V-1 for the public | 5364 | 25075.4 | 5040 | 10496.3 | 45975.7 | 0.5 | Yes |
| V-4 Business for participants, V-1 for the public | 23220 | 13614 | 5040 | 10496.3 | 52370.4 | 0.9 | Yes |
| 2. Bid channel |   |   |   |   |   |   |   |
| Choice | Monthly fee | Extra messages |   |   | Total | Delay to console, 95th pct (s) | Within plan limit? |
| C-1 polling (today) | 0 | 0 |   |   | 0 | 1.9244 | Yes |
| C-2 our own WebSocket service | 0 | 0 |   |   | 0 | 0.3 | Yes |
| C-3 Tidewire Team, participants only | 3564 | 127.5 |   |   | 3691.5 | 0.3 | Yes |
| C-3 Tidewire Pro, everyone including the public | 13644 | 247.5 |   |   | 13891.5 | 0.3 | Yes |
| 3. Hosting |   |   |   |   |   |   |   |
| Choice | Per month |   |   |   | Total | Longest stop if one part fails (s) | Accepted bids safe? |
| H-1 present server | 96 |   |   |   | 3456 | No limit | No |
| H-1L larger server | 188 |   |   |   | 6768 | No limit | No |
| H-2 with DB-R (read replica) | 371 |   |   |   | 13356 | By hand | No |
| H-2 with DB-S (standby) | 464 |   |   |   | 16704 | 55 | Yes |
| H-3 Fernbank Edge | 210 |   |   |   | 7560 | Not quoted | No |
| 4. The recommended arrangement, line by line |   |   |   |   |   |   |   |
| Line | Hours | 36 months | Share |   |   |   |   |
| Crosstie Business, monthly fee |   | 23220 | 0.2748 |   |   |   |   |
| Crosstie, minutes beyond the allowance |   | 13614 | 0.1611 |   |   |   |   |
| Bluestem standard stream for the public, monthly fee (kept) |   | 5040 | 0.0596 |   |   |   |   |
| Bluestem, delivery to the public (kept) |   | 10496.3 | 0.1242 |   |   |   |   |
| Tidewire Team, fee and extra messages |   | 3691.5 | 0.0437 |   |   |   |   |
| Big Rock: two application servers, load balancer, backup |   | 8136 | 0.0963 |   |   |   |   |
| Big Rock: managed database with standby (DB-S) |   | 8568 | 0.1014 |   |   |   |   |
| Mr. Cooper, release 1 (WP-11, 6, 3, 4, 10) | 66 | 5610 | 0.0664 |   |   |   |   |
| Mr. Cooper, release 2 (WP-7, 10) | 72 | 6120 | 0.0724 |   |   |   |   |
| Total | 138 | 84495.9 | 1 |   |   |   |   |
| Limit |   | 90000 |   |   |   |   |   |
| Under (over) the limit |   | 5504.15 |   |   |   |   |   |
| Present arrangement on the same basis, for comparison |   | 23725.6 |   |   |   |   |   |
| 5. Cash outside the Committee's comparison (changeover, 2026) |   |   |   |   |   |   |   |
| Line | Quantity | Price | Amount | Why |   |   |   |
| Crosstie Business, May and June | 2 | 645 | 1290 | Needed for building and the June 18 sale |   |   |   |
| Tidewire Team, May and June | 2 | 99 | 198 | Same |   |   |   |
| Present server kept July to September | 3 | 96 | 288 | Runs until release 2 is live, then kept to the end of September as a way back |   |   |   |
| Hired test server, weeks | 4 | 22 | 88 | Load tests. Big Rock hires by the week at a quarter of the monthly price |   |   |   |
| Hired spare copy of the present server, weeks | 1 | 24 | 24 | Stands by during the Summer Classic |   |   |   |
| Total outside the comparison |   |   | 1888 |   |   |   |   |
| Recommended arrangement including this |   |   | 86383.9 |   |   |   |   |
| 6. What would change the total |   |   |   |   |   |   |   |
| If … | Change | Total | Under (over) the limit |   |   |   |   |
| Every attendance figure rises by this much | 0.1 | 87504.9 | 2495.12 |   |   |   |   |
| Every attendance figure rises by this much | 0.17 | 89711.8 | 288.247 |   |   |   |   |
| Every attendance figure rises by this much | 0.2 | 90657.6 | -657.554 |   |   |   |   |
| Buyers and consignors alone rise by this much | 0.25 | 89609.8 | 390.186 |   |   |   |   |
| They stay connected this many minutes a day outside selling | 60 | 87449.5 | 2550.46 |   |   |   |   |
| Mr. Cooper's hours overrun by this much | 0.25 | 87428.4 | 2571.65 |   |   |   |   |
| Crosstie raises its prices by this much | 0.1 | 88179.3 | 1820.74 |   |   |   |   |
| Tidewire extra messages are held at the base figure in this table; they change the total by less than \$100. |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Work, hours and dates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: work\_estimates\_and\_availability.xlsx. The two people's hours are not interchangeable. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Work estimates (hours) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Package | Goldberg | Cooper |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-1  Shorten Bluestem segments to 2 s (V-2) | 3 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-2  Bluestem low-latency stream (V-3) | 30 | 10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-3  Crosstie: publish, player, tokens (V-4) | 62 | 34 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-4  Two video feeds, chosen by login | 14 | 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-5  Own WebSocket service (C-2) | 90 | 50 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-6  Tidewire: console and bidding page (C-3) | 30 | 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-7  Two servers, managed database, drill (H-2) | 84 | 64 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-8  Rewrite for Fernbank Edge (H-3) | 410 | 210 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-9  Move to SaleBarn Connect (T-1) | 60 | 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-10  Load test and dress rehearsal, each release | 16 | 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WP-11  Small server settings change, each | 4 | 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Hours available each week, and the plan. Row 22 chooses the weeks used for each release (1, 2, or 0 for reserve). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week beginning |   |   | 2026-05-04 | 2026-05-11 | 2026-05-18 | 2026-05-25 | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 | 2026-07-06 | 2026-07-13 | 2026-07-20 | 2026-07-27 |
| Goldberg, hours available |   |   | 21 | 26 | 21 | 20 | 21 | 26 | 21 | 26 | 20 | 4 | 26 | 21 | 26 |
| Cooper, hours available |   |   | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 4 | 12 | 12 | 12 |
| Release worked on (0 = held in reserve) |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 2 | 2 |
| Remark |   |   | Sale May 7 |   | Sale May 21 | Memorial Day | Sale June 4 |   | Sale June 18 |   | Office closed July 3 | Summer Classic July 8 to 10 |   | Sale July 23 |   |
| 3. Hours laid out in order of work (grey rows show hours available so far) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release 1: Goldberg | Hours | Ends at | 21 | 47 | 68 | 88 | 109 | 135 | 135 | 135 | 135 | 135 | 135 | 135 | 135 |
| WP-11  Settings change on web01 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WP-6  Tidewire | 30 | 34 | 17 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WP-3  Crosstie | 62 | 96 | 0 | 13 | 21 | 20 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WP-4  Two feeds by login | 14 | 110 | 0 | 0 | 0 | 0 | 13 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WP-10  Load test, rehearsal | 16 | 126 | 0 | 0 | 0 | 0 | 0 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Release 1: Cooper | Hours | Ends at | 12 | 24 | 36 | 48 | 60 | 72 | 72 | 72 | 72 | 72 | 72 | 72 | 72 |
| WP-11  Settings change on web01 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WP-6  Tidewire | 14 | 18 | 8 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WP-3  Crosstie | 34 | 52 | 0 | 6 | 12 | 12 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WP-4  Two feeds by login | 6 | 58 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WP-10  Load test, rehearsal | 8 | 66 | 0 | 0 | 0 | 0 | 2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Release 2: Goldberg | Hours | Ends at | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 26 | 47 | 73 |
| WP-7  Two servers, database, drill | 84 | 84 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 26 | 21 | 26 |
| WP-10  Load test, rehearsal | 16 | 100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Release 2: Cooper | Hours | Ends at | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 24 | 36 |
| WP-7  Two servers, database, drill | 64 | 64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 12 | 12 |
| WP-10  Load test, rehearsal | 8 | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4. Dates that follow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Goldberg done | Cooper done | Live | In hand, days |   |   |   |   |   |   |   |   |   |   |   |
| Release 1: Crosstie, Tidewire, two feeds | 2026-06-12 | 2026-06-12 | 2026-06-18 | 6 |   |   |   |   |   |   |   |   |   |   |   |
| Release 2: two servers and standby database | 2026-08-14 | 2026-08-21 | 2026-09-03 | 13 |   |   |   |   |   |   |   |   |   |   |   |
| 5. Can it all be ready for the Summer Classic? Hours needed against hours available May 4 to July 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Choice | Goldberg | Cooper | Goldberg spare | Cooper spare | Fits? |   |   |   |   |   |   |   |   |   |   |
| Available May 4 to July 2 | 202 | 108 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Everything recommended, in one or two releases | 226 | 138 | -24 | -30 | No |   |   |   |   |   |   |   |   |   |   |
| Everything recommended, with only one rehearsal and no settings change | 206 | 126 | -4 | -18 | No |   |   |   |   |   |   |   |   |   |   |
| Response first (recommended): Crosstie, Tidewire, two feeds | 126 | 66 | 76 | 42 | Yes |   |   |   |   |   |   |   |   |   |   |
| Continuity first: two servers and standby database only | 104 | 76 | 98 | 32 | Yes |   |   |   |   |   |   |   |   |   |   |
| Response first, with our own WebSocket service in place of Tidewire | 186 | 102 | 16 | 6 | Yes |   |   |   |   |   |   |   |   |   |   |
| Mr. Petrov's arrangement (V-2, C-3, H-3) | 475 | 242 | -273 | -134 | No |   |   |   |   |   |   |   |   |   |   |
| SaleBarn Connect | 76 | 28 | 126 | 80 | Yes |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Measures**

| Measurements from the sale of March 26, 2026 |   |   |   |
|---|---|---|---|
| Calculated from the two exported logs, the buyer ledger and incident WEB-318. |   |   |   |
| Time available before the hammer |   |   |   |
| Measure | Value | Unit | How it is worked out |
| Lots offered | 161 | lots | Lots with a hammer |
| Lots that must be in time | 153 | lots | 95% of the lots, rounded up to a whole lot |
| Time available on 95% of lots | 4.554 | seconds | The most time an arrangement may use and still be in time on the number of lots above |
| Left for the voice to arrive and the bid to show on the console | 1.354 | seconds | After 3.0 s to decide and 0.2 s travel |
| Median time available | 7.401 | seconds |   |
| Shortest time available | 3.256 | seconds |   |
| Average from one lot to the next, March 26 | 105.826 | seconds | First lot opened to last hammer, divided by lots offered |
| Average from one lot to the next, Summer Classic 2026 as planned | 85.5446 | seconds | Selling minutes divided by lots. The Classic runs faster than the measuring sale |
| What happened to bids and Protects sent from a web page |   |   |   |
| Measure | Value | Unit | How it is worked out |
| Bids and Protects sent | 380 | actions |   |
| Came back "lot closed" | 155 | actions |   |
| as a share of all sent | 0.4079 |   |   |
| of these, at our server before the hammer but shown too late | 10 | actions | Only these were lost to the 2-second wait for the console |
| of these, reached our server after the hammer | 145 | actions | No bid channel or server can save these. The sender heard the auctioneer too late |
| median lateness of that second group | 13.618 | seconds | Middle value |
| Protects sent | 15 | actions |   |
| came back "lot closed" | 10 | actions |   |
| Bids refused because the price had passed | 33 | actions |   |
| "Lot closed" actions that would have beaten the hammer with V-4 (relayed) and C-3 | 155 | actions | Illustration: each press moved earlier by the delay that sender actually had, then the new delays added |
| "Lot closed" actions that would have beaten the hammer with V-2 and C-3 | 75 | actions | Same, with the V-2 median of 8 s |
| Delays today |   |   |   |
| Measure | Value | Unit | How it is worked out |
| Voice and picture behind the auction block, median | 21 | seconds | Middle of the buyer and consignor sessions |
| Voice and picture behind the auction block, 95th percentile | 25.7 | seconds | Middle of the 95th-percentile readings of buyer and consignor sessions. Used for V-1 |
| best buyer or consignor session, 95th percentile | 17.8 | seconds | Even the best session is far outside the time available |
| Wait for the clerk's console, 95th percentile | 1.9244 | seconds | Reached server to shown on console. Used for C-1 |
| Wait for the clerk's console, median | 1.06 | seconds |   |
| Who can be reached |   |   |   |
| Measure | Value | Unit | How it is worked out |
| Buyer and consignor sessions | 223 | sessions |   |
| could not use UDP | 16 | sessions |   |
| as a share | 0.0717 |   | Mr. Petrov's "about 5 percent" is of all viewers, the public included |
| Buyer accounts online that met a UDP block | 12 | accounts | Listed on "Blocked buyers" |
| their share of all purchases in 12 months | 0.3441 |   | Purchases by all channels, ledger run of April 13, 2026 |
| their purchases in 12 months | 153,311,409.21 | \$ |   |
| Buyer and consignor sessions that could not open a secure WebSocket | 0 | sessions | So C-3 reaches every buyer and consignor who was online |
| Buyer and consignor sessions on a line slower than 1.5 Mbps | 0.157 |   | They need the smaller pictures (simulcast) or sound only |
| slowest of them | 0.3 | Mbps | Enough for the 180p picture and sound (0.19 Mbps) |
| Load |   |   |   |
| Measure | Value | Unit | How it is worked out |
| Log entries per lot | 21.1491 | messages | Every entry in the bid log counted as one push message, including refused bids |
| Highest attendance planned, everyone | 2400 | people | Summer Classic |
| Highest attendance planned, buyers and consignors | 605 | people | Summer Classic |
| Calls per second at that attendance, as built today | 1200 | per second | Compare with the server ceiling on Inputs. This would fail again |
| Time for every buyer and consignor to reconnect to Tidewire at once | 30.25 | seconds | At the supplier's limit of new connections per second |
| same, if the public were connected too | 120 | seconds | Longer than the 60 seconds allowed |

**Sheet: Combinations**

| Every combination of the building blocks, tested against the conditions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filter the last columns. C-2 is not paired with H-3: Fernbank functions stop after 30 seconds and cannot hold a connection open. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Video | Bid channel | Hosting | Last ask to console, 95th pct (s) | Lots in time | Goldberg hours | Cooper hours | (a) Response | (b) Continuity | (c) All by July 8 | 36-month cost | (d) Cost | (f) Access | (g) Records | Meets all but the date |
| 1 | V-1 for everyone (today) | C-1 polling (today) | H-1 present server | 30.8243 | 0 | 0 | 0 | No | No | Yes | 23725.6 | Yes | Yes | Yes | No |
| 2 | V-1 for everyone (today) | C-1 polling (today) | H-1L larger server | 30.8243 | 0 | 4 | 4 | No | No | Yes | 27377.6 | Yes | Yes | Yes | No |
| 3 | V-1 for everyone (today) | C-1 polling (today) | H-2 with DB-R (read replica) | 30.8243 | 0 | 104 | 76 | No | No | Yes | 40085.6 | Yes | Yes | Yes | No |
| 4 | V-1 for everyone (today) | C-1 polling (today) | H-2 with DB-S (standby) | 30.8243 | 0 | 104 | 76 | No | Yes | Yes | 43433.6 | Yes | Yes | Yes | No |
| 5 | V-1 for everyone (today) | C-1 polling (today) | H-3 Fernbank Edge | 30.8243 | 0 | 426 | 218 | No | No | No | 46359.6 | Yes | Yes | Yes | No |
| 6 | V-1 for everyone (today) | C-2 our own WebSocket service | H-1 present server | 29.2 | 0 | 110 | 62 | No | No | Yes | 28995.6 | Yes | Yes | Yes | No |
| 7 | V-1 for everyone (today) | C-2 our own WebSocket service | H-1L larger server | 29.2 | 0 | 110 | 62 | No | No | Yes | 32307.6 | Yes | Yes | Yes | No |
| 8 | V-1 for everyone (today) | C-2 our own WebSocket service | H-2 with DB-R (read replica) | 29.2 | 0 | 210 | 134 | No | No | No | 45015.6 | Yes | Yes | Yes | No |
| 9 | V-1 for everyone (today) | C-2 our own WebSocket service | H-2 with DB-S (standby) | 29.2 | 0 | 210 | 134 | No | Yes | No | 48363.6 | Yes | Yes | Yes | No |
| 10 | V-1 for everyone (today) | C-3 Tidewire Team, participants only | H-1 present server | 29.2 | 0 | 50 | 26 | No | No | Yes | 29627.1 | Yes | Yes | Yes | No |
| 11 | V-1 for everyone (today) | C-3 Tidewire Team, participants only | H-1L larger server | 29.2 | 0 | 50 | 26 | No | No | Yes | 32939.1 | Yes | Yes | Yes | No |
| 12 | V-1 for everyone (today) | C-3 Tidewire Team, participants only | H-2 with DB-R (read replica) | 29.2 | 0 | 150 | 98 | No | No | Yes | 45647.1 | Yes | Yes | Yes | No |
| 13 | V-1 for everyone (today) | C-3 Tidewire Team, participants only | H-2 with DB-S (standby) | 29.2 | 0 | 150 | 98 | No | Yes | Yes | 48995.1 | Yes | Yes | Yes | No |
| 14 | V-1 for everyone (today) | C-3 Tidewire Team, participants only | H-3 Fernbank Edge | 29.2 | 0 | 472 | 240 | No | No | No | 51921.1 | Yes | Yes | Yes | No |
| 15 | V-1 for everyone (today) | C-3 Tidewire Pro, everyone including the public | H-1 present server | 29.2 | 0 | 50 | 26 | No | No | Yes | 39827.1 | Yes | Yes | Yes | No |
| 16 | V-1 for everyone (today) | C-3 Tidewire Pro, everyone including the public | H-1L larger server | 29.2 | 0 | 50 | 26 | No | No | Yes | 43139.1 | Yes | Yes | Yes | No |
| 17 | V-1 for everyone (today) | C-3 Tidewire Pro, everyone including the public | H-2 with DB-R (read replica) | 29.2 | 0 | 150 | 98 | No | No | Yes | 55847.1 | Yes | Yes | Yes | No |
| 18 | V-1 for everyone (today) | C-3 Tidewire Pro, everyone including the public | H-2 with DB-S (standby) | 29.2 | 0 | 150 | 98 | No | Yes | Yes | 59195.1 | Yes | Yes | Yes | No |
| 19 | V-1 for everyone (today) | C-3 Tidewire Pro, everyone including the public | H-3 Fernbank Edge | 29.2 | 0 | 472 | 240 | No | No | No | 62121.1 | Yes | Yes | Yes | No |
| 20 | V-2 for everyone | C-1 polling (today) | H-1 present server | 15.6243 | 0.0062 | 23 | 14 | No | No | Yes | 24915.6 | Yes | Yes | Yes | No |
| 21 | V-2 for everyone | C-1 polling (today) | H-1L larger server | 15.6243 | 0.0062 | 23 | 14 | No | No | Yes | 28227.6 | Yes | Yes | Yes | No |
| 22 | V-2 for everyone | C-1 polling (today) | H-2 with DB-R (read replica) | 15.6243 | 0.0062 | 123 | 86 | No | No | Yes | 40935.6 | Yes | Yes | Yes | No |
| 23 | V-2 for everyone | C-1 polling (today) | H-2 with DB-S (standby) | 15.6243 | 0.0062 | 123 | 86 | No | Yes | Yes | 44283.6 | Yes | Yes | Yes | No |
| 24 | V-2 for everyone | C-1 polling (today) | H-3 Fernbank Edge | 15.6243 | 0.0062 | 445 | 228 | No | No | No | 47209.6 | Yes | Yes | Yes | No |
| 25 | V-2 for everyone | C-2 our own WebSocket service | H-1 present server | 14 | 0.0186 | 113 | 64 | No | No | Yes | 29165.6 | Yes | Yes | Yes | No |
| 26 | V-2 for everyone | C-2 our own WebSocket service | H-1L larger server | 14 | 0.0186 | 113 | 64 | No | No | Yes | 32477.6 | Yes | Yes | Yes | No |
| 27 | V-2 for everyone | C-2 our own WebSocket service | H-2 with DB-R (read replica) | 14 | 0.0186 | 213 | 136 | No | No | No | 45185.6 | Yes | Yes | Yes | No |
| 28 | V-2 for everyone | C-2 our own WebSocket service | H-2 with DB-S (standby) | 14 | 0.0186 | 213 | 136 | No | Yes | No | 48533.6 | Yes | Yes | Yes | No |
| 29 | V-2 for everyone | C-3 Tidewire Team, participants only | H-1 present server | 14 | 0.0186 | 53 | 28 | No | No | Yes | 29797.1 | Yes | Yes | Yes | No |
| 30 | V-2 for everyone | C-3 Tidewire Team, participants only | H-1L larger server | 14 | 0.0186 | 53 | 28 | No | No | Yes | 33109.1 | Yes | Yes | Yes | No |
| 31 | V-2 for everyone | C-3 Tidewire Team, participants only | H-2 with DB-R (read replica) | 14 | 0.0186 | 153 | 100 | No | No | Yes | 45817.1 | Yes | Yes | Yes | No |
| 32 | V-2 for everyone | C-3 Tidewire Team, participants only | H-2 with DB-S (standby) | 14 | 0.0186 | 153 | 100 | No | Yes | Yes | 49165.1 | Yes | Yes | Yes | No |
| 33 | V-2 for everyone | C-3 Tidewire Team, participants only | H-3 Fernbank Edge | 14 | 0.0186 | 475 | 242 | No | No | No | 52091.1 | Yes | Yes | Yes | No |
| 34 | V-2 for everyone | C-3 Tidewire Pro, everyone including the public | H-1 present server | 14 | 0.0186 | 53 | 28 | No | No | Yes | 39997.1 | Yes | Yes | Yes | No |
| 35 | V-2 for everyone | C-3 Tidewire Pro, everyone including the public | H-1L larger server | 14 | 0.0186 | 53 | 28 | No | No | Yes | 43309.1 | Yes | Yes | Yes | No |
| 36 | V-2 for everyone | C-3 Tidewire Pro, everyone including the public | H-2 with DB-R (read replica) | 14 | 0.0186 | 153 | 100 | No | No | Yes | 56017.1 | Yes | Yes | Yes | No |
| 37 | V-2 for everyone | C-3 Tidewire Pro, everyone including the public | H-2 with DB-S (standby) | 14 | 0.0186 | 153 | 100 | No | Yes | Yes | 59365.1 | Yes | Yes | Yes | No |
| 38 | V-2 for everyone | C-3 Tidewire Pro, everyone including the public | H-3 Fernbank Edge | 14 | 0.0186 | 475 | 242 | No | No | No | 62291.1 | Yes | Yes | Yes | No |
| 39 | V-3 for everyone | C-1 polling (today) | H-1 present server | 10.3244 | 0.1304 | 50 | 22 | No | No | Yes | 36755.6 | Yes | Yes | Yes | No |
| 40 | V-3 for everyone | C-1 polling (today) | H-1L larger server | 10.3244 | 0.1304 | 50 | 22 | No | No | Yes | 40067.6 | Yes | Yes | Yes | No |
| 41 | V-3 for everyone | C-1 polling (today) | H-2 with DB-R (read replica) | 10.3244 | 0.1304 | 150 | 94 | No | No | Yes | 52775.6 | Yes | Yes | Yes | No |
| 42 | V-3 for everyone | C-1 polling (today) | H-2 with DB-S (standby) | 10.3244 | 0.1304 | 150 | 94 | No | Yes | Yes | 56123.6 | Yes | Yes | Yes | No |
| 43 | V-3 for everyone | C-1 polling (today) | H-3 Fernbank Edge | 10.3244 | 0.1304 | 472 | 236 | No | No | No | 59049.6 | Yes | Yes | Yes | No |
| 44 | V-3 for everyone | C-2 our own WebSocket service | H-1 present server | 8.7 | 0.2919 | 140 | 72 | No | No | Yes | 41005.6 | Yes | Yes | Yes | No |
| 45 | V-3 for everyone | C-2 our own WebSocket service | H-1L larger server | 8.7 | 0.2919 | 140 | 72 | No | No | Yes | 44317.6 | Yes | Yes | Yes | No |
| 46 | V-3 for everyone | C-2 our own WebSocket service | H-2 with DB-R (read replica) | 8.7 | 0.2919 | 240 | 144 | No | No | No | 57025.6 | Yes | Yes | Yes | No |
| 47 | V-3 for everyone | C-2 our own WebSocket service | H-2 with DB-S (standby) | 8.7 | 0.2919 | 240 | 144 | No | Yes | No | 60373.6 | Yes | Yes | Yes | No |
| 48 | V-3 for everyone | C-3 Tidewire Team, participants only | H-1 present server | 8.7 | 0.2919 | 80 | 36 | No | No | Yes | 41637.1 | Yes | Yes | Yes | No |
| 49 | V-3 for everyone | C-3 Tidewire Team, participants only | H-1L larger server | 8.7 | 0.2919 | 80 | 36 | No | No | Yes | 44949.1 | Yes | Yes | Yes | No |
| 50 | V-3 for everyone | C-3 Tidewire Team, participants only | H-2 with DB-R (read replica) | 8.7 | 0.2919 | 180 | 108 | No | No | Yes | 57657.1 | Yes | Yes | Yes | No |
| 51 | V-3 for everyone | C-3 Tidewire Team, participants only | H-2 with DB-S (standby) | 8.7 | 0.2919 | 180 | 108 | No | Yes | Yes | 61005.1 | Yes | Yes | Yes | No |
| 52 | V-3 for everyone | C-3 Tidewire Team, participants only | H-3 Fernbank Edge | 8.7 | 0.2919 | 502 | 250 | No | No | No | 63931.1 | Yes | Yes | Yes | No |
| 53 | V-3 for everyone | C-3 Tidewire Pro, everyone including the public | H-1 present server | 8.7 | 0.2919 | 80 | 36 | No | No | Yes | 51837.1 | Yes | Yes | Yes | No |
| 54 | V-3 for everyone | C-3 Tidewire Pro, everyone including the public | H-1L larger server | 8.7 | 0.2919 | 80 | 36 | No | No | Yes | 55149.1 | Yes | Yes | Yes | No |
| 55 | V-3 for everyone | C-3 Tidewire Pro, everyone including the public | H-2 with DB-R (read replica) | 8.7 | 0.2919 | 180 | 108 | No | No | Yes | 67857.1 | Yes | Yes | Yes | No |
| 56 | V-3 for everyone | C-3 Tidewire Pro, everyone including the public | H-2 with DB-S (standby) | 8.7 | 0.2919 | 180 | 108 | No | Yes | Yes | 71205.1 | Yes | Yes | Yes | No |
| 57 | V-3 for everyone | C-3 Tidewire Pro, everyone including the public | H-3 Fernbank Edge | 8.7 | 0.2919 | 502 | 250 | No | No | No | 74131.1 | Yes | Yes | Yes | No |

… (77 more rows in the original file)

**Sheet: Monthly use**

| Use in each calendar month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Crosstie and Tidewire allowances are by calendar month and do not carry forward, so the charges must be worked out month by month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Participant-minutes | Public minutes | Crosstie Business over, participants | Crosstie Growth over, participants | Crosstie Business over, everyone | GB, participants | GB, public | GB, everyone | Tidewire messages (million), participants | Over Team allowance (million) | Over Pro allowance (million) | Tidewire messages (million), everyone | Over Pro allowance, everyone (million) | Participant-days |
| 2026-07-01 | 751680 | 1937400 | 601680 | 711680 | 2539080 | 10147.7 | 26154.9 | 36302.6 | 15.5208 | 11 | 0 | 55.4718 | 31 | 1626 |
| 2026-08-01 | 87640 | 170800 | 0 | 47640 | 108440 | 1183.14 | 2305.8 | 3488.94 | 1.5123 | 0 | 0 | 4.4219 | 0 | 313 |
| 2026-09-01 | 95480 | 186760 | 0 | 55480 | 132240 | 1288.98 | 2521.26 | 3810.24 | 1.7776 | 0 | 0 | 5.2145 | 0 | 341 |
| 2026-10-01 | 444760 | 937360 | 294760 | 404760 | 1232120 | 6004.26 | 12654.4 | 18658.6 | 8.6151 | 4 | 0 | 26.6468 | 2 | 1127 |
| 2026-11-01 | 48720 | 95200 | 0 | 8720 | 0 | 657.72 | 1285.2 | 1942.92 | 0.921 | 0 | 0 | 2.7003 | 0 | 174 |
| 2026-12-01 | 84560 | 167440 | 0 | 44560 | 102000 | 1141.56 | 2260.44 | 3402 | 1.4122 | 0 | 0 | 4.1718 | 0 | 302 |
| 2027-01-01 | 334040 | 726600 | 184040 | 294040 | 910640 | 4509.54 | 9809.1 | 14318.6 | 6.1204 | 2 | 0 | 19.3552 | 0 | 849 |
| 2027-02-01 | 92400 | 180600 | 0 | 52400 | 123000 | 1247.4 | 2438.1 | 3685.5 | 1.6773 | 0 | 0 | 4.9164 | 0 | 330 |
| 2027-03-01 | 94080 | 183120 | 0 | 54080 | 127200 | 1270.08 | 2472.12 | 3742.2 | 1.7469 | 0 | 0 | 5.1072 | 0 | 336 |
| 2027-04-01 | 138600 | 270480 | 0 | 98600 | 259080 | 1871.1 | 3651.48 | 5522.58 | 2.534 | 0 | 0 | 7.4197 | 0 | 495 |
| 2027-05-01 | 86240 | 169680 | 0 | 46240 | 105920 | 1164.24 | 2290.68 | 3454.92 | 1.4686 | 0 | 0 | 4.3209 | 0 | 308 |
| 2027-06-01 | 79240 | 157920 | 0 | 39240 | 87160 | 1069.74 | 2131.92 | 3201.66 | 1.2475 | 0 | 0 | 3.699 | 0 | 283 |
| Year | 2337440 | 5183360 | 1080480 | 1857440 | 5726880 | 31555.4 | 69975.4 | 101531 | 44.5538 | 17 | 0 | 143.446 | 33 | 6484 |
| Check: participant- and public minutes agree with the Calendar |   |   |   |   | Agrees |   |   |   |   |   |   |   |   |   |

**Sheet: Blocked buyers**

| Buyer accounts whose connection blocked UDP on March 26 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| These buyers could not use the cheaper Crosstie plan. Purchases are by all channels, not online only. Company confidential. |   |   |   |   |   |   |
| Account | Name | Location | Type | Purchases, 12 months (\$) | Sessions blocked | Sessions that day |
| B-1413 | Red Gate Cattle Brokers | Oklahoma City, OK | Order buyer | 37,477,128.14 | 2 | 2 |
| B-1599 | Mulberry Flat Feeders LLC | Hereford, TX | Feedyard | 32,716,989.90 | 1 | 1 |
| B-1986 | Verdigris Cattle Brokers | Fort Smith, AR | Order buyer | 19,436,680.74 | 1 | 1 |
| B-1829 | Cow Skin Cattle Brokers | Joplin, MO | Order buyer | 18,377,953.87 | 2 | 2 |
| B-1553 | Double Aught Feedyard | Dodge City, KS | Feedyard | 12,186,569.88 | 1 | 1 |
| B-1828 | Cottonrock Feedyard | Guymon, OK | Feedyard | 10,599,244.50 | 1 | 2 |
| B-1565 | Red Gate Cattle Feeders | Lexington, NE | Feedyard | 7,750,965.26 | 1 | 1 |
| B-1751 | Kiamichi Gap Cattle Brokers | Fort Smith, AR | Order buyer | 5,362,624.31 | 1 | 1 |
| B-1068 | Walnut Prairie Feedyard | Guymon, OK | Feedyard | 4,529,903.84 | 1 | 1 |
| B-1410 | Red Gate Grazing LP | Harrison, AR | Stocker | 2,470,016.14 | 1 | 1 |
| B-1182 | Osage Trace Growers | Idabel, OK | Backgrounder | 1,484,489.70 | 1 | 1 |
| B-1420 | Salt Plains Feedyard | Hereford, TX | Feedyard | 918843 | 1 | 1 |
| Total |   |   |   | 153,311,409.21 |   |   |
| All buyers, ledger total |   |   |   | 445,570,023.59 |   |   |
| Share |   |   |   | 0.3441 |   |   |

**Sheet: Lots**

| Time available on each lot, March 26 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Time available = last ASK to HAMMER, as resolved April 8. All 161 lots offered are counted, sold or not. The three withdrawn lots have no hammer. |   |   |   |   |   |   |
| Lot | Opened | Last ASK | HAMMER | Time available (s) | Result | Lot length (s) |
| 1 | 2026-03-26 10:00 | 2026-03-26 10:01 | 2026-03-26 10:01 | 9.099 | Sold | 74.7 |
| 2 | 2026-03-26 10:02 | 2026-03-26 10:02 | 2026-03-26 10:03 | 7.196 | Sold | 58 |
| 3 | 2026-03-26 10:03 | 2026-03-26 10:04 | 2026-03-26 10:04 | 9.324 | Sold | 65.8 |
| 4 | 2026-03-26 10:05 | 2026-03-26 10:05 | 2026-03-26 10:06 | 6.631 | No sale | 61 |
| 5 | 2026-03-26 10:06 | 2026-03-26 10:08 | 2026-03-26 10:08 | 7.028 | Sold | 99.4 |
| 6 | 2026-03-26 10:08 | 2026-03-26 10:09 | 2026-03-26 10:09 | 5.564 | Sold | 62.5 |
| 7 | 2026-03-26 10:10 | 2026-03-26 10:11 | 2026-03-26 10:11 | 7.539 | Sold | 96.4 |
| 8 | 2026-03-26 10:12 | 2026-03-26 10:13 | 2026-03-26 10:13 | 9.506 | Sold | 82.9 |
| 9 | 2026-03-26 10:13 | 2026-03-26 10:14 | 2026-03-26 10:15 | 11.649 | Sold | 63.6 |
| 10 | 2026-03-26 10:15 | 2026-03-26 10:16 | 2026-03-26 10:17 | 6.158 | Sold | 96 |
| 11 | 2026-03-26 10:17 | 2026-03-26 10:18 | 2026-03-26 10:18 | 7.23 | Sold | 74.1 |
| 12 | 2026-03-26 10:19 | 2026-03-26 10:20 | 2026-03-26 10:20 | 10.414 | Sold | 105.2 |
| 13 | 2026-03-26 10:21 | 2026-03-26 10:22 | 2026-03-26 10:22 | 5.35 | No sale | 86 |
| 14 | 2026-03-26 10:23 | 2026-03-26 10:24 | 2026-03-26 10:24 | 12.246 | Sold | 83.4 |
| 15 | 2026-03-26 10:24 | 2026-03-26 10:26 | 2026-03-26 10:26 | 9.992 | Sold | 105.6 |
| 16 | 2026-03-26 10:27 | 2026-03-26 10:27 | 2026-03-26 10:27 | 5.873 | Sold | 57.9 |
| 17 | 2026-03-26 10:28 | 2026-03-26 10:29 | 2026-03-26 10:29 | 5.981 | Sold | 68.8 |
| 18 | 2026-03-26 10:29 | 2026-03-26 10:30 | 2026-03-26 10:30 | 8.471 | Sold | 62.3 |
| 19 | 2026-03-26 10:31 | 2026-03-26 10:32 | 2026-03-26 10:32 | 12.496 | Sold | 67.1 |
| 20 | 2026-03-26 10:32 | 2026-03-26 10:33 | 2026-03-26 10:33 | 4.039 | Sold | 72.1 |
| 21 | 2026-03-26 10:34 | 2026-03-26 10:35 | 2026-03-26 10:36 | 9.383 | Sold | 104.7 |
| 22 | 2026-03-26 10:36 | 2026-03-26 10:37 | 2026-03-26 10:37 | 8.651 | Sold | 60.5 |
| 23 | 2026-03-26 10:37 | 2026-03-26 10:39 | 2026-03-26 10:39 | 7.61 | Sold | 96.3 |
| 24 | 2026-03-26 10:39 | 2026-03-26 10:40 | 2026-03-26 10:40 | 3.256 | Sold | 51 |
| 25 | 2026-03-26 10:41 | 2026-03-26 10:42 | 2026-03-26 10:42 | 8.385 | Sold | 86.1 |
| 26 | 2026-03-26 10:42 | 2026-03-26 10:44 | 2026-03-26 10:44 | 9.917 | Sold | 87 |
| 27 | 2026-03-26 10:44 | 2026-03-26 10:45 | 2026-03-26 10:45 | 7.094 | Sold | 57.6 |
| 28 | 2026-03-26 10:46 | 2026-03-26 10:47 | 2026-03-26 10:47 | 6.054 | No sale | 53.5 |
| 29 | 2026-03-26 10:47 | 2026-03-26 10:48 | 2026-03-26 10:48 | 7.98 | Sold | 59.3 |
| 30 | 2026-03-26 10:49 | 2026-03-26 10:50 | 2026-03-26 10:50 | 9.209 | Sold | 92.5 |
| 31 | 2026-03-26 10:51 | 2026-03-26 10:52 | 2026-03-26 10:52 | 8.892 | Sold | 108.3 |
| 32 | 2026-03-26 10:53 | 2026-03-26 10:54 | 2026-03-26 10:54 | 9.844 | Sold | 57.7 |
| 33 | 2026-03-26 10:54 | 2026-03-26 10:55 | 2026-03-26 10:56 | 8.993 | No sale | 80.3 |
| 34 | 2026-03-26 10:56 | 2026-03-26 10:57 | 2026-03-26 10:57 | 4.767 | Sold | 60.7 |
| 35 | 2026-03-26 10:57 | 2026-03-26 10:58 | 2026-03-26 10:58 | 5.395 | Sold | 56.3 |
| 36 | 2026-03-26 10:59 | 2026-03-26 11:00 | 2026-03-26 11:00 | 9.771 | Sold | 73.8 |
| 38 | 2026-03-26 11:01 | 2026-03-26 11:01 | 2026-03-26 11:01 | 7.262 | Sold | 51.5 |
| 39 | 2026-03-26 11:02 | 2026-03-26 11:03 | 2026-03-26 11:03 | 6.398 | Sold | 74.1 |
| 40 | 2026-03-26 11:04 | 2026-03-26 11:05 | 2026-03-26 11:05 | 4.17 | Sold | 79.3 |
| 41 | 2026-03-26 11:05 | 2026-03-26 11:06 | 2026-03-26 11:06 | 11.193 | Sold | 70 |
| 42 | 2026-03-26 11:07 | 2026-03-26 11:08 | 2026-03-26 11:08 | 6.497 | Sold | 79.3 |
| 43 | 2026-03-26 11:09 | 2026-03-26 11:10 | 2026-03-26 11:10 | 8.746 | Sold | 104.8 |
| 44 | 2026-03-26 11:11 | 2026-03-26 11:12 | 2026-03-26 11:12 | 6.663 | Sold | 96 |
| 45 | 2026-03-26 11:13 | 2026-03-26 11:14 | 2026-03-26 11:14 | 9.267 | Sold | 65.4 |
| 46 | 2026-03-26 11:14 | 2026-03-26 11:16 | 2026-03-26 11:16 | 5.304 | Sold | 77.1 |
| 47 | 2026-03-26 11:16 | 2026-03-26 11:17 | 2026-03-26 11:18 | 7.755 | Sold | 86.2 |
| 48 | 2026-03-26 11:18 | 2026-03-26 11:20 | 2026-03-26 11:20 | 8.02 | No sale | 99.3 |
| 49 | 2026-03-26 11:20 | 2026-03-26 11:21 | 2026-03-26 11:21 | 6.796 | Sold | 80.4 |
| 50 | 2026-03-26 11:22 | 2026-03-26 11:23 | 2026-03-26 11:23 | 6.762 | Sold | 72.2 |
| 51 | 2026-03-26 11:23 | 2026-03-26 11:24 | 2026-03-26 11:24 | 6.465 | Sold | 58.8 |
| 52 | 2026-03-26 11:25 | 2026-03-26 11:26 | 2026-03-26 11:26 | 8.059 | Sold | 67.8 |
| 53 | 2026-03-26 11:26 | 2026-03-26 11:27 | 2026-03-26 11:28 | 9.636 | Sold | 67.6 |
| 54 | 2026-03-26 11:28 | 2026-03-26 11:29 | 2026-03-26 11:29 | 10.609 | Sold | 76.8 |
| 55 | 2026-03-26 11:30 | 2026-03-26 11:31 | 2026-03-26 11:31 | 10.323 | Sold | 66 |
| 56 | 2026-03-26 11:31 | 2026-03-26 11:32 | 2026-03-26 11:32 | 11.335 | Sold | 80.7 |
| 57 | 2026-03-26 11:33 | 2026-03-26 11:34 | 2026-03-26 11:34 | 8.843 | Sold | 72.5 |
| 58 | 2026-03-26 11:35 | 2026-03-26 11:36 | 2026-03-26 11:36 | 7.866 | Sold | 106.2 |

… (104 more rows in the original file)

**Sheet: Web actions**

| Every bid and Protect sent from a web page, March 26 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| "After the hammer" is seconds between the hammer and the action. A negative figure means it came before the hammer. |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Lot | Action | Account | Result | Reached server: seconds after hammer | Wait for console (s) | Shown on console: seconds after hammer | Sender's picture was behind by (s) | "Closed", but at our server before the hammer | If the sender's voice and picture had been V-4 relayed and C-3: seconds after hammer | If V-2 and C-3: seconds after hammer |
| 880432 | 1 | BID | B-1188 | closed | 8.135 | 1.37 | 9.505 | 20 | 0 | -10.665 | -3.565 |
| 880433 | 1 | BID | B-1986 | closed | 9.196 | 1.49 | 10.686 | 19.2 | 0 | -8.804 | -1.704 |
| 880440 | 2 | BID | B-1814 | accepted | -26.302 | 0.638 | -25.664 | 23.1 | 0 | -48.202 | -41.102 |
| 880447 | 2 | BID | B-1565 | closed | 1.543 | 1.664 | 3.207 | 23.2 | 0 | -20.457 | -13.357 |
| 880450 | 3 | BID | B-1751 | accepted | -38.794 | 1.612 | -37.182 | 22.2 | 0 | -59.794 | -52.694 |
| 880454 | 3 | BID | B-1927 | accepted | -27.702 | 1.07 | -26.632 | 24.5 | 0 | -51.002 | -43.902 |
| 880458 | 3 | BID | B-1386 | accepted | -16.875 | 1.731 | -15.144 | 20.2 | 0 | -35.875 | -28.775 |
| 880473 | 4 | BID | B-1013 | accepted | -12.422 | 1.514 | -10.908 | 20.7 | 0 | -31.922 | -24.822 |
| 880477 | 4 | PROTECT | C-4857 | accepted | -2.269 | 0.442 | -1.827 | 18.1 | 0 | -19.169 | -12.069 |
| 880479 | 4 | BID | B-1508 | closed | 11.454 | 0.668 | 12.122 | 25.2 | 0 | -12.546 | -5.446 |
| 880480 | 4 | BID | B-1674 | closed | 14.655 | 0.266 | 14.921 | 23.4 | 0 | -7.545 | -0.445 |
| 880481 | 4 | BID | B-1235 | closed | 14.872 | 1.958 | 16.83 | 19.8 | 0 | -3.728 | 3.372 |
| 880484 | 5 | BID | B-1068 | accepted | -73.886 | 1.363 | -72.523 | 23.2 | 0 | -95.886 | -88.786 |
| 880488 | 5 | BID | B-1123 | accepted | -60.729 | 0.184 | -60.545 | 22.2 | 0 | -81.729 | -74.629 |
| 880492 | 5 | BID | B-1164 | accepted | -46.028 | 0.876 | -45.152 | 19.2 | 0 | -64.028 | -56.928 |
| 880505 | 5 | BID | B-1762 | closed | 15.055 | 0.872 | 15.927 | 20.5 | 0 | -4.245 | 2.855 |
| 880525 | 7 | BID | B-1148 | accepted | -74.127 | 0.527 | -73.6 | 19.5 | 0 | -92.427 | -85.327 |
| 880548 | 7 | BID | B-1178 | closed | 2.59 | 0.343 | 2.933 | 17.1 | 0 | -13.31 | -6.21 |
| 880578 | 9 | BID | B-1148 | accepted | -21.122 | 0.871 | -20.251 | 19.5 | 0 | -39.422 | -32.322 |
| 880585 | 9 | BID | B-1257 | closed | 6.719 | 1.025 | 7.744 | 16.9 | 0 | -8.981 | -1.881 |
| 880590 | 10 | BID | B-1241 | accepted | -71.212 | 1.851 | -69.361 | 18.4 | 0 | -88.412 | -81.312 |
| 880592 | 10 | BID | B-1877 | accepted | -63.748 | 1.532 | -62.216 | 19.8 | 0 | -82.348 | -75.248 |
| 880610 | 10 | BID | B-1986 | closed | -0.221 | 1.405 | 1.184 | 19.2 | 1 | -18.221 | -11.121 |
| 880616 | 11 | BID | B-1565 | accepted | -42.001 | 1.091 | -40.91 | 23.2 | 0 | -64.001 | -56.901 |
| 880629 | 11 | BID | B-1175 | closed | 13.618 | 1.683 | 15.301 | 19.7 | 0 | -4.882 | 2.218 |
| 880642 | 12 | BID | B-1829 | accepted | -50.995 | 2.008 | -48.987 | 20.35 | 0 | -70.145 | -63.045 |
| 880648 | 12 | BID | B-1326 | accepted | -30.289 | 0.917 | -29.372 | 21 | 0 | -50.089 | -42.989 |
| 880656 | 12 | BID | B-1615 | closed | -0.821 | 1.03 | 0.209 | 22.9 | 1 | -22.521 | -15.421 |
| 880658 | 12 | BID | B-1927 | closed | 9.895 | 0.367 | 10.262 | 24.5 | 0 | -13.405 | -6.305 |
| 880661 | 13 | BID | B-1981 | accepted | -69.794 | 1.072 | -68.722 | 24.8 | 0 | -93.394 | -86.294 |
| 880681 | 13 | BID | B-1314 | accepted | -7.345 | 1.246 | -6.099 | 20 | 0 | -26.145 | -19.045 |
| 880685 | 13 | BID | B-1526 | closed | 22.874 | 0.52 | 23.394 | 26 | 0 | -1.926 | 5.174 |
| 880703 | 14 | BID | B-1829 | accepted | -14.639 | 1.707 | -12.932 | 20.35 | 0 | -33.789 | -26.689 |
| 880706 | 14 | BID | B-1235 | closed | 9.188 | 1.527 | 10.715 | 19.8 | 0 | -9.412 | -2.312 |
| 880709 | 15 | BID | B-1556 | accepted | -80.468 | 1.696 | -78.772 | 22.8 | 0 | -102.068 | -94.968 |
| 880738 | 16 | BID | B-1869 | below\_ask | -20.463 | 1.542 | -18.921 | 17.4 | 0 | -36.663 | -29.563 |
| 880760 | 17 | BID | B-1279 | accepted | -17.328 | 0.783 | -16.545 | 21 | 0 | -37.128 | -30.028 |
| 880767 | 17 | BID | B-1526 | closed | 6.432 | 0.724 | 7.156 | 26 | 0 | -18.368 | -11.268 |
| 880768 | 17 | BID | B-1810 | closed | 15.361 | 0.453 | 15.814 | 20.45 | 0 | -3.889 | 3.211 |
| 880784 | 18 | PROTECT | C-4087 | closed | 17.913 | 0.176 | 18.089 | 23.8 | 0 | -4.687 | 2.413 |
| 880787 | 19 | BID | B-1553 | accepted | -49.725 | 0.796 | -48.929 | 20.6 | 0 | -69.125 | -62.025 |
| 880795 | 19 | BID | B-1311 | accepted | -27.317 | 0.539 | -26.778 | 17.4 | 0 | -43.517 | -36.417 |
| 880820 | 20 | BID | B-1970 | closed | 23.571 | 0.491 | 24.062 | 25.5 | 0 | -0.729 | 6.371 |
| 880826 | 21 | BID | B-1386 | accepted | -71.027 | 1.389 | -69.638 | 20.2 | 0 | -90.027 | -82.927 |
| 880832 | 21 | BID | B-1526 | accepted | -49.078 | 1.735 | -47.343 | 26 | 0 | -73.878 | -66.778 |
| 880838 | 21 | BID | B-1829 | accepted | -30.99 | 1.686 | -29.304 | 20.35 | 0 | -50.14 | -43.04 |
| 880853 | 22 | BID | B-1062 | accepted | -28.729 | 1.793 | -26.936 | 25.2 | 0 | -52.729 | -45.629 |
| 880860 | 22 | PROTECT | C-4237 | closed | 10.874 | 0.346 | 11.22 | 18.5 | 0 | -6.426 | 0.674 |
| 880879 | 23 | BID | B-1594 | accepted | -28.393 | 1.693 | -26.7 | 23.8 | 0 | -50.993 | -43.893 |
| 880883 | 23 | BID | B-1789 | below\_ask | -13.289 | 0.183 | -13.106 | 18 | 0 | -30.089 | -22.989 |
| 880888 | 23 | BID | B-1632 | below\_ask | -4.879 | 1.589 | -3.29 | 19.75 | 0 | -23.429 | -16.329 |
| 880890 | 23 | BID | B-1170 | closed | 9.567 | 0.698 | 10.265 | 19.9 | 0 | -9.133 | -2.033 |
| 880891 | 23 | PROTECT | C-4648 | closed | 20.505 | 0.41 | 20.915 | 25.6 | 0 | -3.895 | 3.205 |
| 880898 | 24 | BID | B-1427 | accepted | -18.688 | 0.925 | -17.763 | 21.9 | 0 | -39.388 | -32.288 |
| 880900 | 24 | BID | B-1210 | accepted | -13.608 | 0.117 | -13.491 | 19.5 | 0 | -31.908 | -24.808 |
| 880902 | 24 | BID | B-1410 | accepted | -9.435 | 1.384 | -8.051 | 22.8 | 0 | -31.035 | -23.935 |
| 880907 | 24 | BID | B-1386 | closed | 14.989 | 1.931 | 16.92 | 20.2 | 0 | -4.011 | 3.089 |

… (323 more rows in the original file)

… (3 more sheets in the original file: Notes, Data\_Events, Data\_Sessions)
