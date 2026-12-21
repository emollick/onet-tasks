# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RTL-TR-042\_R4.2\_test\_report.docx

[Open the file](output/RTL-TR-042_R4.2_test_report.docx) · Word document, 126 KB

Twelve Mile Bayou Water Services, LLC

**Staging Test Report: Node Build R4.2**

Run Ticket Ledger (RTL) \| Report RTL-TR-042 \| October 16, 2026

Prepared by Janet Mendoza. Draft for approval by Natalie Brown. For the RTL members and Twelve Mile Bayou platform engineering.

#### 1. Summary and recommendation

**Recommendation: go with conditions.** R4.2 can go live on October 24 once three things are fixed and retested on the staging (test) network: an unprotected connection, a certificate about to run out, and a slow restart after a double failure. None of them needs a change to the software.

##### Will the ledger cope once Sligo Ridge and Bodcau join?

**Yes.** With both on board we expect 3,100 tickets a day, with short peaks of 10 transactions a second when trucks come back into coverage or operators accept in bulk. (One ticket is three transactions: create, accept, settle.) The ledger kept up at 30 a second, three times that peak, and confirmed 95% of transactions within 3.2 seconds. At 40 a second it fell behind: nothing accepted was lost, but waits reached half a minute. A year of tickets at the new volume leaves storage about half full.

| **Area**    | **Result**             | **In plain terms**                                                                                                                                                                                                                                         |
|-------------|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Performance | 7 of 7 met, 1 recorded | Keeps up with 20 transactions a second, the design target, and with 30. The new build stores more on each ticket, so its top speed is about a tenth lower than the last build’s.                                                                           |
| Resilience  | 2 of 3 met             | Four servers, called validators, agree on every entry. Losing one slows the ledger but does not stop it. Losing two stops it, as designed, and no ticket was lost. Getting going again took over two minutes; the target is one.                           |
| Security    | 3 findings open        | One high, one medium, one low. The high one: anyone on the members’ private network can reach one test gateway without signing in, change which servers it connects to, and probably read the ledger. It gave no way to change tickets or stop the ledger. |

##### Conditions before cut-over

| **\#** | **Condition**                                                                                                                        | **Owner**    | **Due**    |
|--------|--------------------------------------------------------------------------------------------------------------------------------------|--------------|------------|
| 1      | Close the open connection (port 8546) on the rpc-02 gateway and rescan. Confirm it is closed on the production gateways too (S42-01) | Hassan Burke | October 19 |
| 2      | Renew the security certificate on the rpc-02 staging gateway, which runs out November 9 (S42-02)                                     | Grace Wang   | October 21 |
| 3      | Write a restart procedure for losing two validators, and repeat the test: next block within 60 seconds, nothing lost (R-03)          | Hassan Burke | October 21 |

If any of the three is not fixed and passed in staging before the October 24 cut-over, the recommendation becomes no go under the test plan’s rules.

#### 2. What was tested

Besu 25.11.0 with RunTicket contract v3.1 and the new nginx gateway configuration on the six-node staging network, October 13 and 14, 2026, under plan RTL-TP-042 rev 2. Five load steps from 5 to 40 TPS (transactions per second), a two-hour soak at 10 TPS with an idle hour after it, one validator stopped (F1), two validators stopped (F2), and ten security checks. All times are Central (CDT).

The first 30 TPS run (L4) stopped after about a minute because the load generator ran out of file handles. It is not used. The 30 TPS results come from the rerun, L4R. The soak’s per-transaction file was not kept, so its totals come from the run notes: 72,000 sent, 71,894 OK, 61 reverted, 45 rejected, p95 2.46 s.

#### 3. Performance

| **Offered TPS** | **Committed TPS** | **% of offered** | **p50 (s)** | **p95 (s)** | **Failure rate** | **Block fill** |
|-----------------|-------------------|------------------|-------------|-------------|------------------|----------------|
| 5               | 4.98              | 99.6%            | 1.50        | 2.41        | 0.13%            | 14%            |
| 10              | 9.97              | 99.7%            | 1.55        | 2.45        | 0.13%            | 28%            |
| 20              | 19.95             | 99.8%            | 1.61        | 2.52        | 0.23%            | 56%            |
| 30              | 29.93             | 99.8%            | 1.87        | 3.17        | 0.22%            | 88%            |
| 40              | 34.75             | 86.9%            | 18.49       | 28.91       | 0.20%            | 99%            |

p50 and p95 are the waits that 50% and 95% of transactions came in under, from submission to receipt.

(picture: Two charts for R4.1 and R4.2. Committed throughput follows offered load to 30 TPS and levels off near 35 TPS for R4.2. p95 latency stays near 3 s to 30 TPS and rises to 28.9 s at 40 TPS.)

Sustainable throughput is 30 TPS. At 40 TPS the blocks are 99% full, 1,027 transactions queued at the deepest, and the queue took 30 s to clear after the last send. Committed throughput is 86.9% of offered and p95 latency is 28.9 s, so this step misses the P-01 and P-02 limits. Validator CPU averaged 43% at most. The limit is the block gas limit, not the machines. At 127,000 gas per average transaction, a full 9,000,000 gas block every 2 s carries about 35 TPS.

