# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Logging\_specification.docx

[Open the file](output/Logging_specification.docx) · Word document, 184 KB

**What the voting system records**

Logging specification, version 1.4. For the election of officers, Local 52, June 9 and 10, 2026. Draft of May 11, 2026, for approval by Jennifer Kealoha.

#### For the Election Committee

The log is the record your committee uses to account for the election. It is built around one limit: **nobody, including us, may be able to use it to find out how a member voted.** This page says what that gives you and what it leaves out. The pages after it are for the engineers who build and run it.

##### What you can check

| **Your question**                | **What the log shows**                                                                                                                                          |
|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Do the numbers agree?            | Credentials issued, ballots accepted and ballots final on the chain, side by side. A ballot we accepted but failed to put on the chain is named by its receipt. |
| Who took part?                   | The members issued a credential, by day, in number order.                                                                                                       |
| Who was turned away?             | Every refused sign-in and refused ballot, counted by the hour with the reason. Members who were refused and never got a credential are listed by number.        |
| Did the ballots reach the chain? | Each batch of ballots from the time it was made until it was final, to the second, with every attempt to send it.                                               |
| What did Halsted's staff do?     | Each PIN reset, unlock or look at the count: who, what, the date and the time, and whether it went through.                                                     |
| Has the log been altered?        | You can tell for yourselves. See below.                                                                                                                         |

##### What it leaves out, and why

After the count, the results page lists every ballot with its receipt, its batch and the choices on it. So anyone who could connect a member to a receipt, or to the minute a ballot arrived, could look up that member's vote. The log therefore never says when a particular member signed in, whether that member's ballot came in, or when any single ballot arrived. Where staff helped a member, the log gives the time but a code in place of the member's number.

It follows that we cannot tell you or a member “your ballot is in.” Members can: the receipt on their screen is our answer that the ballot was accepted, and after the count they can find it on the results page. (The first item in section 9 must be put right before that holds for every ballot.) We will never ask anyone to read us a receipt.

##### What you will receive

| **While polls are open**   | Credentials issued and ballots accepted, hour by hour. Each hour carries two 64-character **fingerprints**. Please keep these messages. |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| **After each polling day** | The list of members issued a credential. The first day ends at midnight on June 9, the second at 8:00 p.m. on June 10.                  |
| **By Friday, June 12**     | The complete log, and a small program that checks it. You may give copies to any candidate or observer.                                 |

**How you can tell it has not been changed.** Every line in the log is sealed to the line before it, so a changed or missing line breaks the seal from there on. The fingerprints you were sent during voting show where the seal stood at each hour. If we had altered the log later, even skilfully, it would no longer match your messages.

**Who sees it, and for how long.** Section 6. In short: a few named people here, then you. We propose to keep it one year from certification; the agreement now says sixty days, and changing that needs both signatures.

#### 1. Rules the rest follows from

1.  **No link.** No line, and no two lines together, may put a member beside a receipt, or a member or a ballot beside a time finer than the limits in section 3. The blind signature keeps this apart by design; the log must not put it back.

2.  **Arrival is a time.** Docker, the shipper and LogHarbor each stamp a line as it arrives, so leaving the time off a line hides nothing. The desk therefore prints and appends **nothing** when it issues a credential, and the relay nothing when it accepts a ballot.

3.  **Never recorded:** session id (sid), address, browser, PIN right or wrong, token, token signature, blinded token, sealed ballot, staff key, signing key, the node's address or its error text, the settings as a whole.

4.  **Only what is listed.** EVENTS in ledger.py holds every event and field in sections 3 and 4. Anything else is refused. A library's message reaches the console as its logger name and exception type only.

5.  **Logging never stops a vote.** A failure raises log.trouble, which rings the phone. Lines not yet written stay in memory and are tried again every 15 seconds.

#### 2. Where each record goes

(picture)

Green is the election log. Orange is the working stream used for alerts (dashed).

| **Record**      | **Where**                                         | **What it is**                                                                                                                                         |
|-----------------|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| Ledger          | /data/ledger/\<election\>/desk.jsonl, relay.jsonl | The election log. Append only, chained, one line at a time, each forced to disk before the next.                                                       |
| Open sheets     | same folder, desk.open.json, relay.open.json      | What is not in the ledger yet: today's issued members, receipts not yet batched, this hour's counts. Sorted, no times. Replaced whole at every change. |
| Member code key | same folder, member_code.key                      | Made at random on first start. Turns a member number into the code on staff lines. Never shipped or handed over.                                       |
| Reports         | /data/reports/\<election\>/                       | hourly_counts.csv, credential_list\_\<date\>.csv, batches.csv, account.txt. Worked out from the ledger alone, within 30 seconds of the hour.           |
| Console         | container stdout, then LogHarbor                  | One JSON object a line. Batches, counts, staff actions, refusals without a name, heartbeats.                                                           |
| Archive         | /data/archive/\<election\>/\<date\>.log           | The console again, without pin.locked.                                                                                                                 |

#### 3. What the desk and the relay record

**L** = ledger, **C** = console. at is Central time with its offset, to the second. Hourly and daily lines carry the end of their period, whatever moment they were written.

##### Desk

| **Event**       | **When**                                             | **Fields**                                                                                                                        | **To** |
|-----------------|------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|--------|
| desk.start      | Service starts, after roll.db is loaded              | build election polls_open polls_close grace_min roll issued recovered                                                             | L C    |
| desk.hour       | Every clock hour, and at the close                   | from to issued refused pins_locked issued_total. refused counts by reason: wrong_pin, locked, already_issued, not_on_roll, closed | L C    |
| desk.day        | Midnight, and at the close                           | date issued; members, sorted (ledger only)                                                                                        | L C    |
| desk.not_issued | At the close, and at the next hour if more come late | count; members, each with reasons and how often (ledger only). Only members who hold no credential, so no ballot is at stake      | L C    |
| staff.action    | Every staff request, refused ones too                | action operator result on_roll; member_code (ledger only). result: done, refused_bad_key, refused_unknown_action                  | L C    |
| signin.refused  | At once                                              | reason. No member, no address                                                                                                     | C      |
| pin.locked      | Fifth wrong PIN                                      | member. See the note below                                                                                                        | C      |
| desk.alive      | Every minute                                         | none                                                                                                                              | C      |

**The one exception.** pin.locked puts a member number beside a time, so that the help line can ring that member. The member has not voted and cannot until unlocked. The line goes to LogHarbor for 14 days and nowhere else: not the archive, not the ledger. Whoever helps the member will know roughly when they vote, as on any call; the log does not keep it. **A number not on the roll** is counted, not written down, because people type other things into that box, PINs included.

**The member code** is the first 12 hex digits of HMAC-SHA256(key, member number). If a member disputes what was done to their PIN, and the Committee asks in writing, the code for that one number is worked out and looked for in the log.

##### Relay

