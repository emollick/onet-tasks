# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Store\_Hub\_Architecture\_Description\_v1.0.docx

[Open the file](output/Store_Hub_Architecture_Description_v1.0.docx) · Word document, 533 KB

Architecture description, version 1.0. For decision by the Architecture Review Board, Thursday 25 June 2026. This page is for **Patricia Elliott, Marcus Gardner and Carl Richardson**.

**What you are asked to approve.** The Hub runs as three databases on the five servers we own. The first holds everything that must be right together: sales, loyalty, gift cards and the daily close. The second holds price book, inventory and fuel. The third is reporting. The first two have two live copies in Bakersfield and two in Las Vegas. Desert Star’s card journal stays in Tempe.

**Gift cards when the Las Vegas circuit is down.** Registers and pumps keep taking them. App reloads and bulk orders stop until it is back. This works because every register and pump sale is also kept on the store’s own controller for 35 days, and we can ask for it again. App and bulk orders have no such second copy.

What each of you would be signing for

|              | **You get**                                                                                                                                                                                       | **You accept**                                                                                                                                                                                                                                                                          |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Patricia** | Every load or redemption we confirm can be recovered if the Bakersfield building is gone. It is in Las Vegas, or, if the circuit was down, in the store’s journal. You can tell the auditors yes. | In outages (10.4 hours last year) register and pump entries are only in Bakersfield and the store. Rebuilding them takes up to about two hours after the move to Las Vegas. One is lost only if the building and that store’s controller are both destroyed before the circuit is back. |
| **Marcus**   | Registers and pumps accept cards through every outage. Expected 99.99% against the 99.95% you signed, planned work included.                                                                      | App, web and bulk stop for the whole outage: about 545 reloads a year, \$19,000. That is 99.88% against 99.5%. At each circuit drop the registers pause for up to 20 seconds. If Bakersfield is lost, up to 60 minutes.                                                                 |
| **Carl**     | A design inside DPS-04, with the numbers against the one-database picture below.                                                                                                                  | Three databases to patch and watch. Reporting has one live copy: up to 3 days to restore after a server loss, 5 business days after a building loss. One exception to DPS-04 4.2, for Quillview (Yolanda Bergstrom).                                                                    |

**One condition on Patricia’s signature.** The journal shows an approval number and an amount, not the card. We issue that number, so we will put the card’s internal id in it. Corvane must confirm the field takes 26 characters before the first store goes live. If it does not, and the Fresno route in section 5 does not work either, gift cards would have to stop in outages.

Why not one database

| **Test**                                                    | **One database (March sketch)**  | **This design**               | **Limit**             |
|-------------------------------------------------------------|----------------------------------|-------------------------------|-----------------------|
| **Las Vegas copy behind on a price-push night, today**      | 1.9 hours                        | None for sales and gift cards | 0 for gift cards      |
| **Daily close, if Las Vegas must confirm every commit**     | 5.3 hours, late on all 35 nights | 40 minutes                    | 2.5 hours             |
| **Log kept while reporting is down over a holiday weekend** | 802 GB, so reporting breaks      | 268 GB                        | 450 GB                |
| **Card numbers at Silver Mesa**                             | Copied there                     | None                          | Forbidden by contract |

**What it costs.** No purchase. On-hand follows sales by a minute or two instead of instantly. Tempe keeps running to the end of its lease, March 2029.

| **Decision**                                                        | **Approve or send back** | **Signature and date** |
|---------------------------------------------------------------------|--------------------------|------------------------|
| **Patricia Elliott, Treasurer (stored-value terms above)**          |                          |                        |
| **Marcus Gardner, SVP Store Operations (stored-value terms above)** |                          |                        |
| **Carl Richardson, VP Enterprise Architecture, for the board**      |                          |                        |

#### Contents and how to use this document

| 1   | Starting point                             | 2   |
|-----|--------------------------------------------|-----|
| 2   | Deployment view: what runs where           | 3   |
| 3   | Data-flow view: what moves                 | 4   |
| 4   | Decisions                                  | 5   |
| 5   | Stored value when Las Vegas is unreachable | 8   |
| 6   | Failure table                              | 9   |
| 7   | What cannot be met, and what we give up    | 10  |
| 8   | Assumptions                                | 10  |
| 9   | Open points                                | 11  |
| A   | Settings to build from                     | 12  |

The board needs page 1 and sections 4 to 7. Database operations builds from appendix A. The sums are in Store_Hub_placement_and_sizing_v1.0.xlsx; a sheet name in brackets, such as \[Slots\], says where a figure comes from.

A few words are used in one sense only. **Cluster**: one PostgreSQL instance with one log, as in DPS-04 1.2. **WAL**: that log. Every change is written to it first, and the copies are kept up to date by sending it. **Standby**: a live copy fed that way. **Synchronous**: the commit waits until the standby has it on disk. **Stored value**: gift cards, fleet prepaid and the app wallet. **The circuit**: MLW-40771, Bakersfield to Las Vegas.

#### 1 Starting point

The Hub has sixteen schemas, 463 stores that never close, five identical servers (32 cores, 20 TB of data space and 600 GB for WAL each) and a circuit with 100 Mbps for databases. Nothing can be bought before FY29 and the circuit cannot grow before February 2028. The sizes here are for mid-2029: today’s replay figures times 1.26, which is 8% a year for three years.

Four facts shape the design more than any preference:

- **Fourteen events must commit in one piece.** They fall into exactly two groups that never touch each other, so two databases are possible without breaking one of them \[Commit groups\].

- **The nightly price push writes more than the circuit can carry.** At 01:00 on a Wednesday all schemas together write 65 GB of WAL in the hour. The circuit carries 45.

- **The daily close commits one posting at a time.** Each posting locks a single control row per company until its commit returns. A wait added to that commit is multiplied by up to 1.8 million.

- **Silver Mesa may not hold card numbers, encrypted or not.** A standby is a byte-for-byte copy of its whole cluster, so a cluster that contains them can have no copy in Las Vegas.

#### 2 Deployment view: what runs where

(picture: Deployment drawing: three Bakersfield servers, two Las Vegas servers, Fresno etcd vote and Tempe card journal, with WAL streams between them)

Figure 1. Servers, clusters and replication in normal running

| **Cluster**        | **Holds**                                                                       | **In 3 years** | **Copies**                                 | **Who takes over**                                                              |
|--------------------|---------------------------------------------------------------------------------|----------------|--------------------------------------------|---------------------------------------------------------------------------------|
| **pg-bfl-core**    | sales, loyalty, sv_ledger, member, settle, ev_charge, promo, store_ref, lottery | 6.7 TB         | bfl-db1 (primary), bfl-db2, lv-db1, lv-db2 | bfl-db2 by itself, under 5 min. Las Vegas by a person’s decision, within 60 min |
| **pg-bfl-ops**     | inventory, pricebook, replen, tank_telem, fuel_price                            | 3.8 TB         | bfl-db2 (primary), bfl-db1, lv-db2, lv-db1 | bfl-db1 by itself, under 5 min. Las Vegas within 4 h                            |
| **pg-bfl-rpt**     | rpt                                                                             | 12.4 TB        | bfl-db3 only                               | Nobody. Restored from backup                                                    |
| **Not in the Hub** | ds_pay_journal                                                                  | 1.9 TB         | Tempe, as today                            | As today                                                                        |

bfl-db1 and bfl-db2 each carry one primary and the other’s standby. If either fails, the survivor runs both at 61% of its cores in the busiest hour of year 3. bfl-db3 runs at 68%, close to the 70% limit, and passes it after about three and a half years \[Servers\]. Las Vegas has room to run core and ops on one server.

#### 3 Data-flow view: what moves

(picture: Data-flow drawing: feeds F-01 to F-14 between stores, gateway, core, ops, reporting and outside parties)

Figure 2. Feeds in and out. Numbers are from the Feeds sheet of the inventory

| **Feed**                                       | **How it works now**                                                                                                                 | **Fresh within**   |
|------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| **F-01, F-02**                                 | Into core directly. A repeated message is recognised and answered, not stored again (D8)                                             | Seconds            |
| **F-03 core to reporting**                     | PostgreSQL logical replication into landing tables; a job turns them into facts every 5 minutes                                      | About 10 min       |
| **F-04, F-05 and the lottery and EV extracts** | Reporting fetches the day’s snapshot over a read-only link from 04:00. If it missed days, it fetches those too                       | Prior day by 06:00 |
| **F-06 journal file**                          | Sent only after the standbys hold the finished run (A7)                                                                              | By 04:00           |
| **F-07, F-08, F-13**                           | Unchanged, from or to the database that now holds the schema                                                                         | As today           |
| **F-09 sale to on-hand**                       | The sale writes a stock event in its own commit. ops collects events every minute and can take one twice without harm                | 1 to 2 min         |
| **F-10, F-11 offers, store master**            | Offers are written in core, beside loyalty. ops copies offers every 15 minutes and stores every hour; reporting copies stores hourly | 15 min, 1 h        |
| **F-12 campaign vendor**                       | From reporting, weekly. The file gains a list of erased members                                                                      | Weekly             |
| **F-14 disputes**                              | Journal side from Tempe. Sale side from reporting, by card token; next-day sales are enough                                          | Next day           |
| **F-15 lottery**                               | No longer a feed. lottery and settle are in one database                                                                             | At once            |

#### 4 Decisions

Each decision gives the options turned down and the figure that decided it. Tyler Smith’s sketch of 18 March is the starting option throughout. Three of its ideas stay: no transaction ever spans two databases, standbys stream from one primary, and sales are partitioned by month.

##### D1 Three clusters, not one

(picture: Bar chart: WAL per hour on 13 May 2026, 65 GB at 01:00 against a circuit capacity of 45 GB per hour)

Figure 3. WAL by hour on a price-push night. One database sends all of it ahead of, or mixed with, every gift card commit