| **Contract call** | **Average gas, v3.0** | **Average gas, v3.1** | **Change** |
|-------------------|-----------------------|-----------------------|------------|
| createTicket      | 158,210               | 191,399               | +21%       |
| acceptTicket      | 71,250                | 71,247                | None       |
| settleTicket      | 118,300               | 118,299               | None       |

| **ID** | **Level** | **Limit**                                                      | **Measured**                                                  | **Result** |
|--------|-----------|----------------------------------------------------------------|---------------------------------------------------------------|------------|
| P-01   | Must      | At 20 TPS, at least 95% committed                              | 99.8% of 20 TPS                                               | Met        |
| P-02   | Must      | At 20 TPS, p95 5.0 s or less                                   | p95 2.52 s                                                    | Met        |
| P-03   | Must      | At 20 TPS, failures 0.5% or less                               | 0.23%                                                         | Met        |
| P-04   | Should    | At 30 TPS, at least 95% committed, p95 8.0 s or less           | 99.8% of 30 TPS, p95 3.17 s                                   | Met        |
| P-05   | Record    | Sustainable throughput and what limits it                      | 30 TPS, limited by block gas                                  | Recorded   |
| P-06   | Must      | At 20 TPS, block interval averages 1.8 to 2.2 s, none over 4 s | Average 2.00 s, longest 2 s                                   | Met        |
| P-07   | Must      | CPU 60% or less at 20 TPS; heap growth 10% or less in the soak | Highest CPU 40.8% (rpc-01); highest heap growth 8.9% (rpc-02) | Met        |
| P-08   | Must      | 70% of the 250 GB volume or less in 12 months                  | 130.4 GB in 12 months, 52% of volume, at 3,100 tickets a day  | Met        |

**Heap.** rpc-02 is close to the 10% limit at 8.9%; every other node is under 5%. Its heap rose through the soak and did not fall back in the idle hour. It passes, but it should be watched after cut-over.

**Storage.** The projection adds 41.7 GB in a year to the 88.8 GB in place at the end of testing. About four-fifths of the growth is empty blocks, which are written whether or not tickets arrive, so ticket volume has little effect.

**Failures.** The few failed transactions at each step were settles that landed ahead of their accept, or sends refused for a used nonce. Both come from the load generator.

#### 4. Resilience

| **ID** | **Level** | **Limit**                                                                                                  | **Measured**                                                                                             | **Result**  |
|--------|-----------|------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|-------------|
| R-01   | Must      | One validator down: no gap over 10 s, p95 10 s or less, every accepted transaction gets a receipt          | Longest gap 7 s, p95 6.2 s while val-03 was down; all 5,997 accepted transactions got a receipt          | Met         |
| R-02   | Must      | Restarted validator within 2 blocks of the head within 5 min                                               | val-03 back at the head 45 s after the start command                                                     | Met         |
| R-03   | Should    | Two validators down: halts, no fork, nothing accepted is lost, next block within 60 s of the start command | Halted, no fork, all 2,996 accepted transactions got a receipt. Next block 133 s after the start command | **Not met** |

**One validator down (F1).** Every third block needs a second round because its first proposer is missing. The average block interval rose from 2.0 s to 3.4 s, and returned to 2.0 s once val-03 was back.

**Two validators down (F2).** val-03 and val-04 were stopped at 10:02:00. The last block before that was at 10:01:58 and the next at 10:05:43. val-03 was given the start command at 10:03:30. Transactions sent during the halt were held and then confirmed; the longest wait was 3 min 46 s. Block hashes matched on all six nodes afterwards.

**Why the restart was slow.** Each failed round doubles the wait before the next (4, 8, 16, 32, 64 s). The running validators had moved on to later rounds while val-03 began again at the first. Its first five rounds add up to 124 s, and 124 s after it was listening (10:03:39) is 10:05:43, when it proposed the next block in round 5. The timing fits exactly, but we have not confirmed it in the node logs. If it is right, a longer outage would mean a longer restart.

**Fix.** When the chain has halted, restart Besu on all available validators together, so that all begin at the first round. No setting changes. A restart can empty a validator’s transaction queue, so the repeat of F2 must show both that the next block comes within 60 s and that no accepted transaction is lost.

#### 5. Security

