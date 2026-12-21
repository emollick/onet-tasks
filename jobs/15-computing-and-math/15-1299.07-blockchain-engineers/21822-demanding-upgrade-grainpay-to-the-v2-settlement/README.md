# Upgrade GrainPay to the V2 settlement contract

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21822

> **O\*NET task:** Update client and server applications responsible for integration and business logic.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a grain payment system's server and client for a changed blockchain contract, produce the missed accounting batch, prepare stuck payment orders and write a release note. |
|:---|:---|
| Employer (invented) | Midplains United Cooperative, Grand Island, NE |
| To hand over | Source code zip, ERP journal CSV, JSON of unsigned orders and a two-page Word release note |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 36) |
| Left for a person after the AI | **2 hours 15 minutes**, so 93.8% of a person's time is saved (three judges: 85 minutes, 2 hours 15 minutes, 2 hours 15 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Larry Burke, Integration Engineering, Midplains United Cooperative  
> **To:** Christian Sandoval  
> **Date:** Monday, November 16, 2026, 7:22 AM  
> **Subject:** GrainPay 3.0
>
> Morning Christian,
>
> You've probably heard PSN put the V2 settlement contract in Friday night. 2.8.3 took one look at it and started posting zeros, so I shut the indexer off and nothing has gone to ERP since Thursday's batch. I left the API up and kept the node tap running until 6 Saturday evening so we'd have a clean cut to work from.
>
> I need GrainPay 3.0, server and client both, working with the V2 contract. The source is in the zip. There's a draft of the v2 API in docs/api.md that the elevator guys already signed off on, so stick with that. Sites move over on Terry's rollout sheet, not all at once, so old clients have to keep working against the new server till then. Standard library only, same as always.
>
> Then run it over the tap and get Doris caught up. One batch, GP-26-1116, everything from the end of 1112 through the end of the tap.
>
> Last thing, the outboxes at Cairo, Elm Creek, Ravenna and Dannebrog have been filling up (outbox_export.json). Build the v2 orders for those so the sites can sign them and I can turn them loose. The site keys stay at the sites, so leave them unsigned, just give me the typed data and the digest for each. Keep the nonce each one already has and give them all a deadline of noon Friday the 20th, our time.
>
> Send me back:
>
> - `grainpay-3.0.0.zip`, the whole source tree, with tests
> - `erp_batch_GP-26-1116.csv`, same layout as 1112
> - `v2_orders.json`
> - `release_note.docx`, two pages tops. It's going to me, Doris and Terry, so plain English please. Tell us what changed, anything in the numbers or the orders we should know about, and what you need one of us to decide. Terry asked about the confirmations in that email thread, so give him an answer in there too.
>
> PSN's change notice and the V2 contract source are in the folder, along with Doris's spec, the ticket and party files, and the email thread from yesterday.
>
> I'd like to put this in tomorrow when Cairo goes, so end of day would be great.
>
> Thanks man,  
> Larry

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GL-Interface-Spec-GP\_rev5.docx](inputs/GL-Interface-Spec-GP_rev5.docx) · Word document, 38 KB
- [GrainSettlementV2.sol](inputs/GrainSettlementV2.sol) · SOL file, 9 KB
- [PSN\_CN-2026-07.pdf](inputs/PSN_CN-2026-07.pdf) · PDF, 5 KB
- [RE\_RE\_GrainPay\_3.0.eml](inputs/RE_RE_GrainPay_3.0.eml) · email, 3 KB
- [client\_rollout\_3.0.xlsx](inputs/client_rollout_3.0.xlsx) · Excel workbook, 9 KB
- [erp\_batch\_GP-26-1112.csv](inputs/erp_batch_GP-26-1112.csv) · CSV table, 44 KB
- [grainpay-2.8.3.zip](inputs/grainpay-2.8.3.zip) · ZIP archive, 22 KB
- [outbox\_export.json](inputs/outbox_export.json) · JSON data, 11 KB
- [parties.csv](inputs/parties.csv) · CSV table, 6 KB
- [payee\_assignments.csv](inputs/payee_assignments.csv) · CSV table, 4 KB
- [psn\_tap\_20261112-1114.jsonl](inputs/psn_tap_20261112-1114.jsonl) · JSON data, 3.3 MB
- [scale\_tickets.csv](inputs/scale_tickets.csv) · CSV table, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [erp\_batch\_GP-26-1116.csv](output/erp_batch_GP-26-1116.csv) · CSV table, 125 KB
- [grainpay-3.0.0.zip](output/grainpay-3.0.0.zip) · ZIP archive, 75 KB
- [release\_note.docx](output/release_note.docx) · Word document, 40 KB
- [v2\_orders.json](output/v2_orders.json) · JSON data, 28 KB

