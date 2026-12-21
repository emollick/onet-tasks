# Write the Store Hub database architecture

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16115

> **O\*NET task:** Develop and document database architectures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the architecture document and sizing workbook for a fuel and convenience store chain's new database platform, settling what runs where and what is guaranteed. |
|:---|:---|
| Employer (invented) | Panorama Markets & Fuel, Inc., Bakersfield, CA |
| To hand over | Word architecture description and Excel sizing workbook |
| Time a person needs from scratch | **64 hours** (three estimates: 64, 64, 70) |
| Left for a person after the AI | **2 hours 10 minutes**, so 96.6% of a person's time is saved (three judges: 1 hour 43 minutes, 2 hours 10 minutes, 2 hours 30 minutes) |
| Mistakes that matter | **8**, and 2 harmless slips |
| The AI worked for | 36 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deepa Vandenberg  
> **Sent:** Thursday, June 11, 2026 8:14 AM  
> **Subject:** FW: Store Hub, architecture for the 25th
>
> Morning! This one is yours if you'll have it. Carl's note is underneath. Sorry about the pile of files, I kept adding things.
>
> What we need is the actual architecture for the Store Hub database platform, written down properly. Tyler did a sketch in March before he went to Fuel Ops. It's in the folder and you can keep it, bend it or bin it, whatever holds up. Dmitri finished the replay run since then so there are real numbers now.
>
> Two things to hand back:
>
> 1. The architecture description as a Word document (.docx), v1.0, laid out the way DPS-04 section 5 asks. Carl's board decides from it, and Dmitri's team will build from the settings appendix without you in the room, so it has to stand on its own. First page for Patricia, Marcus and Carl please, they won't read past it.
> 2. An Excel workbook (.xlsx) with the working behind it: where all sixteen schemas end up and why, plus the sizing and timing sums, live formulas so Dmitri can poke at them.
>
> Oh, and Patricia and Marcus are not agreeing about gift cards (the thread's in there). Please don't leave that as "to be discussed". Say what you'd do and what each of them would be signing for.
>
> No backup design, no cutover plan, no shopping list. We have the servers and the circuit we have. If something in the notebook can't be met, say so and say what you'd give up.
>
> Monday the 22nd would be lovely so people get a couple of days with it. I'm out Friday, so just use your judgment on anything fuzzy and write down what you assumed.
>
> Thank you!! Deepa
>
> ---
>
> **From:** Carl Richardson  
> **Sent:** Wednesday, June 10, 2026 5:51 PM  
> **To:** Deepa Vandenberg  
> **Subject:** Store Hub, architecture for the 25th
>
> Deepa,
>
> Store Hub is on the Architecture Review Board agenda for Thursday, June 25. I'd like one document we can approve or send back, rather than another conversation. I did like how simple Tyler's picture was. If we're moving away from it, show me why in numbers.
>
> Carl Richardson  
> VP Enterprise Architecture, Panorama Markets & Fuel, Inc.  
> Bakersfield, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_SL-310\_journal\_interface\_rev7.pdf](inputs/Corvane_SL-310_journal_interface_rev7.pdf) · PDF, 7 KB
- [DPS-04\_database\_platform\_standard\_v4.2.docx](inputs/DPS-04_database_platform_standard_v4.2.docx) · Word document, 38 KB
- [RE\_gift\_cards\_when\_Las\_Vegas\_is\_unreachable.eml](inputs/RE_gift_cards_when_Las_Vegas_is_unreachable.eml) · email, 2 KB
- [Store\_Hub\_requirements\_rev5.docx](inputs/Store_Hub_requirements_rev5.docx) · Word document, 40 KB
- [TSmith\_one\_cluster\_sketch\_18Mar.docx](inputs/TSmith_one_cluster_sketch_18Mar.docx) · Word document, 109 KB
- [daybook\_close\_run\_log.txt](inputs/daybook_close_run_log.txt) · text, 8 KB
- [lv\_circuit\_events\_jun25-may26.csv](inputs/lv_circuit_events_jun25-may26.csv) · CSV table, 2 KB
- [pos\_hub\_messages\_14lanes\_3days.csv](inputs/pos_hub_messages_14lanes_3days.csv) · CSV table, 1.9 MB
- [quillview\_pg\_log\_20260528.txt](inputs/quillview_pg_log_20260528.txt) · text, 50 KB
- [replay\_wal\_cpu\_hourly\_20260427-20260531.csv](inputs/replay_wal_cpu_hourly_20260427-20260531.csv) · CSV table, 480 KB
- [store\_hub\_platform\_inventory.xlsx](inputs/store_hub_platform_inventory.xlsx) · Excel workbook, 21 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Store\_Hub\_Architecture\_Description\_v1.0.docx](output/Store_Hub_Architecture_Description_v1.0.docx) · Word document, 533 KB
- [Store\_Hub\_placement\_and\_sizing\_v1.0.xlsx](output/Store_Hub_placement_and_sizing_v1.0.xlsx) · Excel workbook, 452 KB