| **Check**             | **Result**  | **Note**                                                                                                                                                              |
|-----------------------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SEC-01 Ports          | **Finding** | 8546 on rpc-02 open to the office VLAN and the partner VPN (S42-01). 9545 on val-03 open to the office VLAN (S41-03). All else as allowed                             |
| SEC-02 RPC modules    | **Finding** | Port 443 on both gateways: ETH, NET, WEB3, token required. Port 8546 on rpc-02: ADMIN and TXPOOL as well, no token (S42-01)                                           |
| SEC-03 Tokens         | Met         | Five of five refused, on both gateways                                                                                                                                |
| SEC-04 TLS            | **Finding** | TLS 1.2 and 1.3 only on both. rpc-01 certificate good to March 3, 2027. rpc-02 certificate ends November 9, 2026, 26 days after the check; the minimum is 45 (S42-02) |
| SEC-05 Allowlists     | Met         | Unlisted node and account refused                                                                                                                                     |
| SEC-06 Contract rules | Met         | Eight of eight reverted, ticket state unchanged                                                                                                                       |
| SEC-07 Replay         | Met         | Both refused                                                                                                                                                          |
| SEC-08 Limits         | Met         | Rate limit holds: of 1,000 requests at 100/s from one client, 318 (rpc-01) and 317 (rpc-02) were served and the rest got 429. Batch of 101 and 8 MB body refused      |
| SEC-09 Key files      | Met         | 0600, owned by besu, on all six nodes                                                                                                                                 |
| SEC-10 R4.1 findings  | Recorded    | Two closed, one still open (table below)                                                                                                                              |

**S42-01, why it is High and not Critical.** Without a token, a machine on the partner VPN listed rpc-02’s peers and their internal addresses, removed val-02 as a peer and added it back. That is an administrative function open to members, which the plan rates High. It is not Critical because an unlisted node and an unlisted account were still refused, and the peer change affects rpc-02 only: the validators connect to each other directly. The ETH module is on the same port, so ledger reads should also work without a token. Staging holds a copy of production data from September 28, so this matters even though it is a test system.

The port was opened in August for a ticket map trial, after the R4.1 checks. If the trial still needs it, it should run behind nginx with TLS and a token, with ETH, NET and WEB3 only.

**S42-02, what it affects.** Members’ test systems connect to this gateway and would lose a valid certificate on November 9. The production gateways have their own certificates, good to September 15, 2027.

**SEC-08, for members’ engineers.** The limit is new in this build: 30 requests a second per client with a burst of 20. Clients that sync in bulk need to handle a 429 reply by waiting and retrying.

##### SEC-10: findings from the R4.1 report

| **ID** | **R4.1 finding**                                                    | **Now**        | **Evidence**                                                                                                  |
|--------|---------------------------------------------------------------------|----------------|---------------------------------------------------------------------------------------------------------------|
| S41-01 | Node key file on val-03 readable by every local account             | Closed         | SEC-09: val-03 nodekey is now 0600, owned by besu. The install script correction was not part of these checks |
| S41-02 | rpc-01 offers TLS 1.1                                               | Closed         | SEC-04: TLS 1.1 not offered on rpc-01 or rpc-02                                                               |
| S41-03 | Metrics port 9545 on val-03 and val-04 answers from the office VLAN | **Still open** | SEC-01: val-04 now filtered; val-03 still open from the office VLAN. Not reachable from the partner VPN       |

#### 6. Findings register

| **ID** | **Rating** | **Finding**                                                                                                                                         | **Fix**                                                                                                                                | **Owner**    | **Status October 16**            |
|--------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|--------------|----------------------------------|
| S42-01 | High       | The websocket port (8546) on rpc-02 answers from the partner VPN and the office VLAN with no token and no TLS, with the ADMIN and TXPOOL modules on | Set rpc-ws-enabled=false on rpc-02, restart Besu, block 8546 in the host firewall. Check both production gateways for the same setting | Hassan Burke | Open, fix before cut-over        |
| S42-02 | Medium     | The TLS certificate on the rpc-02 staging gateway ends November 9, 2026                                                                             | Issue and install a new certificate                                                                                                    | Grace Wang   | Open, fix before cut-over        |
| S41-03 | Low        | Metrics port 9545 on val-03 answers from the office VLAN (val-04 is fixed)                                                                          | Apply the val-04 firewall rule to val-03: mon-01 only                                                                                  | Hassan Burke | Open since R4.1, fix with S42-01 |

R-03 is a missed criterion, not a security finding, so it has no rating. It is tracked as condition 3. S41-03 is Low and does not hold up the cut-over, but it was due with this build and should be closed in the same firewall change as S42-01.

#### 7. How R4.2 compares with R4.1

At the loads we expect, the two builds perform alike. R4.2 has less room at the top: createTicket now stores the meter ID, seal number and gauge photo hash, which costs 21% more gas, so each block carries fewer transactions. The ceiling falls from 38 to 39 TPS to about 35.