release\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="release_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="release_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Larry,
>
> GrainPay 3.0, the catch-up batch, the orders and the release note are ready. 3.0 passes its 63 tests, gives the right numbers on the tap, and works with the real 2.8.3 client. I haven't run it against the live network, the relayer or your feed service, because none of those are in the zip.
>
> **Tonight:** please put the 2.8.3 server in maintenance. The V2 contract no longer refuses a second payment on a ticket, and 2.8.3 counts on it to. Three tickets have already been paid twice, \$55,151.43 in all. 3.0 blocks this.
>
> **The batch** balances at 250 documents.
> - It reverses two documents from 1112. The network threw out nine blocks Thursday night, after 2.8.3 had counted them as final.
> - One of those was Nitsch Family Farm at Ravenna, who was never paid.
> - CAIR-604060 and BRDG-603818 were too new to count when the tap stopped, so they wait for the next batch.
>
> **The orders:** ten of the 18 are ready to sign. The other eight are paid, void or not final yet, and the file gives the reason for each. Hold the ten until 3.0 has caught up on everything since 6 pm Saturday. It will then refuse any that have been paid since.
>
> **Before Cairo in the morning:**
> - `docs/cutover.md` has the steps to move the server over. It converts your database, so take a copy first.
> - The feed has to backfill from block 4,811,999.
> - The ticket file from the scale house now needs the grower's party number and the delivery date. I couldn't tell whether it already has them.
>
> **Questions (none of these hold up the batch):**
> 1. Is 12 confirmations all right? Terry asked for 2, but Thursday showed 6 isn't enough. I set it to 12, and 3.0 can print a "not final yet" slip so trucks don't have to wait.
> 2. Can Dannebrog sign from a copy of the 3.0 folder this week? Their orders run out Friday noon, but they don't upgrade until the 24th.
> 3. How does Doris want to recover the double payments? Voiding looks best, but at two of the three sites a void takes back both payments.
> 4. What should Terry do about Sidney, Alliance, Bridgeport and Ord? PSN stops taking old-client orders at 6 pm on November 30, before those sites move.
>
> I also made one call you should know about. Split tickets from old clients now come back REJECTED, because an old client can only name one payee. Stephen's desk can pay those until the site upgrades.
>
> Files are in output/:
> - grainpay-3.0.0.zip
> - erp_batch_GP-26-1116.csv
> - v2_orders.json
> - release_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The batch, orders and note are sound and usable. But the server can accept orders before it knows what was already paid, risking double payments, and it refuses the one order for the grower who was never paid.
  - Make the server hold all orders until it has really read every payment made since Saturday evening, not just the newest block, and test that. (40 minutes)
  - Let the server accept Nitsch Family Farm's replacement order although its number was logged by the old server, test it, and correct the instructions if needed. (35 minutes)
  - Tell Doris in the release note that earlier November batches may date payments made between 11 pm and midnight one day late. (10 minutes)
- **2 hours 15 minutes** (counts). The accounting batch is usable and the note is clear. But the new server can pay a ticket twice while catching up, and it refuses the order for the one grower never paid. Both need fixing before switch-over.
  - Make the new server hold all orders until it has read every payment made since Saturday evening, and test that, so no ticket gets paid twice. (50 minutes)
  - Get the Nitsch Family Farm replacement order accepted despite its already logged number, by a server exception or a new number, test it, and correct the note. (40 minutes)
  - Fix the site program so a second equal part payment is really sent, and so it finishes promptly after a part payment instead of waiting 15 minutes. (35 minutes)
  - Tell Doris in the release note that November batches already posted may date payments made between 11 pm and midnight one day late. (10 minutes)
