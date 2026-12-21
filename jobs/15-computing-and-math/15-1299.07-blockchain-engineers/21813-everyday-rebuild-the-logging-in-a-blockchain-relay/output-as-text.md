# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## custody-relay.zip

[Open the file](output/custody-relay.zip) · ZIP archive, 32 KB

```
custody-relay/relaylog.py  (10,165 bytes)
custody-relay/chain.py  (4,773 bytes)
custody-relay/devnode.py  (6,751 bytes)
custody-relay/README.md  (8,478 bytes)
custody-relay/relay.py  (23,447 bytes)
custody-relay/sample_run.jsonl  (81,230 bytes)
custody-relay/sample_handoffs.jsonl  (18,293 bytes)
custody-relay/tracking.py  (10,836 bytes)
```

## custody-relay\_event\_register.xlsx

[Open the file](output/custody-relay_event_register.xlsx) · Excel workbook, 14 KB

**Sheet: Event register**

| Event | Level | Log type | When | Fields | Alert | Alert condition | First action |
|---|---|---|---|---|---|---|---|
| custody\_relay.service.started | INFO | ops | The relay has started and read its settings. | log\_level (string), inbox (string), once (boolean), node\_url (string), signer\_url (string), signer\_token (string), contract (string), relay\_address (string), state\_db (string), dead\_letter\_file (string), receipt\_timeout\_s (number), receipt\_poll\_s (number), signer\_tries (integer), signer\_backoff\_s … | None |   |   |
| custody\_relay.service.heartbeat | INFO | ops | The health check has run: every HEALTH\_EVERY (60 s in production), whether or not the node answers. | uptime\_s (integer), node\_available (boolean, optional), signer\_available (boolean, optional), chain\_stalled (boolean), last\_received\_at (string, optional), received\_count (integer), confirmed\_count (integer), duplicate\_count (integer), refused\_count (integer), failed\_count (integer), block\_number … | Page | env=prod: count of this event with uptime\_s&gt;=60 is 0 over the last 5 minutes. (uptime\_s so that a relay that keeps crashing and restarting is caught too.) | The relay is down or hanging. Look for custody\_relay.service.crashed or custody\_relay.service.stopped as its last record, check the container on the Charleston cluster and restart it. It goes on where it left off in the inbox. |
| custody\_relay.service.stopped | INFO | ops | The relay has stopped the normal way, on a signal or at the end of the file with --once. | stop\_reason (string), signal\_name (string, optional), uptime\_s (integer), pending\_count (integer, optional) | None |   |   |
| custody\_relay.service.crashed | ERROR | ops | The relay could not start, or stopped on an error it does not handle (inbox gone, state file or dead letter file not writable, bad setting). | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), car\_id\_as\_sent (string, optional), tx\_hash (string, optional), error\_type (string), error\_message (string), stack (string, optional) | Ticket | env=prod: count of this event &gt;= 1 over the last 15 minutes. | Read error\_message and the last lines of stack, fix the file or setting it names, and check that heartbeats have come back. The message in hand, if any, is picked up again at the restart. |
| custody\_relay.service.warning\_raised | WARN | ops | A Python library, the saved log details of a pending handoff, or a heartbeat figure had a problem. Handoffs are not affected. | origin (string), error\_type (string, optional), error\_message (string) | None |   |   |
| custody\_relay.handoff.received | INFO | ops | A line has been picked up from the inbox, before any check. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), car\_id\_as\_sent (string, optional), source (string, optional), event\_type (string, optional), from\_party (string, optional), to\_party (string, optional), occurred\_at (string, optional), message\_bytes (integer) | None |   |   |
| custody\_relay.handoff.duplicate\_skipped | INFO | ops | The handoff is already confirmed or pending, so the message was skipped. Final record for this message. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), handoff\_status (string), duration\_ms (integer) | None |   |   |
| custody\_relay.handoff.submitted | INFO | ops | The signer has taken the transaction. The relay starts waiting for the receipt. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), tx\_hash (string), signer\_attempts (integer), nonce (integer, optional) | None |   |   |
| custody\_relay.handoff.receipt\_awaited | DEBUG | ops | One poll for the receipt found nothing yet. DEBUG only. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), tx\_hash (string), attempt (integer) | None |   |   |
| custody\_relay.handoff.pending | WARN | ops | No receipt within RECEIPT\_TIMEOUT. The handoff is set aside and the sweep keeps looking. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), tx\_hash (string), signer\_attempts (integer), waited\_ms (integer) | None |   |   |
| custody\_relay.handoff.still\_pending | DEBUG | ops | A sweep found no receipt yet. DEBUG only. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), tx\_hash (string), sweep\_count (integer), waited\_ms (integer) | None |   |   |
| custody\_relay.handoff.confirmed | INFO | audit | The receipt says the handoff is on the ledger. Final record. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), tx\_hash (string), source (string, optional), event\_type (string, optional), from\_party (string, optional), to\_party (string, optional), occurred\_at (string, optional), block\_number (integer, optional), ledger\_seq … | Ticket | env=prod: count of this event with duration\_ms&gt;60000 is &gt;= 1 over the last 15 minutes. | The handoff is on the ledger, nothing to replay. slowest\_part says where the time went. If it is signer or network, see custody\_relay.dependency.\* and custody\_relay.chain.\* around that time. |
| custody\_relay.handoff.refused | WARN | audit | The contract does not accept the handoff, in the dry run or in the block. The sender has to correct it and resend. Final record. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), tx\_hash (string, optional), source (string, optional), event\_type (string, optional), from\_party (string, optional), to\_party (string, optional), occurred\_at (string, optional), refused\_at (string), … | None |   |   |
| custody\_relay.handoff.invalid | WARN | audit | The message is not valid JSON or broke a rule, and is in the dead letter file. The sender has to correct it and resend. Final record. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), car\_id\_as\_sent (string, optional), source (string, optional), event\_type (string, optional), from\_party (string, optional), to\_party (string, optional), occurred\_at (string, optional), failed\_field (string), … | None |   |   |
| custody\_relay.handoff.failed | ERROR | audit | The relay gave up on a good message because of the signer, the network or itself, and put it in the dead letter file. Final record. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), tx\_hash (string, optional), source (string, optional), event\_type (string, optional), from\_party (string, optional), to\_party (string, optional), occurred\_at (string, optional), dead\_letter\_reason (string), cause … | Ticket | env=prod: count of this event &gt;= 1 over the last 15 minutes. | Nobody replays it otherwise. If there is a tx\_hash, look it up on the ledger first. Check with cause that the fault is over, then replay the message from the dead letter file. If it did get on the ledger after all, the contract refuses the replay with HandoffAlreadyRecorded. |
| custody\_relay.dependency.call\_failed | WARN | ops | A call to the node or the signer failed, or the signer said nonce too low. Every signer try is logged; a call in a loop once a minute at most. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), tx\_hash (string, optional), system (string), operation (string), attempt (integer), call\_ms (integer), error\_type (string), error\_message (string), http\_status (integer, optional), rpc\_error\_code (integer, … | None |   |   |
| custody\_relay.dependency.call\_recovered | INFO | ops | A call in a loop (receipt or health check) works again after failing. | handoff\_ref (string, optional), waybill (string, optional), car\_id (string, optional), tx\_hash (string, optional), system (string), operation (string), failed\_calls (integer), outage\_ms (integer) | None |   |   |
| custody\_relay.dependency.unavailable | ERROR | ops | Nothing but failed calls: 3 in a row for the node, SIGNER\_TRIES (4) in a row for the signer. Logged once per outage. | system (string), failed\_calls (integer), first\_failed\_at (string), error\_type (string), error\_message (string), http\_status (integer, optional) | Page | env=prod: count of this event &gt;= 1, with no custody\_relay.dependency.available for the same system in the 2 minutes after it. | Check that the system named in system is up and can be reached from the Charleston cluster. HTTP 401 or 403 from the signer means its token: compare the vault with the signer. Afterwards replay what is in custody\_relay.handoff.failed. |
| custody\_relay.dependency.available | INFO | ops | The system has answered again after dependency.unavailable. For the signer that is at the next handoff. | system (string), failed\_calls (integer), outage\_ms (integer) | None |   |   |
| custody\_relay.chain.stalled | ERROR | ops | The health check sees no new block for STALL\_AFTER (20 s in production). Logged once per stall; chain\_stalled on the heartbeat stays true while it lasts. | block\_number (integer), block\_age\_s (integer), last\_block\_at (string) | Page | env=prod: count of this event &gt;= 1 over the last 5 minutes. | Check the QBFT validators: are enough of them up and connected to each other? Handoffs are pending meanwhile and confirm by themselves if blocks come back before MAX\_SWEEPS runs out. |
| custody\_relay.chain.resumed | INFO | ops | The health check sees new blocks again. | block\_number (integer), outage\_ms (integer) | None |   |   |

**Sheet: Field notes**

| Field | Type | Meaning | On events (custody\_relay. left off) |
|---|---|---|---|
| handoff\_ref | string | Handoff reference from the message, the key in the relay and on the contract | service.crashed, handoff.received, handoff.duplicate\_skipped, handoff.submitted, handoff.receipt\_awaited, handoff.pending, handoff.still\_pending, handoff.confirmed, handoff.refused, handoff.invalid, handoff.failed, dependency.call\_failed, dependency.call\_recovered |
| waybill | string | Waybill number from the message | service.crashed, handoff.received, handoff.duplicate\_skipped, handoff.submitted, handoff.receipt\_awaited, handoff.pending, handoff.still\_pending, handoff.confirmed, handoff.refused, handoff.invalid, handoff.failed, dependency.call\_failed, dependency.call\_recovered |
| car\_id | string | Car, always as mark, one space, number (CCHX 30166), so one search finds it | service.crashed, handoff.received, handoff.duplicate\_skipped, handoff.submitted, handoff.receipt\_awaited, handoff.pending, handoff.still\_pending, handoff.confirmed, handoff.refused, handoff.invalid, handoff.failed, dependency.call\_failed, dependency.call\_recovered |
| car\_id\_as\_sent | string | What the message had, only when it differs from car\_id (GNRX5213) | service.crashed, handoff.received, handoff.invalid |
| tx\_hash | string | Transaction hash with 0x, on every record once the signer has taken the transaction | service.crashed, handoff.submitted, handoff.receipt\_awaited, handoff.pending, handoff.still\_pending, handoff.confirmed, handoff.refused, handoff.failed, dependency.call\_failed, dependency.call\_recovered |
| source | string | System the message came from: SAP, EDI or TERMINAL | handoff.received, handoff.confirmed, handoff.refused, handoff.invalid, handoff.failed |
| event\_type | string | INTERCHANGE, PLANT\_RELEASE, PLANT\_RECEIPT, STORAGE\_IN or STORAGE\_OUT | handoff.received, handoff.confirmed, handoff.refused, handoff.invalid, handoff.failed |
| from\_party | string | 4 letter code of the party giving up the car | handoff.received, handoff.confirmed, handoff.refused, handoff.invalid, handoff.failed |
| to\_party | string | 4 letter code of the party taking the car | handoff.received, handoff.confirmed, handoff.refused, handoff.invalid, handoff.failed |
| occurred\_at | string | When the handoff took place according to the message. UTC, whole seconds, ending in Z | handoff.received, handoff.confirmed, handoff.refused, handoff.invalid, handoff.failed |
| message\_bytes | integer | Size of the line in the inbox | handoff.received |
| handoff\_status | string | Status the handoff already had: confirmed or pending | handoff.duplicate\_skipped |
| signer\_attempts | integer | How many times the relay tried the signer for this handoff | handoff.submitted, handoff.pending, handoff.confirmed, handoff.refused, handoff.failed |
| nonce | integer | Nonce the transaction was sent with | handoff.submitted |
| attempt | integer | Number of this try or poll, starting at 1 | handoff.receipt\_awaited, dependency.call\_failed |
| waited\_ms | integer | Time since pickup for a handoff that has no outcome yet | handoff.pending, handoff.still\_pending |
| sweep\_count | integer | How many sweeps have looked for the receipt. Left out if the handoff was never pending | handoff.still\_pending, handoff.confirmed, handoff.refused, handoff.failed |
| duration\_ms | integer | Time from pickup to this outcome. For confirmed, to the moment the relay saw the receipt | handoff.duplicate\_skipped, handoff.confirmed, handoff.refused, handoff.invalid, handoff.failed |
| signer\_ms | integer | Part of duration\_ms spent on the signer, including the pauses between tries | handoff.confirmed, handoff.refused, handoff.failed |
| network\_ms | integer | Part of duration\_ms spent on the node and waiting for the block, including waits between sweeps | handoff.confirmed, handoff.refused, handoff.failed |
| relay\_ms | integer | The rest of duration\_ms: the relay itself. The three parts add up to duration\_ms | handoff.confirmed, handoff.refused, handoff.failed |
| slowest\_part | string | Biggest of the three parts: signer, network or relay | handoff.confirmed, handoff.refused, handoff.failed |
| ledger\_seq | integer | Ledger sequence number from the HandoffRecorded event | handoff.confirmed |
| block\_number | integer | Block the transaction is in. On service and chain events, the newest block | service.heartbeat, handoff.confirmed, handoff.refused, chain.stalled, chain.resumed |
| refused\_at | string | dry\_run (nothing was sent) or block (sent, and refused when the block was made) | handoff.refused |
| contract\_error | string | NotCurrentCustodian, HandoffAlreadyRecorded, OccurredBeforeLast, UnknownParty, CarOnHold, Error (text from the contract), unknown or unreadable | handoff.refused |
| reason\_text | string | The reason in words, for support | handoff.refused, handoff.invalid, handoff.failed |
| revert\_selector | string | First 4 bytes of the revert data, with 0x | handoff.refused |
| current\_custodian | string | Party the ledger has the car with. Only for NotCurrentCustodian | handoff.refused |
| last\_occurred\_at | string | Time of the last handoff the ledger has for the car, UTC. Only for OccurredBeforeLast | handoff.refused |
| unknown\_party | string | Party code the contract does not know. Only for UnknownParty | handoff.refused |
| unknown\_party\_field | string | Field that code was in: from\_party or to\_party. Only for UnknownParty | handoff.refused |
| hold\_code | integer | 1 inspection, 2 customer dispute, 3 regulatory. Only for CarOnHold | handoff.refused |
| hold\_name | string | Hold code in words. Only for CarOnHold | handoff.refused |
| contract\_message | string | Text the contract gave, cleaned. Only for Error | handoff.refused |
| failed\_field | string | Field that broke the rule, or message for the line as a whole | handoff.invalid |
| failed\_rule | string | missing, format, not\_known, not\_text, not\_ascii, too\_long, out\_of\_range, not\_json, not\_object or not\_readable | handoff.invalid |
| dead\_letter\_reason | string | Reason in the dead letter file: invalid, signer, no receipt or error | handoff.invalid, handoff.failed |
| cause | string | Whose fault: signer, network or relay | handoff.failed |
| error\_type | string | Kind of error | service.crashed, service.warning\_raised, handoff.failed, dependency.call\_failed, dependency.unavailable |
| error\_message | string | What went wrong. Quoted values are taken out | service.crashed, service.warning\_raised, handoff.failed, dependency.call\_failed, dependency.unavailable |
| stack | string | Traceback as one string, line breaks escaped, without error texts | service.crashed, handoff.failed |
| system | string | node (Besu) or signer (Web3signer) | dependency.call\_failed, dependency.call\_recovered, dependency.unavailable, dependency.available |
| operation | string | JSON-RPC method that was called | dependency.call\_failed, dependency.call\_recovered |
| call\_ms | integer | How long the failed call took | dependency.call\_failed |
| http\_status | integer | HTTP status, if the call got that far and failed there | dependency.call\_failed, dependency.unavailable |
| rpc\_error\_code | integer | JSON-RPC error code, if the system answered with an error. -32001 is nonce too low | dependency.call\_failed |
| repeats\_held\_back | integer | Same failure since the last record and not logged, because a loop logs it once a minute at most | dependency.call\_failed |
| failed\_calls | integer | Failed calls in a row | dependency.call\_recovered, dependency.unavailable, dependency.available |
| first\_failed\_at | string | First failed call of this outage, UTC | dependency.unavailable |
| outage\_ms | integer | How long the fault lasted, as far as the relay could see | dependency.call\_recovered, dependency.available, chain.resumed |
| block\_age\_s | integer | Age of the newest block | service.heartbeat, chain.stalled |
| last\_block\_at | string | Time of the newest block, UTC | chain.stalled |
| uptime\_s | integer | Time since the relay started | service.heartbeat, service.stopped |
| node\_available | boolean | False from dependency.unavailable for the node until dependency.available | service.heartbeat |
| signer\_available | boolean | The same for the signer. Left out until the first signer call after a start | service.heartbeat |
| chain\_stalled | boolean | True from chain.stalled until chain.resumed | service.heartbeat |
| last\_received\_at | string | Last message pickup since the start, UTC | service.heartbeat |
| received\_count | integer | Messages picked up since the previous heartbeat | service.heartbeat |

… (28 more rows in the original file)