| **Measure**                           | **R4.1**                        | **R4.2**                        | **Change**                            |
|---------------------------------------|---------------------------------|---------------------------------|---------------------------------------|
| Throughput at 20 TPS offered          | 19.93 TPS                       | 19.95 TPS                       | Same                                  |
| p95 latency at 20 TPS                 | 2.50 s                          | 2.52 s                          | Same                                  |
| p95 latency at 30 TPS                 | 2.88 s                          | 3.17 s                          | 0.29 s slower                         |
| Throughput at 40 TPS offered          | 38.17 TPS                       | 34.75 TPS                       | 9% lower                              |
| p95 latency at 40 TPS                 | 9.84 s                          | 28.91 s                         | Three times longer                    |
| Sustainable throughput                | 30 TPS                          | 30 TPS                          | Same                                  |
| Block fill at 20 / 30 TPS             | 51% / 77%                       | 56% / 88%                       | Fuller                                |
| Gas for createTicket                  | 158,210                         | 191,399                         | 21% more                              |
| Failure rate at 20 TPS                | 0.17%                           | 0.23%                           | Both well under 0.5%                  |
| Highest CPU at 20 TPS                 | 40.2% (rpc-01)                  | 40.8% (rpc-01)                  | Same                                  |
| Highest heap growth in the soak       | 3.1% (rpc-01)                   | 8.9% (rpc-02)                   | Higher, inside the 10% limit          |
| Storage in 12 months                  | 124.9 GB at 2,400 tickets a day | 130.4 GB at 3,100 tickets a day | R4.2 at 2,400 a day would be 128.4 GB |
| One validator down: longest gap / p95 | 7 s / 6.2 s                     | 7 s / 6.2 s                     | Same                                  |
| Restarted validator back at the head  | 45 s                            | 45 s                            | Same                                  |
| Two validators down                   | Not tested                      | Next block after 133 s          | New test, not met                     |
| Open findings                         | 2 Medium, 1 Low                 | 1 High, 1 Medium, 1 Low         | 2 of 3 old findings closed, 2 new     |

#### 8. Files behind this report

RTL-TR-042_results.xlsx holds the calculated results for each load step, the criteria table and the findings register, with the resilience, heap and storage workings. Definitions are in section 4 of the plan.

## RTL-TR-042\_results.xlsx

[Open the file](output/RTL-TR-042_results.xlsx) · Excel workbook, 26 KB

**Sheet: Load steps**

| Load steps, R4.2 (plan RTL-TP-042 rev 2, October 13, 2026) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Measured window: the 150 s after a 30 s warm-up. Times are CDT. Blue = measured from the logs or taken from the plan. Black = calculated here. |   |   |   |   |   |   |
| L4 is shown for the record only: the load generator ran out of file handles at about 60 s. L4R replaces it. |   |   |   |   |   |   |
| Measure | L1 | L2 | L3 | L4R | L5 | L4 (not used) |
| Offered load (TPS) | 5 | 10 | 20 | 30 | 40 | 30 |
| First submission | 2026-10-13 14:00 | 2026-10-13 14:06 | 2026-10-13 14:12 | 2026-10-13 14:30 | 2026-10-13 14:36 | 2026-10-13 14:18 |
| Window start | 2026-10-13 14:00 | 2026-10-13 14:06 | 2026-10-13 14:12 | 2026-10-13 14:30 | 2026-10-13 14:36 | 2026-10-13 14:18 |
| Window end | 2026-10-13 14:03 | 2026-10-13 14:09 | 2026-10-13 14:15 | 2026-10-13 14:33 | 2026-10-13 14:39 | 2026-10-13 14:21 |
| Submitted in window | 749 | 1500 | 3000 | 4500 | 6000 | 989 |
| OK | 748 | 1498 | 2993 | 4490 | 5988 | 705 |
| Reverted (settle ahead of accept) | 0 | 0 | 5 | 6 | 10 | 0 |
| Rejected (nonce too low) | 1 | 2 | 2 | 4 | 2 | 4 |
| Client error (never sent) | 0 | 0 | 0 | 0 | 0 | 280 |
| Failure rate | 0.0013 | 0.0013 | 0.0023 | 0.0022 | 0.002 | 0.2872 |
| OK receipts in window | 747 | 1496 | 2993 | 4489 | 5212 | 777 |
| Committed throughput (TPS) | 4.98 | 9.9733 | 19.9533 | 29.9267 | 34.7467 | 5.18 |
| Committed as % of offered | 0.996 | 0.9973 | 0.9977 | 0.9976 | 0.8687 | 0.1727 |
| p50 latency (s) | 1.5005 | 1.5485 | 1.6135 | 1.87 | 18.487 | 1.701 |
| p95 latency (s) | 2.4133 | 2.446 | 2.519 | 3.173 | 28.911 | 2.5754 |
| Longest latency (s) | 2.63 | 2.687 | 2.79 | 4.4 | 30.885 | 2.778 |
| Blocks in window | 75 | 75 | 75 | 72 | 74 | 75 |
| Average block interval (s) | 2 | 2 | 2 | 2.0833 | 2.027 | 2 |
| Longest block interval (s) | 2 | 2 | 2 | 3 | 3 | 2 |
| Average block fill | 0.141 | 0.2818 | 0.5631 | 0.8801 | 0.9941 | 0.1354 |
| Average CPU rpc-01 (%) | 17.58 | 25.09 | 40.84 | 56.36 | 70.49 | 17.26 |
| Average CPU rpc-02 (%) | 17.55 | 24.41 | 39.77 | 54.37 | 68.63 | 16.78 |
| Average CPU val-01 (%) | 11.81 | 16.22 | 25.13 | 34.47 | 41.01 | 12.36 |
| Average CPU val-02 (%) | 12.31 | 16.5 | 25.63 | 33.65 | 41.29 | 12.59 |
| Average CPU val-03 (%) | 12.46 | 16.29 | 25.06 | 32.55 | 42.8 | 12.06 |
| Average CPU val-04 (%) | 12.15 | 16.3 | 24.47 | 34.3 | 42.85 | 11.68 |
| Highest average CPU (%) | 17.58 | 25.09 | 40.84 | 56.36 | 70.49 | 17.26 |
| Deepest transaction pool | 11 | 20 | 41 | 78 | 1027 | 30 |
| Last send to last receipt (s) | 2.4 | 2.2 | 2.2 | 1.4 | 29.5 | 1.1 |
| Meets P-01, P-02 and P-03 limits at its own rate | Yes | Yes | Yes | Yes | No | No |
| Sustainable throughput, P-05 (TPS) | 30 |   |   |   |   |   |
| Capacity from gas (OK transactions, L1, L2, L3, L4R and L5) |   |   |   |   |   |   |
| Contract call | v3.0 (R4.1) | v3.1 (R4.2) | Change | OK calls |   |   |
| createTicket | 158210 | 191399 | 0.2098 | 6585 |   |   |
| acceptTicket | 71250 | 71246.9 | -0 | 6196 |   |   |
| settleTicket | 118300 | 118299 | -0 | 6079 |   |   |
| Average of the three calls | 115920 | 126982 | 0.0954 |   |   |   |
| TPS a full 9,000,000 gas block every 2 s can carry | 38.8199 | 35.4382 | -0.0871 |   |   |   |
| Soak totals, from the run notes (per-transaction file not kept) |   |   |   |   |   |   |
| Sent | OK | Reverted | Rejected | Failure rate | p50 / p95 / max (s) | Tickets |
| 72000 | 71894 | 61 | 45 | 0.0015 | 1.55 / 2.46 / 3.81 | 24000 |