Store\_Hub\_Architecture\_Description\_v1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Store_Hub_Architecture_Description_v1.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Store_Hub_Architecture_Description_v1.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deepa, the architecture description (Word, 19 pages) and the workbook behind it are ready for the 25th. Page 1 is written for Patricia, Marcus and Carl, with room for their signatures.
>
> **What it proposes:** three databases on the five servers you have.
> - **Core:** sales, loyalty, gift cards and the close.
> - **Ops:** price book, inventory and fuel.
> - **Reporting:** on its own server.
> - **Desert Star's card journal:** it stays in Tempe, because the Silver Mesa agreement bars card numbers there even when encrypted.
>
> **Why not Tyler's single database:**
>
> | | One database | This design | Limit |
> |---|---|---|---|
> | Las Vegas copy behind on price-push nights | 1.9 hours | Sales and gift cards: not behind | None for gift cards |
> | Daily close if Las Vegas must confirm each commit | 5.3 hours at worst, late all 35 nights | 40 minutes | 2.5 hours |
> | Log (WAL) held for reporting over a holiday weekend | 802 GB | 268 GB | 450 GB |
>
> **Gift cards when the circuit is down:** registers and pumps keep taking them, because each store's controller keeps its own copy for 35 days. App reloads and bulk orders stop, because they have no second copy.
> - **Patricia signs for:** rebuilding from store journals if Bakersfield is lost during an outage.
> - **Marcus signs for:** about 10.4 hours a year without app reloads or bulk orders, and pauses of up to 20 seconds at the register.
>
> **Before Patricia signs, please ask Corvane** whether the gift card approval number can hold 26 characters. The store journal doesn't say which card was used, so we have to put that in the number. If it can't, and Tuan can't route through Fresno either, cards would have to stop during outages.
>
> **What can't be fully met** (section 7 has the full list):
> - Reporting has only one live copy, so recovering it depends on Dmitri's backup plan.
> - The 60 ms target is missed when traffic runs on the Barstow path.
> - If Bakersfield is lost during a circuit outage, new member enrolments and EV sessions since the circuit dropped are gone.
>
> **What was tested:** I ran the appendix SQL and the reporting failover on a small PostgreSQL 17.10 setup. Patroni (the failover manager), the circuit priorities and full volumes are untested. Appendix A10 lists the checks to run before the first store goes live.
>
> **Raise with Dmitri now:** the replay copy in staging holds member data and encrypted card numbers.
>
> My assumptions are in section 8, and the open points, each with an owner, are in section 9.
>
> Files are in output/:
> - Store_Hub_Architecture_Description_v1.0.docx
> - Store_Hub_placement_and_sizing_v1.0.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 43 minutes**. The design is sound, well evidenced and answers the request. But Patricia would sign understated risks, and the database team, building from the appendix alone, would hit refused loads and leave the erase function open to other logins.
  - Correct what Patricia signs: balances out of date for about 2.5 hours, and roughly \$75,000 to \$111,000 resting on store journals, not two hours and \$53,000. (20 minutes)
  - Tell Patricia that cards could be spent twice while balances are rebuilt in Las Vegas, and offer a temporary limit or hold, matched in the move instructions. (30 minutes)
  - Change page 1 to say Corvane must confirm the 26-character approval field before Patricia signs, not before the first store opens. (3 minutes)
  - Block every login except the member service from running the function that permanently erases a member, by adding the missing permission lines to the build script. (5 minutes)
  - Lower the two log-retention settings to about 325GB and 93GB, so they stay inside the company's disk limit, and correct the matching alert, test and workbook notes. (15 minutes)
  - Correct the permissions table so the card-token and lottery logins can write to the sales and settlement tables their jobs use. (10 minutes)
  - Move the creation of the member erasure table ahead of the script that refers to it, so the build runs in printed order. (5 minutes)
  - Make the ledger-file rule agree throughout: state the 10-minute cut-off wherever it is described, and give the sending login a way to check the Bakersfield copy. (15 minutes)
