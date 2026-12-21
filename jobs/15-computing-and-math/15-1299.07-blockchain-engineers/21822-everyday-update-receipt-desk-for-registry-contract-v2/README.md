# Update receipt-desk for registry contract v2

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21822

> **O\*NET task:** Update client and server applications responsible for integration and business logic.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a warehouse receipt service and its browser client so receipts can be released and held in parts, then migrate the staging database and apply queued events. |
|:---|:---|
| Employer (invented) | Gulf Commodity Receipts, Inc., Tampa, FL |
| To hand over | Updated code repository (zip) and migrated staging database (SQLite) |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Gilbert <cgilbert@gulfcommodityreceipts.com>  
> **To:** Dylan Moore <dmoore@gulfcommodityreceipts.com>  
> **Date:** Wednesday, January 14, 2026, 8:52 AM  
> **Subject:** receipt-desk 2.7.0 for registry v2
>
> Morning Dylan,
>
> Hope the long weekend plans are coming together. You've earned it after December.
>
> Registry v2 is ready on Billy's side, so receipt-desk is next, and I'd love for you to take it. Could you update the service and the browser desk so holders can release part of a receipt and lenders can hold part of one? Sandra and Billy's change note has the rules, charges, REST calls and screens. The v2 contract source and the current 2.6.3 code are attached too.
>
> Billy ran the staging cutover Monday night. On Tuesday he put Harold's dock scenarios straight through the contract, since our service can't speak v2 yet. You have our staging database from just before the cutover, and every event FireFly has queued for us since.
>
> By noon Friday, please send me:
>
> 1. **receipt-desk-2.7.0.zip**: the whole repo, with service, desk, database migration, both configs, tests, README and changelog all up to date. Same rule as always, no third-party packages.
> 2. **staging_2.7.0.db**: the staging database after your migration, with the queued events applied.
>
> Christine will load both on the staging box Friday afternoon. She'll check the January billing and the open positions by warehouse before we book production for Saturday the 24th, and Harold's crew will click through the desk on Tuesday.
>
> The contract is frozen, so no changes there. Warehouses issue receipts through their own gateways, so that side isn't ours either.
>
> Thank you! I know this one touches nearly everything, and I'm really glad it's you.
>
> Carolyn
>
> Attached:
> - receipt-desk-2.6.3.zip
> - GCR-1243_registry_v2_changes.docx
> - ReceiptRegistryV2.sol
> - staging_2026-01-12.db
> - staging_v2_events_2026-01-13.ndjson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GCR-1243\_registry\_v2\_changes.docx](inputs/GCR-1243_registry_v2_changes.docx) · Word document, 40 KB
- [ReceiptRegistryV2.sol](inputs/ReceiptRegistryV2.sol) · SOL file, 7 KB
- [receipt-desk-2.6.3.zip](inputs/receipt-desk-2.6.3.zip) · ZIP archive, 23 KB
- [staging\_2026-01-12.db](inputs/staging_2026-01-12.db) · SQLite database, 116 KB
- [staging\_v2\_events\_2026-01-13.ndjson](inputs/staging_v2_events_2026-01-13.ndjson) · NDJSON file, 90 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [receipt-desk-2.7.0.zip](output/receipt-desk-2.7.0.zip) · ZIP archive, 42 KB
- [staging\_2.7.0.db](output/staging_2.7.0.db) · SQLite database, 176 KB

Covering note. The graders had it too.