| **The sketch says**                                  | **What the replay shows**                                                                                                                             | **Verdict**                           |
|------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| **One cluster on the circuit**                       | Two Las Vegas copies of 65 GB in an hour against 45. The copies fall 1.9 hours behind today and 2.8 hours in year 3. One copy would still fall behind | Does not fit                          |
| **ANY 1 of three standbys gives Treasury zero loss** | bfl-db2 is 0.2 ms away and always answers first. Nobody ever waits for Las Vegas, so nothing is guaranteed there                                      | No protection if the building is lost |
| **…so require Las Vegas instead**                    | Then the close waits 9.2 ms more per posting: 3.8 hours on the quietest night, 5.3 on the busiest. All 35 nights miss 04:00                           | Breaks R-12                           |
| **Quillview reads lv-db2**                           | 88 of the 177 statements in the 28 May log create, index or drop tables. A standby refuses them. It would also hold 13 months, not 7 years            | Cannot work                           |
| **Reporting could be fed by a slot instead**         | From one cluster, the slot holds 802 GB over the longest holiday gap (84.5 hours) against 450 allowed. In year 3, 1,010 GB                            | Breaks R-18                           |
| **ds_pay_journal comes along**                       | It would be copied to Silver Mesa. Agreement SM-2209, C.7, rules that out                                                                             | Breach of contract                    |
| **One server has the power**                         | Yes: 59% in year 3. CPU is not a reason to leave the sketch                                                                                           | Holds                                 |

**Turned down:** two clusters with reporting beside ops (78% of a server in year 3, limit 70%) or beside core (96%). More than three: the two commit groups cannot be split further, and nothing else is large enough to matter.

##### D2 Where the sixteen schemas go

| **Goes to**   | **Schemas**                                          | **What decides it**                                                                                                                                                    |
|---------------|------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **core**      | sales, loyalty, sv_ledger, settle                    | Points, cents-off, control FC-11 and the close all write them in one commit. DayBook has one connection string                                                         |
| **core**      | member, ev_charge                                    | Enrolment commits with loyalty. An EV session commits with its sale                                                                                                    |
| **core**      | promo, store_ref, lottery                            | Could go either way. Loyalty offers have a foreign key to promo, every sale refers to store_ref, and settle is lottery’s only reader. Together about 1 GB of WAL a day |
| **ops**       | inventory, pricebook, replen, tank_telem, fuel_price | Receipts, fuel deliveries, order runs and street price changes write them in one commit. Their only ties to core, stock and offers, may lag 15 and 30 minutes          |
| **reporting** | rpt                                                  | Writes its own work tables and needs 21 cores in year 3                                                                                                                |
| **Tempe**     | ds_pay_journal                                       | See D3                                                                                                                                                                 |

**Turned down:** inventory in core, which would keep the stock trigger as it is. It adds 44 GB of WAL a day. The slot would then hold 565 GB in year 3 against 450 \[Slots\].

##### D3 The Desert Star card journal stays in Tempe

It is 1.9 TB of encrypted card numbers and track data, and the key sits in the Tempe security module. Nothing in the Hub writes it or joins to it: StoreLink sends tokens only, and the disputes team looks up by token. **Turned down:** a place in core or ops (copied to Las Vegas, so forbidden); a cluster of its own in Bakersfield (allowed, but it brings card data onto servers that have none, still needs the Tempe key, and saves nothing, because the lease runs to March 2029 either way).

Disputes need 18 months. For the journal to be empty when the lease ends, the old payment switch must write its last record by **30 September 2027**. That date is Treasury’s to plan for (open point 7).

##### D4 Four copies of core and ops, one of reporting

Reporting will be 12.4 TB. Beside a copy of core it would fill 95% of a server’s disk, so a second copy of reporting costs us one copy of core \[Servers\]. The core copy is worth more. A second core copy in Las Vegas means that losing lv-db1 stops app reloads for a minute or so rather than for days. Reporting may be out for 72 hours under its own targets. **Turned down:** reporting in Las Vegas. Its feed would then stop with the circuit, and it would still have only one copy.

##### D5 Each login states how long its commits wait

| **Logins**                                          | **Commit waits for**              | **Why**                                                                                                                            |
|-----------------------------------------------------|-----------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **Stored value: store, app, bulk**                  | Bakersfield standby and Las Vegas | Patricia’s requirement. 28 ms for the two commits at p99; 60 allowed                                                               |
| **Sales without stored value, loyalty, member, EV** | Own disk only                     | Data loss of 5 minutes is accepted and registers must not depend on the circuit. The store journal covers a gap                    |
| **DayBook**                                         | Own disk only                     | 40 minutes on the busiest night, 50 in year 3. A failed close is cleared and run again (R-14); a re-run can start as late as 03:10 |

**Turned down for DayBook:** waiting for the Bakersfield standby (76 minutes in year 3; it would pass, but buys nothing that a re-run does not). Not waiting for disk at all (faster, but the WAL burst would exceed the bandwidth core is guaranteed). The vendor’s eight workers do not help: in a bench test with 8 workers and 8.7 ms of added delay, the control row let through 87 postings a second, against 1,752 with local commit \[Close\].

##### D6 Stored value is accepted by channel

This is the point Patricia and Marcus disagree on. Section 5 sets it out.

##### D7 Reporting is fed by one slot from core and by nightly fetch from ops

BI support works 07:00 to 18:30 with nobody on call. The longest stretch without anyone is 84.5 hours, whenever a holiday touches a weekend; the next is 2 to 6 July 2026. Over the worst such window core writes 268 GB today and 337 GB in year 3. The slot’s ceiling is set at **350 GB**, which lasts 88 hours in year 3. ops gets **100 GB**, so a server never holds more than 450. That is the side left short: in year 3 an outage that starts at 01:00 on a Wednesday and lasts over two hours would outrun it, and the Las Vegas copy of ops would have to be made again.

**Turned down:** a slot on ops as well (667 GB in year 3). The ops data is only needed as of the prior day, so ops keeps ten days of daily snapshots and reporting fetches whichever it has missed.

##### D8 What makes a sale the same sale

The key is banner, store, register, terminal serial, counter start, sequence and completion time. Eight keys were tested on the 12,082 sample messages, which hold 11,710 sales and 372 repeats \[Sale identity\]:

| **Unique on**                                       | **Counted twice** | **Real sales lost** | **Why it fails**                                                                        |
|-----------------------------------------------------|-------------------|---------------------|-----------------------------------------------------------------------------------------|
| **message_id (March sketch)**                       | 372               | 0                   | The controller makes a new one each time it sends                                       |
| **Store, register, sequence (the vendor’s advice)** | 0                 | 1,402               | 138 store numbers exist in both chains, and counters restart at 1                       |
| **With banner and business date added**             | 103               | 185                 | A reopened day changes the date; a re-imaged terminal restarts the count within the day |
| **This design**                                     | 0                 | 0                   |                                                                                         |

Sales are partitioned on completion time, not on arrival. Repeats arrived up to 33 days late, and PostgreSQL checks uniqueness only inside a partition: with the right key but arrival-month partitions, 10 repeats still got through. The vendor calls the counter start “informational”, so the message checksum is compared as well. Same key and different checksum goes to a person, never in the bin.

##### D9 Between clusters: an event, taken once

The sale and its stock event commit together in core. ops reads events every minute, records each one it has applied, and ignores it if it sees it again (DPS-04 3.3). After an outage it carries on from where it was. **Turned down:** writing to ops from the sale (DPS-04 3.1 and 3.2 rule it out, and ops down would mean stores down); a second replication slot (it would eat into the 450 GB that reporting needs).

##### D10 Removal and erasure

- **13 months.** On the first of each month the oldest month of sales is dropped as a partition. Drops and deletes are not published, so reporting keeps its 7 years. The foreign keys from sv_ledger and ev_charge to sales have to go: on a test build the drop failed while they existed. The stored-value entry carries the sale’s identity instead and lives for the life of the card plus 7 years.

- **Erasure.** Three places would have been missed. The stored message holds the phone number the customer keyed; it is now stripped before storage. Quillview’s work tables hold member keys; they are dropped after 28 days. A store can send an old sale again; intake checks for an erased member first. Every copy in the Hub is clean within 40 days of verification, against 45.

##### D11 The circuit is divided in three

Core is guaranteed 60 Mbps and goes first, ops takes what is left, and a small class for cluster votes sits above both. Core averages 28 Mbps in its busiest hour of year 3, but the first 18 minutes of the close run at 51, and gift card commits travel in the same stream \[Circuit\]. ops falls up to one hour behind on Wednesday nights in year 3. It is allowed four.

##### D12 A server fails over by itself, a site by a decision

Patroni with five etcd votes: two in Bakersfield, two in Las Vegas, one in Fresno, whose links do not share the circuit’s fiber. Losing either site, or the circuit, leaves a majority. **Turned down:** automatic moves to Las Vegas. After an outage the copy there is behind, and someone has to decide to take it and ask the stores to resend. Sixty minutes is enough for that.

#### 5 Stored value when Las Vegas is unreachable

Patricia needs a confirmed load or redemption to be recoverable with Bakersfield gone; we owe cardholders \$18.6 million. Marcus needs 99.95% at the register, planned work included: 263 minutes a year. The circuit was down 14 times last year for 623 minutes, 180 of them planned, and Tuan expects the same again.