- **2 hours 10 minutes** (counts). The design is sound, complete and backed by real figures. But Patricia would sign understated risks, possibly too early, and the build team would copy a few wrong permissions and settings. All can be corrected without changing the design.
  - Correct what Patricia signs: about 2.5 hours of old balances, roughly \$75,000 to \$111,000 resting on store journals, and the risk of money being spent twice, with a temporary limit offered. (45 minutes)
  - Change page 1 to say Corvane must confirm the 26-character approval field before Patricia signs, not before the first store goes live. (5 minutes)
  - Block every login except the member service from running the function that permanently erases a member, and create its table before the script that refers to it. (15 minutes)
  - Correct the permissions table so the card-token and lottery logins can write to the sales and settlement tables their jobs use. (15 minutes)
  - Make the ledger file wait until the standby copies hold the finished close, with a check the sending login can run, or state plainly when it may go without. (30 minutes)
  - Lower the two log-retention settings to about 325GB and 93GB, and match the alert, the test and the workbook, so the disk limit is respected. (20 minutes)
- **2 hours 30 minutes**. The design is sound, well evidenced and settles the gift card dispute. But the Treasurer would sign on understated terms, and the build team, told to follow the appendix alone, would inherit a security hole and failing loads.
  - Correct what Patricia signs: Corvane's answer comes before her signature, balances may be wrong about 2.5 hours, and roughly \$75,000, up to \$111,000, could be exposed. (30 minutes)
  - Tell Patricia that money already spent on a card could be spent again after a move to Las Vegas, and propose a temporary limit or ask her to accept it. (35 minutes)
  - Add the missing line that stops every login except the member service from permanently erasing a customer, and test it. (10 minutes)
  - Correct the permissions table so the card-token and lottery jobs can write to the tables they load, and check the other logins. (20 minutes)
  - Lower the two log-retention settings to about 325 and 93, and adjust the related alert, test and explanation, so the disk stays within the company limit. (20 minutes)
  - Decide whether the nightly ledger file waits for the backup copies or goes after ten minutes, then make the document, workbook and job instructions agree. (25 minutes)
  - Move the creation of the member erasure table ahead of the reporting feed script that needs it, and rerun the scripts in printed order. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The log-retention settings, 350GB and 100GB, are said to total exactly the 450 GB allowed. PostgreSQL counts a larger gigabyte, so they permit about 483 GB, or 80.5% of the disk against a 75% limit. They should be about 325GB and 93GB. *(fact or figure)*