**Sheet: Criteria**

| Criteria and checks, R4.2 |   |   |   |   |   |
|---|---|---|---|---|---|
| Results are worked out in the limit-by-limit table below. Security results are read from the check output of October 14. |   |   |   |   |   |
| ID | Level | Criterion | Measured | Result |   |
| P-01 | Must | At 20 TPS, committed throughput is at least 95% of offered load | 99.8% of 20 TPS | Met |   |
| P-02 | Must | At 20 TPS, p95 latency is 5.0 s or less | p95 2.52 s | Met |   |
| P-03 | Must | At 20 TPS, failure rate is 0.5% or less | 0.23% | Met |   |
| P-04 | Should | At 30 TPS, committed throughput is at least 95% of offered load and p95 latency is 8.0 s or less | 99.8% of 30 TPS, p95 3.17 s | Met |   |
| P-05 | Record | Sustainable throughput, and what limits it | 30 TPS, limited by block gas | Recorded |   |
| P-06 | Must | At 20 TPS, average block interval is between 1.8 and 2.2 s and no interval is over 4 s | Average 2.00 s, longest 2 s | Met |   |
| P-07 | Must | At 20 TPS, average CPU on every node is 60% or less. During the soak, heap growth on every node is 10% or less | Highest CPU 40.8% (rpc-01); highest heap growth 8.9% (rpc-02) | Met |   |
| P-08 | Must | Projected data directory size in 12 months is 70% or less of the data volume | 130.4 GB in 12 months, 52% of volume, at 3,100 tickets a day | Met |   |
| R-01 | Must | F1: with one validator stopped, blocks keep coming, no gap is over 10 s, p95 latency for transactions submitted while it is down is 10 s or less, and every transaction the node accepted gets a receipt | Longest gap 7 s, p95 6.2 s while val-03 was down; all 5,997 accepted transactions got a receipt | Met |   |
| R-02 | Must | F1: the restarted validator is within 2 blocks of the head within 5 min of the start command | val-03 back at the head 45 s after the start command | Met |   |
| R-03 | Should | F2: with two validators stopped the chain halts, does not fork, and produces its next block within 60 s of the start command that brings the third validator back. No accepted transaction is lost | Halted, no fork, all 2,996 accepted transactions got a receipt. Next block 133 s after the start command | Not met |   |
| ID | Check | Expected | Found | Result |   |
| SEC-01 | Ports | Only what the port table in the plan allows | 8546 on rpc-02 open to the office VLAN and the partner VPN (S42-01). 9545 on val-03 open to the office VLAN (S41-03). All else as allowed | Finding |   |
| SEC-02 | RPC modules | ETH, NET, WEB3 only; token required | Port 443 on both gateways: ETH, NET, WEB3, token required. Port 8546 on rpc-02: ADMIN and TXPOOL as well, no token (S42-01) | Finding |   |
| SEC-03 | Tokens | All refused | Five of five refused, on both gateways | Met |   |
| SEC-04 | TLS | TLS 1.2 and 1.3 only; at least 45 days left on the certificate | TLS 1.2 and 1.3 only on both. rpc-01 certificate good to March 3, 2027. rpc-02 certificate ends November 9, 2026, 26 days after the check; the minimum is 45 (S42-02) | Finding |   |
| SEC-05 | Allowlists | Unlisted node and unlisted account refused | Unlisted node and account refused | Met |   |
| SEC-06 | Contract rules | All revert; ticket state unchanged | Eight of eight reverted, ticket state unchanged | Met |   |
| SEC-07 | Replay | Refused | Both refused | Met |   |
| SEC-08 | Limits | Over 30 requests/s per client answered with 429; oversize batch and body refused | Rate limit holds: of 1,000 requests at 100/s from one client, 318 (rpc-01) and 317 (rpc-02) were served and the rest got 429. Batch of 101 and 8 MB body refused | Met |   |
| SEC-09 | Key files | 0600, owned by the besu service account | 0600, owned by besu, on all six nodes | Met |   |
| SEC-10 | R4.1 findings | State each as closed or still open, with evidence | Two closed, one still open: see Findings sheet | Recorded |   |
| Limit by limit |   |   |   |   |   |
| ID | Must be | What is tested | Measured | Limit | Inside? |
| P-01 | At least | Committed, % of offered at 20 TPS | 0.9977 | 0.95 | Yes |
| P-02 | At most | p95 latency at 20 TPS (s) | 2.519 | 5 | Yes |
| P-03 | At most | Failure rate at 20 TPS | 0.0023 | 0.005 | Yes |
| P-04 | At least | Committed, % of offered at 30 TPS | 0.9976 | 0.95 | Yes |
| P-04 | At most | p95 latency at 30 TPS (s) | 3.173 | 8 | Yes |
| P-06 | At least | Average block interval at 20 TPS (s), lower limit | 2 | 1.8 | Yes |
| P-06 | At most | Average block interval at 20 TPS (s), upper limit | 2 | 2.2 | Yes |
| P-06 | At most | Longest block interval at 20 TPS (s) | 2 | 4 | Yes |
| P-07 | At most | Highest average CPU at 20 TPS (%) | 40.84 | 60 | Yes |
| P-07 | At most | Highest heap growth in the soak | 0.0887 | 0.1 | Yes |
| P-08 | At most | Share of the volume in 12 months | 0.5217 | 0.7 | Yes |
| R-01 | At most | F1 longest gap (s) | 7 | 10 | Yes |
| R-01 | At most | F1 p95 latency while down (s) | 6.221 | 10 | Yes |
| R-01 | At most | F1 accepted transactions without a receipt | 0 | 0 | Yes |
| R-02 | At most | F1 start command to back at the head (s) | 45 | 300 | Yes |
| R-03 | At most | F2 start command to next block (s) | 133 | 60 | No |
| R-03 | At most | F2 accepted transactions without a receipt | 0 | 0 | Yes |
| R-03 | At most | F2 chain halted: blocks between stop and restart | 0 | 0 | Yes |
| R-03 | At most | F2 block heights with differing hashes (run notes) | 0 | 0 | Yes |
| Plan section 7: every Must is met, no Critical is open, and R-03, S42-01 and S42-02 can each be fixed by configuration or procedure and retested before October 24. Recommendation: go with conditions. |   |   |   |   |   |