| **Choice**                              | **Registers and pumps**                     | **If Bakersfield is lost**                                                                     | **Verdict**                                                 |
|-----------------------------------------|---------------------------------------------|------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| **A. No Las Vegas, no gift cards**      | 99.88%. About 11,100 refused tenders a year | Nothing lost                                                                                   | Fails 99.95%, even counting only unplanned outages (99.92%) |
| **B. Never wait for Las Vegas**         | 99.99%                                      | The last seconds are lost. App loads among them cannot be rebuilt                              | Fails Patricia’s test                                       |
| **C. Quorum of any one (March sketch)** | 99.99%                                      | Same as B, and hours instead of seconds on a price-push night: the near standby always answers | Fails Patricia’s test                                       |
| **D. By channel**                       | 99.99%                                      | Nothing confirmed is lost. Outage hours are rebuilt from store journals                        | **Recommended**                                             |
| **E. A third site in Fresno**           | 99.99%, and possibly the app too            | Nothing lost                                                                                   | Not yet: see below                                          |

**Why D works.** The two of them are asking about different things. 94% of entries come through a register or pump. For those, the controller writes the sale to its own mirrored disk before the receipt prints, keeps it for 35 days after delivery, and will send it again on request, approval number included. So there is a second copy outside Bakersfield even when the circuit is down. App reloads (4.6%) and bulk orders (1.3%) do not pass a controller. They have no second copy, so we do not confirm them without Las Vegas.

##### What happens, minute by minute

- **Circuit up.** Every stored-value commit waits for the Bakersfield standby and for Las Vegas. The customer sees nothing: 28 ms at p99.

- **Circuit drops.** Commits in progress hold for up to 20 seconds while the cluster notices. Then registers and pumps carry on with two copies in Bakersfield. The app says “try again in a few minutes”.

- **The app pressed twice.** Each reload carries its own number, so a second press finds the first one. The app is told “done” only after Las Vegas has been seen to hold the entry, and only then is the card payment taken.

- **Circuit back.** Las Vegas catches up first. Then the app opens again, without anyone doing anything.

- **Bakersfield lost during an outage.** Las Vegas takes over within 60 minutes. The stores resend everything since the copy stopped, at a pace the hub sets. In the longest outage at year-3 volume that takes about two more hours. Until then, a card used during the outage can show its old balance.

What is signed

|                                          | **Statement**                                                                                                                                                                                                                                                                                                                                                                                                                             |
|------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Patricia Elliott, Treasurer**          | I accept that while the circuit is down, register and pump entries are protected by two servers in Bakersfield and the journal in the store, and not by Las Vegas. On last year’s figures that is 0.12% of the year. The most that would rest on journals at one time is about \$53,000, in the longest outage at average May rates. I accept that balances may be out of date for about two hours after a move made in those conditions. |
| **Marcus Gardner, SVP Store Operations** | I accept that app and web reloads and bulk orders stop whenever Las Vegas cannot confirm them: 10.4 hours on last year’s figures. I accept a pause of up to 20 seconds at the register each time the circuit drops, and up to 60 minutes if Bakersfield is lost.                                                                                                                                                                          |

**The condition.** A journaled tender shows svAuth and an amount, but not which card. Without the card, a resent redemption cannot be posted. The hub issues svAuth, so the number will carry load or redemption, the issuing site, the card’s internal id, a serial and a check number: 26 characters (A5). SL-310 does not give a length for the field. Deepa needs Corvane’s answer, and one resend from a test store, before Patricia signs.

**If Corvane says no, choice E.** Both Fresno links run apart from the circuit. On paper core WAL fits through them (100 Mbps, about 18 ms round trip, 40 ms for two commits), which would keep Las Vegas synchronous in most outages and let the app stay open too. It is not chosen now because the pack has no outage history or usage for those links, and they serve a district office. Tuan can say whether it is allowed (open point 2). Until one of the two is proven, the honest answer during an outage is choice A.

**If Las Vegas itself is lost for days,** the app stays closed. R-03 allows 44 hours a year. Patricia can open it earlier by signing a dated override, which then accepts two servers in one building. From day 30 the store journals begin to run out as well, so by then a copy outside Bakersfield must exist again.

#### 6 Failure table

Stored value is “SV” here. Times are limits; most will be shorter.

[TABLE]

Feeds

| **Feed stops**                              | **Effect and recovery**                                                                                                                                                                                    |
|---------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **F-01 stores**                             | Stores keep selling and send later. Gift cards and loyalty need the hub and are refused in that store. Nothing is lost                                                                                     |
| **F-02 gateway**                            | App shows “try again”. Nothing is lost                                                                                                                                                                     |
| **F-03 to reporting**                       | Core keeps its WAL for 88 hours in year 3, longer today. The feed catches up by itself. After that the slot is cut off and the landing tables must be refilled from core, which has the data for 12 months |
| **F-04, F-05, lottery, EV**                 | Missed days are fetched next time, up to 10 days back                                                                                                                                                      |
| **F-06 journal file**                       | The close can start again until 03:10 and still make 04:00. After that, a manual journal                                                                                                                   |
| **F-07 price file, F-08 street price**      | Stores and signs keep the last price. Both resume when ops is back                                                                                                                                         |
| **F-09 stock events**                       | On-hand stands still, then catches up an hour of events per run. Events are kept 14 days                                                                                                                   |
| **F-10, F-11 offers, stores**               | The last copy stays in use                                                                                                                                                                                 |
| **F-12 vendor, F-13 tokens, F-14 disputes** | Picked up at the next run. Disputes lose the sale side while reporting is out                                                                                                                              |

#### 7 What cannot be met, and what we give up

| **Requirement**                                        | **Where it falls short**                                                                                                                 | **What we give up**                                                                                                                  |
|--------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **R-04: 60 ms at p99**                                 | On the Barstow path two commits take 66 ms. The circuit ran degraded for 958 minutes last year: 0.18% of the year, but 1.3% of July 2025 | The p99 in a month like that. Over a year it holds. Dropping Las Vegas instead would cost far more than 6 ms                         |
| **R-01 and zero loss together**                        | Not possible for every channel with this circuit                                                                                         | App, web and bulk during outages                                                                                                     |
| **5-minute data loss at site loss, for member and EV** | Not met if Bakersfield is lost while the circuit is down                                                                                 | Enrolments and EV sessions since the drop. They have no store journal                                                                |
| **rpt: 24 h loss, 72 h and 5 business days**           | No room for a second live copy                                                                                                           | Independence from the backup plan. 12.4 TB cannot cross the circuit in time (11.5 days), so a restorable copy is needed on each site |
| **R-21: every live copy**                              | The Hub is covered. The campaign vendor’s files and the staging replay build are not                                                     | Nothing yet: open points 4 and 5                                                                                                     |
| **Tempe switched off**                                 | Not before its records are 18 months old                                                                                                 | The early saving. The lease runs on in any case                                                                                      |

All other numbered requirements are met; \[Requirements\] lists each one.

#### 8 Assumptions

- CPU and WAL come from 27 April to 31 May, which includes the Memorial Day weekend. Thanksgiving and July may run higher. The tightest margins are the slot ceiling (4% in year 3) and bfl-db3 (0.8 cores).

- Not measured: the CPU cost of a standby and of the feed (1 and 0.5 cores), 1 ms of statement time per stored-value commit, and 20 seconds to notice a lost circuit.

- Patricia’s requirement covers what we confirmed to a customer. A tender still waiting for approval was not confirmed.

- A sale keeps the trading day of its first arrival. Later dates are logged for Finance.

- 13 months is read as a ceiling. Sales are between 12 and 13 months old when they are dropped.

- The gateway, intake service and DayBook can run in Las Vegas. The pack covers the databases only.

- R-01 is measured to the hub commit. The database part is 99.99%. The pack has no figures for the store links.

- DayBook’s connection string accepts a list of hosts or a service name. If it does not, it gets a DNS alias that is moved at failover.

- Price files are due at 04:30 store time. In winter that is 03:30 Pacific in Arizona, and the replay push still writes after 03:00. This design does not change that, but Merchandising should watch it.

- member_key in sales is the loyalty account id. The inventory calls it “the loyalty surrogate”.

- The decision to move to Las Vegas is Deepa Vandenberg’s, or her named deputy’s.

#### 9 Open points

|        | **Point**                                                                                                                                    | **Owner**         | **Needed by**         |

… (the rest is in the original file)

## Store\_Hub\_placement\_and\_sizing\_v1.0.xlsx

[Open the file](output/Store_Hub_placement_and_sizing_v1.0.xlsx) · Excel workbook, 452 KB

**Sheet: Read me**