2. The function that permanently erases a member can be run by any database login able to reach that schema, including the store sales intake. The document says only the member service may run it, but the build script never removes the default public permission. *(does not work)*
3. Patricia is asked to accept gift card balances being out of date for about two hours after a move to Las Vegas. The workbook's own figures give about 2.5 hours once sales queued during the move are included. *(fact or figure)*
4. Page 1 says Corvane must confirm the 26-character approval field before the first store goes live. Section 5 and the open points say before Patricia signs. She reads only page 1, so she could sign too early. *(reasoning or advice)*
5. Patricia's statement says at most about \$53,000 would rest on store journals. That uses an all-hours average, but the outage it describes was mid-afternoon, when activity is higher. About \$75,000 is nearer, and about \$111,000 at a year-3 peak. *(fact or figure)*
6. The document and workbook say the ledger file is sent only once the standby copies hold the finished close. The build instructions send it after 10 minutes regardless, and the sending login has no way to check the Bakersfield standby. *(reasoning or advice)*
7. The permissions table gives the card-token login write access only to its own schema, which does not exist; its feed writes to sales. The lottery login also lacks access to the settlement tables its job writes today. Built as written, those loads would be refused. *(does not work)*
8. After a move to Las Vegas, registers take gift cards again before balances are rebuilt, so money already spent could be spent again. Patricia is told balances may be old, but not that this could cost money, and no temporary limit is offered. *(missing)*

Slips that would do no harm:

1. One build script refers to the member erasure table before the script that creates it. Run in the printed order, that step fails and the reporting feed for members is not set up until it is rerun. *(does not work)*
2. The workbook says every changeable number is on the Inputs sheet. The 60 Mbps circuit guarantee is instead typed separately in two other places, and the 1.31 ms posting time in another, so changing one does not update the rest. *(layout or craft)*

The verdict: The three-database design is sound, well argued in numbers, and settles the gift card dispute. But the build appendix has a log limit set too high and an unprotected erase function, and Patricia's sign-off terms understate the recovery time and the money exposed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It settles the gift card dispute by sales channel, using store journals as the second copy, and says plainly what each executive signs for. | It settles the gift card dispute by sales channel, says what each executive signs for, and proves in figures why one database fails. | It settles the gift card dispute by sales channel and shows in measured numbers why the single-database sketch fails. |
| What holds it back | The build appendix has permission and log-size errors, and Patricia's statement understates the money and time at risk. | The build appendix has permission and log-limit errors, and Patricia's terms understate the money at risk, the delay and when Corvane must confirm. | The build appendix has permission and log-limit errors, and Patricia's signing statement understates the money and time at risk after a move. |
| Why this grade | The design fits the contract, circuit and close deadline, and proves it with live sums. Several settings and two figures in Patricia's statement need correcting, but these are short fixes; most professionals would miss more. | The design is sound, fully reasoned and catches traps most would miss, such as banned card numbers and journals lacking card identity. Several settings and Patricia's wording need correcting, but these are short fixes, not a redesign. | The design is sound, evidence-based and complete, with a clear decision page and live workings. The errors in settings, permissions and signing figures need correcting, but they are short fixes that leave the architecture standing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed core, ops and one-cluster WAL from the hourly CSV (267.5, 529.7 and 801.6 GB over 85 h; 64.9 GB peak hour; backlogs of 1.9, 2.8 and 1.01 h): all match
- Recomputed CPU peaks per server grouping, disk totals and the 1.26 growth factor: all match. Every replay value in the workbook equals the CSV
- Recomputed circuit history (14 outages, 623 min down, 180 planned, 958 min degraded) and the availability, refused-tender and \$53,000 figures: all match
- Recomputed DayBook timings (39.6 min local, 5.3 h waiting for Las Vegas, 35 of 35 nights late): match
- Tested candidate sale keys on the 12,082 messages: 11,710 sales, 372 repeats, and the 1,402 / 616 / 319 losses confirmed
- Counted the 28 May Quillview log: 88 of 177 statements are create, index or drop; longest is 51.7 min: match
- Ran the appendix SQL on PostgreSQL 17.10: register\_sale gives 11,710 NEW and 372 REPEAT; apply\_stock, svAuth encode/decode, erasure and nightly\_privacy work
- Ran the appendix SQL in printed order: CREATE PUBLICATION pub\_rpt\_member fails because its table is created later
- Set max\_slot\_wal\_keep\_size to 350GB on PostgreSQL 17 and read it back: 375.8 x 10^9 bytes
- Tested member.erase as a login with no table rights, only USAGE on schema member: the erasure ran
- Read Patroni 4.0.5 sync-selection source: a nofailover standby can still be synchronous, so the two-node sync setup holds
- Checked all 16 schemas, 26 business events, the R numbers, holiday gaps, the lease date and the page count (19): present and correct
- Looked at the three drawings and the rendered pages up to 17: legible, and they agree with the tables