**Sheet: Findings**

| Findings register, October 16, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ratings follow the scale in plan section 6. Due dates are proposed. |   |   |   |   |   |   |   |   |   |
| ID | Rating | Finding | Why this rating | Evidence | Fix | Retest | Owner | Due | Status |
| S42-01 | High | The websocket port (8546) on rpc-02 answers from the partner VPN and the office VLAN with no token and no TLS, with the ADMIN and TXPOOL modules on | Unauthenticated access to an administrative function from a network a member can reach. Not Critical: the node and account allowlists still refused an unlisted node and an unlisted account, and the peer change affects rpc-02 only, not the links between validators. | SEC-01 scan from both sources; SEC-02 admin\_peers, admin\_removePeer and admin\_addPeer all accepted without a token; rpc-02 config.toml, \[websocket\] block | Set rpc-ws-enabled=false on rpc-02, restart Besu, block 8546 in the host firewall. Check both production gateways for the same setting | Rescan 8546 from both sources; confirm 8546 is filtered on both production gateways | Hassan Burke | October 19 | Open, fix before cut-over |
| S42-02 | Medium | The TLS certificate on the rpc-02 staging gateway ends November 9, 2026 | A control that works today but will lapse within 45 days. Staging only: the production certificates run to September 15, 2027. | SEC-04 testssl output: validity 2025-11-09 to 2026-11-09 | Issue and install a new certificate | Rerun SEC-04 on rpc-02; at least 45 days left | Grace Wang | October 21 | Open, fix before cut-over |
| S41-03 | Low | Metrics port 9545 on val-03 answers from the office VLAN (val-04 is fixed) | Departs from the standard; metrics only, no access to ledger data or control. Not reachable from the partner VPN. | SEC-01 scan from the office VLAN | Apply the val-04 firewall rule to val-03: mon-01 only | Rescan 9545 on val-03 from the office VLAN | Hassan Burke | October 19 | Open since R4.1, fix with S42-01 |
| Missed criterion (no rating) |   |   |   |   |   |   |   |   |   |
| ID | Level | What was missed |   | Evidence | Fix | Retest | Owner | Due | Status |
| R-03 | Should | With two validators stopped, the next block came 133 s after the start command; the limit is 60 s |   | Resilience sheet, F2 | Restart procedure: when the chain has halted, restart Besu on all available validators together | Repeat F2: next block within 60 s, no accepted transaction lost | Hassan Burke | October 21 | Open, fix before cut-over |
| R4.1 findings (SEC-10) |   |   |   |   |   |   |   |   |   |
| ID | Rating | R4.1 finding | Evidence, October 14 | Now |   |   |   |   |   |
| S41-01 | Medium | Node key file on val-03 readable by every local account | SEC-09: val-03 nodekey is now 0600, owned by besu. The install script correction was not part of these checks | Closed |   |   |   |   |   |
| S41-02 | Medium | rpc-01 offers TLS 1.1 | SEC-04: TLS 1.1 not offered on rpc-01 or rpc-02 | Closed |   |   |   |   |   |
| S41-03 | Low | Metrics port 9545 on val-03 and val-04 answers from the office VLAN | SEC-01: val-04 now filtered; val-03 still open from the office VLAN. Not reachable from the partner VPN | Still open |   |   |   |   |   |