| Store Hub database platform: placement, sizing and timing |   |   |   |   |
|---|---|---|---|---|
| Working behind the architecture description v1.0, for the Architecture Review Board of 25 June 2026 |   |   |   |   |
| Main results |   | Value | Limit | Result |
| Commits | Same-commit events split across clusters | 0 | 0 | OK |
| CPU | Busiest server in normal running, year 3 (bfl-db3) | 0.6762 | 0.7 | OK |
| CPU | One Bakersfield server carrying core and ops, year 3 | 0.6057 | 0.7 | OK |
| WAL volume | Slots at both ceilings, GB per server | 450 | 450 | OK |
| Reporting | Held over the longest holiday gap, year 3, GB | 336.988 | 350 | OK |
| Circuit | ops behind at the worst hour, year 3, hours | 1.0143 | 4 | OK |
| Close | Longest night, year 3, minutes | 49.8533 | 150 | OK |
| Stored value | Registers and pumps, minutes lost a year | 13.6667 | 262.8 | OK |
| Stored value | App, web and bulk, hours lost a year | 10.6111 | 43.8 | OK |
| Stored value | Two commits at p99, ms | 27.52 | 60 | OK |
| Sheet | What it answers |   |   |   |
| Inputs | Every number that can be changed, with its source. Assumptions are in a block of their own |   |   |   |
| Placement | All sixteen schemas: cluster, reason, changes, copies, recovery. Column D drives the rest |   |   |   |
| Commit groups | The 26 business events against the placement |   |   |   |
| Servers | CPU, disk and WAL volume per server, normal and after each failure |   |   |   |
| Slots | Holiday gaps and how much WAL is kept for reporting |   |   |   |
| Circuit | What crosses to Las Vegas, and why core gets 60 Mbps |   |   |   |
| Close | 35 nights of DayBook under three commit settings |   |   |   |
| Stored value | Circuit history, the four choices, availability, latency |   |   |   |
| Resend | How fast store journals can be taken back in |   |   |   |
| Sale identity | Eight candidate keys against 12,082 messages |   |   |   |
| One cluster | The March sketch against the same figures |   |   |   |
| Requirements | Every R number, met or not, and what is given up |   |   |   |
| Hourly | 840 hours of sums by cluster, rolling windows and backlog |   |   |   |
| Replay data | The replay file, one row per hour |   |   |   |
| Blue on yellow: can be changed. Black: calculated or copied from a source file. 1 GB = 10^9 bytes. Times are Pacific. |   |   |   |   |
| CPU and WAL come from 27 April to 31 May only. July and Thanksgiving may run higher; the headroom column in Servers shows how much room that leaves. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow can be changed. Everything else in the workbook follows from these cells and from the replay data. |   |   |   |
| Input | Value | Unit | Where it comes from |
| Growth and limits |   |   |   |
| Transaction growth per year | 0.08 |   | Requirements rev 5, section 7 (Finance planning rate) |
| Years sized for | 3 | years | DPS-04 2.1 |
| Growth factor | 1.2597 | x | Calculated |
| Cores per server | 32 | cores | Inventory, Servers |
| CPU ceiling, hourly average | 0.7 |   | DPS-04 2.2 |
| Data volume per server | 20000 | GB | Inventory, Servers |
| WAL volume per server | 600 | GB | Inventory, Servers. One volume per server, shared by every cluster on it (DPS-04 1.3) |
| Share of the WAL volume slots may hold | 0.75 |   | DPS-04 2.3 |
| WAL that slots may hold per server | 450 | GB | Calculated |
| max\_slot\_wal\_keep\_size, pg-bfl-core | 350 | GB | Set by this design. See Slots |
| max\_slot\_wal\_keep\_size, pg-bfl-ops | 100 | GB | Set by this design. See Slots |
| Circuit MLW-40771 |   |   |   |
| Usable database bandwidth | 100 | Mbps | Inventory, Network (hard cap, no change before Feb 2028) |
| The same, per hour | 45 | GB/h | Calculated |
| Round trip p50 | 8.7 | ms | Inventory, Network (May 2026) |
| Round trip p99 | 11.8 | ms | Inventory, Network (May 2026) |
| Round trip on the Barstow path | 31 | ms | Inventory, Network |
| Round trip on either server LAN | 0.2 | ms | Inventory, Network ("under 0.2 ms") |
| WAL flush, every server | 0.48 | ms | DayBook run log, pg\_test\_fsync |
| Close |   |   |   |
| Close starts | 01:30 | PT | Requirements R-12 |
| Journal file due | 04:00 | PT | Requirements R-12 |
| Assumptions made for this design (not measured) |   |   |   |
| CPU to replay one standby copy | 1 | cores | Assumption. Standby replay is mostly one process. Measure on first build |
| CPU to send or apply the reporting feed | 0.5 | cores | Assumption. Measure on first build |
| Statement time per stored-value commit | 1 | ms | Assumption. Lookup, insert and balance update by key, in memory |
| Longest pause when a synchronous copy drops | 20 | s | wal\_sender\_timeout 10 s + Patroni loop 5 s, rounded up. Bench test released 4 s after the 10 s timeout; Patroni itself not tested |
| Pause for a planned switchover | 60 | s | Assumption |
| Planned switchovers of the core primary per year | 4 |   | Assumption: quarterly patching |
| Unplanned server failover, once a year | 5 | min | Inventory, rto\_server\_loss for sv\_ledger |
| Move to Las Vegas if Bakersfield is lost | 60 | min | Inventory, rto\_site\_loss for sv\_ledger |

**Sheet: Placement**

| Where the sixteen schemas end up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change the cluster in column D (core, ops, rpt, outside) and the commit test, CPU, WAL and circuit sums follow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Schema | Business owner | Size today GB | Cluster | Why it goes there | What changes in the schema | Size in 3 years GB | WAL GB/day today | Card numbers? | Bakersfield copies | Las Vegas copies | Data loss allowed | Data loss in this design, site loss | Server loss: allowed | Server loss: this design | Site loss: allowed |
| sales | Store Operations, M. Gardner | 3480 | core | BT-02, 04, 05, 11, 18, 24 and 25 write it together with loyalty, sv\_ledger, settle and ev\_charge in one commit | Unique on the sale identity, not message\_id. Partition on txn\_utc. Strip phone number and member key from the stored message | 4383.8 | 37.6526 | No | 2 | 2 | 5 min | Circuit up: seconds (stored value: none). Circuit down at that moment: see Stored value | 5 min | under 5 min | 60 min |
| loyalty | Marketing / Store Ops | 1120 | core | BT-02 and BT-03: points and cents-off commit with the sale | None | 1410.88 | 12.7733 | No | 2 | 2 | 5 min | Circuit up: seconds (stored value: none). Circuit down at that moment: see Stored value | 5 min | under 5 min | 60 min |
| sv\_ledger | Treasury, P. Elliott | 212 | core | Control FC-11 (BT-04, BT-05): the entry commits with the sale. DayBook updates it (BT-11) | Drop the foreign key to sales: it would block the 13-month removal while entries live for card life + 7 years | 267.059 | 2.137 | No | 2 | 2 | See Treasury mail | Circuit up: seconds (stored value: none). Circuit down at that moment: see Stored value | 5 min | under 5 min | 60 min |
| member | Privacy, F. Thomas | 96 | core | BT-09: enrolment commits with loyalty. loyalty.account refers to member.profile | Name, email only go to reporting; phone, plate and birth month do not | 120.932 | 1.2221 | No | 2 | 2 | 5 min | Circuit up: seconds (stored value: none). Circuit down at that moment: see Stored value | 5 min | under 5 min | 60 min |
| settle | Finance Ops | 340 | core | DayBook has one connection string and one commit per posting across settle, sales and sv\_ledger (BT-11) | Vendor schema untouched. Login daybook\_svc runs with synchronous\_commit = local | 428.302 | 8.8759 | No | 2 | 2 | Re-runnable, see R-14 | Circuit up: seconds (stored value: none). Circuit down at that moment: see Stored value | 1 h | under 5 min | 4 h |
| ev\_charge | Fuel Ops | 18 | core | BT-18: session closes in the same commit as the sale | Drop the foreign key to sales (same reason as sv\_ledger) | 22.6748 | 1.1182 | No | 2 | 2 | 5 min | Circuit up: seconds (stored value: none). Circuit down at that moment: see Stored value | 15 min | under 5 min | 60 min |
| promo | Merchandising | 9 | core | loyalty.offer\_issued has a foreign key to promo.offer. The pricebook side (BT-17) tolerates the 30-minute cycle | Add banner to offer\_store | 11.3374 | 0.6139 | No | 2 | 2 | 24 h | Circuit up: seconds (stored value: none). Circuit down at that moment: see Stored value | 1 h | under 5 min | 8 h |
| store\_ref | Store Operations | 3 | core | sales.txn\_header refers to it at every insert. Other databases take a copy hourly (BT-22 asks for next morning) | Master copy. Key is banner + store\_no | 3.7791 | 0.0599 | No | 2 | 2 | 24 h | Circuit up: seconds (stored value: none). Circuit down at that moment: see Stored value | 1 h | under 5 min | 8 h |
| lottery | Finance Ops | 6 | core | Its one consumer is settle (BT-19). Same database, so the manual CSV step goes away. 0.4 GB of WAL a day | Add banner to daily\_recon | 7.5583 | 0.3531 | No | 2 | 2 | 24 h | Circuit up: seconds (stored value: none). Circuit down at that moment: see Stored value | 8 h | under 5 min | 24 h |
| inventory | Supply Chain | 960 | ops | BT-13, 14 and 21 commit with replen, pricebook and tank\_telem. The link to sales (BT-08) may be 15 minutes behind | The trigger on txn\_line is replaced by sales.stock\_event, applied every minute. Add banner to fuel\_book | 1209.32 | 44.3285 | No | 2 | 2 | 4 h | Up to about 1 h behind on price-push nights; up to 4 h with the circuit down | 30 min | under 5 min | 8 h |
| pricebook | Merchandising | 1240 | ops | BT-13 and BT-16: cost moves with on-hand, pump price with sign. Writes about half of the WAL and is kept off the core stream | Add banner to push\_ack | 1562.04 | 60.0099 | No | 2 | 2 | 24 h | Up to about 1 h behind on price-push nights; up to 4 h with the circuit down | 1 h | under 5 min | 8 h |
| replen | Supply Chain | 310 | ops | BT-13, 14 and 21 commit with inventory | Add banner to suggested\_order | 390.511 | 10.3879 | No | 2 | 2 | 4 h | Up to about 1 h behind on price-push nights; up to 4 h with the circuit down | 1 h | under 5 min | 8 h |
| tank\_telem | Fuel Ops | 520 | ops | BT-14: fuel delivery commits with inventory and replen | None | 655.05 | 16.7795 | No | 2 | 2 | 4 h | Up to about 1 h behind on price-push nights; up to 4 h with the circuit down | 30 min | under 5 min | 8 h |
| fuel\_price | Fuel Ops | 14 | ops | BT-16: street price commits with pricebook | Add banner to posted\_price | 17.636 | 0.7089 | No | 2 | 2 | 4 h | Up to about 1 h behind on price-push nights; up to 4 h with the circuit down | 30 min | under 5 min | 8 h |
| ds\_pay\_journal | Treasury / Payments | 1910 | outside | Card numbers (pan\_enc, trk2\_enc). Silver Mesa clause C.7 forbids them in any form, and the key is in the Tempe HSM | Stays on the Tempe host, which is in lease to Mar 2029. Not loaded into the Hub. No update is needed for new sales: StoreLink sends tokens only | 2406.05 | 4.9901 | Yes | 0 | 0 | 4 h | Unchanged (Tempe) | 8 h | Unchanged | 24 h |
| rpt | BI, Y. Bergstrom | 9870 | rpt | Quillview writes work tables, so it needs its own writable primary. 16.8 cores at 07:00 does not fit beside anything else | store\_no must carry the banner, because Quillview joins on store\_no alone | 12433.4 | 0 | No | 1 | 0 | 24 h | Last backup | 72 h | 72 h, from backup | 5 bus. days |
| Totals by cluster |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cluster | Schemas | Size today GB |   |   |   | Size in 3 years GB | WAL GB/day today |   |   |   |   |   |   |   |   |
| core | 9 in pg-bfl-core | 5284 |   |   |   | 6656.32 | 64.8059 |   |   |   |   |   |   |   |   |
| ops | 5 in pg-bfl-ops | 3044 |   |   |   | 3834.56 | 132.215 |   |   |   |   |   |   |   |   |
| rpt | 1 in pg-bfl-rpt | 9870 |   |   |   | 12433.4 | 0 |   |   |   |   |   |   |   |   |
| outside | 1 in Tempe, not in the Hub | 1910 |   |   |   | 2406.05 | 4.9901 |   |   |   |   |   |   |   |   |
| WAL for rpt was not captured in the replay, so its 0.0 means unknown. It never crosses the circuit in this design. Sizes grow with transactions; the 13-month, 25-month and 7-year windows are already full, so this is the right shape for them and slightly high for the ledgers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Commit groups**