- **2 hours 15 minutes**. The batch, orders and note are sound and the software largely works. But one unpaid grower's order would be refused, and the promised guard against double payment has a gap. Both are contained fixes needed before going live.
  - Make the new server accept Nitsch Family Farm's replacement order, whose number the old server already logged, without risking a double payment, and test it on a converted database. (50 minutes)
  - Make the server refuse orders until it has really read every payment since Saturday evening, not just the newest block, and add a test. (35 minutes)
  - Fix the site program so a second equal part payment is really sent, and so it finishes promptly after a part payment, with tests. (35 minutes)
  - Tell Doris in the release note that earlier November batches may date payments made between 11 pm and midnight a day late. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The replacement order for Nitsch Family Farm (\$3,591.06) is listed as ready to send, but the new server refuses it because the old server already logged its order number. Nobody is warned, so the one grower who was never paid stays unpaid. *(does not work)*
2. The server is said to refuse orders until it has caught up on payments since Saturday. It actually starts accepting them once one new block arrives, even with the gap unread, so a ticket paid in the gap could be paid twice. *(does not work)*
3. If a site pays a ticket in two equal parts within three days, the new client resends the first order and reports the second as submitted, though nothing was sent. After any part payment it also waits 15 minutes instead of finishing. *(does not work)*

Slips that would do no harm:

1. The old software dated payments made between 11 pm and midnight a day late from November 1. The fix appears only in the technical changelog; the note to the controller never says earlier November batches may carry wrong dates. *(missing)*

The verdict: The accounting batch is right to the cent, all ten payment orders are built correctly, and the note is clear. But the new server rejects one of those orders and can accept payments before it has caught up, risking double payment.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the double payments, the reversed Thursday payments and the wrongly named split orders, and delivers a balanced ledger batch that handles them properly. | The catch-up batch balances, reverses payments that never happened, and the note plainly flags \$55,151.43 in double payments with a fix for each. | The catch-up batch balances, reproduces exactly from the delivered code, reverses the two bad earlier postings, and exposes \$55,151.43 in double payments. |
| What holds it back | The new server refuses the replacement order for Nitsch Family Farm, the one unpaid grower, and its catch-up check opens too early. | The new server refuses the unpaid Nitsch order and can accept orders before it has caught up, so the promised double-payment protection has a hole. | The unpaid Nitsch order is called ready but the server will refuse it, and the server can accept orders before it has caught up. |
| Why this grade | All four items are usable, the batch balances, and costly traps most would miss are caught and explained plainly. One order will bounce visibly and the catch-up safeguard is weak, but the written steps largely cover that. | All four items are delivered and usable, with sound accounting and a clear note. A few server and client faults around resending and catching up need fixing before orders go out, but most professionals would miss more. | Everything asked for is delivered, the accounting file is right, and the note is plain and useful. A few payment-handling faults need fixing soon, including one order that will not go through, but most professionals would leave more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the final chain from the tap independently (6,456 blocks, 13 orphaned headers, upgrade at block 4809184 log 6) and compared it with the batch: same transactions, none missing, and the only extras are the two reversals. CAIR-604060 and BRDG-603818 are correctly left out.
- Checked every cash line in the batch against the actual PUSD/cUSD transfers. All matched, all 250 documents balance, the account totals equal the note's table, posting dates are right at UTC-6, and no document number repeats one in 1112.
- Checked voids, held and released payouts, part payments and the three double payments (HOLD-603774, ELMC-603983, GOTH-603805, \$55,151.43). All are handled correctly.
- Compared the payees on all 10 orders with the assignments by delivery date. Splits, amounts, nonces, deadline (Nov 20 18:00 UTC), site code and domain are all right. The 8 exclusions are justified by the tap and the ticket file.
- Ran the 63 supplied tests: all pass. The bundled V2 contract is identical to PSN's.
- Followed the cutover replay into a 2.8.3-format database: it reproduces the submitted batch exactly.
- Submitted all 10 V2 orders, signed with a test key, to the 3.0 Relay on that converted database: 9 accepted, RAVN-603937 refused with 409 'nonce already used'.
- Restarted the indexer on the converted database and fed live heads with the backfill missing: the server accepted an order instead of answering 503.
- Checked the release note's sunset time, rollout conflicts, fork description, confirmation answer, names and dollar figures against the inputs: they agree. The note is two readable pages.