> Carolyn, receipt-desk 2.7.0 and the migrated staging database are ready. One decision is needed before Harold's crew clicks through on Tuesday.
>
> **For Tuesday:** the staging config still uses the stub gateway, as it did in 2.6.3. It accepts requests but mines nothing, so every release, hold or transfer the crew submits will sit at "waiting for confirmation". Do you want them to see confirmations? If so, someone needs to set `gateway.mode` to `firefly` in `config/staging.json` and check that FireFly can reach the box. I could only test against the stub, so the first real v2 submission should happen on staging before the 24th.
>
> **What Christine should see**
>
> All 92 queued messages are in: 90 applied and 2 were repeat deliveries. Every import matched our records, and nothing is left pending. I recalculated every receipt, hold, release weight and charge separately, and they all agree.
>
> January billing so far is **\$87.75**:
>
> | Charge | Count | Amount |
> |---|---|---|
> | issue | 5 | \$20.00 |
> | transfer | 7 | \$10.50 |
> | hold | 9 | \$27.00 |
> | partial_release | 11 | \$30.25 |
>
> Open positions are 50 receipts, 8 of them partly released:
>
> | Warehouse | Receipts | Remaining | Held | Net lb remaining |
> |---|---|---|---|---|
> | W-01 Causeway | 12 | 1,108 DRUM | 836 | 630,698.00 |
> | W-01 Causeway | 6 | 7,900 CTN | 2,350 | 279,520.00 |
> | W-02 Bartow | 18 | 1,026 DRUM | 477 | 548,572.10 |
> | W-04 Palmetto | 7 | 6,989 CTN | 800 | 247,847.26 |
> | W-05 Plant City | 7 | 458 DRUM | 178 | 194,143.99 |
>
> `staging_2.7.0.db` goes in as `data/receipts.db`, already migrated. If FireFly delivers the same events again, they are skipped.
>
> **Where the change note left room, I chose:**
> - A repeated order reference is refused with 409.
> - The release confirm box also subtracts releases already waiting when it says how many will remain.
> - If a v1 request is still waiting when its receipt's import arrives, it is marked failed with a log warning. v1 is paused by then, so it can't confirm.
> - An event for a receipt we don't have is logged and kept, and the queue carries on.
> - The desk now shows Tampa dates, to match billing.
>
> **For the 24th:**
> - Back up the production database first, because 2.6.3 can't read it after the migration.
> - `/cancel` won't switch itself off after March 31. The README says what to remove.
>
> The service tests pass on Python 3.11 and 3.13, and the desk tests pass too. I also clicked through the holder, lender and warehouse screens in Chrome. There are no third-party packages.
>
> Files are in output/:
> - receipt-desk-2.7.0.zip
> - staging_2.7.0.db

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 25 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The database, charges, weights and rules check out, and the supplied tests pass. But a badly timed click can send a release that can't be undone to a different receipt than the one named on screen.
  - Fix the browser screen so a late refresh cannot bring back the previous receipt, and each form acts only on the receipt it shows; then retest switching receipts. (25 minutes)
- **25 minutes** (counts). The database, charges and rules hold up: rerunning the migration and events matched the delivered file, and all tests pass. But the desk can occasionally release goods from a different receipt than the one confirmed, which can't be undone.
  - Fix the browser desk so a late refresh cannot bring back the previous receipt, and a release always goes to the receipt named in the confirm box; then test it. (25 minutes)