| Which events write what, and whether the split keeps them whole |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| An x marks a schema the event writes today. The cluster row is read from Placement. A same-commit event that touches two clusters shows SPLIT. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Cluster | core | core | core | core | core | core | core | core | core | ops | ops | ops | ops | ops |
| BT | Event | sales | loyalty | sv\_ledger | member | settle | ev\_charge | promo | store\_ref | lottery | inventory | pricebook | replen | tank\_telem | fuel\_price |
| BT-01 | Indoor or pump sale arrives from store | x |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BT-02 | Points accrue on a sale | x | x |   |   |   |   |   |   |   |   |   |   |   |   |
| BT-03 | Cents-off redemption at pump | x | x |   |   |   |   |   |   |   |   |   |   |   |   |
| BT-04 | Stored-value redemption in store | x |   | x |   |   |   |   |   |   |   |   |   |   |   |
| BT-05 | Stored-value load in store | x |   | x |   |   |   |   |   |   |   |   |   |   |   |
| BT-06 | App or web wallet reload |   |   | x |   |   |   |   |   |   |   |   |   |   |   |
| BT-07 | Corporate bulk gift card order |   |   | x |   | x |   |   |   |   |   |   |   |   |   |
| BT-08 | Sale reduces on-hand | x |   |   |   |   |   |   |   |   | x |   |   |   |   |
| BT-09 | Member enrols |   | x |   | x |   |   |   |   |   |   |   |   |   |   |
| BT-10 | Member erasure |   | x |   | x |   |   |   |   |   |   |   |   |   |   |
| BT-11 | Daily close | x |   | x |   | x |   |   |   |   |   |   |   |   |   |
| BT-12 | Nightly price book push |   |   |   |   |   |   |   |   |   |   | x |   |   |   |
| BT-13 | Merchandise receipt against PO |   |   |   |   |   |   |   |   |   | x | x | x |   |   |
| BT-14 | Fuel delivery booked |   |   |   |   |   |   |   |   |   | x |   | x | x |   |
| BT-15 | Tank and dispenser polling |   |   |   |   |   |   |   |   |   |   |   |   | x |   |
| BT-16 | Street price change |   |   |   |   |   |   |   |   |   |   | x |   |   | x |
| BT-17 | Promotion published |   |   |   |   |   |   | x |   |   |   | x |   |   |   |
| BT-18 | EV session closes | x |   |   |   |   | x |   |   |   |   |   |   |   |   |
| BT-19 | Lottery recon |   |   |   |   | x |   |   |   | x |   |   |   |   |   |
| BT-20 | Cycle count |   |   |   |   |   |   |   |   |   | x |   |   |   |   |
| BT-21 | Suggested order run |   |   |   |   |   |   |   |   |   | x |   | x |   |   |
| BT-22 | Store master change |   |   |   |   |   |   |   | x |   |   |   |   |   |   |
| BT-23 | Dispute lookup |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BT-24 | Refund or void | x | x | x |   |   |   |   |   |   |   |   |   |   |   |
| BT-25 | Tender correction after close | x |   |   |   | x |   |   |   |   |   |   |   |   |   |
| BT-26 | Nightly lottery, EV and tank extract to rpt |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Same-commit events split by this placement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result: the same-commit events form exactly two groups. {sales, loyalty, sv\_ledger, member, settle, ev\_charge} and {inventory, pricebook, replen, tank\_telem, fuel\_price}. Only BT-08 and BT-17 join them, and both may lag. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Servers**

| Server sizing: CPU, disk and WAL volume |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Limits from DPS-04 2.1 to 2.3. CPU is the busiest hour of the replay for the clusters that share the server in that hour, grown, plus the assumed cost of standbys and the feed. |   |   |   |   |   |   |   |
| CPU, busiest hour |   |   |   |   |   |   |   |
| Server and situation | Runs | Peak in replay, cores | In 3 years | Standbys and feed, cores | Total cores | % of server | Test (70%) |
| bfl-db1, normal | core primary, ops standby | 9.55 | 12.0302 | 1.5 | 13.5302 | 0.4228 | OK, headroom 8.9 cores |
| bfl-db2, normal | ops primary, core standby | 10.93 | 13.7687 | 1 | 14.7687 | 0.4615 | OK, headroom 7.6 cores |
| bfl-db3, normal | rpt primary | 16.78 | 21.138 | 0.5 | 21.638 | 0.6762 | OK, headroom 0.8 cores |
| lv-db1 or lv-db2, normal | core and ops standbys | 0 | 0 | 2 | 2 | 0.0625 | OK, headroom 20.4 cores |
| bfl-db2 after bfl-db1 fails | core and ops primaries | 14.99 | 18.8831 | 0.5 | 19.3831 | 0.6057 | OK, headroom 3.0 cores |
| bfl-db1 after bfl-db2 fails | core and ops primaries | 14.99 | 18.8831 | 0.5 | 19.3831 | 0.6057 | OK, headroom 3.0 cores |
| lv-db1 after Bakersfield is lost | core primary, ops standby. Reporting off | 9.55 | 12.0302 | 1 | 13.0302 | 0.4072 | OK, headroom 9.4 cores |
| lv-db2 after Bakersfield is lost | ops primary, core standby. Reporting off | 10.93 | 13.7687 | 1 | 14.7687 | 0.4615 | OK, headroom 7.6 cores |
| Last Las Vegas server, Bakersfield lost | core and ops primaries. Reporting off | 14.99 | 18.8831 | 0 | 18.8831 | 0.5901 | OK, headroom 3.5 cores |
| Arrangements turned down on CPU |   |   |   |   |   |   |   |
| Arrangement | Runs | Peak in replay, cores | In 3 years | Standbys and feed, cores | Total cores | % of server | Test (70%) |
| Reporting beside ops | ops and rpt primaries | 19.45 | 24.5014 | 0.5 | 25.0014 | 0.7813 | FAILS, headroom -2.6 cores |
| Reporting beside core | core and rpt primaries | 24.09 | 30.3465 | 0.5 | 30.8465 | 0.964 | FAILS, headroom -8.4 cores |
| One cluster, all but rpt | 15 schemas, one primary | 15.08 | 18.9965 | 0 | 18.9965 | 0.5936 | OK, headroom 3.4 cores |
| One cluster passes on CPU. It is turned down on WAL, the circuit, the close and card data, not on CPU. |   |   |   |   |   |   |   |
| Years until bfl-db3 reaches 70% | Reporting grows at the planning rate |   | 3.4602 |   |   |   |   |
| Disk in 3 years |   |   |   |   |   |   |   |
| Server | Holds | Data GB |   |   |   | % of volume | Test (80%, working limit) |
| bfl-db1, bfl-db2, lv-db1, lv-db2 (each) | one copy of core, one of ops | 10490.9 |   |   |   | 0.5245 | OK |
| bfl-db3 | rpt | 12433.4 |   |   |   | 0.6217 | OK |
| Turned down: rpt beside a core copy |   | 19089.7 |   |   |   | 0.9545 | FAILS |
| Turned down: rpt beside core and ops copies |   | 22924.2 |   |   |   | 1.1462 | FAILS |
| So a second live copy of reporting fits on no server that keeps its core copy. All four core copies are worth more; see decision D4 in the document. |   |   |   |   |   |   |   |
| WAL volume, worst case per server |   |   |   |   |   |   |   |
| Server | Held for | GB |   |   |   | % of volume | Test (75%) |
| bfl-db1, bfl-db2, lv-db1, lv-db2 (each) | core slots + ops slots, both at their ceilings | 450 |   |   |   | 0.75 | OK |
| bfl-db3 | no slot today; ceiling 100 GB set anyway | 100 |   |   |   | 0.1667 | OK |

**Sheet: Slots**