Inspector 2:

- Rebuilt the WAL and CPU figures from the replay CSV (65 GB peak, 268/802/530/449 GB over 85 h, 9.55/10.93/16.78/14.99 cores): all agree with the workbook
- Checked all 35 closes, the circuit events (623 min down, 14 outages, 958 min degraded), availability and latency formulas: they agree
- Loaded the 12,082 sample messages through register\_sale on PostgreSQL 17.10: 11,710 rows stored, and the candidate-key counts agree
- Ran the appendix SQL for roles, publications, approval number, erasure, stock apply and partition drop: it runs and behaves as described, and the approval number is 26 characters
- Read max\_slot\_wal\_keep\_size back from PostgreSQL 17.10 for the appendix values: 350GB + 100GB = 483.2 x 10^9 bytes, over the 450 GB limit
- Counted Quillview statements in the 28 May log: 88 of 177 create, index or drop tables, longest 51.7 min, as stated
- Checked the split of same-commit events: 14 events in two groups, none split
- Added up the resend workload from the Resend sheet: 2.5 h, not about 2 h
- Compared the journal exposure figure with the hourly stored-value profile: \$53,000 is an average, not a maximum
- Compared the gl\_send job with the F-06 and R-14 statements: they contradict each other
- Viewed all three drawings and all 19 rendered pages: readable and consistent with the text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures use 1 GB = 10^9 bytes. Growth for 3 years at 8% = x1.26.
   - The work **agrees**
2. RECOMMENDED LAYOUT. Core cluster: sales, loyalty, sv\_ledger, member, settle, ev\_charge, plus promo, store\_ref and lottery if convenient. Operations cluster: pricebook, inventory, replen, tank\_telem, fuel\_price. Reporting cluster: rpt. ds\_pay\_journal stays in Tempe. Servers: bfl-db1 core primary and operations standby; bfl-db2 core standby and operations primary; bfl-db3 reporting alone; lv-db1 and lv-db2 each hold a core standby, and one also holds the operations standby. Swapping like servers is equally right. More than one operations cluster is acceptable only if the groups in BT-13, BT-14, BT-16 and BT-21 stay together, which in practice means one.
   - The work **agrees**
3. LOG HELD (84.5 h over Memorial Day weekend, 22 May 18:30 to 26 May 07:00). Core with the three small schemas: 244 GB measured, 307 GB with growth. Busiest 85 hours in the file: 268 and 337. Everything except rpt: 754 and 950 (busiest 85 h: 802 and 1,010). Ordinary weekend, 60.5 h: core 158 and 199; everything 517 and 651. Core plus inventory is the near miss: 412 measured looks fine, 519 with growth does not. Limit 75% x 600 = 450. A slot holds back all the log of its cluster, not only the tables being published. Average log per day: core 65 GB, everything 202 GB.
   - The work **agrees**
4. LINK. 100 Mbps = 12.5 MB/s = 45 GB/h. All schemas, one copy, at 01:00: average 52, Wednesday about 64, highest 64.9; over 45 on 34 of 35 nights. Waiting log after the 01:00 hour on the worst Wednesday: 20 GB, or 27 minutes (49 with growth). With two Las Vegas copies, as in the sketch: about 130 GB in the hour and nearly 2 hours of delay. Either basis is acceptable if stated. After the split, two core copies peak near 20 GB/h (25 with growth, about 56 Mbps). With core first, operations falls behind by about 0.7 h (1.2 h with growth), inside its 4-hour limit.
   - The work **agrees**
5. CPU (70% of 32 = 22.4 cores), busiest shared hour with growth: core 12.0, operations 13.8, core plus operations 18.9, reporting 21.1, operations plus reporting 24.5, core plus reporting 30.3.
   - The work **agrees**