**Sheet: Resilience**

| Resilience runs F1 and F2 (October 14, 2026) |   |   |
|---|---|---|
| Times are CDT. Blue = measured from the logs or taken from the plan. Black = calculated here. |   |   |
| Node head heights come from a 15 s scrape, so the F1 catch-up time is good to 15 s. |   |   |
| F1: val-03 stopped, 10 TPS |   |   |
| Measure | Value | Source or note |
| Stop command, val-03 | 2026-10-14 09:32 | Run notes |
| Start command, val-03 | 2026-10-14 09:37 | Run notes |
| First scrape with val-03 within 2 blocks of the head | 2026-10-14 09:37 | node\_metrics; 22 behind at 09:37:30, level at 09:37:45 |
| Start command to back at the head (s) | 45 | R-02 limit 300 s |
| Average block interval before the stop (s) | 2 | blocks.csv, 09:30:00 to 09:32:00 |
| Average block interval while down (s) | 3.36 | blocks.csv, 09:32:00 to 09:37:00 |
| Longest gap in the whole run (s) | 7 | blocks.csv, block at 09:35:58. R-01 limit 10 s |
| Blocks while down | 89 |   |
| of which needed a second round | 30 | round column |
| Transactions submitted while down | 3000 | tx\_log |
| p50 latency (s) | 2.29 |   |
| p95 latency (s) | 6.221 | R-01 limit 10 s |
| longest latency (s) | 7.698 |   |
| Submitted, whole run | 6000 |   |
| Rejected by the node | 3 |   |
| Accepted | 5997 |   |
| Accepted with a receipt | 5997 | OK and reverted both have receipts |
| Accepted without a receipt (lost) | 0 | R-01 limit 0 |
| F2: val-03 and val-04 stopped, 5 TPS |   |   |
| Measure | Value | Source or note |
| Stop command, val-03 and val-04 | 2026-10-14 10:02 | Run notes |
| Last block before the halt (6454184) | 2026-10-14 10:01 | blocks.csv |
| Start command, val-03 | 2026-10-14 10:03 | Run notes |
| val-03 listening | 2026-10-14 10:03 | Run notes |
| Next block (6454185, proposed by val-03 in round 5) | 2026-10-14 10:05 | blocks.csv |
| Start command to next block (s) | 133 | R-03 limit 60 s |
| Gap between blocks (s) | 225 |   |
| val-03 listening to next block (s) | 124 |   |
| Round timers 0 to 4 added up (s) | 124 | requesttimeoutseconds 4, doubling. Matches the row above; not confirmed in the node logs |
| Block hashes compared | Identical | Run notes: 6454184, 6454185, 6454200 and head, all six nodes |
| Submitted, whole run | 3000 |   |
| Rejected by the node | 4 |   |
| Accepted | 2996 |   |
| Accepted with a receipt | 2996 |   |
| Accepted without a receipt (lost) | 0 | R-03 limit 0 |
| Longest latency (s) | 225.563 | Submitted at the start of the halt |

**Sheet: Heap and storage**