| WAL held while the reporting feed is down |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| R-18: a feed that breaks at close of business is picked up the next working morning and must catch up. DPS-04 2.3: slots may hold 75% of the WAL volume. |   |   |   |   |   |   |
| Longest time nobody looks |   |   |   |   |   |   |
| BI support ends | 18:30 |   |   |   |   |   |
| BI support starts | 07:00 |   |   |   |   |   |
| Office holiday | Date observed | Last working day before | First working day after | Hours unattended |   |   |
| Independence Day 2026 | 2026-07-03 | 2026-07-02 | 2026-07-06 | 84.5 |   |   |
| Labor Day 2026 | 2026-09-07 | 2026-09-04 | 2026-09-08 | 84.5 |   |   |
| Thanksgiving Day 2026 | 2026-11-26 | 2026-11-25 | 2026-11-27 | 36.5 |   |   |
| Christmas Day 2026 | 2026-12-25 | 2026-12-24 | 2026-12-28 | 84.5 |   |   |
| New Year's Day 2027 | 2027-01-01 | 2026-12-31 | 2027-01-04 | 84.5 |   |   |
| Memorial Day 2027 | 2027-05-31 | 2027-05-28 | 2027-06-01 | 84.5 |   |   |
| Independence Day 2027 | 2027-07-05 | 2027-07-02 | 2027-07-06 | 84.5 |   |   |
| Labor Day 2027 | 2027-09-06 | 2027-09-03 | 2027-09-07 | 84.5 |   |   |
| Thanksgiving Day 2027 | 2027-11-25 | 2027-11-24 | 2027-11-26 | 36.5 |   |   |
| Christmas Day 2027 | 2027-12-25 | 2027-12-24 | 2027-12-27 | 60.5 |   |   |
| New Year's Day 2028 | 2028-01-01 | 2027-12-31 | 2028-01-03 | 60.5 |   |   |
| Memorial Day 2028 | 2028-05-29 | 2028-05-26 | 2028-05-30 | 84.5 |   |   |
| Independence Day 2028 | 2028-07-04 | 2028-07-03 | 2028-07-05 | 36.5 |   |   |
| Labor Day 2028 | 2028-09-04 | 2028-09-01 | 2028-09-05 | 84.5 |   |   |
| Thanksgiving Day 2028 | 2028-11-23 | 2028-11-22 | 2028-11-24 | 36.5 |   |   |
| Christmas Day 2028 | 2028-12-25 | 2028-12-22 | 2028-12-26 | 84.5 |   |   |
| New Year's Day 2029 | 2029-01-01 | 2028-12-29 | 2029-01-02 | 84.5 |   |   |
| Memorial Day 2029 | 2029-05-28 | 2029-05-25 | 2029-05-29 | 84.5 |   |   |
| Independence Day 2029 | 2029-07-04 | 2029-07-03 | 2029-07-05 | 36.5 |   |   |
| Labor Day 2029 | 2029-09-03 | 2029-08-31 | 2029-09-04 | 84.5 |   |   |
| Thanksgiving Day 2029 | 2029-11-22 | 2029-11-21 | 2029-11-23 | 36.5 |   |   |
| Christmas Day 2029 | 2029-12-25 | 2029-12-24 | 2029-12-26 | 36.5 |   |   |
| Ordinary weekend |   |   |   | 60.5 |   |   |
| Longest |   |   |   | 84.5 |   |   |
| Window used in the sums, whole hours |   |   |   | 85 |   |   |
| What the slot would hold over the worst window of that length |   |   |   |   |   |   |
| Which WAL stream feeds reporting | Today GB | In 3 years GB | Limit GB | Result in 3 years | Result today | Note |
| pg-bfl-core (this design) | 267.512 | 336.988 | 350 | OK | OK | Limit shown is the ceiling set for the slot, not the whole 75% |
| core with inventory added | 448.586 | 565.089 | 450 | FAILS | OK | Why inventory is not in core |
| One cluster, all but rpt | 801.611 | 1009.8 | 450 | FAILS | FAILS | The March sketch |
| ops, if it also used a slot | 529.71 | 667.282 | 450 | FAILS | FAILS | Why ops feeds reporting by nightly copy, not by a slot |
| Hours the core ceiling covers in 3 years |   | 88.2821 |   |   |   |   |
| Splitting the 450 GB between core and ops |   |   |   |   |   |   |
| Length of a circuit outage, hours | Worst ops WAL today GB | Worst ops WAL in 3 years GB | ops ceiling GB | Las Vegas ops copy survives? |   |   |
| 1 | 57.918 | 72.96 | 100 | OK |   |   |
| 2 | 77.785 | 97.9867 | 100 | OK |   |   |
| 3 | 88.208 | 111.117 | 100 | FAILS at the worst hour in year 3 |   |   |
| 4 | 97.298 | 122.567 | 100 | FAILS at the worst hour in year 3 |   |   |
| The longest outage in the circuit history is 165 minutes. In year 3, an outage that long that also starts at 01:00 on a Wednesday would push the Las Vegas ops copy past its ceiling. It would have to be rebuilt: |   |   |   |   |   |   |
| Days to copy ops over the circuit, year 3 |   | 8.8763 | At the 40 Mbps left beside the core guarantee. |   |   |   |
| The same when core is quiet |   | 3.8409 | At what is left beside the average core stream. |   |   |   |
| Days to copy rpt over the circuit, year 3 |   | 11.5124 | At the full 100 Mbps. Why a lost reporting database is restored from a copy on its own site. |   |   |   |

**Sheet: Circuit**

| What the Las Vegas circuit has to carry |   |   |   |
|---|---|---|---|
| 100 Mbps is 45 GB an hour. The core stream goes first; ops takes what is left. |   |   |   |
|   | Today | In 3 years | Note |
| Circuit capacity, GB per hour | 45 | 45 |   |
| Busiest hour, one cluster, one copy, GB | 64.931 | 81.7944 | Wednesday 13 May, 01:00. Ad-break price push plus the close |
| Busiest hour, one cluster, two Las Vegas copies, GB | 129.862 | 163.589 | The March sketch streams to lv-db1 and lv-db2 separately |
| Largest backlog, one cluster, two copies, GB | 84.862 | 127.766 |   |
| Las Vegas behind by, hours | 1.8858 | 2.8393 | At the worst hour. Stored value would have no current copy outside Bakersfield for that long |
| Largest backlog, one cluster, one copy, GB |   | 36.7944 | Even one copy does not keep up |
| This design: busiest hour of core, GB | 9.93 | 12.5089 |   |
| The same, Mbps | 22.0667 | 27.7976 | Hourly average |
| This design: ops behind by, hours |   | 1.0143 | Allowed: 4 h (inventory, replen, tank\_telem), 24 h (pricebook) |
| Hours per week that ops is behind at all |   | 8 |   |
| Why core gets 60 Mbps guaranteed |   |   |   |
| The close writes faster than the hourly average suggests | Value |   | Note |
| WAL written by settle on 23 May, 01:00 and 02:00 hours, GB | 10.825 |   | Close for 22 May |
| Postings in that close | 2580975 |   |   |
| Bytes of WAL per posting | 4194.15 |   |   |
| Postings a second while both companies run | 1526.72 |   | One posting at a time per company, 1.31 ms each |
| WAL rate in the first 18 minutes of the close, Mbps | 51.2263 |   | The rate is set by the row lock, so growth makes the burst longer, not faster |
| Guaranteed to core, Mbps | 60 |   | Stored-value commits travel in this stream, so it must never queue behind ops |
| Test | OK |   |   |

**Sheet: Close**