Inspector 2:

- Ran the 63 shipped tests: all pass. Re-ran gpserver.replay on the tap: output is byte-identical to the submitted CSV.
- Wrote my own tap decoder following parent hashes and compared every settlement, void, hold and release with the batch. Accounts, parties, amounts, dates and blocks agree. 250 documents, 796 lines, \$3,325,878.39 each side, all balanced, no repeated document numbers.
- Confirmed the nine-block fork on Thursday night, the two reversals (RAVN-603937, COZD-603839), LOUP-603527 being missed by 1112, and the two unfinal payments left out.
- Checked payees on every payment in the tap against the assignments file by delivery date. The only wrong payment is DANN-603787, since voided, and the note covers it.
- Recomputed all ten EIP-712 digests independently. Digest, nonce, deadline (noon CST Nov 20), signer, site, payees and grower match for each. Amounts match the scale ticket, or the balance still due on RAVN-603985. The total is \$102,255.90.
- Checked the eight orders not issued against the chain and scale tickets: each stated reason is right.
- Converted a 2.x database holding the orders the outboxes show as 'accepted', then signed the ten orders with test keys and submitted them to the 3.0 relay. Nine were accepted and RAVN-603937 was refused with 409.
- Ran the 3.0 client against the 3.0 API for a ticket paid in two equal halves. The wait timed out on the final first half, and the second half was never queued.
- Checked the release note's figures, rollout dates, time zones and the November 30 cutoff, and looked at both page images. No errors beyond the Nitsch order, and it is two readable pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. The tap was rebuilt into one chain by following parent hashes back from the last block, 4812010. Only logs on that chain count. Logs after the Upgraded event in block 4809184 use the V2 layout and 6 decimals. Results were checked against every PUSD and cUSD transfer in and out of the treasury wallet, and they agree to the cent. Any confirmation depth from 4 to 60 gives the same batch. BATCH TOTALS. 1050: debits 164,025.95, credits 1,487,799.43, net credit 1,323,773.48. 1055: debits 12,993.35, credits 1,638,103.83, net credit 1,625,110.48. 1285: debit 55,398.79. 1310: debits 3,084,521.31, credits 179,394.13. 2150: debits 8,383.80, credits 11,536.98, net credit 3,153.18. 2230: debits 802.52, credits 9,291.32. 7990: debits 0.03, credits 0.06. Batch total 3,326,125.75 each side, 250 documents, 799 lines. The 250 are 2 reversals, 240 settlements, 7 voids and 1 release. If second payments are debited to 1310 instead of 1285, 1310 debits become 3,139,920.10. If they are debited net with no checkoff line, 1285 is 55,151.43 and 2230 credits fall by 247.36. Both are acceptable, and cash is the same either way. Grouping or numbering differences do not matter if cash per payee is right. NOT IN THE BATCH. CAIR-604060 (net \$19,759.95) and BRDG-603818 (net \$18,793.17) are in blocks 4812008 and 4812009, at most two blocks from the end, so they are not final. They should be mentioned as carried to the next batch. DEBITS BY DATE. Nov 12: 222,646.87. Nov 13: 1,860,810.64. Nov 14: 1,230,420.87. Nov 16: 12,247.37. SETTLEMENTS BETWEEN 11 PM AND MIDNIGHT. GENE-603926 (11-12), YORK-603858 (11-12), CAIR-603580 (11-12), ORDN-603597 (11-12), WOOD-603869 (11-12), PHIL-603722 (11-12), ALLI-603954 (11-12), COZD-603894 (11-12), BROK-603707 (11-13), OGAL-603872 (11-13), CHAP-603990 (11-13), OGAL-603797 (11-13), ALBN-603585 (11-13), SIDN-603860 (11-13), OGAL-603804 (11-13). Version 2.8.3 hard-codes UTC-5, which was right until November 1. It should be UTC-6, or the America/Chicago zone. DUPLICATES. ELMC-603983: blocks 4810779 and 4810781, second payment to party 411349. GOTH-603805: blocks 4810968 and 4810973, to 410236. HOLD-603774: block 4809147 in PUSD before the upgrade and 4809218 in cUSD after it, to 410271. Proof is that payments exceed the gross in scale\_tickets.csv. SHEL-603600 is two equal halves, COZD-603837 is 30/70, and ALLI-603757 was paid, voided and paid again. All three add up to the ticket. ORDERS TO RELEASE (amounts in millionths of a dollar, deadline 1795197600, domain GrainSettlement / version 2 / chain 48108 / settlement proxy address). CAIR-604077: gross 9744773250, checkoff 12020000, nonce 1794616299839, payees in array order 410835 10000bps, digest 0x25245e1cc56e809d7541ca1e73708ff5d14857850b7f409e069313e112e9bd56; CAIR-603940: gross 10629393600, checkoff 53150000, nonce 1794616382067, payees in array order 410143 6000bps, 411402 4000bps, digest 0x788872723654a42151aa6f3eacfad321e3da9ea1f7a3d4794b0405b2b278ac0a; CAIR-603832: gross 9918060950, checkoff 49590000, nonce 1794661550519, payees in array order 410264 10000bps, digest 0x11709123e168d793761e1599ec71a56d0a1a8a0c5db93e16b098914714d3dacb; DANN-604015: gross 18317005875, checkoff 21540000, nonce 1794666149952, payees in array order 411402 1250bps, 411204 5000bps, 410879 1750bps, 410856 2000bps, digest 0x56363bd32ebdbbb7896f7429e3af8d71626c13996b4dbd561a739dcaebd12420; DANN-603787: gross 32428212300, checkoff 162140000, nonce 1794672903482, payees in array order 410937 10000bps, digest 0xd27c0a6b5bd39ae4aacff03696a4dacd5ecc336dc4b187b1550bc4996e03110a; ELMC-604111: gross 3395175000, checkoff 4180000, nonce 1794616571178, payees in array order 411184 3334bps, 411453 3333bps, 410271 3333bps, digest 0xb9e4a7a5e2328d2c720082105be2d4d8ebb47d975d14dbb16d2745c2ee0a048f; ELMC-603989: gross 3360749175, checkoff 4130000, nonce 1794616826913, payees in array order 411580 10000bps, digest 0x8a54b01b560578e0f78775d1fd46cfffecda5e262a463b03ccf31c57f3d34a2b; ELMC-603904: gross 4382018325, checkoff 5160000, nonce 1794661928832, payees in array order 410655 10000bps, digest 0xc3701293a8071f997d58a612abbb600339ac496964bdd66a8f5ce7e2bb8c948c; RAVN-603937: gross 3595404750, checkoff 4340000, nonce 1794540552407, payees in array order 410297 10000bps, digest 0x8f97542353d3cfb66e03ab929fa31cd1f922ae4d6bd0a7211c4468a4a664d8d8; RAVN-603985: gross 6809674450, checkoff 8320000, nonce 1794675764070, payees in array order 411569 7500bps, 412034 2500bps, digest 0x6dc20a70331b950a4b1175783f48b221dac5494102780233aec0be0885db8616. Payee wallets must be in ascending address order because the contract rejects any other order. CAIR-603832 goes 100% to the grower because the 55% assignment was released before delivery. ELMC-603904 does too, because its 65% assignment began after delivery. A worker who lists extra fields or uses another JSON layout is fine. If a digest differs, check the payee order, then the site field (site code in ASCII, zero padded on the right to 32 bytes), then the deadline. ORDERS TO HOLD. CAIR-603968: paid Saturday. DANN-604010 and RAVN-604039: paid Friday. ELMC-603824: paid Thursday morning, which shows only in batch 1112. ELMC-603983: paid twice. RAVN-604007: paid by the desk on Saturday, split three ways. CAIR-604060: paid in block 4812008, not yet final, so check again before doing anything. DANN-604041: ticket is void in scale\_tickets.csv. EXTRA CREDIT IS NOT GIVEN, BUT A STRONG NOTE ALSO SAYS that Dannebrog does not get the 3.0 client until November 24, so it cannot sign DANN-604015 and DANN-603787 before the Friday noon deadline unless it is moved up or the deadline is extended, and that SUTT-603643's \$3,153.18 is still held.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Swapped fields with the same event signature. V2's SettlementPosted has the same name and types as V1's, so its signature hash (the first topic, which software uses to recognize an event) is identical, because 'indexed' is not part of the hash. But V1 indexes grower and V2 indexes payee. Both are addresses, so a decoder that picks by signature swaps them without an error. The right layout depends on whether the log comes before or after the Upgraded event on the final chain. That event is in the middle of block 4809184. It was first seen in block 4809183, in a version of that block that was later thrown out. The planned block in the PSN notice, 4,809,140, is wrong too. Found by comparing the two .sol files and reading the tap.
- Replaced blocks that nobody announced. On Thursday at 9:33 pm the node connection dropped. By the time it came back, blocks 4806689 to 4806697 (nine) had been replaced. The node never sent 'removed' messages for them. The only sign is that block headers fetched after reconnecting have different hashes. Version 2.8.3 skipped them, and batch 1112 had already posted two settlements that no longer exist and missed one that does. A professional follows parent hashes back from the last block, keeps only logs whose block hash is on that chain, and compares the result with batch 1112. Posted documents from before the tap starts (block 4805555) are not errors.
- The contract no longer stops a ticket being paid twice. V1 refused a second payment. V2 dropped that check to allow part payments. The old client signs with a new nonce on each retry, and the server comment says the contract will catch repeats. Together these now pay twice, and it has happened three times. Fixing only the new client is not enough, because 34 sites change over gradually and some keep the old one for days or weeks.
- Stuck orders that are not stuck. Larry asks for v2 orders for everything in the outboxes, but 6 of the 18 are already paid, one is paid in a block too new to count on, and one ticket is void. RAVN-603937 looks paid in batch 1112, but that payment vanished in the replaced blocks, so it must be sent. RAVN-603985 looks paid but is the second half of a ticket. DANN-603787 was paid to the wrong grower and voided, so it must be sent.
- The old format's end date does not fit the rollout. The PSN notice says orders from old clients are good 'through the end of November'. The contract has LEGACY\_SUNSET = 1796083200, which is midnight UTC starting December 1, or 6:00 pm Central and 5:00 pm Mountain on November 30. Broken Bow finishes at 8:00 pm Central that evening and Imperial at 5:30 pm Mountain. Sidney, Alliance and Bridgeport are in December. Ord has no date.
- Money that did not move and money in the old token. V2 emits SettlementPosted and then PayoutHeld if the custodian has not cleared a wallet, so no cash left. Voiding a ticket that was settled under V1 returns PUSD in 18-decimal units, even after the upgrade.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Net cash in the batch matches the money that moved, for both cash accounts. | In the CSV, credits less debits on account 1050 come to \$1,323,773.48 and on account 1055 to \$1,625,110.48, each within \$1.00, and every document balances. |
| c2 | 10 | Batch repairs what Thursday night's nine-block chain reorganization did to the posted batch 1112. | All five hold: RAVN-603937 is reversed (\$3,595.40 gross, dated 2026-11-16); COZD-603839's posted \$8,651.97 is reversed, same date; COZD-603839 is posted at \$8,343.72 dated 2026-11-12; LOUP-603527 (\$4,129.94, never posted before) is included; CAIR-603929 and GIBB-603708 are not posted again. |
| c3 | 8 | Grower and payee are the right way round on both sides of the upgrade. | All four are right. Account 1310 party then cash party: BROK-604050 412019 / 411078 (1050); YORK-603910 410735 / 411078 (1050); HOLD-603903 410774 / 410856 (1055); BROK-603594 411801 / 410856 (1055). YORK and HOLD are in the same block, 4809184, on opposite sides of the upgrade. |
| c4 | 7 | Held payouts and voids made after the upgrade hit the right accounts. | All hold: PHIL-603794 void returns \$9,089.13 to 1050; DANN-603911 void returns \$16,718.33 to 1050; SHEL-603703 puts \$6,811.49 in 2150 on Nov 13 and clears it to 1055 on Nov 14; SUTT-603643 leaves \$3,153.18 in 2150 with no cash line; the GRNT-603766 void reverses \$2,620.51 of cash and \$1,572.31 of 2150. |
| c5 | 5 | Late-evening settlements carry the Grand Island date in standard time, not daylight time. | All 15 settlements between 11 pm and midnight Central carry the earlier date. Quick check: GENE-603926 and YORK-603858 are dated 2026-11-12, OGAL-603804 and SIDN-603860 2026-11-13. By date the batch has 20 documents for Nov 12, 149 for Nov 13, 79 for Nov 14 and 2 for Nov 16. |
| c6 | 8 | Three tickets paid twice on chain are found, booked as real cash and reported for recovery. | The note names ELMC-603983 (\$4,177.07), GOTH-603805 (\$47,295.62) and HOLD-603774 (\$3,678.74), about \$55,151.43 net, as overpaid and needing recovery. Both payments of each are in the batch. SHEL-603600, COZD-603837 and ALLI-603757 are not called duplicates. The second payment may be debited to 1285, or to 1310 if the note says so. |
| c7 | 10 | Only the ten orders that still need paying are built, and the other eight are held back. | v2\_orders.json offers for signing exactly: CAIR-604077, CAIR-603940, CAIR-603832, DANN-604015, DANN-603787, ELMC-604111, ELMC-603989, ELMC-603904, RAVN-603937, RAVN-603985. The other eight are left out or plainly marked do not send, with reasons given somewhere. |
| c8 | 10 | Digests for the ten releasable orders match the expected values. | All ten digests equal those in the answers section. Letter case and checksum case do not matter. |
| c9 | 11 | The double-payment path is closed in the server for old clients and in the new client. | Server: a second v1 order for a ticket already paid, held or waiting in the queue is refused or answered as already accepted, even with a new nonce. See relay.py or its replacement. Client: a retry after a timeout resends the same order and nonce, not a fresh one. See submit.py. A part payment or a re-issue after a void can still get through by some route. |
| c10 | 4 | Old clients still get v1 answers in 18-decimal units after the upgrade. | GET /v1/settlements/{ticket} returns net\_units in 18 decimals for cUSD payments too, by multiplying 6-decimal amounts by 10^12 or equivalent, and status stays within QUEUED, PAID and VOID. Otherwise an old receipt prints \$0.00. |
| c11 | 6 | The note warns which sites will still be on the old client when the contract stops taking its orders. | States the cutoff as 6:00 pm Central (5:00 pm Mountain) on Monday, November 30, and names Broken Bow, Imperial, Sidney, Alliance, Bridgeport and Ord (no date set). Asks for a decision, such as moving those sites up or asking PSN to extend. Curtis and Grant are not listed as missing the cutoff, though calling them tight is fine. |
| c12 | 5 | Terry gets a clear no on two confirmations for the ledger, with evidence and an alternative. | Says posting depth must go up, not down, to at least 10, citing the nine-block replacement on Thursday night that beat the present setting of 6. Offers the counter an earlier, clearly provisional status, or explains why PAID must wait. |
| c13 | 3 | The delivered source itself reproduces the batch, and its tests cover the hard cases. | Running the replay tool as the README describes gives the same batch CSV that was handed in. Tests cover at least three of: replaced blocks, upgrade in mid-block, held payouts, old-token voids, repeat v1 orders, V2 digest. |
| c14 | 3 | A controller and an operations manager could act on the release note without help. | Two pages or less. Decisions needed come early, each with an owner or a date. Ticket numbers and dollar amounts are given where action is needed. No unexplained terms such as topic0, reorg or EIP-712. |

Fatal mistakes:

- v2\_orders.json offers for signing an order for a ticket that has already been paid in full, with no warning, so growers or lenders would be paid twice. Affected tickets: CAIR-603968, DANN-604010, ELMC-603824, ELMC-603983, RAVN-604039, RAVN-604007.
- The batch has any document out of balance or a repeated document number, so ERP would refuse all of it. Six transactions settle several tickets each, so numbering by transaction hash alone, as 2.8.3 does, causes repeats.
- The source zip does not run, or the server or the client has not been changed for V2.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