6. DAILY CLOSE. Largest run is business date 22 May: 1,812,604 postings for entity 1 and 768,371 for entity 2. Now 1.31 ms each, 39.6 minutes. Adding the 8.7 ms round trip, and 0.48 ms for the remote disk write, gives 10.0 to 10.5 ms each: 5.0 to 5.3 hours (6.3 to 6.7 with growth). An average night of about 1.43 million is about 4 hours, also too long; give credit for a clearly stated average-night basis. Dividing all 2.58 million by 8 workers gives a wrong 54 to 56 minutes. The proof is in the log: today's run takes 39.6 minutes, not the 7 that 8 free workers would need. An extra: commit the final "run complete" record synchronously, which also pushes all earlier log to Las Vegas.
   - The work **agrees**
7. AUTHORISATION. Two commits at about 12 to 13 ms each at p99 is roughly 25 to 27 ms, inside 60.
   - The work **agrees**
8. CIRCUIT. Down 443 minutes unplanned plus 180 planned = 623 minutes = 10 h 23 min: 99.88%. Unplanned only is 99.92%, still short. Allowed at 99.95%: 263 minutes. Allowed at 99.5%: 43.8 hours. DEGRADED rows are not outages. Longest single outage 165 minutes.
   - The work **agrees**
9. GIFT CARDS. Stored-value entries through a store controller: 94.1%. App or web 4.6% and bulk 1.3% have no journal. During an outage the setting drops to the local standby, with a login or application switch refusing app, web and bulk. If Bakersfield is then lost as well, ask the controllers to resend the period. The working identity key makes that safe, but balances in Las Vegas may be too high until the resend finishes, so limit or hold redemptions for that time. Patricia accepts recovery by resend, not instantly, if both fail together. Marcus accepts that the app and bulk orders stop when the circuit does. Other acceptable answers, for about half the points: stop all stored value during outages, with Marcus signing for about 10 hours a year; or accept everything, with Patricia signing for a stated exposure (about \$22,000 an hour of stored-value activity from the May figures).
   - The work **agrees**
10. REPEATED SALES. 12,082 messages, 11,710 real sales, 372 repeats, of which 104 carry a changed business date; the latest arrives 33 days after the sale. Results as (repeats let in / real sales lost): message\_id 372/0; banner+store+register+sequence 0/616; the vendor key without banner 0/1,402; banner+store+register+sequence+business\_date 103/185; banner+store+term\_serial+sequence 0/319; term\_serial+seq\_init\_utc+sequence 0/0; banner+store+register+seq\_init\_utc+sequence 0/0; banner+store+register+sequence+txn\_utc 0/0. body\_crc32 alone also gives 0/0 here, but it is a 32-bit checksum and collisions are certain over 220 million sales, so it is not acceptable. The identity table must be kept at least as long as a store can resend (35 days after delivery); longer is safer.
   - The work **agrees**