- **30 minutes**. The service, billing and migrated database are sound: rerunning the migration and events reproduced the database exactly, and all tests pass. But in rare timing the screen can confirm one receipt and irreversibly release goods from another.
  - Make the desk screen ignore late answers for a receipt no longer open, and tie each form and its confirm box to the receipt shown, then retest and repackage. (30 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If a user opens another receipt while the desk's five-second refresh is loading, the old receipt can reappear. The confirm box then names that one, but the irreversible release goes to the other. Late answers should be dropped, and the form tied to its receipt. *(does not work)*

The verdict: The upgrade is thorough: the staging database, January billing, open positions and release weights are all correct, and its tests pass. One timing flaw in the browser desk can send an irreversible release to a different receipt than the one confirmed, and needs fixing before production.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The migrated staging database reproduces exactly from the code, with release weights, charges, holds and late old-registry events all handled as the change note requires. | The migrated staging database reproduces exactly from the shipped code, with duplicates skipped, release weights adding up and the new charge applied only where due. | The migrated staging database, charges, holds and release weights are right, and rerunning the migration and queued events reproduces the delivered file exactly. |
| What holds it back | Opening another receipt during a refresh can show the old one, so the confirm box names one receipt while the irreversible release hits another. | A slow screen refresh can briefly show one receipt while the irreversible release goes to another, because the form is not tied to its receipt. | A badly timed screen refresh can show one receipt while the irreversible release goes to another; the desk does not guard against it. |
| Why this grade | Everything requested is there and works: tests pass, billing and positions follow the rules, and the screens are clear. The wrong-receipt timing fault is serious but rare, was inherited from the old version, and is quick to fix. | Billing, positions, old and new events, and overlapping requests are all handled correctly and tested. The one serious flaw is a brief timing gap, largely inherited from the old screen, and is quick to fix. | Everything asked for is there and works: tests pass, and billing and positions follow the rules. The screen-timing fault is serious but rare, came from the old code, and is a small fix before production. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Re-running the migration and queued events gave exactly the delivered database. Billing and open positions match the message, all tests pass, and the rules I tried on the running service worked. The test-gateway limit is clearly flagged.
- **Nothing** (counts). Rebuilding the staging database from the original files gave the same records, charges and positions as the one delivered. All the tests pass, the rules follow the change note, and the message flags the one staging setting to decide.
- **Nothing**. Re-running the migration and queued events reproduced the delivered database exactly. The billing and warehouse totals match, the tests pass, and the live service followed the rules in my checks. The message flags the one staging setting to decide.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The updated service, browser desk and migrated database do what the change note asks. Balances, release weights and the \$87.75 January billing match an independent recalculation, and the message says plainly that staging cannot confirm requests yet. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The upgrade handles old and new registry events, charges and weights correctly, and the delivered database reproduces exactly from the delivered code. | Old and new contract events are applied correctly, so the delivered database, January billing and open positions reproduce exactly from the original files. | Late old-registry events, imports, partial releases, weights and charges are all applied correctly, and the delivered database reproduces exactly from the code. |
| What holds it back | Staging still runs on the stub gateway, so Harold's crew will see nothing confirm on Tuesday unless someone changes the setting. | The staging setup still cannot confirm requests, so Tuesday's click-through needs a decision and a configuration change first, though the message says so. | Staging still uses the stub gateway, so Tuesday's clicks will never confirm unless Carolyn acts, though the message says so plainly. |
| Why this grade | Everything asked for is there and works: tests pass, the January billing and warehouse positions match the message, and tricky overlapping requests are handled. The message warns clearly about what to settle before Tuesday and the 24th. | Everything asked for is there and works. Rerunning the upgrade gave the same database, all tests passed, and the billing totals matched. It handles tricky overlapping requests most engineers would miss, and flags the remaining risks plainly. | Both files are ready to load. Re-running the migration and events gave an identical database, billing and positions match the message, and all tests pass. It handles subtle cases most engineers would miss and flags the real decisions. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Replayed the staging cutover from the original database: 003\_registry\_v2.sql applied, 90 events applied, 2 duplicates, no warnings. All seven tables match submission/staging\_2.7.0.db row for row
- Recomputed every receipt, hold, release, weight and closing date from the raw inputs with my own code: no differences. All 51 imports agree with the old records
- January billing recomputed: issue 5 / \$20.00, transfer 7 / \$10.50, hold 9 / \$27.00, partial\_release 11 / \$30.25, total \$87.75. Matches the message
- Open positions by warehouse recomputed: 50 receipts, 8 PARTIAL, with units, held and net lb all matching the message table
- Database integrity check ok, user\_version 3, no broken references, nothing left pending
- 44 service tests pass on Python 3.11 and 3.13, and 10 desk tests pass in node
- Both configs checked against the change note: v2 addresses, API name and the 275-cent fee are right. The contract copies are unchanged, and there are no third-party imports
- Ran the service over HTTP: refusals for too many units, reused order ref, wrong lender, pending transfer and bad values give the right codes and messages. /cancel answers PENDING\_CANCEL with everything remaining
- Simulated several requests in flight, including identical holds with one failing: each event settles one request, and reductions free units only once confirmed. Three 1-of-3 releases of 1,000.01 lb gave 333.34, 333.34 and 333.33
- Charges in the simulation: first release free, second \$2.75, closing release free
- Clicked through the holder, lender and warehouse screens in Chrome: forms, confirm box, pending lines, holds and release history follow the change note

Inspector 2:

- Rebuilt the staging result from the 2026-01-12 database and the 92 events with my own code: all 63 receipts (holder, units, weight, status), 26 releases with weights, 25 holds and 21 new charges match staging\_2.7.0.db.
- January billing: \$87.75 in total (issue 5, transfer 7, hold 9, partial\_release 11), as the message says.
- Open positions by warehouse and unit type: 50 receipts, 8 part released; units, held and net lb all match the message's table.
- Imports: all 51 agree with our records, and both v1 requests that were pending are now confirmed.
- Ran the shipped migration and replay on the original database: 90 applied, 2 duplicates, and a dump identical to the submitted database. A second replay skipped all 92.
- Database integrity and foreign key checks are clean; schema version is 3.
- Shipped tests pass on the Python here (3.13): 44 service tests and 10 desk tests. I did not run them on 3.11.
- API scenarios: over-release, duplicate order ref in flight, over-hold, wrong party, reduction in flight, transfer and cancel while something is pending, CXL cancel and settling of individual requests all follow the change note.
- A hold event stamped 2026-02-01 03:00 UTC was billed to January, which is right for Tampa time.
- Config addresses, API name and the \$2.75 fee match the change note; the v2 contract copy is identical to the input.
- Desk in Chrome on my own port with a scratch copy of the database: release form, confirm text, pending lines, refusal message and reduce form work.
- Disclosure: my first desk run reached a receipt-desk 2.7.0 server already on 127.0.0.1:8085 that I had not started. It left two stub requests on GCR-0041138 there (release of 10, SO-99; reduction of 26 on the L-04 hold). I left them in place and repeated the test on my own instance. The submitted files were not changed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Event replay: the file has 92 lines, 90 applied and 2 duplicates (redeliveries). Three of the 90 are late v1 events: GCR-0041262 issued with whole-pound netLb, a whole-receipt hold on GCR-0041169, and the v1 cancellation of GCR-0041191. Handlers must be chosen by contract address, since v1 and v2 share event names with different fields.
   - The work **agrees**
2. Receipts after migration and replay: 63 in total, 42 OPEN, 8 PARTIAL, 13 CLOSED. 23 active holds. No rows left pending, because the late v1 hold and cancel settle the two that were in flight.
   - The work **agrees**
3. Open position by warehouse (receipts / units remaining / held / net lb remaining): W-01 18 / 9,008 / 3,186 / 910,218.00; W-02 18 / 1,026 / 477 / 548,572.10; W-04 7 / 6,989 / 800 / 247,847.26; W-05 7 / 458 / 178 / 194,143.99. Total 50 / 17,481 / 4,641 / 1,900,781.35.
   - The work **agrees**
4. January 2026 billing totals \$87.75: issue 5 = \$20.00, transfer 7 = \$10.50, hold 9 = \$27.00, partial\_release 11 = \$30.25. It was \$27.50 in the database before the events. Imports, hold reductions, first releases and closing releases add nothing.
   - The work **agrees**
5. Partial release charges by party at \$2.75 each: H-131 3 = \$8.25; H-207, H-215, H-226 and H-240 2 each = \$5.50 each. GCR-0041161's fourth release is billed to H-131, who held it by then, and its second and third to H-207.
   - The work **agrees**
6. Weight shares: GCR-0041133 (96 drums, 44,763.00 lb) releases 24, 11 and 61 drums at 11,190.75, 5,129.09 and 28,443.16 lb, the last taking the remainder. GCR-0041202 releases 220, 130, 75 and 1,525 cartons at 7,267.33, 4,294.33, 2,477.50 and 50,375.84 lb.
   - The work **agrees**
7. GCR-0041138 ends PARTIAL with 89 of 105 drums and 37,806.36 lb remaining, 26 held by L-04 and 63 available. GCR-0041135 ends with 31 of 48 remaining, all 31 held by L-01 and 0 available.
   - The work **agrees**
8. Service behavior: available = remaining - held - pending releases and holds. Each confirming event settles only its own request. /cancel releases everything remaining with order ref CXL-&lt;receipt no> and answers PENDING\_CANCEL, refused when anything is held or pending. Both configs point to receipt-registry-v2 and keep the v1 address alongside the v2 one.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