| Heap growth (P-07) and storage projection (P-08) |   |   |   |
|---|---|---|---|
| Blue = measured from the logs or taken from the plan. Black = calculated here. |   |   |   |
| Average heap during the soak, MB |   |   |   |
| Node | First 30 min (18:00 to 18:30) | Last 30 min (19:30 to 20:00) | Growth |
| rpc-01 | 1857.18 | 1937.93 | 0.0435 |
| rpc-02 | 1894.19 | 2062.12 | 0.0887 |
| val-01 | 1622.38 | 1653.28 | 0.019 |
| val-02 | 1630.22 | 1629.02 | -0.0007 |
| val-03 | 1630.16 | 1651.61 | 0.0132 |
| val-04 | 1637.02 | 1629.92 | -0.0043 |
| Highest growth |   |   | 0.0887 |
| Storage on val-01 |   |   |   |
| Measure | Value | Unit | Source or note |
| Data directory, soak start (Oct 13 18:00) | 88481.1 | MB | node\_metrics |
| Data directory, soak end (Oct 13 20:00) | 88675.8 | MB | node\_metrics |
| Data directory, idle start (Oct 13 20:30) | 88677.7 | MB | node\_metrics |
| Data directory, idle end (Oct 13 21:30) | 88681.5 | MB | node\_metrics |
| Data directory, end of testing (Oct 14 10:12) | 88752.3 | MB | node\_metrics, last scrape |
| Tickets in the soak | 24000 | tickets | Run notes |
| Tickets a day | 3100 | tickets | Plan section 3, with the two new members |
| Data volume | 250000 | MB | Plan section 2, 1 GB = 1,000 MB |
| Idle growth per hour | 3.75 | MB | Overnight check, 21:30 to 09:29: 3.77 MB an hour |
| Soak growth less idle growth | 187.26 | MB |   |
| Growth per ticket | 0.0078 | MB |   |
| 12 months of tickets | 8828.53 | MB |   |
| 12 months of idle growth | 32850 | MB |   |
| Projected data directory in 12 months | 130431 | MB |   |
| Share of the volume | 0.5217 |   | P-08 limit 70% |
| Same projection at 2,400 tickets a day | 128437 | MB | For comparison with R4.1, which used 2,400 |

**Sheet: R4.1 comparison**

| R4.2 against R4.1 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R4.1 figures are from report RTL-TR-041. Blue = measured from the logs or taken from the plan. Black = calculated here. |   |   |   |   |   |   |   |   |   |   |   |   |
| Offered TPS | Committed R4.1 | Committed R4.2 | Change | p50 R4.1 (s) | p50 R4.2 (s) | p95 R4.1 (s) | p95 R4.2 (s) | Change (s) | Failure R4.1 | Failure R4.2 | Block fill R4.1 | Block fill R4.2 |
| 5 | 4.98 | 4.98 | 0 | 1.49 | 1.5005 | 2.39 | 2.4133 | 0.0233 | 0.0013 | 0.0013 | 0.13 | 0.141 |
| 10 | 9.96 | 9.9733 | 0.0013 | 1.52 | 1.5485 | 2.42 | 2.446 | 0.026 | 0.0013 | 0.0013 | 0.26 | 0.2818 |
| 20 | 19.93 | 19.9533 | 0.0012 | 1.58 | 1.6135 | 2.5 | 2.519 | 0.019 | 0.0017 | 0.0023 | 0.51 | 0.5631 |
| 30 | 29.89 | 29.9267 | 0.0012 | 1.73 | 1.87 | 2.88 | 3.173 | 0.293 | 0.002 | 0.0022 | 0.77 | 0.8801 |
| 40 | 38.17 | 34.7467 | -0.0897 | 5.71 | 18.487 | 9.84 | 28.911 | 19.071 | 0.0022 | 0.002 | 0.99 | 0.9941 |
| Measure |   |   | R4.1 |   |   | R4.2 |   |   | Change |   |   |   |
| Sustainable throughput |   |   | 30 TPS |   |   | 30 TPS |   |   | Same |   |   |   |
| Block fill at 20 / 30 TPS |   |   | 51% / 77% |   |   | 56% / 88% |   |   | Fuller |   |   |   |
| Gas for createTicket |   |   | 158,210 |   |   | 191,399 |   |   | 21% more |   |   |   |
| Failure rate at 20 TPS |   |   | 0.17% |   |   | 0.23% |   |   | Both well under 0.5% |   |   |   |
| Highest CPU at 20 TPS |   |   | 40.2% (rpc-01) |   |   | 40.8% (rpc-01) |   |   | Same |   |   |   |
| Highest heap growth in the soak |   |   | 3.1% (rpc-01) |   |   | 8.9% (rpc-02) |   |   | Higher, inside the 10% limit |   |   |   |
| Storage in 12 months |   |   | 124.9 GB at 2,400 tickets a day |   |   | 130.4 GB at 3,100 tickets a day |   |   | R4.2 at 2,400 a day would be 128.4 GB |   |   |   |
| One validator down: longest gap / p95 |   |   | 7 s / 6.2 s |   |   | 7 s / 6.2 s |   |   | Same |   |   |   |
| Restarted validator back at the head |   |   | 45 s |   |   | 45 s |   |   | Same |   |   |   |
| Two validators down |   |   | Not tested |   |   | Next block after 133 s |   |   | New test, not met |   |   |   |
| Open findings |   |   | 2 Medium, 1 Low |   |   | 1 High, 1 Medium, 1 Low |   |   | 2 of 3 old findings closed, 2 new |   |   |   |