| How long the DayBook close takes under each commit setting |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every posting updates one control row per company, and that row stays locked until the commit returns. So postings for one company run one after another and eight workers do not help. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Extra wait per posting, ms |   | 0 | 0.68 | 9.18 | 0 | 0.68 | 9.18 |   |   |
|   |   |   |   |   |   | Today |   |   | In 3 years |   |   |   |   |
| Business date | Run started | Postings, Panorama | Postings, Desert Star | Measured ms per posting | Measured minutes | This design: local, min | Wait for Bakersfield standby, min | Wait for Las Vegas, min | Local, finish | Bakersfield standby, finish | Las Vegas, finish | Las Vegas, today | Las Vegas test, today |
| 2026-04-26 | 2026-04-27 01:30 | 1356262 | 566664 | 1.29 | 29.1333 | 29.1596 | 44.5306 | 236.668 | 02:06 | 02:26 | 06:28 | 05:26 | LATE |
| 2026-04-27 | 2026-04-28 01:30 | 1335825 | 577382 | 1.35 | 30.05 | 30.0561 | 45.1954 | 234.437 | 02:07 | 02:26 | 06:25 | 05:24 | LATE |
| 2026-04-28 | 2026-04-29 01:30 | 1343908 | 555605 | 1.35 | 30.15 | 30.2379 | 45.4689 | 235.856 | 02:08 | 02:27 | 06:27 | 05:25 | LATE |
| 2026-04-29 | 2026-04-30 01:30 | 1387404 | 593739 | 1.28 | 29.7 | 29.598 | 45.3219 | 241.871 | 02:07 | 02:27 | 06:34 | 05:31 | LATE |
| 2026-04-30 | 2026-05-01 01:30 | 1446509 | 607659 | 1.31 | 31.5167 | 31.5821 | 47.9759 | 252.898 | 02:09 | 02:30 | 06:48 | 05:42 | LATE |
| 2026-05-01 | 2026-05-02 01:30 | 1623826 | 690630 | 1.31 | 35.5833 | 35.4535 | 53.8569 | 283.899 | 02:14 | 02:37 | 07:27 | 06:13 | LATE |
| 2026-05-02 | 2026-05-03 01:30 | 1497603 | 648168 | 1.33 | 33.1 | 33.1969 | 50.1697 | 262.33 | 02:11 | 02:33 | 07:00 | 05:52 | LATE |
| 2026-05-03 | 2026-05-04 01:30 | 1358303 | 562717 | 1.31 | 29.5833 | 29.6563 | 45.0504 | 237.477 | 02:07 | 02:26 | 06:29 | 05:27 | LATE |
| 2026-05-04 | 2026-05-05 01:30 | 1335002 | 571811 | 1.34 | 29.8833 | 29.815 | 44.9451 | 234.07 | 02:07 | 02:26 | 06:24 | 05:24 | LATE |
| 2026-05-05 | 2026-05-06 01:30 | 1347329 | 556079 | 1.34 | 30.0167 | 30.0903 | 45.3601 | 236.232 | 02:07 | 02:27 | 06:27 | 05:26 | LATE |
| 2026-05-06 | 2026-05-07 01:30 | 1375413 | 587331 | 1.33 | 30.45 | 30.4883 | 46.0763 | 240.927 | 02:08 | 02:28 | 06:33 | 05:30 | LATE |
| 2026-05-07 | 2026-05-08 01:30 | 1423189 | 620962 | 1.27 | 30.2167 | 30.1242 | 46.2536 | 247.872 | 02:07 | 02:28 | 06:42 | 05:37 | LATE |
| 2026-05-08 | 2026-05-09 01:30 | 1657334 | 695495 | 1.29 | 35.6333 | 35.6327 | 54.4158 | 289.205 | 02:14 | 02:38 | 07:34 | 06:19 | LATE |
| 2026-05-09 | 2026-05-10 01:30 | 1495607 | 641811 | 1.33 | 33.0333 | 33.1526 | 50.1028 | 261.981 | 02:11 | 02:33 | 07:00 | 05:51 | LATE |
| 2026-05-10 | 2026-05-11 01:30 | 1345457 | 561388 | 1.31 | 29.3333 | 29.3758 | 44.6243 | 235.231 | 02:07 | 02:26 | 06:26 | 05:25 | LATE |
| 2026-05-11 | 2026-05-12 01:30 | 1347247 | 562158 | 1.31 | 29.3667 | 29.4149 | 44.6837 | 235.544 | 02:07 | 02:26 | 06:26 | 05:25 | LATE |
| 2026-05-12 | 2026-05-13 01:30 | 1337919 | 559182 | 1.32 | 29.5 | 29.4342 | 44.5973 | 234.136 | 02:07 | 02:26 | 06:24 | 05:24 | LATE |
| 2026-05-13 | 2026-05-14 01:30 | 1406843 | 580821 | 1.34 | 31.3667 | 31.4195 | 47.3637 | 246.667 | 02:09 | 02:29 | 06:40 | 05:36 | LATE |
| 2026-05-14 | 2026-05-15 01:30 | 1456082 | 604457 | 1.28 | 31.1333 | 31.0631 | 47.5653 | 253.844 | 02:09 | 02:29 | 06:49 | 05:43 | LATE |
| 2026-05-15 | 2026-05-16 01:30 | 1652907 | 702536 | 1.35 | 37.1167 | 37.1904 | 55.9234 | 290.085 | 02:16 | 02:40 | 07:35 | 06:20 | LATE |
| 2026-05-16 | 2026-05-17 01:30 | 1515323 | 637885 | 1.34 | 33.7667 | 33.8422 | 51.0159 | 265.687 | 02:12 | 02:34 | 07:04 | 05:55 | LATE |
| 2026-05-17 | 2026-05-18 01:30 | 1335934 | 565816 | 1.31 | 29.0833 | 29.1679 | 44.3085 | 233.566 | 02:06 | 02:25 | 06:24 | 05:23 | LATE |
| 2026-05-18 | 2026-05-19 01:30 | 1326890 | 561416 | 1.28 | 28.3333 | 28.307 | 43.3451 | 231.321 | 02:05 | 02:24 | 06:21 | 05:21 | LATE |
| 2026-05-19 | 2026-05-20 01:30 | 1330314 | 566601 | 1.33 | 29.5333 | 29.4886 | 44.5655 | 233.027 | 02:07 | 02:26 | 06:23 | 05:23 | LATE |
| 2026-05-20 | 2026-05-21 01:30 | 1378103 | 594472 | 1.31 | 30.1333 | 30.0886 | 45.7071 | 240.938 | 02:07 | 02:27 | 06:33 | 05:30 | LATE |
| 2026-05-21 | 2026-05-22 01:30 | 1574145 | 679897 | 1.3 | 34.2167 | 34.1065 | 51.9468 | 274.951 | 02:12 | 02:35 | 07:16 | 06:04 | LATE |
| 2026-05-22 | 2026-05-23 01:30 | 1812604 | 768371 | 1.31 | 39.5667 | 39.5752 | 60.118 | 316.904 | 02:19 | 02:45 | 08:09 | 06:46 | LATE |
| 2026-05-23 | 2026-05-24 01:30 | 1680128 | 717190 | 1.31 | 36.6333 | 36.6828 | 55.7242 | 293.742 | 02:16 | 02:40 | 07:40 | 06:23 | LATE |
| 2026-05-24 | 2026-05-25 01:30 | 1478811 | 624731 | 1.34 | 33 | 33.0268 | 49.7866 | 259.285 | 02:11 | 02:32 | 06:56 | 05:49 | LATE |
| 2026-05-25 | 2026-05-26 01:30 | 1497468 | 622360 | 1.28 | 31.9 | 31.946 | 48.9173 | 261.059 | 02:10 | 02:31 | 06:58 | 05:51 | LATE |
| 2026-05-26 | 2026-05-27 01:30 | 1318414 | 569062 | 1.32 | 29 | 29.0051 | 43.9471 | 230.722 | 02:06 | 02:25 | 06:20 | 05:20 | LATE |
| 2026-05-27 | 2026-05-28 01:30 | 1388253 | 594098 | 1.35 | 31.15 | 31.2357 | 46.9692 | 243.638 | 02:09 | 02:29 | 06:36 | 05:33 | LATE |
| 2026-05-28 | 2026-05-29 01:30 | 1434374 | 605834 | 1.35 | 32.2 | 32.2734 | 48.5297 | 251.733 | 02:10 | 02:31 | 06:47 | 05:41 | LATE |
| 2026-05-29 | 2026-05-30 01:30 | 1624107 | 701130 | 1.28 | 34.5333 | 34.6476 | 53.0542 | 283.136 | 02:13 | 02:36 | 07:26 | 06:13 | LATE |
| 2026-05-30 | 2026-05-31 01:30 | 1495207 | 647148 | 1.28 | 31.9333 | 31.8977 | 48.8434 | 260.664 | 02:10 | 02:31 | 06:58 | 05:50 | LATE |
| Summary |   |   |   |   |   | This design: local | Bakersfield standby | Las Vegas |   |   |   |   |   |
| Longest night today, minutes |   |   |   |   | 39.5667 | 39.5752 | 60.118 | 316.904 |   |   |   |   |   |
| Longest night in 3 years, minutes |   |   |   |   |   | 49.8533 | 75.7314 | 399.207 |   |   |   |   |   |
| Nights that miss 04:00 today, of 35 |   |   |   |   |   | 0 | 0 | 35 |   |   |   |   |   |
| Shortest night today, minutes |   |   |   |   |   | 28.307 | 43.3451 | 230.722 |   |   |   |   |   |
| Latest re-run start that still makes 04:00, year 3 |   |   |   |   |   | 03:10 |   |   |   |   |   |   |   |
| Bench check, PostgreSQL 17.10 on one machine, three instances, 8.7 ms delay added to one link, 8 workers on one control row: 1,752 postings a second with local, 1,112 waiting for the near standby, 87 (11.5 ms each) waiting for the far one. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The control row is per company and business date, so only Panorama (entity 1) sets the finish time. Settlement work grows with transactions. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Stored value**