| **Event**      | **When**                                 | **Fields**                                                                                                                                                                                                             | **To** |
|----------------|------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| relay.start    | Service starts, after relay.db is loaded | build election chain_id contract max_batch flush_after_s reprice_after_s accepted batches recovered unexplained                                                                                                        | L C    |
| relay.hour     | Every clock hour, and at the close       | from to accepted refused waiting accepted_total batched_total left_out_total; refused_ballots (ledger only): receipt, reason, and whether that same ballot was accepted. Reasons: already_used, bad_credential, closed | L C    |
| ballot.refused | At once                                  | reason                                                                                                                                                                                                                 | C      |
| batch.made     | Batch made up                            | batch nonce ballots why root left_out; receipts, left_out_receipts, sorted (ledger only). why: full or waited. left_out: **ballots accepted that are in neither this batch nor the queue. Must be 0**                  | L C    |
| batch.sent     | Every attempt                            | batch attempt tx max_fee_gwei result. result: ok, already_there, no_answer (may have arrived), error\_\<code\>                                                                                                         | L C    |
| batch.mined    | First seen in a block                    | batch attempt tx block block_hash log_index after_s. The hash is the one the node reports, not the latest one sent. after_s counts from batch.made                                                                     | L C    |
| batch.reverted | In a block, refused by the contract      | batch attempt tx block block_hash after_s                                                                                                                                                                              | L C    |
| batch.dropped  | Was in a block and no longer is          | batch block                                                                                                                                                                                                            | L C    |
| batch.moved    | Same transaction, different block        | batch tx block block_hash                                                                                                                                                                                              | L C    |
| batch.final    | Block finalized                          | batch attempt tx block finalized_block after_s                                                                                                                                                                         | L C    |
| node.error     | Node answers with an error               | code only (429 is our plan's limit)                                                                                                                                                                                    | L C    |
| relay.alive    | Every minute, from the batching loop     | none                                                                                                                                                                                                                   | C      |

The batch number is the id to search on: it runs from batch.made to batch.final. The relay looks every 15 seconds, so batch.mined and batch.final can be up to 15 seconds behind the chain. Both services may also write log.repaired (bytes_cut) and log.trouble (where error).

#### 4. What everything else records

| **Part**         | **Records**                                                                                                                                                                                 | **Does not**                                                                                                                        |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Proxy (nginx)    | Requests that fail with 5xx or 429: proxy request.failed place=desk status=502. Place is desk, ballot or page                                                                               | Ordinary requests. error_log is off below crit and sent to /dev/null, since nginx writes the caller's address into every error line |
| Reporter (new)   | counts.hour: the hour's and running totals, unused credentials, left_out_total, hours_to_close, both fingerprints. box.disk, or box.disk_low under 15% free, hourly. The files in section 2 | Holds no keys and has no network                                                                                                    |
| Shipper (Vector) | Passes on our own lines. Anything else, a traceback say, becomes other unrecognised.line; the text stays in the container's local log                                                       | Send a line it cannot read                                                                                                          |
| The box          | Every log-on and sudo command, from /var/log/auth.log, to LogHarbor and the archive. Docker keeps 5 × 10 MB of console per container                                                        | Firewall, hosting or snapshot logs of who connected: these must be off, or they break rule 1                                        |

The box's clock is kept by chrony. Chris checks the offset at 6:30 on each polling morning and writes it down. Nothing in the code checks it.

#### 5. The ledger: format, sealing, restart

One JSON object a line, in this order: seq, at, svc, event, the event's fields, prev, hash. seq starts at 1 and has no gaps. prev is the hash of the line before, or 64 zeros on line 1. hash is SHA-256, in hex, of the line without hash, written as JSON with keys sorted, no spaces and non-ASCII escaped. Desk and relay have a chain each. A batch, with the long values cut:

> {"seq": 106, "at": "2026-04-28T12:04:30-05:00", "svc": "relay", "event": "batch.made", "batch": 26, "nonce": 343, "ballots": 25, "why": "full", "root": "ad80…", "left_out": 4, "receipts": \[…\], "left_out_receipts": \[…\], "prev": "…", "hash": "…"}

**Checking.** python3 verify_ledger.py FOLDER --counts hourly_counts.csv walks both chains, compares them with the fingerprints sent during voting, adds up credentials and ballots, and works out each batch's root from its receipts to compare with the chain. The chain alone would not catch us rebuilding the whole file. The fingerprints the Committee already holds do.

**Restart.** A vote reaches roll.db or relay.db before the member is answered; the log comes a moment later. So on every start each service compares database, ledger and open sheet, and puts back whatever the log missed (recovered). A half-written last line is cut off and reported (log.repaired). unexplained must be 0. Tested by restarting both services 60 times during the rehearsal, 20 of them with the last record torn off: nothing was missing. **This covers a restart. It does not cover losing the disk;** see section 9.

**Files.** The ledger and the open sheets are mode 0640, the key 0600. Each service holds a lock on its own ledger, so there is one process per service; a second one is refused and raises log.trouble. An open sheet is written to a temporary file, forced to disk, then renamed over the old one. A batch's lines go to the ledger first and come off the sheet second, so a crash between the two repeats nothing.

**Console lines** carry level, at, svc, event, the fields, and msg: the same content as plain words in fixed order, such as relay batch.made batch=26 nonce=343 …. Alert rules match on msg, so they work however LogHarbor quotes the JSON.

#### 6. Who can see it, and how long we keep it

| **Record**                   | **Who**                                                                                                          | **How long**                                                                         |
|------------------------------|------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| Ledger, on the box           | Whoever can log on to the box. This should be Christopher Chavez and one named stand-in; each log-on is recorded | One year from certification, or until any protest or complaint is closed if later \* |

… (the rest is in the original file)

## Memo\_to\_Jennifer\_Kealoha.docx

[Open the file](output/Memo_to_Jennifer_Kealoha.docx) · Word document, 39 KB

**MEMO**

**To:** Jennifer Kealoha **From:** Blockchain engineer **Date:** May 11, 2026

**Re:** What the rehearsal shows in the new logs, and what needs you

**The system loses ballots.** In the rehearsal it accepted 826 and gave each a receipt, but only 820 reached the chain. When more than 25 ballots are waiting at once, it sends 25 and forgets the rest: four at 12:04 p.m. on April 28, two at 3:05 p.m. on the 29th. The same build ran Local 418 in March, where Business Agent was decided by four votes and Mr. Jenkins says forty-some people in a hall voted at once. I don't know how many were lost there. We can count.

##### Now, with Denise

1.  **Stop Friday's clean-up.** Chris plans to erase the March log and databases on the 15th. The protest is undecided, and federal law has a union's election records kept for a year (29 U.S.C. 481(e)). Seal them instead.

2.  **Send nobody the March log.** Chris has offered it to Mr. Jenkins for Thursday. The old log puts one session number beside a member's number and beside that member's receipt, and the results page shows the votes by receipt. Together they show how each member voted. All 826 rehearsal ballots can be traced that way. Offer him the counts below instead. Denise: what do we owe Local 418, given who has had access?

3.  **Count March.** Chris can run tools/old_log_counts.py on the box. It prints totals, never names, and answers Mr. Jenkins's questions 1, 2, 3 and 5. For 4 it gives times; the old log never kept who. If four or more ballots were lost, his race is in doubt. Ask Jeffrey whether the sealed ballots were stored anywhere and could still be opened. Mr. Jenkins asks for a reply by Friday.

4.  **Call Agnieszka today.** Maria told her 151 batches went final with 820 ballots on chain. True, but 826 were accepted. Her time to raise rehearsal concerns ends Wednesday (2.2), and our 24-hour duty to tell her (8.2) may already be running.

5.  **Replace three keys:** chain signing, node account, staff page. The old log printed them where seven LogHarbor log-ins could read them. Chris should also close the two contractors' log-ins. First check that the contract accepts a new signer.

##### Before June 9

6.  **Approve the ballot fix.** I left the voting side alone, as you asked. Two lines change; on a separate copy all 826 reached the chain. Ridgeline should review it. I would not open the polls without it.

7.  **Amend the agreement.** 9.1 deletes everything at sixty days; the law needs a year. And nothing in it allows ballots until 8:15 p.m.; six rehearsal ballots came in after 8:00.

8.  **Pay for a second live copy of the data.** 6.4 says a server failure loses nothing. A restart now loses nothing (tested). A dead disk still would: everything is on one box.

9.  **Decide about quiet hours.** Ten rehearsal batches held one ballot. Anyone who knows who voted at that hour can find the vote on the results page. No log can cure that; it needs a talk about the voting side.

##### The rest of the rehearsal

850 credentials were issued and 24 have no accepted ballot; two of those tried after 8:15. Chris's three “batch failed” calls were two slow answers and a four-minute outage at the node provider; all were on chain within 2.5 minutes. The slowest batch, 43, took 11.5 minutes and two fee increases; the old log recorded the wrong transaction for it, so please have Jeffrey check the results page doesn't link to that one. Staff: Tammy reset a PIN and unlocked a member; Chris reset a PIN at 9:02 a.m. on the 29th for a member who never signed in, which is worth asking him about; Maria's reset at 2:30 p.m. on the 28th **never took effect**, because the key was mistyped. Member 22765 was locked at 1:09 p.m. on the 29th and nobody unlocked them. Five members came after 8:00 and were refused.

##### What each person gets

| **Tammy**   | Not the look-up by member, nor the list of who didn't finish: both need the link that exposes votes. Instead: the locked-PIN message with the number to ring, how many credentials are unused 3 hours and 1 hour before close, and each day's list of who got one. To callers: “If you have a receipt, we accepted your ballot; look for it on the results page.” That is safe to say only after the fix. |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Jeffrey** | JSON lines and fuller batch lines, yes. One id from sign-in to block, no; that is the March problem. The batch number runs from made to final instead.                                                                                                                                                                                                                                                    |
| **Chris**   | No clean start, no zip for Mr. Jenkins. The phone now rings for real trouble: in the rehearsal, three times (both losses, the outage).                                                                                                                                                                                                                                                                    |
| **Maria**   | Both. The credential list and hourly counts write themselves; she only sends them.                                                                                                                                                                                                                                                                                                                        |

## rehearsal\_logs/console.log

[Open the file](output/rehearsal_logs/console.log) · log, 890 KB

```
{"level": "INFO", "at": "2026-04-28T06:55:00-05:00", "svc": "desk", "event": "desk.start", "build": "1.4", "election": "L52-2026-REHEARSAL", "polls_open": "2026-04-28T07:00:00-05:00", "polls_close": "2026-04-29T20:00:00-05:00", "grace_min": 15, "roll": 1163, "issued": 0, "recovered": 0, "msg": "desk desk.start build=1.4 election=L52-2026-REHEARSAL polls_open=2026-04-28T07:00:00-05:00 polls_close=2026-04-29T20:00:00-05:00 grace_min=15 roll=1163 issued=0 recovered=0"}
{"level": "INFO", "at": "2026-04-28T06:55:00-05:00", "svc": "relay", "event": "relay.start", "build": "1.4", "election": "L52-2026-REHEARSAL", "chain_id": 11155111, "contract": "0x7c41D09bE2f5A86c13eF0b94a7735dD2cE81B64a", "max_batch": 25, "flush_after_s": 600, "reprice_after_s": 300, "accepted": 0, "batches": 0, "recovered": 0, "unexplained": 0, "msg": "relay relay.start build=1.4 election=L52-2026-REHEARSAL chain_id=11155111 contract=0x7c41D09bE2f5A86c13eF0b94a7735dD2cE81B64a max_batch=25 flush_after_s=600 reprice_after_s=300 accepted=0 batches=0 recovered=0 unexplained=0"}
{"level": "INFO", "at": "2026-04-28T06:55:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T06:55:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T06:56:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T06:56:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T06:57:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T06:57:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T06:58:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T06:58:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T06:59:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T06:59:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T06:55:00-05:00", "to": "2026-04-28T07:00:00-05:00", "issued": 0, "refused": {}, "pins_locked": 0, "issued_total": 0, "msg": "desk desk.hour from=2026-04-28T06:55:00-05:00 to=2026-04-28T07:00:00-05:00 issued=0 refused=0 pins_locked=0 issued_total=0"}
{"level": "INFO", "at": "2026-04-28T07:00:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:00:00-05:00", "svc": "relay", "event": "relay.hour", "from": "2026-04-28T06:55:00-05:00", "to": "2026-04-28T07:00:00-05:00", "accepted": 0, "refused": {}, "waiting": 0, "accepted_total": 0, "batched_total": 0, "left_out_total": 0, "msg": "relay relay.hour from=2026-04-28T06:55:00-05:00 to=2026-04-28T07:00:00-05:00 accepted=0 refused=0 waiting=0 accepted_total=0 batched_total=0 left_out_total=0"}
{"level": "INFO", "at": "2026-04-28T07:00:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:00:00-05:00", "svc": "reporter", "event": "counts.hour", "from": "2026-04-28T06:55:00-05:00", "to": "2026-04-28T07:00:00-05:00", "credentials": 0, "ballots": 0, "credentials_total": 0, "ballots_total": 0, "unused": 0, "left_out_total": 0, "hours_to_close": 37, "desk_fingerprint": "aa143761588b39601bfbd8c65298f54b3f61f1a06c9ac9ba198e3b4710feec9f", "relay_fingerprint": "e76c8f79c843c1788f8285da7afcc3e1d784b2a9984b64bd2161ad62b40a9b87", "msg": "reporter counts.hour from=2026-04-28T06:55:00-05:00 to=2026-04-28T07:00:00-05:00 credentials=0 ballots=0 credentials_total=0 ballots_total=0 unused=0 left_out_total=0 hours_to_close=37 desk_fingerprint=aa143761588b39601bfbd8c65298f54b3f61f1a06c9ac9ba198e3b4710feec9f relay_fingerprint=e76c8f79c843c1788f8285da7afcc3e1d784b2a9984b64bd2161ad62b40a9b87"}
{"level": "INFO", "at": "2026-04-28T07:01:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:01:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:02:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:02:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:03:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:03:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:04:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:04:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:05:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:05:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:06:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:06:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:07:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:07:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:08:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:08:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:09:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:09:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:10:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:10:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:11:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:11:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:11:02-05:00", "svc": "relay", "event": "ballot.refused", "reason": "bad_credential", "msg": "relay ballot.refused reason=bad_credential"}
{"level": "INFO", "at": "2026-04-28T07:12:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:12:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:13:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:13:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:14:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:14:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:15:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:15:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:16:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:16:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:17:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:17:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:17:00-05:00", "svc": "relay", "event": "batch.made", "batch": 1, "nonce": 318, "ballots": 13, "why": "waited", "root": "68b18468907c6224219122b45d71058183f739bd78e8bba47a63b130d995de3c", "left_out": 0, "msg": "relay batch.made batch=1 nonce=318 ballots=13 why=waited root=68b18468907c6224219122b45d71058183f739bd78e8bba47a63b130d995de3c left_out=0"}
{"level": "INFO", "at": "2026-04-28T07:17:00-05:00", "svc": "relay", "event": "batch.sent", "batch": 1, "attempt": 1, "tx": "0x7cc42a211303ca68a9d7ec5d888e8e632e453589166d1627c6700a262f539710", "max_fee_gwei": 2.0, "result": "ok", "msg": "relay batch.sent batch=1 attempt=1 tx=0x7cc42a211303ca68a9d7ec5d888e8e632e453589166d1627c6700a262f539710 max_fee_gwei=2.0 result=ok"}
{"level": "INFO", "at": "2026-04-28T07:17:30-05:00", "svc": "relay", "event": "batch.mined", "batch": 1, "attempt": 1, "tx": "0x7cc42a211303ca68a9d7ec5d888e8e632e453589166d1627c6700a262f539710", "block": 10742227, "block_hash": "0x7070ce1de1a3510640f56f10917d1b87054e46034ae8a003638fb70af9cf4dcd", "log_index": 196, "after_s": 30, "msg": "relay batch.mined batch=1 attempt=1 tx=0x7cc42a211303ca68a9d7ec5d888e8e632e453589166d1627c6700a262f539710 block=10742227 block_hash=0x7070ce1de1a3510640f56f10917d1b87054e46034ae8a003638fb70af9cf4dcd log_index=196 after_s=30"}
{"level": "INFO", "at": "2026-04-28T07:18:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:18:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:19:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:19:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:20:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:20:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:21:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:21:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:22:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:22:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:23:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:23:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:24:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:24:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:25:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:25:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:26:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}
{"level": "INFO", "at": "2026-04-28T07:26:00-05:00", "svc": "relay", "event": "relay.alive", "msg": "relay relay.alive"}
{"level": "INFO", "at": "2026-04-28T07:27:00-05:00", "svc": "desk", "event": "desk.alive", "msg": "desk desk.alive"}

… (the rest is in the original file)
```

## rehearsal\_logs/ledger/L52-2026-REHEARSAL/desk.jsonl

[Open the file](output/rehearsal_logs/ledger/L52-2026-REHEARSAL/desk.jsonl) · JSON data, 27 KB

```
{"seq": 1, "at": "2026-04-28T06:55:00-05:00", "svc": "desk", "event": "desk.start", "build": "1.4", "election": "L52-2026-REHEARSAL", "polls_open": "2026-04-28T07:00:00-05:00", "polls_close": "2026-04-29T20:00:00-05:00", "grace_min": 15, "roll": 1163, "issued": 0, "recovered": 0, "prev": "0000000000000000000000000000000000000000000000000000000000000000", "hash": "45314cca1bc6e065bee829fb42036c2afe6a62a511468d777f0ac336c35943c1"}
{"seq": 2, "at": "2026-04-28T07:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T06:55:00-05:00", "to": "2026-04-28T07:00:00-05:00", "issued": 0, "refused": {}, "pins_locked": 0, "issued_total": 0, "prev": "45314cca1bc6e065bee829fb42036c2afe6a62a511468d777f0ac336c35943c1", "hash": "aa143761588b39601bfbd8c65298f54b3f61f1a06c9ac9ba198e3b4710feec9f"}
{"seq": 3, "at": "2026-04-28T08:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T07:00:00-05:00", "to": "2026-04-28T08:00:00-05:00", "issued": 58, "refused": {"wrong_pin": 4}, "pins_locked": 0, "issued_total": 58, "prev": "aa143761588b39601bfbd8c65298f54b3f61f1a06c9ac9ba198e3b4710feec9f", "hash": "bbe26296714a8ec4132e3a6e2b8965e8ad9e7e74ee91babae3ca562787491d4c"}
{"seq": 4, "at": "2026-04-28T09:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T08:00:00-05:00", "to": "2026-04-28T09:00:00-05:00", "issued": 40, "refused": {"wrong_pin": 7}, "pins_locked": 0, "issued_total": 98, "prev": "bbe26296714a8ec4132e3a6e2b8965e8ad9e7e74ee91babae3ca562787491d4c", "hash": "77d4e6dae3176e84e0d0121c817d39a3054d13c4d36a3cdc1b5fe7a2f8a9cdb0"}
{"seq": 5, "at": "2026-04-28T10:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T09:00:00-05:00", "to": "2026-04-28T10:00:00-05:00", "issued": 24, "refused": {"already_issued": 3, "not_on_roll": 1, "wrong_pin": 3}, "pins_locked": 0, "issued_total": 122, "prev": "77d4e6dae3176e84e0d0121c817d39a3054d13c4d36a3cdc1b5fe7a2f8a9cdb0", "hash": "a64854795611888acdbd4abd66bee7450ffd6b23d979dbc21fd604d44bd41d1d"}
{"seq": 6, "at": "2026-04-28T10:33:04-05:00", "svc": "desk", "event": "staff.action", "action": "reset_pin", "operator": "tpalmer", "result": "done", "member_code": "c3a0cbd0f808", "on_roll": true, "prev": "a64854795611888acdbd4abd66bee7450ffd6b23d979dbc21fd604d44bd41d1d", "hash": "d2004d1fe086a2897143f689c9017fde4a462b6833c3412ef346aa4ea02e894e"}
{"seq": 7, "at": "2026-04-28T11:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T10:00:00-05:00", "to": "2026-04-28T11:00:00-05:00", "issued": 19, "refused": {"locked": 1, "wrong_pin": 6}, "pins_locked": 1, "issued_total": 141, "prev": "d2004d1fe086a2897143f689c9017fde4a462b6833c3412ef346aa4ea02e894e", "hash": "dfd73043b29157550768e9d5bc8fbccf1e2f0fa71a650b77fdf8e6b94809d3af"}
{"seq": 8, "at": "2026-04-28T12:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T11:00:00-05:00", "to": "2026-04-28T12:00:00-05:00", "issued": 22, "refused": {"already_issued": 1, "wrong_pin": 2}, "pins_locked": 0, "issued_total": 163, "prev": "dfd73043b29157550768e9d5bc8fbccf1e2f0fa71a650b77fdf8e6b94809d3af", "hash": "f56e048a8e4d70219b91ebe3c5d50ec192f808bf0b4ecf8b541a65e796a258b4"}
{"seq": 9, "at": "2026-04-28T12:30:11-05:00", "svc": "desk", "event": "staff.action", "action": "roll_count", "operator": "jkealoha", "result": "done", "member_code": null, "on_roll": null, "prev": "f56e048a8e4d70219b91ebe3c5d50ec192f808bf0b4ecf8b541a65e796a258b4", "hash": "b237a3b07fda5139209c1698474bed7e1962a60073daecd9de1a258f6fe2c6e5"}
{"seq": 10, "at": "2026-04-28T13:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T12:00:00-05:00", "to": "2026-04-28T13:00:00-05:00", "issued": 94, "refused": {"wrong_pin": 1}, "pins_locked": 0, "issued_total": 257, "prev": "b237a3b07fda5139209c1698474bed7e1962a60073daecd9de1a258f6fe2c6e5", "hash": "0af10b2a001cfde03c2f3818fe1d945282db87c9cb541325843d0b0cb0b8da7d"}
{"seq": 11, "at": "2026-04-28T14:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T13:00:00-05:00", "to": "2026-04-28T14:00:00-05:00", "issued": 26, "refused": {"already_issued": 1, "wrong_pin": 6}, "pins_locked": 0, "issued_total": 283, "prev": "0af10b2a001cfde03c2f3818fe1d945282db87c9cb541325843d0b0cb0b8da7d", "hash": "63b522d14107a873d68ea643249e0f2ac3b042af5b22383ec20c0fc8ec3ad9b3"}
{"seq": 12, "at": "2026-04-28T14:30:00-05:00", "svc": "desk", "event": "staff.action", "action": "reset_pin", "operator": "mross", "result": "refused_bad_key", "member_code": "7d5361bcc048", "on_roll": true, "prev": "63b522d14107a873d68ea643249e0f2ac3b042af5b22383ec20c0fc8ec3ad9b3", "hash": "f3ce82ca78667907fcd63378eec3d1ddbdea0db32ae8cf305935b22a43b4a7fb"}
{"seq": 13, "at": "2026-04-28T15:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T14:00:00-05:00", "to": "2026-04-28T15:00:00-05:00", "issued": 24, "refused": {"already_issued": 1, "wrong_pin": 4}, "pins_locked": 0, "issued_total": 307, "prev": "f3ce82ca78667907fcd63378eec3d1ddbdea0db32ae8cf305935b22a43b4a7fb", "hash": "9606009077727a863d436ce51283869c1846c9dca3b674d0cf092dd6d13399c0"}
{"seq": 14, "at": "2026-04-28T16:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T15:00:00-05:00", "to": "2026-04-28T16:00:00-05:00", "issued": 38, "refused": {"wrong_pin": 2}, "pins_locked": 0, "issued_total": 345, "prev": "9606009077727a863d436ce51283869c1846c9dca3b674d0cf092dd6d13399c0", "hash": "cf58f03b17335d2e765c243d060eee44014fde09b555802bf653cc21fed3025e"}
{"seq": 15, "at": "2026-04-28T17:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T16:00:00-05:00", "to": "2026-04-28T17:00:00-05:00", "issued": 30, "refused": {"not_on_roll": 1, "wrong_pin": 8}, "pins_locked": 0, "issued_total": 375, "prev": "cf58f03b17335d2e765c243d060eee44014fde09b555802bf653cc21fed3025e", "hash": "ad9bcc1ba208848ed410ad291f6e5113d14d3af515f18c1885dc2f936090b172"}
{"seq": 16, "at": "2026-04-28T18:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T17:00:00-05:00", "to": "2026-04-28T18:00:00-05:00", "issued": 26, "refused": {"wrong_pin": 2}, "pins_locked": 0, "issued_total": 401, "prev": "ad9bcc1ba208848ed410ad291f6e5113d14d3af515f18c1885dc2f936090b172", "hash": "f9495a38b2554cb5762c8b0983cf22d3c3b1c0ae76855b1580efb1415ec7e3a4"}
{"seq": 17, "at": "2026-04-28T19:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T18:00:00-05:00", "to": "2026-04-28T19:00:00-05:00", "issued": 24, "refused": {"not_on_roll": 1, "wrong_pin": 5}, "pins_locked": 0, "issued_total": 425, "prev": "f9495a38b2554cb5762c8b0983cf22d3c3b1c0ae76855b1580efb1415ec7e3a4", "hash": "5daafcf3fb58958632059554256c8a6afc5e406530e39be7cd5a4a89e175ca98"}
{"seq": 18, "at": "2026-04-28T19:52:30-05:00", "svc": "desk", "event": "staff.action", "action": "unlock", "operator": "tpalmer", "result": "done", "member_code": "c8043ec252b9", "on_roll": true, "prev": "5daafcf3fb58958632059554256c8a6afc5e406530e39be7cd5a4a89e175ca98", "hash": "a89771edfc9b9f0eb55f91e15ad5f147ef20f862c83cf20712370188e6f5b6b4"}
{"seq": 19, "at": "2026-04-28T20:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T19:00:00-05:00", "to": "2026-04-28T20:00:00-05:00", "issued": 21, "refused": {"locked": 1, "wrong_pin": 9}, "pins_locked": 1, "issued_total": 446, "prev": "a89771edfc9b9f0eb55f91e15ad5f147ef20f862c83cf20712370188e6f5b6b4", "hash": "79f0ea87688f3d5419e20d5d6ad783e13c9d393dfddaa0ae293da0c2de405a70"}
{"seq": 20, "at": "2026-04-28T20:01:40-05:00", "svc": "desk", "event": "staff.action", "action": "roll_count", "operator": "mross", "result": "done", "member_code": null, "on_roll": null, "prev": "79f0ea87688f3d5419e20d5d6ad783e13c9d393dfddaa0ae293da0c2de405a70", "hash": "5f93ed71eca9bce4fb23f5bf27ebb0e4dec48352bcfd53843cbc3a1ffe553b7b"}
{"seq": 21, "at": "2026-04-28T21:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T20:00:00-05:00", "to": "2026-04-28T21:00:00-05:00", "issued": 15, "refused": {"wrong_pin": 1}, "pins_locked": 0, "issued_total": 461, "prev": "5f93ed71eca9bce4fb23f5bf27ebb0e4dec48352bcfd53843cbc3a1ffe553b7b", "hash": "92aaf3f237cdde13ae6294693908842523e88b340d8497f24786ae59a7126ccd"}
{"seq": 22, "at": "2026-04-28T22:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T21:00:00-05:00", "to": "2026-04-28T22:00:00-05:00", "issued": 9, "refused": {"wrong_pin": 1}, "pins_locked": 0, "issued_total": 470, "prev": "92aaf3f237cdde13ae6294693908842523e88b340d8497f24786ae59a7126ccd", "hash": "c9fe6e6c4fe2c54f903da46f1905aa0f8733feddd46c5465c6246e61d37ec563"}
{"seq": 23, "at": "2026-04-28T23:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T22:00:00-05:00", "to": "2026-04-28T23:00:00-05:00", "issued": 5, "refused": {"wrong_pin": 1}, "pins_locked": 0, "issued_total": 475, "prev": "c9fe6e6c4fe2c54f903da46f1905aa0f8733feddd46c5465c6246e61d37ec563", "hash": "2ee4378d6023c3fad0c894558a44a5c5e0a8fa73762462402ad57908883f9783"}
{"seq": 24, "at": "2026-04-29T00:00:00-05:00", "svc": "desk", "event": "desk.hour", "from": "2026-04-28T23:00:00-05:00", "to": "2026-04-29T00:00:00-05:00", "issued": 1, "refused": {}, "pins_locked": 0, "issued_total": 476, "prev": "2ee4378d6023c3fad0c894558a44a5c5e0a8fa73762462402ad57908883f9783", "hash": "ece064432dee8f0a7c253121c2d36b5976922f3b7f7c92151b55aadd9ed1e56b"}

… (the rest is in the original file)
```

## rehearsal\_logs/ledger/L52-2026-REHEARSAL/relay.jsonl

[Open the file](output/rehearsal_logs/ledger/L52-2026-REHEARSAL/relay.jsonl) · JSON data, 332 KB

```
{"seq": 1, "at": "2026-04-28T06:55:00-05:00", "svc": "relay", "event": "relay.start", "build": "1.4", "election": "L52-2026-REHEARSAL", "chain_id": 11155111, "contract": "0x7c41D09bE2f5A86c13eF0b94a7735dD2cE81B64a", "max_batch": 25, "flush_after_s": 600, "reprice_after_s": 300, "accepted": 0, "batches": 0, "recovered": 0, "unexplained": 0, "prev": "0000000000000000000000000000000000000000000000000000000000000000", "hash": "97e9164089519f9ea9d56c0d37dd068bfcf923e0f9a90af150a0c0b48fcb468c"}
{"seq": 2, "at": "2026-04-28T07:00:00-05:00", "svc": "relay", "event": "relay.hour", "from": "2026-04-28T06:55:00-05:00", "to": "2026-04-28T07:00:00-05:00", "accepted": 0, "refused": {}, "refused_ballots": [], "waiting": 0, "accepted_total": 0, "batched_total": 0, "left_out_total": 0, "prev": "97e9164089519f9ea9d56c0d37dd068bfcf923e0f9a90af150a0c0b48fcb468c", "hash": "e76c8f79c843c1788f8285da7afcc3e1d784b2a9984b64bd2161ad62b40a9b87"}
{"seq": 3, "at": "2026-04-28T07:17:00-05:00", "svc": "relay", "event": "batch.made", "batch": 1, "nonce": 318, "ballots": 13, "why": "waited", "root": "68b18468907c6224219122b45d71058183f739bd78e8bba47a63b130d995de3c", "left_out": 0, "receipts": ["0d1295ecde153db32a9ecb56f74760aa1a2572b5a1a29c4cde7d2ca3bc77282a", "35e35de850be1eaa5bc6c31f6e09cc8fc79dac0b16aa3efdbc1a2e5110f63785", "48351627f9c9ebd5d41f013d3ecc7954357303405c83c331c52d8baffaf245c5", "5614ce11d214632f1ef6eadc8fea10414b567bb7a6844e658e53044acdfedb7a", "60286e89c121d66782a64f5eee9f1391e32301e473b1a7aa558884fe843a1d4d", "6573baea1a9dd084e86d482433cda05f113f04948108bafb5b45ca160afccf6b", "7a928ec96a9a21d3b1772da101c3e8c4d7e99a71d20fbefefec44021816d18cd", "a11ce177112c94e3d5591b6d3425901f732505142230c0539a1b040d9a0a5213", "acbd2a6e0126556b8ef1d6c2d96ed606f4981a214dd875943fa7242d1c4ee414", "c0183eae6807aa15858624cc022ae90e445452105dc48fa7b1b197d61eaf9f40", "c01c10179e405081bf3c9a9017a080fd41b22221fe2c68450645850b582100b4", "cc6d93d8a5e6e937136a2f0dd4c1d51cead4b87791fffc5a3ed703eee7dde125", "f07f12f934002f0cb604c71bfdb87fc2040d4b0f9f5cc9baa988d02c9b4eafd5"], "left_out_receipts": [], "prev": "e76c8f79c843c1788f8285da7afcc3e1d784b2a9984b64bd2161ad62b40a9b87", "hash": "ec873ee7510405c8c0329a7039ea6b1b6737e366a2fe0e4b3ede0018e21b73fc"}
{"seq": 4, "at": "2026-04-28T07:17:00-05:00", "svc": "relay", "event": "batch.sent", "batch": 1, "attempt": 1, "tx": "0x7cc42a211303ca68a9d7ec5d888e8e632e453589166d1627c6700a262f539710", "max_fee_gwei": 2.0, "result": "ok", "prev": "ec873ee7510405c8c0329a7039ea6b1b6737e366a2fe0e4b3ede0018e21b73fc", "hash": "efed533c6f192f3e4c86fd9095a536e612c13ab95c1e5f1e22ed69ccb4207cfc"}
{"seq": 5, "at": "2026-04-28T07:17:30-05:00", "svc": "relay", "event": "batch.mined", "batch": 1, "attempt": 1, "tx": "0x7cc42a211303ca68a9d7ec5d888e8e632e453589166d1627c6700a262f539710", "block": 10742227, "block_hash": "0x7070ce1de1a3510640f56f10917d1b87054e46034ae8a003638fb70af9cf4dcd", "log_index": 196, "after_s": 30, "prev": "efed533c6f192f3e4c86fd9095a536e612c13ab95c1e5f1e22ed69ccb4207cfc", "hash": "2de81412b777eb90b4d87ee3e5335dc5466b4643d865f6cacf13a60836035f3d"}
{"seq": 6, "at": "2026-04-28T07:28:00-05:00", "svc": "relay", "event": "batch.made", "batch": 2, "nonce": 319, "ballots": 8, "why": "waited", "root": "1db92c3fe60fec755f9b09233c3d48c45ebeba92f7da750210b194d13b481161", "left_out": 0, "receipts": ["157e2899fffbdf0ac7c5bb54ca6978fda3c63f54640b79f71b0dc6d0754ed1f7", "29f5e40afaefbba55dab6b50bb98bc2049b6f8cfed6487097853853c74ec80fc", "59cc820f1673125f2b83e6ef74e74639486b5be274a587b07434253c55d8a098", "6d210202e99765b2d3746266e9b4f0b0a7a427897428144b1e65d807b46f221d", "9021f0d6cbf1798fdc521056b63fa16a8f6378a99fb3060fe849596d722ce7ce", "a4c040a432074b15c849e15fd22f2b4ef815e3f5336978403444d9e6ab908753", "e3f6290b1036d380ff8cc069792264d315f3474b6c5b7692a3bcbc8a07390504", "e9b48d97da7fc9086961b58b435b428bc4e8a5d8b9a03021f19d0c2d18e67e39"], "left_out_receipts": [], "prev": "2de81412b777eb90b4d87ee3e5335dc5466b4643d865f6cacf13a60836035f3d", "hash": "296ce631bb53a5989decf51dc1d387e8a3f0b5c32b756b1e3c7b4bb407b203d7"}
{"seq": 7, "at": "2026-04-28T07:28:00-05:00", "svc": "relay", "event": "batch.sent", "batch": 2, "attempt": 1, "tx": "0x9a702775b374d5024e927b60111e0cdd80c8e7803ff1eb069df770da52d2e667", "max_fee_gwei": 2.0, "result": "ok", "prev": "296ce631bb53a5989decf51dc1d387e8a3f0b5c32b756b1e3c7b4bb407b203d7", "hash": "d2a8440a02e522eff5a9e0a2af2daedae9ca594f5bfe0543a4bacb60f66895b3"}
{"seq": 8, "at": "2026-04-28T07:28:30-05:00", "svc": "relay", "event": "batch.mined", "batch": 2, "attempt": 1, "tx": "0x9a702775b374d5024e927b60111e0cdd80c8e7803ff1eb069df770da52d2e667", "block": 10742283, "block_hash": "0xbd964bcdfa8456ffab77f326f8da1e06db9205a695548346ba4062272c394695", "log_index": 112, "after_s": 30, "prev": "d2a8440a02e522eff5a9e0a2af2daedae9ca594f5bfe0543a4bacb60f66895b3", "hash": "93bd06d99d18026fb5f0439294dc4845cafcb3a25c6ef2dae01edd04ad1ee285"}
{"seq": 9, "at": "2026-04-28T07:31:00-05:00", "svc": "relay", "event": "batch.final", "batch": 1, "attempt": 1, "tx": "0x7cc42a211303ca68a9d7ec5d888e8e632e453589166d1627c6700a262f539710", "block": 10742227, "finalized_block": 10742228, "after_s": 840, "prev": "93bd06d99d18026fb5f0439294dc4845cafcb3a25c6ef2dae01edd04ad1ee285", "hash": "b0902086874f1ca58e433f2dfd05cd4389cda9ddaf91ec9f64531d363d3424d0"}
{"seq": 10, "at": "2026-04-28T07:40:15-05:00", "svc": "relay", "event": "batch.made", "batch": 3, "nonce": 320, "ballots": 10, "why": "waited", "root": "2e06fb89d321882d05be88a2c833ff53c3dfa65595ff6ccf7f37f2fb3e71a6b2", "left_out": 0, "receipts": ["185a6e57c2c7e5cedb48b8a98d76a7a6c47725b4ed3a79037e05bc18b8b0ba69", "26d15fb4965774b7819e874e07d595491a9fd141f231a5c4448aa99cce7e24e3", "295a2e2232c45fec7909ac35d7164875af4640c53160eadffe2faacafbe1c9bd", "762cc5887840c192374cdd75d2c55690518c36d2fc609bb803f0d05d5fa989c6", "77fe7af78e76305d699fb44b7b85c349f904b27c9c16862598660dcc919ae0ab", "c33f1709e46244dd645a09da4e5a9a31a69413bb9a2e095803ce034e11f9eb2b", "d45212a433c7d974c0e36ca05a54f487fdc982243a694eb06a44e37576ce28a0", "d4bd0cd88e609a4b4d65595cc84aba3736dac80d357e97c2156e5a66ac29255f", "e539cdbcd9f728440798604fc459a21ff1a2a07bcd9a5f33fe5302cb0268b38d", "ec43e53a74ed9c436e117ca073f46d446cf5505cb6483106c93d4362794e30e6"], "left_out_receipts": [], "prev": "b0902086874f1ca58e433f2dfd05cd4389cda9ddaf91ec9f64531d363d3424d0", "hash": "4ed91cc5761eeadc85129712dc0f3e6ae95c94bb4b7e443b2b3018efdd02fd2e"}
{"seq": 11, "at": "2026-04-28T07:40:15-05:00", "svc": "relay", "event": "batch.sent", "batch": 3, "attempt": 1, "tx": "0x42445623dc67c35fac2513c8f11bb8c2c9f453b23783162397ad13c02e976caa", "max_fee_gwei": 2.0, "result": "ok", "prev": "4ed91cc5761eeadc85129712dc0f3e6ae95c94bb4b7e443b2b3018efdd02fd2e", "hash": "c4d7f7ca6a7a372b483cc719ff93ad083d8a919a4293db99d1876952e802b34e"}
{"seq": 12, "at": "2026-04-28T07:41:00-05:00", "svc": "relay", "event": "batch.mined", "batch": 3, "attempt": 1, "tx": "0x42445623dc67c35fac2513c8f11bb8c2c9f453b23783162397ad13c02e976caa", "block": 10742344, "block_hash": "0xb15ea13cb549452a0a3a63a41a55b7de4b416aad0b019e875359beb3c80ef01d", "log_index": 68, "after_s": 45, "prev": "c4d7f7ca6a7a372b483cc719ff93ad083d8a919a4293db99d1876952e802b34e", "hash": "10f09e91cd077efd8878613414454a6bd3944676836d9ced368d6480a7d379f7"}
{"seq": 13, "at": "2026-04-28T07:42:00-05:00", "svc": "relay", "event": "batch.final", "batch": 2, "attempt": 1, "tx": "0x9a702775b374d5024e927b60111e0cdd80c8e7803ff1eb069df770da52d2e667", "block": 10742283, "finalized_block": 10742283, "after_s": 840, "prev": "10f09e91cd077efd8878613414454a6bd3944676836d9ced368d6480a7d379f7", "hash": "561bb6b4fb31530415e9a9992ec15f8846d5d2377a635a5f9d871ae8fe46d05a"}
{"seq": 14, "at": "2026-04-28T07:50:30-05:00", "svc": "relay", "event": "batch.made", "batch": 4, "nonce": 321, "ballots": 11, "why": "waited", "root": "e43462a28e6e2752254c958ae459a26ce7077e9954f36e9d1d744d44075c8487", "left_out": 0, "receipts": ["20f9487a8eae37dd5ad794ed1ff2389350bbddccfcd458e260af102c8e2cc7ab", "4609928bf0537955c5f2023e686987b33f20431fd0d690b77f002d7f9f038138", "79f5028123913d18fc99c9d04b9dba7cb51f38fe9ffcf223eee4f5e937c9068e", "8a122cb82a52da7a12e8c2549636972bedc417a32ffe3d4cc900f039c3bafd6e", "8a28356e56de57bc74f91a80b2943292b4253d7d4c587290f0c2ac7481644adf", "9243f1352b2b1a173b1828463b35f53c5694e28c0e3f33d278039a69ea0f7ea2", "9c7409924ddfe2c60bf0586d6f337e7976dc46e9360b2251e11416532e7ed3ea", "b64b5a4185b505aaff4c36968fd41f5f5bdc72adfdd742965313967c67810efb", "cd12647f5548bee009f4797efb551ecec87d2cc5d20023d126546f2ebd68a7f7", "cd4bb09796b2456e7519c4455583545e7d2466052e8396ad76dedfbab9632b82", "debb03ad5bb0ca92eb8dda035879b724029d7940ead81e0537d3ffbdeea7b873"], "left_out_receipts": [], "prev": "561bb6b4fb31530415e9a9992ec15f8846d5d2377a635a5f9d871ae8fe46d05a", "hash": "931c89ad3cdae35cbcc329a7e8b1d661aaac62ec5cf1cbc2051f7a04dce452da"}
{"seq": 15, "at": "2026-04-28T07:50:30-05:00", "svc": "relay", "event": "batch.sent", "batch": 4, "attempt": 1, "tx": "0xb1fc95cf44256c26b66a49f83757b65be18a3cb6fd5b484faf85435c93a363f2", "max_fee_gwei": 2.0, "result": "ok", "prev": "931c89ad3cdae35cbcc329a7e8b1d661aaac62ec5cf1cbc2051f7a04dce452da", "hash": "13ca121812eb7595601255edbf0961d73b3ce15c1b3d2893da9ab5d2e68b9482"}
{"seq": 16, "at": "2026-04-28T07:51:00-05:00", "svc": "relay", "event": "batch.mined", "batch": 4, "attempt": 1, "tx": "0xb1fc95cf44256c26b66a49f83757b65be18a3cb6fd5b484faf85435c93a363f2", "block": 10742395, "block_hash": "0x936f047a5fed34737cbd5af1af9afcce777ece335c0ebab4e870c6891e2e43a0", "log_index": 252, "after_s": 30, "prev": "13ca121812eb7595601255edbf0961d73b3ce15c1b3d2893da9ab5d2e68b9482", "hash": "faec5998419de58b6723403fbda0be90f39d862958dc489fe010643b2c05bea9"}
{"seq": 17, "at": "2026-04-28T07:54:15-05:00", "svc": "relay", "event": "batch.final", "batch": 3, "attempt": 1, "tx": "0x42445623dc67c35fac2513c8f11bb8c2c9f453b23783162397ad13c02e976caa", "block": 10742344, "finalized_block": 10742344, "after_s": 840, "prev": "faec5998419de58b6723403fbda0be90f39d862958dc489fe010643b2c05bea9", "hash": "45e742d016646600477f2b6941c574b9c93e221ff9c87310818eb21751e65688"}
{"seq": 18, "at": "2026-04-28T08:00:00-05:00", "svc": "relay", "event": "relay.hour", "from": "2026-04-28T07:00:00-05:00", "to": "2026-04-28T08:00:00-05:00", "accepted": 50, "refused": {"bad_credential": 1}, "refused_ballots": [{"receipt": "c01c10179e405081bf3c9a9017a080fd41b22221fe2c68450645850b582100b4", "reason": "bad_credential", "same_as_accepted": true}], "waiting": 8, "accepted_total": 50, "batched_total": 42, "left_out_total": 0, "prev": "45e742d016646600477f2b6941c574b9c93e221ff9c87310818eb21751e65688", "hash": "b1a52f2842e11e7f91d6128699cd7f17f59e92a2a53f14e5c3bae2d0ce23a71a"}
{"seq": 19, "at": "2026-04-28T08:01:00-05:00", "svc": "relay", "event": "batch.made", "batch": 5, "nonce": 322, "ballots": 10, "why": "waited", "root": "4ac255fa1237ecde09ce0cd77283571259b3779a7922a2b77d10660e02b38f04", "left_out": 0, "receipts": ["125ada6a42f07d72f665b5dc87611a47a021bece617530c23df3df51f830acd9", "359b6aa33134e9c669472b34912c536711a514fe476b18bd0b07efd57db2ce4c", "3a4b88159573d6cde509b42acc9915902dc220b78dc600cf9385e965e043d20d", "43cd8f1c9eded241bc480f62068173259c2837108625f967ed2e9666b3e08d28", "7c451c89d7c5e39fd64176d77c61f1a32728b8e07f4d2e1f837b0e0f60384466", "7f868fdfb36514a2f90cbc671b7bb8f6af9bb6a19699329d6e9aa752a72ded7f", "aac67285044f4b0c8cea210414877bf492922b0606f31d1b3754488924ae0e91", "b07571ad6460f23c3a70ccbae94d9749339bfe2e5a6ebe836c792606abd163a3", "c24ec072480885ff87f87e6c66ae9622a12e9cf676ae6f3f894a233a95f48ac1", "cbc0a44216080512af18385609258381647eee4932af07e29b21dbc487b72362"], "left_out_receipts": [], "prev": "b1a52f2842e11e7f91d6128699cd7f17f59e92a2a53f14e5c3bae2d0ce23a71a", "hash": "5104f7e92e229e27982631351324a21f8ea36b915f961ae4d615b4fdb6e52d3c"}

… (the rest is in the original file)
```

## rehearsal\_logs/reports/account.txt

[Open the file](output/rehearsal_logs/reports/account.txt) · text, 1 KB

```
Election L52-2026-REHEARSAL, counted up to 2026-04-29T20:55:00-05:00
  credentials issued                850
  ballots accepted                  826
    of those, after the close         6
  ballots in a batch                820   (151 batches made)
  ballots in a final batch          820   (151 batches final)
  ACCEPTED BUT LEFT OUT               6
  credentials with no ballot         24
  sign-ins refused                  138   (14 already_issued, 5 closed, 3 locked, 4 not_on_roll, 112 wrong_pin)
  ballots refused                    17   (12 already_used, 3 bad_credential, 2 closed)
    of those, never accepted          2
```

## rehearsal\_logs/reports/batches.csv

[Open the file](output/rehearsal_logs/reports/batches.csv) · CSV table, 35 KB

| batch | ballots | left\_out | made | sends | on\_chain | minutes\_to\_chain | final | state | tx | block | root |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 0 | 2026-04-28T07:17:00-05:00 | 1 | 2026-04-28T07:17:30-05:00 | 0.5 | 2026-04-28T07:31:00-05:00 | final | 0x7cc42a211303ca68a9d7ec5d888e8e632e453589166d1627c6700a262f539710 | 10742227 | 68b18468907c6224219122b45d71058183f739bd78e8bba47a63b130d995de3c |
| 2 | 8 | 0 | 2026-04-28T07:28:00-05:00 | 1 | 2026-04-28T07:28:30-05:00 | 0.5 | 2026-04-28T07:42:00-05:00 | final | 0x9a702775b374d5024e927b60111e0cdd80c8e7803ff1eb069df770da52d2e667 | 10742283 | 1db92c3fe60fec755f9b09233c3d48c45ebeba92f7da750210b194d13b481161 |
| 3 | 10 | 0 | 2026-04-28T07:40:15-05:00 | 1 | 2026-04-28T07:41:00-05:00 | 0.8 | 2026-04-28T07:54:15-05:00 | final | 0x42445623dc67c35fac2513c8f11bb8c2c9f453b23783162397ad13c02e976caa | 10742344 | 2e06fb89d321882d05be88a2c833ff53c3dfa65595ff6ccf7f37f2fb3e71a6b2 |
| 4 | 11 | 0 | 2026-04-28T07:50:30-05:00 | 1 | 2026-04-28T07:51:00-05:00 | 0.5 | 2026-04-28T08:04:30-05:00 | final | 0xb1fc95cf44256c26b66a49f83757b65be18a3cb6fd5b484faf85435c93a363f2 | 10742395 | e43462a28e6e2752254c958ae459a26ce7077e9954f36e9d1d744d44075c8487 |
| 5 | 10 | 0 | 2026-04-28T08:01:00-05:00 | 1 | 2026-04-28T08:01:30-05:00 | 0.5 | 2026-04-28T08:15:00-05:00 | final | 0x93cf4e4209711ee8b4a2c3c9b8f726962c825e32720b483b618a28c4b69670fe | 10742447 | 4ac255fa1237ecde09ce0cd77283571259b3779a7922a2b77d10660e02b38f04 |
| 6 | 9 | 0 | 2026-04-28T08:12:15-05:00 | 1 | 2026-04-28T08:12:45-05:00 | 0.5 | 2026-04-28T08:26:15-05:00 | final | 0x1ff236efcf458a2e3f827032fb6da80868d3810409c066d80585bc871bdba9f0 | 10742504 | a7d2e5d8e65fa937c46598953f430595142a3c77bd6bfe71ca27bcda67d53d75 |
| 7 | 9 | 0 | 2026-04-28T08:24:00-05:00 | 1 | 2026-04-28T08:24:30-05:00 | 0.5 | 2026-04-28T08:38:00-05:00 | final | 0xb0d2963b83c0889a8e60ae3a77b66535174af47f88909e3737f003e3361bb84f | 10742562 | 647a0bc061d9ea1fa4a6f7085ae81b4de4f23c284dd78c09c5fa8429331050cc |
| 8 | 9 | 0 | 2026-04-28T08:34:30-05:00 | 1 | 2026-04-28T08:35:15-05:00 | 0.8 | 2026-04-28T08:48:45-05:00 | final | 0x43aa073046d8a2938ded07f59500ad6276c8d85a9ef974b4b45e0d2099822a50 | 10742616 | 290cddf77cfc13d7ac58706a985800828ed4819649fc142ae641bbc66da2870d |
| 9 | 4 | 0 | 2026-04-28T08:44:45-05:00 | 1 | 2026-04-28T08:45:15-05:00 | 0.5 | 2026-04-28T08:59:00-05:00 | final | 0xe668355b6d4b65b05fe199cc1e85b29d08fd5ee686abbacfc11a09808744fb52 | 10742667 | 4b647a0b0fa5da6a9f75adf32ad27aac8a1ea17c58bdff9dc663a0dd9bc2b9cf |
| 10 | 6 | 0 | 2026-04-28T08:55:30-05:00 | 1 | 2026-04-28T08:56:15-05:00 | 0.8 | 2026-04-28T09:09:45-05:00 | final | 0xa5563a87dad21cea81490a3bd39041cf4797ff547581970933dab88904df4ca6 | 10742721 | 1ba030580758b7a30436c139acc42bce75e9c2140ab31407e69cc4dd5e296cd5 |
| 11 | 5 | 0 | 2026-04-28T09:06:45-05:00 | 1 | 2026-04-28T09:07:15-05:00 | 0.5 | 2026-04-28T09:20:45-05:00 | final | 0x1aa053dd409adb4e4f29753c54425bafc152daeb960c91833a3e449642203f74 | 10742776 | 5fc72f7b549fbad7daadb8409e117dd09b16511ba2f221088fb5d0b6a66552cd |
| 12 | 8 | 0 | 2026-04-28T09:17:30-05:00 | 1 | 2026-04-28T09:18:00-05:00 | 0.5 | 2026-04-28T09:31:30-05:00 | final | 0x0f3c9c69ce5a032430ac4c7e7c289f79788a56a11e424b4a7e26393175f46bf3 | 10742830 | cd832c2b11646ef6cd52b57c041b4a2ca58d1984780d93a53fd3285d8d808a49 |
| 13 | 3 | 0 | 2026-04-28T09:33:15-05:00 | 1 | 2026-04-28T09:33:45-05:00 | 0.5 | 2026-04-28T09:47:15-05:00 | final | 0x21a5c100c23ef29a351e4b665d84da35c35d42a2f59ca9d15d86e8f4d81eec09 | 10742909 | 60e83a9a4b78af4f89039043ca1e5f5716d4fa873d8359f873ff2ef37c1c155d |
| 14 | 4 | 0 | 2026-04-28T09:43:45-05:00 | 1 | 2026-04-28T09:44:15-05:00 | 0.5 | 2026-04-28T09:57:45-05:00 | final | 0x7c7c55590c2b576865d3cf4f2d9f3472410ecabcc6e7ad173300f3d3c7489eab | 10742961 | 925f0fc2a752bc1a56a6f36f9a8c065f9b91c3d7a3c8564ac7c694e27f8726dd |
| 15 | 5 | 0 | 2026-04-28T09:54:00-05:00 | 1 | 2026-04-28T09:54:30-05:00 | 0.5 | 2026-04-28T10:08:00-05:00 | final | 0x2281df6b0d4122ddfde82b0c42c21fc6482621ea925507cc8dacc61d98076de5 | 10743013 | 97dbaa020aee41e3331b84586755ea00ba8c3e19d99427104d5b84f0d287a2fb |
| 16 | 5 | 0 | 2026-04-28T10:09:30-05:00 | 1 | 2026-04-28T10:10:00-05:00 | 0.5 | 2026-04-28T10:23:30-05:00 | final | 0xccd51f069bb74f82b1a7da9adcb562f6a44a17bab9ea39f3c67425b8fce15bb8 | 10743090 | be0ceaf60e99742613255e4120daab0aa136eca25bd45524b6707b4028172b24 |
| 17 | 2 | 0 | 2026-04-28T10:29:00-05:00 | 1 | 2026-04-28T10:29:30-05:00 | 0.5 | 2026-04-28T10:43:00-05:00 | final | 0x0d2448d35ef701fd1cd2d83a3e90590ae0e9d772657993947d40c9f74df57301 | 10743188 | cb00ab2acda0351dd2ac0e1887ad220e5ac62636d26eb14b1cb2a30d5e9a37b5 |
| 18 | 4 | 0 | 2026-04-28T10:40:00-05:00 | 1 | 2026-04-28T10:40:30-05:00 | 0.5 | 2026-04-28T10:54:00-05:00 | final | 0x40af6aa6ddc454ea8a6af2ea769a437ffe6e21b84a2fea5f0967fa48db1f990e | 10743243 | c0c70f847d706615871eb930c6f9c70de893a34318870860a67ea8e94e43b289 |
| 19 | 5 | 0 | 2026-04-28T10:50:15-05:00 | 1 | 2026-04-28T10:51:00-05:00 | 0.8 | 2026-04-28T11:04:30-05:00 | final | 0x13c4684703bc54689b09f8bf3b79ca47c88b5957885d240ae37689baf8856a16 | 10743295 | 23aca9469cb167e6ccff3998feb86792810ef98226bde01e05837d416e4c7344 |
| 20 | 3 | 0 | 2026-04-28T11:04:00-05:00 | 1 | 2026-04-28T11:04:30-05:00 | 0.5 | 2026-04-28T11:18:00-05:00 | final | 0x7ef0fba58badf7b3017546bf42faf9fdc0ca14abd9cdfa89c3cfbfda12c22bfe | 10743362 | 49f72196bc29fcf19c355684b80dcb0a68e5764d72d579de91591bf3bd4ddd17 |
| 21 | 2 | 0 | 2026-04-28T11:16:00-05:00 | 1 | 2026-04-28T11:16:30-05:00 | 0.5 | 2026-04-28T11:30:00-05:00 | final | 0xb71c62d971a39fc9dcf3687d94be381f34feb93baab3dd3398859408f0bf2f3e | 10743423 | f326190b53bf1983d2e13d33aaef2af769b4ab4c1013fcade4908f2cbebb26b4 |
| 22 | 4 | 0 | 2026-04-28T11:27:00-05:00 | 1 | 2026-04-28T11:27:45-05:00 | 0.8 | 2026-04-28T11:41:00-05:00 | final | 0xd1194056c86938cbf232c6e9df09398b6dbb1d3153fa132dce447a169e615eec | 10743478 | dbfbcca18f7e24af977e4df0138322b43adef71816578036202a347abea753ce |
| 23 | 2 | 0 | 2026-04-28T11:38:45-05:00 | 1 | 2026-04-28T11:39:15-05:00 | 0.5 | 2026-04-28T11:52:45-05:00 | final | 0x814808e711c2519758b7fb977fbea28ce68f2daea39b1a1b25d7d695097c2f8c | 10743536 | c844fb616f48c1f55b35b003b6b020bbad2e3ab443c3e8b968e310811fe98e24 |
| 24 | 7 | 0 | 2026-04-28T11:52:15-05:00 | 1 | 2026-04-28T11:52:45-05:00 | 0.5 | 2026-04-28T12:06:15-05:00 | final | 0x3e4bb2ffebfc3bc318ff2ce4b72709704508e351cb888651529f799de8d070bc | 10743604 | df35b33b380011db4adce1c44ac5b2ff2a9b70e0449e8b18bf1a25e1ea146034 |
| 25 | 20 | 0 | 2026-04-28T12:03:30-05:00 | 1 | 2026-04-28T12:04:00-05:00 | 0.5 | 2026-04-28T12:17:30-05:00 | final | 0x9607430660456e96b911cdf5c93cede1ceefe1b51c26b686c5f03e1f26dd62e1 | 10743660 | 6bffeee64c816ad5d319e351b753ba7e9d7bec56f0802fbe6c5c70c991f78c37 |
| 26 | 25 | 4 | 2026-04-28T12:04:30-05:00 | 1 | 2026-04-28T12:05:15-05:00 | 0.8 | 2026-04-28T12:18:45-05:00 | final | 0xa346e6c981be408c2128e2882b313bb7372c2be4cadf3eb55deb8818f72fb23f | 10743666 | ad80c2ae48fcb0897611225c394e0fdc73a31e67e2200b780c7a7087d8511be8 |
| 27 | 25 | 0 | 2026-04-28T12:12:00-05:00 | 1 | 2026-04-28T12:12:30-05:00 | 0.5 | 2026-04-28T12:26:00-05:00 | final | 0x336956d96321b412248662d47443d91685c4d77e4a0ef55933af9e1816ec097b | 10743702 | 685409c83927d1413fccb60430017db032110656ea9c91db3bd0dad830ce19df |
| 28 | 4 | 0 | 2026-04-28T12:23:30-05:00 | 1 | 2026-04-28T12:24:15-05:00 | 0.8 | 2026-04-28T12:37:45-05:00 | final | 0x2aedc0b2574b5f9bf905bdf99fa10ecd317cc059c9a66b219d52d90fd5e1194a | 10743761 | 8f9010a1105759951c37b221d39b53552de8f077000ef404170a34c72712af05 |
| 29 | 9 | 0 | 2026-04-28T12:34:30-05:00 | 1 | 2026-04-28T12:35:15-05:00 | 0.8 | 2026-04-28T12:48:45-05:00 | final | 0xbdae220f21da02d268b90f903c6439421be97d89b11917f79a5cbd9cb46a8f8f | 10743816 | f82932ec33158bdd6f26ad71684e4d765f46c10e9d0d98b189457d8972a56495 |
| 30 | 7 | 0 | 2026-04-28T12:45:15-05:00 | 1 | 2026-04-28T12:45:45-05:00 | 0.5 | 2026-04-28T12:59:15-05:00 | final | 0xa0ed2cd535caf094ff11b9d149026aeae7a46527559cab868e9a754d74752bb3 | 10743869 | e33c640a4295e1d9ea10ce466e19401a010c5fe4abb1e0192ef552681b842afe |
| 31 | 4 | 0 | 2026-04-28T12:57:15-05:00 | 1 | 2026-04-28T12:57:45-05:00 | 0.5 | 2026-04-28T13:11:00-05:00 | final | 0xf426d05822be1f7d54587bce5c1b6a376903d160b43e9c384a24086b887116c4 | 10743928 | 5c0557a477360da8c8b598ecf806edbf0844ac831fee6762d7675303b2ed3469 |
| 32 | 3 | 0 | 2026-04-28T13:12:30-05:00 | 1 | 2026-04-28T13:13:00-05:00 | 0.5 | 2026-04-28T13:26:30-05:00 | final | 0x666ffba020b8220fe062c839a0c75694bba63aabc7397ef3b45cdaf83b254c0b | 10744005 | 03d24c5bff77042eed519d69cb408e04aae641ea7dab24cfc853bcfd38af4a36 |
| 33 | 4 | 0 | 2026-04-28T13:23:15-05:00 | 1 | 2026-04-28T13:23:45-05:00 | 0.5 | 2026-04-28T13:37:15-05:00 | final | 0x80ee731b1f75f7206575fad54f1dc1c9fc41d016cfeba5323addd78cf8f6794d | 10744059 | 96b5ac85b83cda37181fc78b476c83dbd9b8e919d0a6961b4326ec5ce622e622 |
| 34 | 6 | 0 | 2026-04-28T13:34:00-05:00 | 1 | 2026-04-28T13:34:45-05:00 | 0.8 | 2026-04-28T13:48:00-05:00 | final | 0x8d47d137ac6bd70da9bfd068f2af11942d474f2fc8f67ae480cbb49ea34370d2 | 10744113 | b9187bf07d2d75c3c314ba1a29ab223596cdb71539e0a9e9e76c93691c0a9a88 |
| 35 | 6 | 0 | 2026-04-28T13:44:15-05:00 | 1 | 2026-04-28T13:44:45-05:00 | 0.5 | 2026-04-28T13:58:15-05:00 | final | 0x6fba95b78e822af511155724d44c7461a5898d1255bc23dae41695e9e8518c0a | 10744164 | 2009d555a613d3bb083fe78e559d1598a4ed7fe64d71083c57439a517576a569 |
| 36 | 5 | 0 | 2026-04-28T13:55:00-05:00 | 1 | 2026-04-28T13:55:30-05:00 | 0.5 | 2026-04-28T14:09:00-05:00 | final | 0xf2399ec2b3c78aee6725f9d35d633b776ed0e5d018e701b2aa4b148af33668ef | 10744217 | cc041b82d72ad477de4e2bddb8b0ecd91f4c7e241e19c94f132aaebbf68ba028 |
| 37 | 4 | 0 | 2026-04-28T14:07:45-05:00 | 1 | 2026-04-28T14:08:30-05:00 | 0.8 | 2026-04-28T14:22:00-05:00 | final | 0xbc57be159b5666160adf565c9c18b480cc9a0b319b0b4c1e167dc0079ecda3c5 | 10744282 | 857954e75e4d4d9a4cb9af222ccbc1763036b527c6624012cd6d9cf8b955c8fa |
| 38 | 6 | 0 | 2026-04-28T14:18:15-05:00 | 1 | 2026-04-28T14:19:00-05:00 | 0.8 | 2026-04-28T14:32:30-05:00 | final | 0x737474b2077160dca3adf7cfde5bd516d4a4086b4372c8ba8a1a855d5bf40953 | 10744335 | fefa189eae96db219129df2182e9910c1d751eae1ed7d1f6cd74e6e6b83c6420 |
| 39 | 4 | 0 | 2026-04-28T14:30:30-05:00 | 1 | 2026-04-28T14:31:15-05:00 | 0.8 | 2026-04-28T14:44:45-05:00 | final | 0x891d75ff84a41e85554ca43f8fd15eddc3d12462b247ab6ba35705cff6a17d02 | 10744396 | 3f10c345dd113e453ae51bad4918f5f6dd0e42aaf4258fcc31b6b14006a6aa84 |
| 40 | 6 | 0 | 2026-04-28T14:44:30-05:00 | 1 | 2026-04-28T14:45:00-05:00 | 0.5 | 2026-04-28T14:58:30-05:00 | final | 0xce201259b73367787078077c89c0acff415da1656b98d4c13e7a2f6d91119930 | 10744465 | 848ba1bf4e20dcf82911645fc528dcd8ee2d7ca2d1667a85793fa104ea42e566 |
| 41 | 5 | 0 | 2026-04-28T14:58:15-05:00 | 1 | 2026-04-28T14:58:45-05:00 | 0.5 | 2026-04-28T15:12:00-05:00 | final | 0x4e63fa78bffbdd4b9f97b01cc0726471f17e8f6271cbe50d3777765f52dba82f | 10744533 | 2bf9aca9cd9b7488c2ddea689fb07e1910c47ec1f4a32c04422cdfab93b8d8f3 |
| 42 | 4 | 0 | 2026-04-28T15:08:30-05:00 | 1 | 2026-04-28T15:09:15-05:00 | 0.8 | 2026-04-28T15:22:45-05:00 | final | 0x7641d2f9e658a886521fc79e7c24a6a9a07eff99eaa016aacc9d4fdb77227db7 | 10744586 | 87bc405b4973c4bb7d3965f69b711bfd582bb5e68d2a099f4868e5a9e3c97cc2 |
| 43 | 10 | 0 | 2026-04-28T15:19:30-05:00 | 3 | 2026-04-28T15:31:00-05:00 | 11.5 | 2026-04-28T15:44:30-05:00 | final | 0x7660e48f8dbc2ac2031a2efaae08b138aa1a79b457839546aee4d1b51cdfacd4 | 10744695 | c2d0385968c2e57341b39fa836b457f38e8b064220dfae8e2fa9b106840f8066 |
| 44 | 6 | 0 | 2026-04-28T15:29:45-05:00 | 1 | 2026-04-28T15:30:15-05:00 | 0.5 | 2026-04-28T15:44:00-05:00 | final | 0x55aa4adce0bc63a4abae92e3226c05963f2cde94dd48f222a46f946d67cd97bd | 10744692 | eb9cd7b6884a540fbb9c1ddcab32440028ddcf5353d94519691529d08de74096 |
| 45 | 11 | 0 | 2026-04-28T15:40:30-05:00 | 1 | 2026-04-28T15:41:00-05:00 | 0.5 | 2026-04-28T15:54:15-05:00 | final | 0x7bab8ea58cada8eb91e3a9f20e73a38ee98cf85bcb1f30126c6256f37eb2129d | 10744744 | e8c37edaa1f42a178326b8af3a9a53a784afb831034c4faf890277bbf06f8df8 |
| 46 | 4 | 0 | 2026-04-28T15:51:00-05:00 | 1 | 2026-04-28T15:51:30-05:00 | 0.5 | 2026-04-28T16:05:00-05:00 | final | 0xaed63ff9187ddb72af23d9927ab0d70bb43006591ad6986288a855dc2f385b6b | 10744797 | 0d1f7b64bf04cee9f194da9a798a816b9eb17356306368cfe90a19cedcc69209 |
| 47 | 4 | 0 | 2026-04-28T16:04:45-05:00 | 1 | 2026-04-28T16:05:15-05:00 | 0.5 | 2026-04-28T16:19:00-05:00 | final | 0x70c8cb702b7b3bae1c7eff92bfb4c79763055769d4b181a47e38fe51b419c8ef | 10744867 | 585ff6ea444a61212c7c39ada452746ada8f33c08159bf7a20f952c4340d49d0 |
| 48 | 6 | 0 | 2026-04-28T16:15:15-05:00 | 1 | 2026-04-28T16:15:45-05:00 | 0.5 | 2026-04-28T16:29:15-05:00 | final | 0x7f47fa738a9cbb8dea5972cec4f99637a5c3d5339f07312e61967b20afdc3b33 | 10744919 | a8378c2ca49ac4fc1d2ee7d950493218a56077f4d887e86fdf04dc6b8c119cdf |
| 49 | 5 | 0 | 2026-04-28T16:32:00-05:00 | 1 | 2026-04-28T16:32:45-05:00 | 0.8 | 2026-04-28T16:46:00-05:00 | final | 0xea03d8d7e8867cea84ee03917c212a7fc3f725378723527439f0cd078479b2a9 | 10745003 | 3fdef30e198f4ed74f210a62f93b548e1f66e59e4d1e9145975aeb24006996eb |
| 50 | 7 | 0 | 2026-04-28T16:42:30-05:00 | 1 | 2026-04-28T16:43:00-05:00 | 0.5 | 2026-04-28T16:56:30-05:00 | final | 0x4d9d32fa4905423e3930db97a73397f6474b3d7728d98477096d1787e4b2c60c | 10745055 | a70e1b4299ef25266b69cf16a9b9689997a5dd2b269fa5b09665785d58a8d754 |
| 51 | 6 | 0 | 2026-04-28T16:53:45-05:00 | 1 | 2026-04-28T16:54:00-05:00 | 0.2 | 2026-04-28T17:07:45-05:00 | final | 0xd98555bc13e7fd5b0933254e01aeed36110b71ec071725d8c1baff06bb0d22c2 | 10745111 | 3bc466dbb5ff6dd9e8e7be9fdcc35d03905c4e942af8ef75e51b79fb528e994f |
| 52 | 2 | 0 | 2026-04-28T17:05:00-05:00 | 1 | 2026-04-28T17:05:30-05:00 | 0.5 | 2026-04-28T17:19:00-05:00 | final | 0xac6a0e1573d6ef87e2e0e907be8e0b9304af2e9b0701f558a20c1a48810d442b | 10745167 | 2abb3c222885e129e77c9a473bcee5bd8016dcef982d4379a53266c5d64ed64c |
| 53 | 4 | 0 | 2026-04-28T17:15:15-05:00 | 1 | 2026-04-28T17:15:45-05:00 | 0.5 | 2026-04-28T17:29:00-05:00 | final | 0x1d4c143d555006357b7be3a596966b071e28a77c8b69dd99533fabf3dde45a20 | 10745218 | 26d93baddcba56c3a129a87c8f8d840e7d52493d3a32f27c4eb5e3fa93ffd2b7 |
| 54 | 6 | 0 | 2026-04-28T17:31:30-05:00 | 1 | 2026-04-28T17:32:00-05:00 | 0.5 | 2026-04-28T17:45:15-05:00 | final | 0x93cdd04301b0bde74c97d4fadaceceea7ec9789e27c8a61804cdbc879f18764f | 10745299 | d9f467e3a14b26efabe8c597aa2807cf5ebb89f758a9f27af834d52c8167b337 |
| 55 | 2 | 0 | 2026-04-28T17:45:15-05:00 | 1 | 2026-04-28T17:45:45-05:00 | 0.5 | 2026-04-28T17:59:15-05:00 | final | 0x84859fb89540998fda9e43b61457ded432b2dade2b26f3e8dfd453c990f7eabf | 10745369 | 2e9679479a9cb2f2a011a9468738171b59a8fb7e6c0aae85b8da1f10117c1495 |
| 56 | 12 | 0 | 2026-04-28T17:56:45-05:00 | 1 | 2026-04-28T17:58:45-05:00 | 2.0 | 2026-04-28T18:12:15-05:00 | final | 0x5ea92b907c47f20694e18c5a9a977dbfa750a0e63214e318d5d44811a34c0e41 | 10745434 | b5cd6432aa4d58de319f8a60d351a650e2f013ecdf27046049d53a5cabade204 |
| 57 | 5 | 0 | 2026-04-28T18:08:15-05:00 | 1 | 2026-04-28T18:08:45-05:00 | 0.5 | 2026-04-28T18:22:00-05:00 | final | 0x63a424d73889bf64c2a5aac1e3d2ce5842476659b6673e855590e875b95c93c3 | 10745483 | ad1dbe400ec43ca181abfb4a5d35972fb7e3284d87e63b7f200b8b1f568f3e89 |
| 58 | 3 | 0 | 2026-04-28T18:30:00-05:00 | 1 | 2026-04-28T18:30:45-05:00 | 0.8 | 2026-04-28T18:44:00-05:00 | final | 0x2b92d6dbe55a54deb684e4c428076eed503b871913192191a438bdb0a5be69c6 | 10745593 | d58f52d33ae0cf65f23e569bee82cc916fe77ad998b7f7beb9838132ab54775f |
| 59 | 7 | 0 | 2026-04-28T18:45:00-05:00 | 1 | 2026-04-28T18:45:45-05:00 | 0.8 | 2026-04-28T18:59:00-05:00 | final | 0x5c449c017c83301e5b80e4eee87c7aab0cbe6fdc2b0b2a6468daa21b0c40b7e3 | 10745668 | a064409d642d2b95a02fb5928295f9b20973cf9b87d2c352fbb50f98a5bfc292 |

… (92 more rows in the original file)

## rehearsal\_logs/reports/credential\_list\_2026-04-28.csv

[Open the file](output/rehearsal_logs/reports/credential_list_2026-04-28.csv) · CSV table, 8 KB

| member\_number | credential\_issued\_on |
|---|---|
| 20100 | 2026-04-28 |
| 20111 | 2026-04-28 |
| 20127 | 2026-04-28 |
| 20147 | 2026-04-28 |
| 20167 | 2026-04-28 |
| 20172 | 2026-04-28 |
| 20183 | 2026-04-28 |
| 20191 | 2026-04-28 |
| 20195 | 2026-04-28 |
| 20229 | 2026-04-28 |
| 20230 | 2026-04-28 |
| 20231 | 2026-04-28 |
| 20234 | 2026-04-28 |
| 20241 | 2026-04-28 |
| 20254 | 2026-04-28 |
| 20256 | 2026-04-28 |
| 20258 | 2026-04-28 |
| 20269 | 2026-04-28 |
| 20271 | 2026-04-28 |
| 20284 | 2026-04-28 |
| 20287 | 2026-04-28 |
| 20298 | 2026-04-28 |
| 20338 | 2026-04-28 |
| 20341 | 2026-04-28 |
| 20354 | 2026-04-28 |
| 20360 | 2026-04-28 |
| 20382 | 2026-04-28 |
| 20410 | 2026-04-28 |
| 20412 | 2026-04-28 |
| 20416 | 2026-04-28 |
| 20424 | 2026-04-28 |
| 20436 | 2026-04-28 |
| 20437 | 2026-04-28 |
| 20440 | 2026-04-28 |
| 20453 | 2026-04-28 |
| 20476 | 2026-04-28 |
| 20481 | 2026-04-28 |
| 20508 | 2026-04-28 |
| 20524 | 2026-04-28 |
| 20531 | 2026-04-28 |
| 20542 | 2026-04-28 |
| 20546 | 2026-04-28 |
| 20567 | 2026-04-28 |
| 20568 | 2026-04-28 |
| 20582 | 2026-04-28 |
| 20615 | 2026-04-28 |
| 20619 | 2026-04-28 |
| 20632 | 2026-04-28 |
| 20643 | 2026-04-28 |
| 20645 | 2026-04-28 |
| 20653 | 2026-04-28 |
| 20658 | 2026-04-28 |
| 20660 | 2026-04-28 |
| 20677 | 2026-04-28 |
| 20682 | 2026-04-28 |
| 20699 | 2026-04-28 |
| 20706 | 2026-04-28 |
| 20713 | 2026-04-28 |
| 20715 | 2026-04-28 |

… (417 more rows in the original file)

## rehearsal\_logs/reports/credential\_list\_2026-04-29.csv

[Open the file](output/rehearsal_logs/reports/credential_list_2026-04-29.csv) · CSV table, 7 KB

| member\_number | credential\_issued\_on |
|---|---|
| 20104 | 2026-04-29 |
| 20109 | 2026-04-29 |
| 20116 | 2026-04-29 |
| 20120 | 2026-04-29 |
| 20122 | 2026-04-29 |
| 20137 | 2026-04-29 |
| 20144 | 2026-04-29 |
| 20145 | 2026-04-29 |
| 20154 | 2026-04-29 |
| 20161 | 2026-04-29 |
| 20168 | 2026-04-29 |
| 20175 | 2026-04-29 |
| 20177 | 2026-04-29 |
| 20179 | 2026-04-29 |
| 20209 | 2026-04-29 |
| 20211 | 2026-04-29 |
| 20225 | 2026-04-29 |
| 20235 | 2026-04-29 |
| 20237 | 2026-04-29 |
| 20238 | 2026-04-29 |
| 20244 | 2026-04-29 |
| 20247 | 2026-04-29 |
| 20272 | 2026-04-29 |
| 20275 | 2026-04-29 |
| 20278 | 2026-04-29 |
| 20280 | 2026-04-29 |
| 20283 | 2026-04-29 |
| 20290 | 2026-04-29 |
| 20293 | 2026-04-29 |
| 20304 | 2026-04-29 |
| 20317 | 2026-04-29 |
| 20323 | 2026-04-29 |
| 20334 | 2026-04-29 |
| 20369 | 2026-04-29 |
| 20373 | 2026-04-29 |
| 20384 | 2026-04-29 |
| 20393 | 2026-04-29 |
| 20404 | 2026-04-29 |
| 20415 | 2026-04-29 |
| 20428 | 2026-04-29 |
| 20433 | 2026-04-29 |
| 20450 | 2026-04-29 |
| 20454 | 2026-04-29 |
| 20457 | 2026-04-29 |
| 20465 | 2026-04-29 |
| 20466 | 2026-04-29 |
| 20475 | 2026-04-29 |
| 20484 | 2026-04-29 |
| 20503 | 2026-04-29 |
| 20510 | 2026-04-29 |
| 20516 | 2026-04-29 |
| 20520 | 2026-04-29 |
| 20521 | 2026-04-29 |
| 20529 | 2026-04-29 |
| 20539 | 2026-04-29 |
| 20558 | 2026-04-29 |
| 20562 | 2026-04-29 |
| 20591 | 2026-04-29 |
| 20608 | 2026-04-29 |

… (315 more rows in the original file)

## rehearsal\_logs/reports/hourly\_counts.csv

[Open the file](output/rehearsal_logs/reports/hourly_counts.csv) · CSV table, 8 KB

| from | to | credentials | ballots | credentials\_total | ballots\_total | signins\_refused | ballots\_refused | left\_out\_total | desk\_seq | desk\_fingerprint | relay\_seq | relay\_fingerprint |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-28T06:55:00-05:00 | 2026-04-28T07:00:00-05:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | aa143761588b39601bfbd8c65298f54b3f61f1a06c9ac9ba198e3b4710feec9f | 2 | e76c8f79c843c1788f8285da7afcc3e1d784b2a9984b64bd2161ad62b40a9b87 |
| 2026-04-28T07:00:00-05:00 | 2026-04-28T08:00:00-05:00 | 58 | 50 | 58 | 50 | 4 | 1 | 0 | 3 | bbe26296714a8ec4132e3a6e2b8965e8ad9e7e74ee91babae3ca562787491d4c | 18 | b1a52f2842e11e7f91d6128699cd7f17f59e92a2a53f14e5c3bae2d0ce23a71a |
| 2026-04-28T08:00:00-05:00 | 2026-04-28T09:00:00-05:00 | 40 | 42 | 98 | 92 | 7 | 0 | 0 | 4 | 77d4e6dae3176e84e0d0121c817d39a3054d13c4d36a3cdc1b5fe7a2f8a9cdb0 | 43 | 673c8863c5b396836b59a838eee4196f31d8d162a11a0af4d3a4ecfdd25436a2 |
| 2026-04-28T09:00:00-05:00 | 2026-04-28T10:00:00-05:00 | 24 | 23 | 122 | 115 | 7 | 1 | 0 | 5 | a64854795611888acdbd4abd66bee7450ffd6b23d979dbc21fd604d44bd41d1d | 64 | 420b68e3d43f8b6b8adf935900df1735e3d607bed91d5163a502aad06f71e388 |
| 2026-04-28T10:00:00-05:00 | 2026-04-28T11:00:00-05:00 | 19 | 18 | 141 | 133 | 7 | 1 | 0 | 7 | dfd73043b29157550768e9d5bc8fbccf1e2f0fa71a650b77fdf8e6b94809d3af | 81 | faf2df47e756dde3c4d142cfabbbaf514430a478611a8863fb89f72d1bb8a2e4 |
| 2026-04-28T11:00:00-05:00 | 2026-04-28T12:00:00-05:00 | 22 | 18 | 163 | 151 | 3 | 1 | 0 | 8 | f56e048a8e4d70219b91ebe3c5d50ec192f808bf0b4ecf8b541a65e796a258b4 | 102 | a7fa526b1def38cbcf6988d34e4241e0d89b096fb6e804f668e4b9366ed7ff7e |
| 2026-04-28T12:00:00-05:00 | 2026-04-28T13:00:00-05:00 | 94 | 95 | 257 | 246 | 1 | 1 | 4 | 10 | 0af10b2a001cfde03c2f3818fe1d945282db87c9cb541325843d0b0cb0b8da7d | 131 | a588eadef43b33f2eff2da8fd635be897f2ff12555ea085c302db4d5469177e1 |
| 2026-04-28T13:00:00-05:00 | 2026-04-28T14:00:00-05:00 | 26 | 26 | 283 | 272 | 7 | 0 | 4 | 11 | 63b522d14107a873d68ea643249e0f2ac3b042af5b22383ec20c0fc8ec3ad9b3 | 152 | 122b1c662ec0fb59f62dfc286c3c7feb421a5986a913e69f480e72521c0afc65 |
| 2026-04-28T14:00:00-05:00 | 2026-04-28T15:00:00-05:00 | 24 | 24 | 307 | 296 | 5 | 0 | 4 | 13 | 9606009077727a863d436ce51283869c1846c9dca3b674d0cf092dd6d13399c0 | 173 | 1d7b142261f192a981136d094a0bed29bc1894a8346bc3f2ce51209713471845 |
| 2026-04-28T15:00:00-05:00 | 2026-04-28T16:00:00-05:00 | 38 | 36 | 345 | 332 | 2 | 2 | 4 | 14 | cf58f03b17335d2e765c243d060eee44014fde09b555802bf653cc21fed3025e | 196 | babe544ecfbfe749b3a14c086c4897260e8d36cc7421f1c703637fc575527f3d |
| 2026-04-28T16:00:00-05:00 | 2026-04-28T17:00:00-05:00 | 30 | 27 | 375 | 359 | 9 | 3 | 4 | 15 | ad9bcc1ba208848ed410ad291f6e5113d14d3af515f18c1885dc2f936090b172 | 217 | 1e2f2a0671d91cef64d3aced4d8c7c7596be3bad7e5a820cda68e80e0500faad |
| 2026-04-28T17:00:00-05:00 | 2026-04-28T18:00:00-05:00 | 26 | 26 | 401 | 385 | 2 | 0 | 4 | 16 | f9495a38b2554cb5762c8b0983cf22d3c3b1c0ae76855b1580efb1415ec7e3a4 | 240 | 2099ab87074bfa00207974c7ed7a5ab8ce0f0e4ceab7fd8ea6140785db74b41b |
| 2026-04-28T18:00:00-05:00 | 2026-04-28T19:00:00-05:00 | 24 | 22 | 425 | 407 | 6 | 1 | 4 | 17 | 5daafcf3fb58958632059554256c8a6afc5e406530e39be7cd5a4a89e175ca98 | 257 | 29270cc07fc7669c8bafada647109710077f1a8cf6820556398ef6e26a8bf097 |
| 2026-04-28T19:00:00-05:00 | 2026-04-28T20:00:00-05:00 | 21 | 21 | 446 | 428 | 10 | 0 | 4 | 19 | 79f0ea87688f3d5419e20d5d6ad783e13c9d393dfddaa0ae293da0c2de405a70 | 278 | 2dd58ce2bfc81c47509bb2ec1136ea3d5ed426d1d4439d2c1403ebca7760f479 |
| 2026-04-28T20:00:00-05:00 | 2026-04-28T21:00:00-05:00 | 15 | 16 | 461 | 444 | 1 | 0 | 4 | 21 | 92aaf3f237cdde13ae6294693908842523e88b340d8497f24786ae59a7126ccd | 296 | cbad29261795515b2b53396c41744cf2d8735b8c657958ab33726a8d6fec47e0 |
| 2026-04-28T21:00:00-05:00 | 2026-04-28T22:00:00-05:00 | 9 | 8 | 470 | 452 | 1 | 0 | 4 | 22 | c9fe6e6c4fe2c54f903da46f1905aa0f8733feddd46c5465c6246e61d37ec563 | 313 | 377a5106ad9d5f73f6f62eeec84d7619cffcf5b81dffdcea20a0cd160a2c12b8 |
| 2026-04-28T22:00:00-05:00 | 2026-04-28T23:00:00-05:00 | 5 | 7 | 475 | 459 | 1 | 0 | 4 | 23 | 2ee4378d6023c3fad0c894558a44a5c5e0a8fa73762462402ad57908883f9783 | 327 | 7c0c05bd720b9957d192e1fe2b5330699a7b61b9dc7eec27db5ec208c447065e |
| 2026-04-28T23:00:00-05:00 | 2026-04-29T00:00:00-05:00 | 1 | 1 | 476 | 460 | 0 | 0 | 4 | 24 | ece064432dee8f0a7c253121c2d36b5976922f3b7f7c92151b55aadd9ed1e56b | 336 | 3f529e007748f1d2d7777819f9244146184e7dae18f7ad3b34743273f6813ac7 |
| 2026-04-29T00:00:00-05:00 | 2026-04-29T01:00:00-05:00 | 1 | 1 | 477 | 461 | 0 | 0 | 4 | 26 | da70915833100ddf1e0cde2049e9e522834df9502bba85881e5024a813e2cb26 | 340 | 6a85602bbff8f3ec930dcd187bbb403277d36997e2433d5b77eb1b950d6de1bf |
| 2026-04-29T01:00:00-05:00 | 2026-04-29T02:00:00-05:00 | 1 | 1 | 478 | 462 | 1 | 0 | 4 | 27 | 33631f101ce45863bb62da9e950ecfd3439eee546175311864c22d9a1f68cdc3 | 346 | 6bccd711b3b5a7e40e2f9d7b2134e688b19493655b5ae8c18cfc5df9f2197212 |
| 2026-04-29T02:00:00-05:00 | 2026-04-29T03:00:00-05:00 | 1 | 1 | 479 | 463 | 0 | 0 | 4 | 28 | fb4214f86b5ee59bc269ad1d8868648f8a6ae14dff7bd96990f359774a068eaa | 351 | 1dcd7d2ee4575c6cf80d29a63fa82bd015003f6a5b6ccab4ec16e3afa5306933 |
| 2026-04-29T03:00:00-05:00 | 2026-04-29T04:00:00-05:00 | 1 | 1 | 480 | 464 | 0 | 0 | 4 | 29 | 4f25a017d1e7b3d0770c9d13ee7f41de9bb515d4b94218a2fef72ee4d814121a | 356 | a28f40f3f768ea4e86c5905593b6a77783dcc0f526594b70aa01037a5d7cfa59 |
| 2026-04-29T04:00:00-05:00 | 2026-04-29T05:00:00-05:00 | 1 | 1 | 481 | 465 | 1 | 0 | 4 | 30 | c4135b130b14c742fc2a2921afe93d083f83a1717e5133311577ab704142d7b8 | 361 | 9b9f1aa4d2188c969c1182a16de56458e5658f2e5f4ae9100054015a9d2f1191 |
| 2026-04-29T05:00:00-05:00 | 2026-04-29T06:00:00-05:00 | 1 | 1 | 482 | 466 | 0 | 0 | 4 | 31 | 09ad0eed2e4f48a61298fe01b554905da28202a1213d0074cba1576ca97bb7ec | 366 | 36facc1704fc5606a33bfe7a2a10a5d104f1036c1f775832eb86d10977967cd1 |
| 2026-04-29T06:00:00-05:00 | 2026-04-29T07:00:00-05:00 | 18 | 15 | 500 | 481 | 0 | 0 | 4 | 32 | a2ebd820f53cc7af062135a2019aa510fe53ae8bdd89a12829454d089497a812 | 378 | 0265983c3d0cbc648442d24a2b19f6848b33364a1e363a918a85d7f6d25274da |
| 2026-04-29T07:00:00-05:00 | 2026-04-29T08:00:00-05:00 | 40 | 39 | 540 | 520 | 1 | 0 | 4 | 33 | 7311cfc37507b188dd0cf87e57d3fb48cb6e1583bdc7632939e0c4692ca44292 | 399 | 4f20427659765ec1dac2271395cb2f51011120ed9a7d9b7084e11b0b7f05bc3d |
| 2026-04-29T08:00:00-05:00 | 2026-04-29T09:00:00-05:00 | 28 | 27 | 568 | 547 | 6 | 0 | 4 | 35 | 7dfecdcd50abbb859be8ca35c3ecd6f0fc297e789f4135f71fc92818d0307115 | 421 | 76d1925a89c27e479b8aff2942673f76097d08e5705bcac65990ad32eeafc627 |
| 2026-04-29T09:00:00-05:00 | 2026-04-29T10:00:00-05:00 | 16 | 16 | 584 | 563 | 1 | 0 | 4 | 37 | 340a644c70f02875f1dc33cc441e7da2432bb46519340bb3f6c95e53495bbfe8 | 442 | 1ff7e0e317e2618580e3381365bc3f6d69a49fb1857c03b65e92ee045a0ce635 |
| 2026-04-29T10:00:00-05:00 | 2026-04-29T11:00:00-05:00 | 13 | 11 | 597 | 574 | 2 | 0 | 4 | 38 | 2a2394c6e6937499c30cc1dffee190a74540290a0c4ed822403714051a1c63ad | 475 | caaab79fc677a7c7f53ab7cd3e76fba61164d88951fa336afecb6dcdd2eee4c8 |
| 2026-04-29T11:00:00-05:00 | 2026-04-29T12:00:00-05:00 | 15 | 17 | 612 | 591 | 5 | 0 | 4 | 39 | 31a12e97f2c97eba4a47bfe3bb73aa5a4d4e5b0e5b325adaa4c66e5d5d590024 | 495 | f819aa2020af8533146875beabfb3fc79b40b3d645222ab4f6f08eb1ed834fbf |
| 2026-04-29T12:00:00-05:00 | 2026-04-29T13:00:00-05:00 | 24 | 23 | 636 | 614 | 4 | 1 | 4 | 40 | 782f6ed5f2060db919afd58c698aed933b4bb4e545434799f9982add2a6998fe | 516 | 208283f0b9b9bfe5b99df934926762c85784fed46e09d37b776bf1663a9b3db2 |
| 2026-04-29T13:00:00-05:00 | 2026-04-29T14:00:00-05:00 | 20 | 19 | 656 | 633 | 15 | 0 | 4 | 41 | 244f2cb5c2392c3b1fd8bffcc1cae141740fc5a798028a014e0c17688a3548c3 | 534 | 423959ee93c851df87113d0151f29a349645c8f2e3bc2094995536e7513b600b |
| 2026-04-29T14:00:00-05:00 | 2026-04-29T15:00:00-05:00 | 18 | 17 | 674 | 650 | 3 | 0 | 4 | 42 | 7cdef15a348defca7e2f21efcab98858f4102d79e247e0c7dc75f80404bb6cba | 551 | 3135d00387a935902aa693b5f1b7ef3d83bba522e70c20171a1a919d55db4359 |
| 2026-04-29T15:00:00-05:00 | 2026-04-29T16:00:00-05:00 | 88 | 87 | 762 | 737 | 3 | 2 | 6 | 43 | 37128eafbe6269e8ea08b769085617a3a33016001052a017029dbb5ee6bb9be7 | 576 | d58b0095a33dbe12c5832982e06c0fd25a9b9d396ec64541d205addefc39dde4 |
| 2026-04-29T16:00:00-05:00 | 2026-04-29T17:00:00-05:00 | 22 | 25 | 784 | 762 | 4 | 0 | 6 | 44 | 4c3ec8f4f347b94a221e2b3759e71cbbef685980d146fda0fa9a1a431c7bb762 | 600 | 415c4cf807b8f60823f693e588d86b000161b3707eb479a76acf1d2f82019eb8 |
| 2026-04-29T17:00:00-05:00 | 2026-04-29T18:00:00-05:00 | 20 | 19 | 804 | 781 | 7 | 0 | 6 | 45 | 1c7c38584a7512ab21aa1269ff7b02ecbfca5086489061e47fbf1de24db03822 | 622 | ac046734a6b00b3d68b42e403c5b4e332760babfe5b047972395f71341f181fe |
| 2026-04-29T18:00:00-05:00 | 2026-04-29T19:00:00-05:00 | 19 | 17 | 823 | 798 | 4 | 0 | 6 | 46 | 4d63ffbf1d13c76a15686264c3d255d1d5c6c554f37bec9e75ecbd52fcada636 | 639 | ccdd97acb1b0c12ae8798d749ae3e87a4d6262c2f6ca8f32047523f044cd6d07 |
| 2026-04-29T19:00:00-05:00 | 2026-04-29T20:00:00-05:00 | 27 | 22 | 850 | 820 | 3 | 1 | 6 | 47 | 676982e2a6107f9694a962098cea8c986e540f1e21a8cb9a8be2fade961b17df | 660 | 279eb1904d008020e336d9cb8fca93cecd99d53db7e6effed94bcaf3e5a39c30 |
| 2026-04-29T20:00:00-05:00 | 2026-04-29T20:55:00-05:00 | 0 | 6 | 850 | 826 | 5 | 2 | 6 | 51 | 50198f8924df10a706c2ab41acc73d1c0c1808730d9d7607ef476f82cafbdf11 | 670 | 5abca6c88ec1af736d628a909960feae16b3c489a618013f3b843e76727ca283 |

## services.zip

[Open the file](output/services.zip) · ZIP archive, 33 KB

```
services/common.py  (3,089 bytes)
services/replay.py  (6,454 bytes)
services/ledger.py  (24,884 bytes)
services/verify_ledger.py  (4,432 bytes)
services/desk.py  (3,398 bytes)
services/relay.py  (6,655 bytes)
services/docker-compose.yml  (5,142 bytes)
services/CHANGES.md  (2,232 bytes)
services/tests/alerts_dryrun.py  (2,846 bytes)
services/tests/test_logging.py  (10,851 bytes)
services/alerts.yml  (3,807 bytes)
services/tools/old_log_counts.py  (3,877 bytes)
services/reports.py  (9,407 bytes)
```