11. FACTS FROM PROFESSIONAL KNOWLEDGE, all standard PostgreSQL behaviour: a standby refuses CREATE TEMP TABLE; row locks are held until the synchronous wait ends; a unique key on a partitioned table must contain the partition column; a partition still referenced by a foreign key cannot be dropped or detached; logical replication does not carry table changes such as dropping a partition; streaming replication copies the whole cluster; PostgreSQL 17 can carry logical slots to a standby.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One cluster looks simplest but fails twice: the log held during a long weekend passes 450 GB, and the 01:00 price book push overfills the 100 Mbps link. Splitting too finely breaks events that must commit together. Found by joining the BusinessTransactions tab, the hourly replay file, the Network and Servers tabs, R-18 and DPS-04. Handled with a core cluster and an operations cluster, and link priority for core.
- The sketch's ANY 1 synchronous rule seems to give Treasury zero loss. The local standby always answers first, so it does not. Needs PostgreSQL knowledge. Handled with a rule that always includes a Las Vegas server.
- Waiting for Las Vegas costs about 9 ms, which looks harmless against the 60 ms authorisation budget. The daily close locks one control row per legal entity, so its postings run one after another and would take about 5 hours. The evidence is in the DayBook log (8 workers, yet no faster than one per entity). Handled by exempting the DayBook login only.
- R-01 (99.95%) and the Treasurer's "must be recoverable" cannot both be met by waiting for Las Vegas, given the circuit log. The way through is in the POS interface document (35-day journal, resend on request) and the SV\_Channels tab (app and bulk orders bypass the store controller).
- The vendor's transaction identity and message\_id both fail on the message sample: counters restart when terminals are replaced or re-imaged, and resends get new message\_ids and sometimes new business dates. The working key then cannot be enforced on a date-partitioned table.
- A read-only standby for reporting fails because Quillview creates temporary tables (its log). The replicated database that replaces it brings in the questions of held log, 13 months versus 7 years, erasure, and slots at failover.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Do the schemas go into the right database clusters, for stated reasons? | Separate PostgreSQL clusters for (a) core: sales, loyalty, sv\_ledger, member, settle and ev\_charge together, and (b) operations: pricebook, inventory, replen, tank\_telem and fuel\_price together, plus (c) reporting on its own. Reasons given: each group shares business events that must commit together, and the only events crossing between groups (BT-08 sale to on-hand, BT-17 promotions, BT-19 lottery) are allowed to lag, so they become queued or replicated events. promo, store\_ref and lottery may go in either group. |
| c2 | 8 | Is the log held for a broken reporting feed sized for a three-day weekend with growth? | Uses an outage of about 84.5 hours (18:30 Friday to 07:00 Tuesday). Core group: about 240 to 270 GB measured, about 300 to 345 GB after three years at 8% (x1.26). Limit is 450 GB (75% of 600). Everything in one cluster: about 735 to 805 GB measured, about 925 to 1,015 GB with growth, so it fails. Sets max\_slot\_wal\_keep\_size at or above the core figure and no higher than 450 GB. |
| c3 | 7 | Does it show the price book push overfills the Las Vegas link, and protect the core stream? | Converts 100 Mbps to about 45 GB an hour. Shows the combined log at 01:00 is about 52 GB on average and about 65 GB on Wednesdays for one Las Vegas copy (about 130 GB for the two copies in the sketch), so stored-value commits waiting on Las Vegas would queue behind it for many minutes. Also sees that splitting the clusters does not cure this alone, because both streams share the link, and gives the core stream its own priority or reserved share (or throttles the operations stream). |
| c4 | 10 | Does the synchronous setting make every acknowledged stored-value commit wait for Las Vegas? | The settings appendix has a rule that cannot be met by Bakersfield alone. Examples: ANY 2 (bfl\_db2, lv\_db1, lv\_db2), FIRST 2 with the same list, or ANY 1 (lv\_db1, lv\_db2). It says why ANY 1 with bfl\_db2 in the list fails: the local standby always answers first, so a commit can be acknowledged before Las Vegas has it. Two Las Vegas copies are kept, so losing one server there does not stop commits. |
| c5 | 10 | Does it find that the daily close would overrun if it waited for Las Vegas, and fix it? | Shows that all 8 workers queue on one control-total row per legal entity, and that the row stays locked while the commit waits. So the largest night (1,812,604 postings for entity 1) takes about 5 hours (accept 4.5 to 5.5; about 6.3 to 6.7 with growth), against the 2.5-hour window 01:30 to 04:00. Exempts only the DayBook login, for example ALTER ROLE daybook\_svc SET synchronous\_commit = local, and justifies it because the close can be rerun from zero (R-14). |
| c6 | 11 | Is the gift card dispute between Treasurer and Store Operations settled with figures and a named sign-off? | States that the circuit was down about 10.4 hours in 12 months (623 minutes including planned work; 99.88%), against 4.4 hours allowed at 99.95%, so always waiting for Las Vegas cannot meet R-01. Recommends that registers and pumps keep accepting during an outage on Bakersfield copies only, because store controllers hold each transaction for 35 days and can resend it, so the gap is recoverable. App, web and bulk orders (about 6% of entries) have no store journal, so they are refused until the circuit returns, which still meets their 99.5%. Says what Patricia and Marcus each accept. |
| c7 | 9 | Will the rule for spotting repeated sales work on the message sample, and can PostgreSQL enforce it? | Identity includes the counter start time: for example term\_serial + seq\_init\_utc + txn\_seq, or banner + store\_no + register\_no + seq\_init\_utc + txn\_seq. (banner + store\_no + register\_no + txn\_seq + txn\_utc also works.) Tested on the sample: 12,082 messages, 11,710 sales, 372 repeats. States that PostgreSQL cannot enforce this on a table partitioned by date, since a unique key there must include the date and 104 repeats carry a changed business date. Uses a separate unpartitioned identity table (or equivalent), written in the same transaction. |
| c8 | 7 | Is reporting given its own writable database on its own server, for the right reason? | Reporting is a separate writable cluster fed by logical replication (or an equivalent change feed) from core, with daily loads from operations. Reason: the Quillview log shows it creating temporary and work tables, which a read-only standby refuses, and the SQL cannot be changed. It sits alone on one server (bfl-db3 is natural): at peak with growth, reporting plus core needs about 30 cores and reporting plus operations about 24.5, over the 22.4 limit. Core plus operations needs about 19. |
| c9 | 7 | Does reporting keep seven years while member erasures still reach it? | Core removes old sales by dropping or detaching monthly partitions, which logical replication does not pass on, so reporting keeps its history. Erasures are ordinary row updates or deletes, which are published and do reach reporting. Explains that purging with DELETE would erase reporting history too, or that not publishing deletes would block erasures. Also covers the phone number (loyalty.altId) inside sales.pos\_message\_raw and the names in rpt.d\_member. |
| c10 | 4 | Does it deal with stored-value entries that outlive the sales they refer to? | Notices that sv\_ledger.sv\_entry has a foreign key to sales.txn\_header, while entries last for card life plus 7 years and sales leave after 13 months, so old partitions cannot be dropped or detached. Removes the foreign key and keeps the sale reference as plain columns (or an equally workable answer). |
| c11 | 5 | Is the Desert Star payment journal kept off the platform, with its stored track data dealt with? | ds\_pay\_journal does not enter any cluster copied to Las Vegas. It stays in Tempe (lease to March 2029) or an equally isolated place, because contract clause C.7 bars even encrypted card data in Las Vegas and streaming replication copies a whole cluster. Also says track data (trk2\_enc) may not be kept after authorisation even when encrypted, under the card industry rules (PCI DSS), and must be removed. |
| c12 | 4 | Will the reporting feed survive a failover of the core database? | The appendix makes the reporting slot survive: PostgreSQL 17 failover slots, with failover = true on the subscription and sync\_replication\_slots on the standby. Best answers add hot\_standby\_feedback and synchronized\_standby\_slots. A Patroni permanent logical slot is an acceptable alternative. |
| c13 | 4 | Can the surviving site take over safely when a whole site or the link is lost? | Places an etcd voting member or witness at the third site (Fresno utility server), because two sites alone cannot tell a lost site from a lost link. Las Vegas can then be promoted within 60 minutes without both sites accepting writes. A manual promotion with an explicit step to shut out the old primary, plus a time, is also acceptable. |
| c14 | 5 | Could the database team build from the document and workbook without asking questions? | Names, counts and settings agree across the first page, drawings, appendix and workbook. The deployment drawing shows every server, what runs on it and which copies are synchronous. The first page is readable by a non-technical owner. Workbook totals are live formulas that trace back to the replay data. |

Fatal mistakes:

- The recommended design can lose stored-value transactions already acknowledged to customers when Bakersfield is lost, and the document says or implies it cannot.
- Card numbers or track data from ds\_pay\_journal are placed in a cluster that is copied to Las Vegas.
- Stored-value entries and their sales are put in different clusters, so they no longer commit together (control FC-11).
- No settings appendix, or no architecture document, so there is nothing to approve or build from.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