| Stored value: circuit history, choices and what each one costs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 12 months of circuit events, June 2025 to May 2026. T. Lindqvist: assume next year looks like last year. |   |   |   |   |   |   |   |
| Circuit events |   |   |   |   |   |   |   |
| Remarks | Start (PT) | End (PT) | State | Planned | Minutes down | Minutes degraded |   |
| Carrier card reset | 2025-06-17 03:12 | 2025-06-17 03:31 | DOWN | N | 19 | 0 |   |
| Ran on Barstow path, RTT 31 ms | 2025-06-29 11:40 | 2025-06-29 13:05 | DEGRADED | N | 0 | 85 |   |
| Fiber cut near Tehachapi. Backup path did not pick up, BGP timer. INC-20771 | 2025-07-09 14:02 | 2025-07-09 16:47 | DOWN | N | 165 | 0 |   |
| On Barstow path until splice done | 2025-07-09 16:47 | 2025-07-10 02:20 | DEGRADED | N | 0 | 573 |   |
| Flap | 2025-08-02 22:15 | 2025-08-02 22:22 | DOWN | N | 7 | 0 |   |
| Carrier maintenance MLW-CHG-1180 | 2025-08-28 01:00 | 2025-08-28 02:35 | DOWN | Y | 95 | 0 |   |
| Router reload, Las Vegas side | 2025-09-14 06:50 | 2025-09-14 07:01 | DOWN | N | 11 | 0 |   |
| Power event at Silver Mesa meet-me room. INC-22418 | 2025-10-21 17:08 | 2025-10-21 17:52 | DOWN | N | 44 | 0 |   |
| 1.8% loss, carrier rerouted | 2025-11-04 09:30 | 2025-11-04 10:10 | DEGRADED | N | 0 | 40 |   |
| Carrier core outage, both paths. Day before Thanksgiving. INC-23006 | 2025-11-26 16:31 | 2025-11-26 18:02 | DOWN | N | 91 | 0 |   |
| Flap, optics replaced | 2025-12-19 05:40 | 2025-12-19 05:58 | DOWN | N | 18 | 0 |   |
| Optics and firmware, our change CHG-5512 | 2026-01-08 01:00 | 2026-01-08 02:05 | DOWN | Y | 65 | 0 |   |
| Carrier config push rolled back | 2026-02-03 10:17 | 2026-02-03 10:50 | DOWN | N | 33 | 0 |   |
| On Barstow path, RTT 31 ms | 2026-02-22 19:00 | 2026-02-22 22:45 | DEGRADED | N | 0 | 225 |   |
| Failover test of backup path (it worked after the 20 min) | 2026-03-15 01:00 | 2026-03-15 01:20 | DOWN | Y | 20 | 0 |   |
| Carrier, no root cause given. INC-24377 | 2026-03-30 19:44 | 2026-03-30 20:19 | DOWN | N | 35 | 0 |   |
| Flap | 2026-04-18 12:01 | 2026-04-18 12:10 | DOWN | N | 9 | 0 |   |
| Flap | 2026-05-12 23:20 | 2026-05-12 23:31 | DOWN | N | 11 | 0 |   |
| RTT 14 to 22 ms, congestion | 2026-05-27 13:15 | 2026-05-27 13:50 | DEGRADED | N | 0 | 35 |   |
| Total |   |   |   |   | 623 | 958 |   |
| of which unplanned |   |   |   |   | 443 |   |   |
| Number of outages |   |   |   |   | 14 |   |   |
| Longest outage |   |   |   |   | 165 |   |   |
| Stored-value activity, May 2026 |   |   |   |   |   |   |   |
| Channel | Entries | Amount \$ | Store journal? | Share | Entries a minute | \$ a minute |   |
| Indoor register | 748611 | 11,402,118.40 | Y | 0.8841 | 16.77 | 255.424 |   |
| Pump card reader | 47902 | 2,918,440.15 | Y | 0.0566 | 1.0731 | 65.3772 |   |
| App / web wallet | 39047 | 1366645 | N | 0.0461 | 0.8747 | 30.6148 |   |
| Corporate bulk | 11206 | 602350 | N | 0.0132 | 0.251 | 13.4935 |   |
| Stores (journal copy exists) | 796513 | 14,320,558.55 | Y | 0.9407 | 17.843 | 320.801 |   |
| Availability over 12 months |   |   |   |   |   |   |   |
|   | Minutes lost a year | Availability | Signed | Result |   |   | How it is made up |
| A. Nothing without Las Vegas: registers and pumps | 632 | 0.9988 | 0.9995 | FAILS |   |   | Every outage minute, planned work included, plus switchovers and one failover |
| A, counting unplanned outages only | 443 | 0.9992 | 0.9995 | FAILS |   |   | Fails even if planned work did not count |
| D. This design: registers and pumps | 13.6667 | 1 | 0.9995 | Meets |   |   | A pause at each circuit drop, switchovers, one failover |
| D, in a year when Bakersfield is lost | 73.6667 | 0.9999 | 0.9995 | Meets |   |   | The same plus the move to Las Vegas |
| D. This design: app, web and bulk | 636.667 | 0.9988 | 0.995 | Meets |   |   | Refused for every outage minute |
| Allowed at 99.95%, minutes a year | 262.8 |   |   |   |   |   |   |
| Allowed at 99.5%, hours a year | 43.8 |   |   |   |   |   |   |
| What each choice leaves behind, in a year like the last one |   |   |   |   |   |   |   |
|   | Value | Unit |   |   |   |   | Note |
| A: tenders refused at registers and pumps | 11116.2 | a year |   |   |   |   | May rate, all hours alike. The afternoon runs up to 1.7 times this |
| D: app and web reloads refused | 544.944 | a year |   |   |   |   | Same basis |
| D: value of those reloads | 19073 | \$ |   |   |   |   | They can be repeated when the circuit is back |
| D: store stored value held by Bakersfield and the store journals only, all outages | 199859 | \$ a year |   |   |   |   | Not a loss. It is what would have to be rebuilt from journals if Bakersfield were lost at that moment |
| D: the same, in the longest outage | 52932.2 | \$ |   |   |   |   |   |
| Share of the year in which that applies | 0.0012 |   |   |   |   |   | Two unrelated things must happen together |
| R-04: database time in one stored-value authorisation, two commits |   |   |   |   |   |   |   |
| Circuit state | Round trip ms | Two commits, ms | Limit ms | Result |   |   | Note |
| Normal, p50 | 8.7 | 21.32 | 60 | Meets |   |   |   |
| Normal, p99 | 11.8 | 27.52 | 60 | Meets |   |   | Adding two p99 round trips is pessimistic |
| Congested, 27 May 2026 | 22 | 47.92 | 60 | Meets |   |   | Highest value in the remark |
| On the Barstow path | 31 | 65.92 | 60 | FAILS |   |   | Accepted all the same, only slower. The customer cannot see 6 ms |
| Share of the year degraded | 0.0018 |   |   |   |   |   |   |
| Share of July 2025 degraded | 0.0128 | Over 1%, so a p99 taken month by month would have failed in July. Over a year it passes. |   |   |   |   |   |

**Sheet: Resend**

| Rebuilding from the store journals |   |   |   |
|---|---|---|---|
| SL-310 section 7. A resend across the estate is answered by every controller at once, so the hub has to set the pace. |   |   |   |
|   | Value | Unit | Note |
| Sales a day | 555000 |   | Inventory, BT-01 |
| Average, messages a second | 6.4236 | /s |   |
| Busiest hour of the day against the average | 1.6641 | x | 17:00, from sales WAL |
| All controllers at once | 18520 | /s | 463 stores at up to 40 a second |
| CPU per sale | 0.4629 | core-s | All CPU charged to the sales schema, so an upper bound |
| Spare CPU on the core primary in Las Vegas, busiest hour, year 3 | 9.3698 | cores | Servers |
| Resend rate the hub can take in that hour | 20.2419 | /s | Half a store's full sending rate. The intake service holds this pace |
| Messages in the longest outage, busiest hours, year 3 | 133313 |   |   |
| Time to take them in | 1.8294 | h | Worst case. Off-peak it is faster. Load test is an open point |
| Messages waiting after a 60-minute move to Las Vegas, year 3 | 48477.3 |   |   |
| Time to take them in | 0.6652 | h |   |

**Sheet: Sale identity**

| Which fields identify a sale |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| pos\_hub\_messages\_14lanes\_3days.csv: 12,082 messages, 14 lanes, 3 days. Counted by keeping the first message for each key. Truth: same lane, terminal, completion time and body checksum. |   |   |   |   |   |   |   |
| Unique on | Messages kept | Real sales lost | \$ lost | Counted twice | \$ counted twice | Result | Why |
| message\_id (March sketch) | 12082 | 0 | 0 | 372 | 9736.25 | FAILS | The controller makes a new one for every send |
| store, register, sequence (SL-310 section 3) | 10308 | 1402 | 36297.9 | 0 | 0 | FAILS | 138 Desert Star store numbers also exist at Panorama, and counters restart at 1 |
| banner, store, register, sequence | 11094 | 616 | 15034.2 | 0 | 0 | FAILS | Counters restart when a terminal is replaced or re-imaged |
| banner, store, register, sequence, business date | 11628 | 185 | 4426.89 | 103 | 2327.57 | FAILS | Repeats after a day is reopened carry a new date; counters restart within a day |
| banner, store, register, terminal, sequence | 11391 | 319 | 8227.72 | 0 | 0 | FAILS | A re-imaged terminal keeps its serial number |
| banner, store, register, terminal, counter start, sequence | 11710 | 0 | 0 | 0 | 0 | OK | Right on every message |
| the same, inside a received\_utc month partition | 11720 | 0 | 0 | 10 | 336.83 | FAILS | Repeats arrive up to 33 days later, in another partition |
| the same, plus txn\_utc, partitioned on txn\_utc (this design) | 11710 | 0 | 0 | 0 | 0 | OK | txn\_utc does not change on a resend, so it can be the partition key |
| Distinct sales in the file | 11710 |   |   |   |   |   |   |
| Repeated messages | 372 |   |   |   |   |   |   |
| Share of messages that are repeats | 0.0308 |   |   |   |   |   |   |
| These counts are results of a scan, so they are values. The file loaded through the function in appendix A5 of the document gives 11,710 new and 372 repeats. |   |   |   |   |   |   |   |

**Sheet: One cluster**

| The March sketch, tested |   |   |   |   |
|---|---|---|---|---|
| Each claim in the 18 March note against the figures. Values link to the other sheets. |   |   |   |   |
| Question | One cluster | This design | Limit | Reading |
| Nights the close misses 04:00 if Las Vegas must confirm, of 35 | 35 | 0 | 0 | Needed for Patricia's guarantee if every login commits the same way |
| Longest close under that rule, hours, today | 5.2817 | 0.6596 | 2.5 | Local commit for the DayBook login only |
| Las Vegas behind at the worst hour today, hours | 1.8858 | Core: none |   | ANY 1 is answered by bfl-db2 in 0.2 ms, so nobody waits for Las Vegas and nobody notices it is behind |
| The same in 3 years, hours | 2.8393 | 1.0143 | 4 | Ops only. Core goes first on the circuit |
| WAL held over the longest holiday gap, today, GB | 801.611 | 267.512 | 450 | The reporting feed breaks on the first holiday weekend |
| The same in 3 years, GB | 1009.8 | 336.988 | 450 | Core ceiling is 350 |
| Quillview statements that write, 28 May log, of 177 | 88 | 88 |   | A standby is read only. CREATE TABLE, CREATE INDEX and DROP all fail there |
| Longest Quillview statement, minutes | 51.7 | 51.7 |   | On a standby it would be cancelled or hold up replay |
| Years of history reporting would see | 1.0833 | 7 | 7 | The standby only has what sales keeps |
| Copies of card numbers at Silver Mesa | 2 | 0 | 0 | ds\_pay\_journal would be copied with everything else. Clause C.7 |
| Messages counted twice in the 3-day sample | 372 | 0 | 0 | message\_id is new on every send |
| CPU of the primary, year 3, share of server | 0.5936 | 0.6057 | 0.7 | Not a reason to move away from it |
| Clusters to patch and watch | 1 | 3 |   | The price of this design |

… (3 more sheets in the original file: Requirements, Hourly, Replay data)
