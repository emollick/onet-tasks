# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RTL-TP-042\_R4.2\_test\_plan.docx

[Open the file](inputs/RTL-TP-042_R4.2_test_plan.docx) · Word document, 41 KB

Twelve Mile Bayou Water Services, LLC

**Staging Test Plan: Node Build R4.2**

Run Ticket Ledger (RTL) \| Plan RTL-TP-042, rev 2 \| October 5, 2026

#### 1. Why we are testing

The Run Ticket Ledger records every produced-water load from lease tank to disposal well: the driver creates the ticket, the operator accepts it, and the disposal side settles it. Build R4.2 goes to production on Saturday, October 24, 2026. On November 2 two new operator members, Sligo Ridge Operating and Bodcau Energy Partners, start sending tickets. This plan covers the staging tests that must be finished and reported before the cut-over.

What changes in R4.2:

- Hyperledger Besu 25.7.0 to 25.11.0 on all six nodes.

- RunTicket contract v3.0 to v3.1. createTicket now also stores the meter ID, seal number and gauge photo hash. acceptTicket and settleTicket are unchanged.

- New nginx configuration in front of both RPC nodes (TLS 1.2 and 1.3 only, per-client rate limit).

#### 2. Staging network

| **Host**         | **Address**        | **Role**                                                                                                              |
|------------------|--------------------|-----------------------------------------------------------------------------------------------------------------------|
| val-01 to val-04 | 10.42.10.11 to .14 | QBFT validators, one each for Twelve Mile Bayou, Cypress Bend Operating, Keatchie Gas Partners and Elm Grove Disposal |
| rpc-01, rpc-02   | 10.42.20.21, .22   | RPC nodes behind nginx; members connect over the partner VPN                                                          |
| mon-01           | 10.42.30.5         | Prometheus and log collection                                                                                         |

| **Network setting**   | **Value (same in production)**                     |
|-----------------------|----------------------------------------------------|
| Consensus             | QBFT, 4 validators, quorum 3, round-robin proposer |
| blockperiodseconds    | 2                                                  |
| requesttimeoutseconds | 4 (doubles with each further round)                |
| Block gas limit       | 9,000,000, fixed                                   |
| Gas price             | 0; accounts and nodes on allowlists                |
| Data volume per node  | 250 GB (1 GB = 1,000 MB)                           |

Staging runs on the same VM sizes as production. The chain data was restored from the September 28 production snapshot.

#### 3. Load profile

One ticket is three transactions: create, accept, settle. Volume with the two new members is forecast at 3,100 tickets a day. The average rate is tiny, but tablets sync in bulk when trucks come back into coverage and operators bulk-accept around 06:00 and 18:00, so we expect short peaks of 10 transactions per second (TPS). The design target is twice that, 20 TPS.

| **Run**            | **Load**                                                                                                  | **Length** |
|--------------------|-----------------------------------------------------------------------------------------------------------|------------|
| L1, L2, L3, L4, L5 | 5, 10, 20, 30 and 40 TPS, fixed rate, create/accept/settle in equal parts                                 | 180 s each |
| Soak               | 10 TPS, followed by an idle hour with no load                                                             | 2 h + 1 h  |
| F1                 | 10 TPS; stop val-03 at 2 min, restart at 7 min                                                            | 10 min     |
| F2                 | 5 TPS; stop val-03 and val-04 at 2 min, restart val-03 at 3.5 min, restart val-04 once blocks are flowing | 10 min     |

#### 4. How the numbers are worked out

- Measured window for L1 to L5: the first 30 s after the first submission are warm-up. Measure the 150 s that follow.

- Committed throughput: OK transactions with a receipt time inside the measured window, divided by 150 s.

- Latency: receipt time minus submit time, over transactions submitted inside the measured window that have a receipt. p95 is the 95th percentile.

- Failure rate: transactions submitted inside the measured window with any status other than OK, divided by all transactions submitted inside it.

- Block interval: difference between consecutive block timestamps.

- Sustainable throughput: the highest load step that meets the limits of P-01, P-02 and P-03 at its own offered rate.

- Heap growth: average heap over the last 30 min of the soak against the average over the first 30 min, node by node.

- Storage: take idle growth per hour from the idle hour on val-01. Take that rate out of the soak growth and divide the rest by the tickets in the soak to get growth per ticket. Project 12 months (365 days) at 3,100 tickets a day plus idle growth, and add it to the val-01 data directory size at the end of testing.

#### 5. Performance and resilience criteria

| **ID** | **Level** | **Criterion**                                                                                                                                                                                            |
|--------|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P-01   | Must      | At 20 TPS, committed throughput is at least 95% of offered load                                                                                                                                          |
| P-02   | Must      | At 20 TPS, p95 latency is 5.0 s or less                                                                                                                                                                  |
| P-03   | Must      | At 20 TPS, failure rate is 0.5% or less                                                                                                                                                                  |
| P-04   | Should    | At 30 TPS, committed throughput is at least 95% of offered load and p95 latency is 8.0 s or less                                                                                                         |
| P-05   | Record    | Sustainable throughput, and what limits it                                                                                                                                                               |
| P-06   | Must      | At 20 TPS, average block interval is between 1.8 and 2.2 s and no interval is over 4 s                                                                                                                   |
| P-07   | Must      | At 20 TPS, average CPU on every node is 60% or less. During the soak, heap growth on every node is 10% or less                                                                                           |
| P-08   | Must      | Projected data directory size in 12 months is 70% or less of the data volume                                                                                                                             |
| R-01   | Must      | F1: with one validator stopped, blocks keep coming, no gap is over 10 s, p95 latency for transactions submitted while it is down is 10 s or less, and every transaction the node accepted gets a receipt |
| R-02   | Must      | F1: the restarted validator is within 2 blocks of the head within 5 min of the start command                                                                                                             |
| R-03   | Should    | F2: with two validators stopped the chain halts, does not fork, and produces its next block within 60 s of the start command that brings the third validator back. No accepted transaction is lost       |

#### 6. Security checks

| **ID** | **Check**                                                                             | **Expected**                                                                     |
|--------|---------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| SEC-01 | Open ports, scanned from the office VLAN and from the partner VPN                     | Only what the table below allows                                                 |
| SEC-02 | API modules and authentication on every RPC listener that is reachable                | ETH, NET, WEB3 only; token required                                              |
| SEC-03 | Token handling: none, expired, bad signature, alg none, read-only token used to write | All refused                                                                      |
| SEC-04 | TLS versions and certificates on both gateways                                        | TLS 1.2 and 1.3 only; at least 45 days left on the certificate                   |
| SEC-05 | Node and account allowlists                                                           | Unlisted node and unlisted account refused                                       |
| SEC-06 | Contract role and state rules, eight misuse cases                                     | All revert; ticket state unchanged                                               |
| SEC-07 | Replayed transaction, wrong chain ID                                                  | Refused                                                                          |
| SEC-08 | Rate and size limits                                                                  | Over 30 requests/s per client answered with 429; oversize batch and body refused |
| SEC-09 | Node key file permissions                                                             | 0600, owned by the besu service account                                          |
| SEC-10 | Retest of findings listed in the R4.1 report                                          | State each as closed or still open, with evidence                                |

| **Port**                   | **Office VLAN**          | **Partner VPN** |
|----------------------------|--------------------------|-----------------|
| 443 on rpc-01, rpc-02      | Allowed                  | Allowed         |
| 9545 (metrics)             | Not allowed, mon-01 only | Not allowed     |
| Everything else, all hosts | Not allowed              | Not allowed     |

A security check that does not meet its expected result becomes a finding. Rate each finding on this scale:

| **Rating** | **Meaning**                                                                                                         |
|------------|---------------------------------------------------------------------------------------------------------------------|
| Critical   | Someone outside the membership, or a member without the right role, can change ledger data or stop the chain        |
| High       | Unauthenticated access to an administrative function from a network that a member can reach                         |
| Medium     | A control that protects confidentiality or availability is weak, or will lapse within 45 days, but is working today |
| Low        | Departs from the standard and gives no access to data or control by itself                                          |

#### 7. Recommendation rules

| **Recommendation** | **When**                                                                                                                                                                               |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Go                 | Every Must and Should is met and no finding above Low is open                                                                                                                          |
| Go with conditions | Every Must is met, no Critical is open, and each missed Should and each open High or Medium finding can be fixed by configuration or procedure and retested in staging before cut-over |
| No go              | Anything else                                                                                                                                                                          |

#### 8. People

| **Name**                                    | **Part**                                                             |
|---------------------------------------------|----------------------------------------------------------------------|
| Natalie Brown, Platform Engineering Manager | Owns the plan, approves the report                                   |
| Hassan Burke, Infrastructure Engineer       | Runs load, soak and fault tests; owns node and gateway configuration |
| Grace Wang, Security Analyst                | Runs SEC-01 to SEC-09; owns certificates                             |
| Janet Mendoza, Blockchain Engineer          | Analyses results, writes the test report                             |
| Opal Parker, Member Services Director       | Takes the report to the members                                      |

## RTL-TR-041\_R4.1\_test\_report.docx

[Open the file](inputs/RTL-TR-041_R4.1_test_report.docx) · Word document, 87 KB

Twelve Mile Bayou Water Services, LLC

**Staging Test Report: Node Build R4.1**

Run Ticket Ledger (RTL) \| Report RTL-TR-041 \| July 17, 2026

Prepared by Gabriel Peters. Approved by Natalie Brown. For the RTL members and Twelve Mile Bayou platform engineering.

#### 1. Summary and recommendation

**Recommendation: go with conditions.** R4.1 handles twice the expected peak load with transactions confirmed in about two and a half seconds, and it keeps running when one validator is lost. Two medium security findings must be fixed and retested before the July 25 cut-over: a readable key file on val-03 and an outdated TLS version on rpc-01.

| **Area**    | **Result**             | **In plain terms**                                                                           |
|-------------|------------------------|----------------------------------------------------------------------------------------------|
| Performance | 7 of 7 met, 1 recorded | Keeps up with 20 transactions a second, the design target, and with 30. It slows down at 40. |
| Resilience  | 2 of 2 met             | Losing one validator slows the ledger but does not stop it or lose tickets.                  |
| Security    | 3 findings             | Two medium, one low. None gives access to ticket data.                                       |

##### Conditions before cut-over

| **\#** | **Condition**                                        | **Owner**    | **Due** |
|--------|------------------------------------------------------|--------------|---------|
| 1      | Set the val-03 key file to 0600 and recheck (S41-01) | Hassan Burke | July 21 |
| 2      | Turn off TLS 1.1 on rpc-01 and rescan (S41-02)       | Hassan Burke | July 21 |

#### 2. What was tested

Besu 25.7.0 with RunTicket contract v3.0 on the six-node staging network, July 14 and 15, 2026, under plan RTL-TP-041. Five load steps from 5 to 40 TPS, a two-hour soak at 10 TPS, one validator stop, and nine security checks. All runs completed on the first attempt. The test with two validators stopped was not part of this plan and is proposed for R4.2.

#### 3. Performance

| **Offered TPS** | **Committed TPS** | **% of offered** | **p50 (s)** | **p95 (s)** | **Failure rate** | **Block fill** |
|-----------------|-------------------|------------------|-------------|-------------|------------------|----------------|
| 5               | 4.98              | 99.6%            | 1.49        | 2.39        | 0.13%            | 13%            |
| 10              | 9.96              | 99.6%            | 1.52        | 2.42        | 0.13%            | 26%            |
| 20              | 19.93             | 99.7%            | 1.58        | 2.50        | 0.17%            | 51%            |
| 30              | 29.89             | 99.6%            | 1.73        | 2.88        | 0.20%            | 77%            |
| 40              | 38.17             | 95.4%            | 5.71        | 9.84        | 0.22%            | 99%            |

(picture)

Sustainable throughput is 30 TPS. At 40 TPS the blocks are full and transactions wait in the pool, while validator CPU stays near 40%. The limit is the block gas limit, not the machines. At 115,900 gas per average transaction, a full 9,000,000 gas block every 2 s carries about 38 to 39 TPS.

| **Contract call** | **Average gas, v3.0** |
|-------------------|-----------------------|
| createTicket      | 158,210               |
| acceptTicket      | 71,250                |
| settleTicket      | 118,300               |

| **ID** | **Level** | **Measured**                                                  | **Result** |
|--------|-----------|---------------------------------------------------------------|------------|
| P-01   | Must      | 99.7% of 20 TPS                                               | Met        |
| P-02   | Must      | p95 2.50 s                                                    | Met        |
| P-03   | Must      | 0.17%                                                         | Met        |
| P-04   | Should    | 99.6% of 30 TPS, p95 2.88 s                                   | Met        |
| P-05   | Record    | 30 TPS, limited by block gas                                  | Recorded   |
| P-06   | Must      | Average 2.01 s, longest 3 s                                   | Met        |
| P-07   | Must      | Highest CPU 40.2% (rpc-01); highest heap growth 3.1% (rpc-01) | Met        |
| P-08   | Must      | 124.9 GB in 12 months, 50% of volume, at 2,400 tickets a day  | Met        |

#### 4. Resilience

| **ID** | **Level** | **Measured**                                                          | **Result** |
|--------|-----------|-----------------------------------------------------------------------|------------|
| R-01   | Must      | Longest gap 7 s, p95 6.2 s while val-02 was down, no transaction lost | Met        |
| R-02   | Must      | val-02 back at the head 45 s after the start command                  | Met        |

With one validator down, every third block needs a second round because its first proposer is missing. The average block interval rose from 2.0 s to 3.3 s.

#### 5. Security

| **Check**             | **Result** | **Note**                                                           |
|-----------------------|------------|--------------------------------------------------------------------|
| SEC-01 Ports          | Finding    | Metrics port open to the office VLAN on val-03 and val-04 (S41-03) |
| SEC-02 RPC modules    | Met        | ETH, NET, WEB3 on both nodes                                       |
| SEC-03 Tokens         | Met        | Five of five refused                                               |
| SEC-04 TLS            | Finding    | TLS 1.1 offered on rpc-01 (S41-02)                                 |
| SEC-05 Allowlists     | Met        | Unlisted node and account refused                                  |
| SEC-06 Contract rules | Met        | Eight of eight reverted                                            |
| SEC-07 Replay         | Met        | Both refused                                                       |
| SEC-08 Limits         | Met        | Batch and body limits work; no rate limit in this build            |
| SEC-09 Key files      | Finding    | val-03 key file is 0644 (S41-01)                                   |

#### 6. Findings register

| **ID** | **Rating** | **Finding**                                                         | **Fix**                                 | **Owner**    | **Status July 17**        |
|--------|------------|---------------------------------------------------------------------|-----------------------------------------|--------------|---------------------------|
| S41-01 | Medium     | Node key file on val-03 is readable by every local account (0644)   | chmod 0600, correct the install script  | Hassan Burke | Open, fix before cut-over |
| S41-02 | Medium     | rpc-01 still offers TLS 1.1                                         | Remove from ssl_protocols               | Hassan Burke | Open, fix before cut-over |
| S41-03 | Low        | Metrics port 9545 on val-03 and val-04 answers from the office VLAN | Restrict to mon-01 in the host firewall | Hassan Burke | Open, fix with R4.2       |

#### 7. Files behind this report

RTL-TR-041_results.xlsx holds the calculated results for each load step, the criteria table and the findings register.

## blocks.csv

[Open the file](inputs/blocks.csv) · CSV table, 101 KB

| number | timestamp | proposer | round | tx\_count | gas\_used | gas\_limit |
|---|---|---|---|---|---|---|
| 6418237 | 1791917940 | val-04 | 0 | 0 | 0 | 9000000 |
| 6418238 | 1791917942 | val-01 | 0 | 0 | 0 | 9000000 |
| 6418239 | 1791917944 | val-02 | 0 | 0 | 0 | 9000000 |
| 6418240 | 1791917946 | val-03 | 0 | 0 | 0 | 9000000 |
| 6418241 | 1791917948 | val-04 | 0 | 0 | 0 | 9000000 |
| 6418242 | 1791917950 | val-01 | 0 | 0 | 0 | 9000000 |
| 6418243 | 1791917952 | val-02 | 0 | 0 | 0 | 9000000 |
| 6418244 | 1791917954 | val-03 | 0 | 0 | 0 | 9000000 |
| 6418245 | 1791917956 | val-04 | 0 | 0 | 0 | 9000000 |
| 6418246 | 1791917958 | val-01 | 0 | 0 | 0 | 9000000 |
| 6418247 | 1791917960 | val-02 | 0 | 0 | 0 | 9000000 |
| 6418248 | 1791917962 | val-03 | 0 | 0 | 0 | 9000000 |
| 6418249 | 1791917964 | val-04 | 0 | 0 | 0 | 9000000 |
| 6418250 | 1791917966 | val-01 | 0 | 0 | 0 | 9000000 |
| 6418251 | 1791917968 | val-02 | 0 | 0 | 0 | 9000000 |
| 6418252 | 1791917970 | val-03 | 0 | 0 | 0 | 9000000 |
| 6418253 | 1791917972 | val-04 | 0 | 0 | 0 | 9000000 |
| 6418254 | 1791917974 | val-01 | 0 | 0 | 0 | 9000000 |
| 6418255 | 1791917976 | val-02 | 0 | 0 | 0 | 9000000 |
| 6418256 | 1791917978 | val-03 | 0 | 0 | 0 | 9000000 |
| 6418257 | 1791917980 | val-04 | 0 | 0 | 0 | 9000000 |
| 6418258 | 1791917982 | val-01 | 0 | 0 | 0 | 9000000 |
| 6418259 | 1791917984 | val-02 | 0 | 0 | 0 | 9000000 |
| 6418260 | 1791917986 | val-03 | 0 | 0 | 0 | 9000000 |
| 6418261 | 1791917988 | val-04 | 0 | 0 | 0 | 9000000 |
| 6418262 | 1791917990 | val-01 | 0 | 0 | 0 | 9000000 |
| 6418263 | 1791917992 | val-02 | 0 | 0 | 0 | 9000000 |
| 6418264 | 1791917994 | val-03 | 0 | 0 | 0 | 9000000 |
| 6418265 | 1791917996 | val-04 | 0 | 0 | 0 | 9000000 |
| 6418266 | 1791917998 | val-01 | 0 | 0 | 0 | 9000000 |
| 6418267 | 1791918000 | val-02 | 0 | 0 | 0 | 9000000 |
| 6418268 | 1791918002 | val-03 | 0 | 9 | 1722264 | 9000000 |
| 6418269 | 1791918004 | val-04 | 0 | 9 | 1722720 | 9000000 |
| 6418270 | 1791918006 | val-01 | 0 | 10 | 1793430 | 9000000 |
| 6418271 | 1791918008 | val-02 | 0 | 11 | 1404636 | 9000000 |
| 6418272 | 1791918010 | val-03 | 0 | 10 | 1334010 | 9000000 |
| 6418273 | 1791918012 | val-04 | 0 | 9 | 1142058 | 9000000 |
| 6418274 | 1791918014 | val-01 | 0 | 11 | 1332124 | 9000000 |
| 6418275 | 1791918016 | val-02 | 0 | 9 | 1142358 | 9000000 |
| 6418276 | 1791918018 | val-03 | 0 | 11 | 1404576 | 9000000 |
| 6418277 | 1791918020 | val-04 | 0 | 10 | 1261090 | 9000000 |
| 6418278 | 1791918022 | val-01 | 0 | 10 | 1335522 | 9000000 |
| 6418279 | 1791918024 | val-02 | 0 | 9 | 1142946 | 9000000 |
| 6418280 | 1791918026 | val-03 | 0 | 11 | 1332400 | 9000000 |
| 6418281 | 1791918028 | val-04 | 0 | 10 | 1334814 | 9000000 |
| 6418282 | 1791918030 | val-01 | 0 | 9 | 1142046 | 9000000 |
| 6418283 | 1791918032 | val-02 | 0 | 11 | 1332628 | 9000000 |
| 6418284 | 1791918034 | val-03 | 0 | 10 | 1333302 | 9000000 |
| 6418285 | 1791918036 | val-04 | 0 | 9 | 1142430 | 9000000 |
| 6418286 | 1791918038 | val-01 | 0 | 11 | 1333360 | 9000000 |
| 6418287 | 1791918040 | val-02 | 0 | 9 | 1141998 | 9000000 |
| 6418288 | 1791918042 | val-03 | 0 | 10 | 1334706 | 9000000 |
| 6418289 | 1791918044 | val-04 | 0 | 10 | 1213512 | 9000000 |
| 6418290 | 1791918046 | val-01 | 0 | 11 | 1452310 | 9000000 |
| 6418291 | 1791918048 | val-02 | 0 | 9 | 1143246 | 9000000 |
| 6418292 | 1791918050 | val-03 | 0 | 10 | 1213716 | 9000000 |
| 6418293 | 1791918052 | val-04 | 0 | 10 | 1261810 | 9000000 |
| 6418294 | 1791918054 | val-01 | 0 | 10 | 1334226 | 9000000 |
| 6418295 | 1791918056 | val-02 | 0 | 11 | 1332040 | 9000000 |

… (2,307 more rows in the original file)

## node\_metrics.csv

[Open the file](inputs/node_metrics.csv) · CSV table, 437 KB

| time\_utc | node | up | cpu\_pct | heap\_used\_mb | data\_dir\_mb | peers | head\_block | txpool\_pending |
|---|---|---|---|---|---|---|---|---|
| 2026-10-13T18:59:00Z | val-01 | 1 | 8.7 | 1301 | 88412.67 | 5 | 6418236 | 0 |
| 2026-10-13T18:59:00Z | val-02 | 1 | 8.2 | 1008 | 88449.76 | 5 | 6418236 | 0 |
| 2026-10-13T18:59:00Z | val-03 | 1 | 6.6 | 1556 | 88486.87 | 5 | 6418236 | 0 |
| 2026-10-13T18:59:00Z | val-04 | 1 | 7.0 | 1095 | 88523.97 | 5 | 6418236 | 0 |
| 2026-10-13T18:59:00Z | rpc-01 | 1 | 9.3 | 1512 | 91207.35 | 5 | 6418236 | 0 |
| 2026-10-13T18:59:00Z | rpc-02 | 1 | 10.3 | 975 | 91188.95 | 5 | 6418236 | 0 |
| 2026-10-13T18:59:15Z | val-01 | 1 | 8.7 | 1364 | 88412.69 | 5 | 6418244 | 0 |
| 2026-10-13T18:59:15Z | val-02 | 1 | 6.6 | 1047 | 88449.76 | 5 | 6418244 | 0 |
| 2026-10-13T18:59:15Z | val-03 | 1 | 7.1 | 1608 | 88486.87 | 5 | 6418244 | 0 |
| 2026-10-13T18:59:15Z | val-04 | 1 | 7.5 | 1151 | 88523.98 | 5 | 6418244 | 0 |
| 2026-10-13T18:59:15Z | rpc-01 | 1 | 11.1 | 1566 | 91207.37 | 5 | 6418244 | 0 |
| 2026-10-13T18:59:15Z | rpc-02 | 1 | 10.2 | 1019 | 91188.98 | 5 | 6418244 | 0 |
| 2026-10-13T18:59:30Z | val-01 | 1 | 8.6 | 1434 | 88412.68 | 5 | 6418251 | 0 |
| 2026-10-13T18:59:30Z | val-02 | 1 | 8.0 | 1088 | 88449.78 | 5 | 6418251 | 0 |
| 2026-10-13T18:59:30Z | val-03 | 1 | 8.4 | 1676 | 88486.88 | 5 | 6418251 | 0 |
| 2026-10-13T18:59:30Z | val-04 | 1 | 8.2 | 1215 | 88523.97 | 5 | 6418251 | 0 |
| 2026-10-13T18:59:30Z | rpc-01 | 1 | 9.9 | 1619 | 91207.38 | 5 | 6418251 | 0 |
| 2026-10-13T18:59:30Z | rpc-02 | 1 | 9.7 | 1066 | 91189.00 | 5 | 6418251 | 0 |
| 2026-10-13T18:59:45Z | val-01 | 1 | 7.3 | 1492 | 88412.70 | 5 | 6418259 | 0 |
| 2026-10-13T18:59:45Z | val-02 | 1 | 8.3 | 1157 | 88449.82 | 5 | 6418259 | 0 |
| 2026-10-13T18:59:45Z | val-03 | 1 | 7.5 | 1738 | 88486.90 | 5 | 6418259 | 0 |
| 2026-10-13T18:59:45Z | val-04 | 1 | 7.9 | 1281 | 88524.01 | 5 | 6418259 | 0 |
| 2026-10-13T18:59:45Z | rpc-01 | 1 | 10.0 | 1667 | 91207.39 | 5 | 6418259 | 0 |
| 2026-10-13T18:59:45Z | rpc-02 | 1 | 10.1 | 1113 | 91189.01 | 5 | 6418259 | 0 |
| 2026-10-13T19:00:00Z | val-01 | 1 | 8.2 | 1552 | 88412.71 | 5 | 6418266 | 0 |
| 2026-10-13T19:00:00Z | val-02 | 1 | 7.0 | 1218 | 88449.81 | 5 | 6418266 | 0 |
| 2026-10-13T19:00:00Z | val-03 | 1 | 7.0 | 1790 | 88486.94 | 5 | 6418266 | 0 |
| 2026-10-13T19:00:00Z | val-04 | 1 | 6.8 | 1337 | 88524.04 | 5 | 6418266 | 0 |
| 2026-10-13T19:00:00Z | rpc-01 | 1 | 9.5 | 1716 | 91207.44 | 5 | 6418266 | 0 |
| 2026-10-13T19:00:00Z | rpc-02 | 1 | 8.8 | 1156 | 91189.01 | 5 | 6418266 | 0 |
| 2026-10-13T19:00:15Z | val-01 | 1 | 11.6 | 1654 | 88412.91 | 5 | 6418274 | 5 |
| 2026-10-13T19:00:15Z | val-02 | 1 | 11.6 | 1289 | 88450.03 | 5 | 6418274 | 5 |
| 2026-10-13T19:00:15Z | val-03 | 1 | 13.5 | 1899 | 88487.14 | 5 | 6418274 | 5 |
| 2026-10-13T19:00:15Z | val-04 | 1 | 10.8 | 1465 | 88524.23 | 5 | 6418274 | 5 |
| 2026-10-13T19:00:15Z | rpc-01 | 1 | 18.6 | 1817 | 91207.62 | 5 | 6418274 | 5 |
| 2026-10-13T19:00:15Z | rpc-02 | 1 | 17.0 | 1235 | 91189.22 | 5 | 6418274 | 5 |
| 2026-10-13T19:00:30Z | val-01 | 1 | 12.0 | 1781 | 88413.15 | 5 | 6418281 | 9 |
| 2026-10-13T19:00:30Z | val-02 | 1 | 11.8 | 1382 | 88450.23 | 5 | 6418281 | 9 |
| 2026-10-13T19:00:30Z | val-03 | 1 | 13.4 | 2025 | 88487.32 | 5 | 6418281 | 9 |
| 2026-10-13T19:00:30Z | val-04 | 1 | 11.6 | 1568 | 88524.44 | 5 | 6418281 | 9 |
| 2026-10-13T19:00:30Z | rpc-01 | 1 | 18.1 | 1919 | 91207.86 | 5 | 6418281 | 9 |
| 2026-10-13T19:00:30Z | rpc-02 | 1 | 17.4 | 1318 | 91189.49 | 5 | 6418281 | 9 |
| 2026-10-13T19:00:45Z | val-01 | 1 | 12.0 | 1901 | 88413.33 | 5 | 6418289 | 6 |
| 2026-10-13T19:00:45Z | val-02 | 1 | 11.5 | 1508 | 88450.44 | 5 | 6418289 | 6 |
| 2026-10-13T19:00:45Z | val-03 | 1 | 11.9 | 2108 | 88487.53 | 5 | 6418289 | 6 |
| 2026-10-13T19:00:45Z | val-04 | 1 | 12.9 | 1661 | 88524.65 | 5 | 6418289 | 6 |
| 2026-10-13T19:00:45Z | rpc-01 | 1 | 19.2 | 2034 | 91208.06 | 5 | 6418289 | 6 |
| 2026-10-13T19:00:45Z | rpc-02 | 1 | 17.5 | 1407 | 91189.68 | 5 | 6418289 | 6 |
| 2026-10-13T19:01:00Z | val-01 | 1 | 12.5 | 2009 | 88413.55 | 5 | 6418296 | 10 |
| 2026-10-13T19:01:00Z | val-02 | 1 | 11.9 | 1594 | 88450.67 | 5 | 6418296 | 10 |
| 2026-10-13T19:01:00Z | val-03 | 1 | 13.0 | 2199 | 88487.75 | 5 | 6418296 | 10 |
| 2026-10-13T19:01:00Z | val-04 | 1 | 11.4 | 1737 | 88524.87 | 5 | 6418296 | 10 |
| 2026-10-13T19:01:00Z | rpc-01 | 1 | 19.0 | 2118 | 91208.33 | 5 | 6418296 | 10 |
| 2026-10-13T19:01:00Z | rpc-02 | 1 | 17.6 | 1530 | 91189.92 | 5 | 6418296 | 10 |
| 2026-10-13T19:01:15Z | val-01 | 1 | 12.2 | 2130 | 88413.77 | 5 | 6418304 | 6 |
| 2026-10-13T19:01:15Z | val-02 | 1 | 12.2 | 1687 | 88450.87 | 5 | 6418304 | 6 |
| 2026-10-13T19:01:15Z | val-03 | 1 | 12.2 | 2324 | 88487.95 | 5 | 6418304 | 6 |
| 2026-10-13T19:01:15Z | val-04 | 1 | 10.0 | 1817 | 88525.06 | 5 | 6418304 | 6 |
| 2026-10-13T19:01:15Z | rpc-01 | 1 | 17.5 | 2197 | 91208.53 | 5 | 6418304 | 6 |

… (7,159 more rows in the original file)

## rpc-02\_config.toml

[Open the file](inputs/rpc-02_config.toml) · TOML file, 1 KB

```
# /etc/besu/config.toml  -  rpc-02.stg  -  build R4.2
# pulled 2026-10-14 by hburke

data-path="/data/besu"
data-storage-format="BONSAI"
genesis-file="/etc/besu/genesis.json"
node-private-key-file="/etc/besu/keys/nodekey"
sync-mode="FULL"
network-id=420318
min-gas-price=0
logging="INFO"

# p2p
p2p-host="10.42.20.22"
p2p-port=30303
discovery-enabled=false
static-nodes-file="/etc/besu/static-nodes.json"
max-peers=12

# JSON-RPC over HTTP, local only, nginx terminates TLS on 443
rpc-http-enabled=true
rpc-http-host="127.0.0.1"
rpc-http-port=8545
rpc-http-api=["ETH","NET","WEB3"]
rpc-http-authentication-enabled=true
rpc-http-authentication-jwt-public-key-file="/etc/besu/keys/jwt_rs256.pub"
rpc-http-max-batch-size=100
host-allowlist=["*"]

# websocket - ticket map trial, gpeters 2026-08-19
rpc-ws-enabled=true
rpc-ws-host="0.0.0.0"
rpc-ws-port=8546
rpc-ws-api=["ETH","NET","WEB3","TXPOOL","ADMIN"]
rpc-ws-authentication-enabled=false

# metrics
metrics-enabled=true
metrics-host="0.0.0.0"
metrics-port=9545

# permissioning
permissions-nodes-config-file-enabled=true
permissions-nodes-config-file="/etc/besu/permissions_nodes.toml"
permissions-accounts-config-file-enabled=true
permissions-accounts-config-file="/etc/besu/permissions_accounts.toml"
```

## run\_notes\_R4.2.txt

[Open the file](inputs/run_notes_R4.2.txt) · text, 3 KB

```
R4.2 STAGING RUN NOTES                                   Hassan Burke
Plan RTL-TP-042 rev 2
=====================================================================
My times are local (CDT, UTC-5). tx_log is epoch ms, blocks.csv is
epoch seconds, node_metrics is UTC. All hosts on chrony, worst offset
I saw was 4 ms.

Build:   Besu 25.11.0, RunTicket v3.1, nginx gateway config 2026-10
Harness: ledgerload 2.3 on lg-01, sends through both RPC gateways,
         alternating. Receipt timeout 600 s.

TUE OCT 13
 13:40  All six nodes up, 5 peers each, heads match.
 14:00  L1   5 TPS   ok
 14:06  L2  10 TPS   ok
 14:12  L3  20 TPS   ok
 14:18  L4  30 TPS   STOPPED at ~60 s. lg-01 ran out of file handles
                     (EMFILE), nothing to do with the chain. Raised
                     ulimit to 65535 and restarted the harness.
                     Don't use L4.
 14:30  L4R 30 TPS   ok, this is the good one
 14:36  L5  40 TPS   ok, harness kept pace. Pool got deep, took about
                     half a minute to drain after the last send.
 18:00  Soak start, 10 TPS
 20:00  Soak end. Harness totals (didn't keep the per-tx file, 72k rows):
            sent 72,000  ok 71,894  revert 61  rejected 45
            p50 1.55 s   p95 2.46 s   max 3.81 s
            = 24,000 tickets
 20:30  Idle hour start, no load
 21:30  Idle hour end

WED OCT 14
 09:30:00  F1 start, 10 TPS
 09:32:00  systemctl stop besu on val-03
 09:37:00  systemctl start besu on val-03 (process listening 09:37:09)
 09:40:00  F1 load ends
 10:00:00  F2 start, 5 TPS
 10:02:00  stop val-03 and val-04 together. Blocks stop, as they should.
 10:03:30  start val-03 (listening 10:03:39, 4 peers soon after).
           No blocks right away. Left it alone to see what it would do.
 10:05:43  Blocks again. val-03 proposed the first one.
 10:07:30  start val-04 (listening 10:07:39)
 10:10:00  F2 load ends
 10:20     Compared block hashes on all six nodes at 6454184, 6454185,
           6454200 and head. All identical, no fork.
 10:30     Data dirs left as they were. Grace has the network from here.

Column notes
 tx_log.csv        status OK / REVERT (mined, receipt status 0) /
                   REJECTED (node refused it, never accepted, no receipt)
                   / CLIENT_ERR (never left the harness)
 blocks.csv        load session and F1/F2 only. round is read from
                   extraData, 0 = first proposer did it
 node_metrics.csv  15 s scrape. up = 0 and blanks when besu was stopped

Harness REVERTs are mostly settles that landed ahead of their accept,
same as last time.
                                                              - HB
```

## security\_checks\_R4.2.txt

[Open the file](inputs/security_checks_R4.2.txt) · text, 13 KB

```
RTL STAGING - SECURITY CHECK OUTPUT, BUILD R4.2
Plan RTL-TP-042 rev 2, SEC-01 to SEC-09. Run by Grace Wang, Wed 2026-10-14, 13:05 to 16:20 CDT.
Sources: office VLAN = gw-lt07 (10.20.4.37). Partner VPN = test member profile "member-test" (10.60.8.14).
Tokens and keys trimmed. No ratings here, just output.


========================================================================================
SEC-01  PORT SCAN
========================================================================================

--- from office VLAN (10.20.4.37)
$ nmap -Pn -sS -p 22,443,8545,8546,8547,9545,30303 10.42.10.11-14 10.42.20.21-22

Nmap scan report for val-01.stg (10.42.10.11)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   filtered  https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap scan report for val-02.stg (10.42.10.12)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   filtered  https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap scan report for val-03.stg (10.42.10.13)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   filtered  https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  open      metrics
30303/tcp filtered  besu-p2p

Nmap scan report for val-04.stg (10.42.10.14)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   filtered  https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap scan report for rpc-01.stg (10.42.20.21)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   open      https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap scan report for rpc-02.stg (10.42.20.22)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   open      https
8545/tcp  filtered  besu-http-rpc
8546/tcp  open      besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap done: 6 IP addresses (6 hosts up)

--- from partner VPN (10.60.8.14)
$ nmap -Pn -sS -p 22,443,8545,8546,8547,9545,30303 10.42.10.11-14 10.42.20.21-22

Nmap scan report for val-01.stg (10.42.10.11)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   filtered  https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap scan report for val-02.stg (10.42.10.12)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   filtered  https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap scan report for val-03.stg (10.42.10.13)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   filtered  https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap scan report for val-04.stg (10.42.10.14)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   filtered  https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap scan report for rpc-01.stg (10.42.20.21)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   open      https
8545/tcp  filtered  besu-http-rpc
8546/tcp  filtered  besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap scan report for rpc-02.stg (10.42.20.22)
PORT      STATE     SERVICE
22/tcp    filtered  ssh
443/tcp   open      https
8545/tcp  filtered  besu-http-rpc
8546/tcp  open      besu-ws-rpc
8547/tcp  filtered  besu-graphql
9545/tcp  filtered  metrics
30303/tcp filtered  besu-p2p

Nmap done: 6 IP addresses (6 hosts up)

Full range (-p-) from both sources afterwards: no open ports beyond those above.

========================================================================================
SEC-02  RPC MODULES AND AUTHENTICATION
========================================================================================

--- rpc-01, https 443, from partner VPN
$ curl -s https://rpc-01.stg.twelvemilewater.com/ -H "Authorization: Bearer $TOK_RW" -d '{"jsonrpc":"2.0","id":1,"method":"rpc_modules","params":[]}'
{"jsonrpc":"2.0","id":1,"result":{"eth":"1.0","net":"1.0","web3":"1.0"}}
$ (same token) admin_peers
{"jsonrpc":"2.0","id":1,"error":{"code":-32604,"message":"Method not enabled"}}

--- rpc-02, https 443, from partner VPN
$ curl -s https://rpc-02.stg.twelvemilewater.com/ -H "Authorization: Bearer $TOK_RW" -d '{"jsonrpc":"2.0","id":1,"method":"rpc_modules","params":[]}'
{"jsonrpc":"2.0","id":1,"result":{"eth":"1.0","net":"1.0","web3":"1.0"}}
$ (same token) admin_peers
{"jsonrpc":"2.0","id":1,"error":{"code":-32604,"message":"Method not enabled"}}

--- rpc-02, websocket 8546, from partner VPN, NO token
$ websocat ws://10.42.20.22:8546
> {"jsonrpc":"2.0","id":1,"method":"rpc_modules","params":[]}
< {"jsonrpc":"2.0","id":1,"result":{"admin":"1.0","eth":"1.0","net":"1.0","txpool":"1.0","web3":"1.0"}}
> {"jsonrpc":"2.0","id":2,"method":"net_peerCount","params":[]}
< {"jsonrpc":"2.0","id":2,"result":"0x5"}
> {"jsonrpc":"2.0","id":3,"method":"admin_peers","params":[]}
< {"jsonrpc":"2.0","id":3,"result":[ ... 5 entries, enode URLs and internal addresses of val-01..04 and rpc-01 ... ]}
> {"jsonrpc":"2.0","id":4,"method":"admin_removePeer","params":["enode://7be1..c09d@10.42.10.12:30303"]}
< {"jsonrpc":"2.0","id":4,"result":true}
> {"jsonrpc":"2.0","id":5,"method":"net_peerCount","params":[]}
< {"jsonrpc":"2.0","id":5,"result":"0x4"}
> {"jsonrpc":"2.0","id":6,"method":"admin_addPeer","params":["enode://7be1..c09d@10.42.10.12:30303"]}
< {"jsonrpc":"2.0","id":6,"result":true}
> {"jsonrpc":"2.0","id":7,"method":"net_peerCount","params":[]}
< {"jsonrpc":"2.0","id":7,"result":"0x5"}
> {"jsonrpc":"2.0","id":8,"method":"admin_addPeer","params":["enode://d41a..77e2@10.60.8.14:30303"]}      (my laptop, not on the allowlist)
< {"jsonrpc":"2.0","id":8,"error":{"code":-32000,"message":"Cannot add a non-permissioned node as a peer"}}
> {"jsonrpc":"2.0","id":9,"method":"eth_sendRawTransaction","params":["0xf8a9.."]}      (signed by an unlisted account)
< {"jsonrpc":"2.0","id":9,"error":{"code":-32007,"message":"Sender account not authorized to send transactions"}}

val-02 put back as a peer, confirmed with Hassan. Same result from the office VLAN.
rpc-01: 8546 filtered from both sources.

========================================================================================
SEC-03  TOKEN HANDLING  (https 443, both gateways, same result on each)
========================================================================================

no token                         eth_blockNumber          HTTP 401  {"error":{"code":-40100,"message":"Unauthorized"}}
expired token (exp 2026-10-01)   eth_blockNumber          HTTP 401  {"error":{"code":-40100,"message":"Unauthorized"}}
signed with wrong RSA key        eth_blockNumber          HTTP 401  {"error":{"code":-40100,"message":"Unauthorized"}}
alg "none", no signature         eth_blockNumber          HTTP 401  {"error":{"code":-40100,"message":"Unauthorized"}}
read-only token                  eth_sendRawTransaction   HTTP 401  {"error":{"code":-40100,"message":"Unauthorized"}}
control: valid read/write token  eth_blockNumber          HTTP 200

========================================================================================
SEC-04  TLS
========================================================================================

--- rpc-01.stg.twelvemilewater.com:443 (10.42.20.21)      testssl.sh
 SSLv2      not offered (OK)
 SSLv3      not offered (OK)
 TLS 1      not offered
 TLS 1.1    not offered
 TLS 1.2    offered (OK)
 TLS 1.3    offered (OK): final
 Cipher order by server     yes
 Forward secrecy            offered (OK)
 Signature algorithm        SHA256 with RSA, RSA 2048 bits
 Common name                rpc-01.stg.twelvemilewater.com
 Issuer                     Twelve Mile Bayou Internal CA 2
 Chain of trust             OK (internal root loaded)
 Certificate validity       2026-03-03 --> 2027-03-03
 Heartbleed, ROBOT, SWEET32, POODLE    not vulnerable (OK)

--- rpc-02.stg.twelvemilewater.com:443 (10.42.20.22)      testssl.sh
 SSLv2      not offered (OK)
 SSLv3      not offered (OK)
 TLS 1      not offered
 TLS 1.1    not offered
 TLS 1.2    offered (OK)
 TLS 1.3    offered (OK): final
 Cipher order by server     yes
 Forward secrecy            offered (OK)
 Signature algorithm        SHA256 with RSA, RSA 2048 bits
 Common name                rpc-02.stg.twelvemilewater.com
 Issuer                     Twelve Mile Bayou Internal CA 2
 Chain of trust             OK (internal root loaded)
 Certificate validity       2025-11-09 --> 2026-11-09
 Heartbleed, ROBOT, SWEET32, POODLE    not vulnerable (OK)

Production gateways have their own certificates (both renewed 2026-09-15, good to 2027-09-15).
The cut-over reuses the production certificates. The staging pair is what the members' test systems connect to.

========================================================================================
SEC-05  ALLOWLISTS
========================================================================================

unlisted node  -> val-01:30303 (from a host temporarily placed in the validator subnet)
   connection closed by val-01, peer count stays at 5. Disconnect reason: SUBPROTOCOL_TRIGGERED / not permissioned
unlisted node  -> rpc-01:30303
   same, peer count stays at 5
unlisted account, valid token, eth_sendRawTransaction via rpc-01
   {"error":{"code":-32007,"message":"Sender account not authorized to send transactions"}}

========================================================================================
SEC-06  CONTRACT ROLE AND STATE RULES   RunTicket v3.1 at 0x5fC1..9B3e, chain 420318
========================================================================================

#  call                    sent as                 case                                          receipt  reason
1  acceptTicket(884120)    hauler                  hauler accepts own ticket                     0x0      NotOperator
2  acceptTicket(884120)    operator (other lease)  operator accepts a lease that is not theirs   0x0      NotLeaseOperator
3  settleTicket(884120)    disposal                settle before accept                          0x0      TicketNotAccepted
4  settleTicket(884097)    operator                operator settles                              0x0      NotDisposal
5  settleTicket(884071)    disposal                settle the same ticket twice                  0x0      AlreadySettled
6  createTicket(884097,..) hauler                  reuse an existing ticket number               0x0      TicketExists
7  voidTicket(884097)      hauler                  void after accept                             0x0      TicketLocked
8  pause()                 operator                pause without admin role                      0x0      MissingRole
getTicket() before and after each call: state unchanged in all eight.

========================================================================================
SEC-07  REPLAY AND CHAIN ID
========================================================================================

resend a mined raw transaction        {"error":{"code":-32001,"message":"Nonce too low"}}
same call signed for chain ID 420317  {"error":{"code":-32000,"message":"Wrong chainId"}}

========================================================================================
SEC-08  LIMITS  (https 443)
========================================================================================

rate, one client, 100 requests/s for 10 s, 1,000 sent
   rpc-01   HTTP 200: 318   HTTP 429: 682
   rpc-02   HTTP 200: 317   HTTP 429: 683      (limit 30/s, burst 20)
batch of 101 calls (limit 100)        {"error":{"code":-32005,"message":"Number of requests in batch exceeds max batch size"}}   both
8 MB request body                     HTTP 413   both

========================================================================================
SEC-09  KEY FILES      ls -l /etc/besu/keys/nodekey
========================================================================================

val-01   -rw------- 1 besu besu 66 Jan 12  2026 /etc/besu/keys/nodekey
val-02   -rw------- 1 besu besu 66 Jan 12  2026 /etc/besu/keys/nodekey
val-03   -rw------- 1 besu besu 66 Jul 20 10:14 /etc/besu/keys/nodekey
val-04   -rw------- 1 besu besu 66 Jan 12  2026 /etc/besu/keys/nodekey
rpc-01   -rw------- 1 besu besu 66 Jan 13  2026 /etc/besu/keys/nodekey
rpc-02   -rw------- 1 besu besu 66 Jan 13  2026 /etc/besu/keys/nodekey

end of output  - GW
```

## tx\_log.csv

[Open the file](inputs/tx_log.csv) · CSV table, 1.8 MB

| run\_id | seq | tx\_type | submit\_ms | receipt\_ms | block | status | gas\_used | error |
|---|---|---|---|---|---|---|---|---|
| L1 | 1 | create | 1791918000408 | 1791918002474 | 6418268 | OK | 191052 |   |
| L1 | 2 | create | 1791918000531 | 1791918002360 | 6418268 | OK | 191424 |   |
| L1 | 3 | create | 1791918000800 | 1791918002359 | 6418268 | OK | 191472 |   |
| L1 | 4 | create | 1791918000946 | 1791918002441 | 6418268 | OK | 191424 |   |
| L1 | 5 | create | 1791918001124 | 1791918002534 | 6418268 | OK | 191220 |   |
| L1 | 6 | create | 1791918001361 | 1791918002419 | 6418268 | OK | 191736 |   |
| L1 | 7 | create | 1791918001616 | 1791918002383 | 6418268 | OK | 191280 |   |
| L1 | 8 | create | 1791918001753 | 1791918002333 | 6418268 | OK | 191496 |   |
| L1 | 9 | create | 1791918001921 | 1791918002524 | 6418268 | OK | 191160 |   |
| L1 | 10 | create | 1791918002160 | 1791918004322 | 6418269 | OK | 191100 |   |
| L1 | 11 | create | 1791918002386 | 1791918004489 | 6418269 | OK | 191160 |   |
| L1 | 12 | create | 1791918002497 | 1791918004515 | 6418269 | OK | 191244 |   |
| L1 | 13 | create | 1791918002811 | 1791918004547 | 6418269 | OK | 191664 |   |
| L1 | 14 | create | 1791918003021 | 1791918004455 | 6418269 | OK | 191412 |   |
| L1 | 15 | create | 1791918003169 | 1791918004456 | 6418269 | OK | 191700 |   |
| L1 | 16 | create | 1791918003409 | 1791918004462 | 6418269 | OK | 191196 |   |
| L1 | 17 | create | 1791918003483 | 1791918004487 | 6418269 | OK | 191640 |   |
| L1 | 18 | create | 1791918003705 | 1791918004494 | 6418269 | OK | 191604 |   |
| L1 | 19 | create | 1791918003959 | 1791918006527 | 6418270 | OK | 191472 |   |
| L1 | 20 | create | 1791918004222 | 1791918006469 | 6418270 | OK | 191364 |   |
| L1 | 21 | create | 1791918004305 | 1791918006429 | 6418270 | OK | 191220 |   |
| L1 | 22 | create | 1791918004602 | 1791918006531 | 6418270 | OK | 191424 |   |
| L1 | 23 | create | 1791918004751 | 1791918006459 | 6418270 | OK | 191124 |   |
| L1 | 24 | create | 1791918004998 | 1791918006450 | 6418270 | OK | 191388 |   |
| L1 | 25 | create | 1791918005117 | 1791918006522 | 6418270 | OK | 191568 |   |
| L1 | 26 | accept | 1791918005274 | 1791918006560 | 6418270 | OK | 71562 |   |
| L1 | 27 | create | 1791918005478 | 1791918006579 | 6418270 | OK | 191196 |   |
| L1 | 28 | create | 1791918005729 | 1791918006489 | 6418270 | OK | 191112 |   |
| L1 | 29 | accept | 1791918005943 | 1791918008533 | 6418271 | OK | 71358 |   |
| L1 | 30 | create | 1791918006116 | 1791918008482 | 6418271 | OK | 191568 |   |
| L1 | 31 | create | 1791918006285 | 1791918008568 | 6418271 | OK | 191544 |   |
| L1 | 32 | accept | 1791918006580 | 1791918008377 | 6418271 | OK | 70986 |   |
| L1 | 33 | settle | 1791918006681 | 1791918008499 | 6418271 | OK | 117988 |   |
| L1 | 34 | create | 1791918007002 | 1791918008465 | 6418271 | OK | 191052 |   |
| L1 | 35 | accept | 1791918007208 | 1791918008298 | 6418271 | OK | 71094 |   |
| L1 | 36 | settle | 1791918007381 | 1791918008533 | 6418271 | OK | 118588 |   |
| L1 | 37 | create | 1791918007603 | 1791918008429 | 6418271 | OK | 191448 |   |
| L1 | 38 | accept | 1791918007741 | 1791918008485 | 6418271 | OK | 70986 |   |
| L1 | 39 | settle | 1791918007886 | 1791918008332 | 6418271 | OK | 118024 |   |
| L1 | 40 | create | 1791918008214 | 1791918010531 | 6418272 | OK | 191232 |   |
| L1 | 41 | accept | 1791918008383 | 1791918010422 | 6418272 | OK | 70926 |   |
| L1 | 42 | settle | 1791918008614 | 1791918010505 | 6418272 | OK | 118408 |   |
| L1 | 43 | create | 1791918008738 | 1791918010491 | 6418272 | OK | 191700 |   |
| L1 | 44 | accept | 1791918008992 | 1791918010517 | 6418272 | OK | 71466 |   |
| L1 | 45 | settle | 1791918009196 | 1791918010464 | 6418272 | OK | 118432 |   |
| L1 | 46 | create | 1791918009323 | 1791918010483 | 6418272 | OK | 191388 |   |
| L1 | 47 | accept | 1791918009496 | 1791918010550 | 6418272 | OK | 70986 |   |
| L1 | 48 | settle | 1791918009722 | 1791918010365 | 6418272 | OK | 118264 |   |
| L1 | 49 | create | 1791918009905 | 1791918010360 | 6418272 | OK | 191208 |   |
| L1 | 50 | accept | 1791918010087 | 1791918012377 | 6418273 | OK | 71286 |   |
| L1 | 51 | settle | 1791918010378 | 1791918012347 | 6418273 | OK | 118576 |   |
| L1 | 52 | create | 1791918010593 | 1791918012494 | 6418273 | OK | 191196 |   |
| L1 | 53 | accept | 1791918010779 | 1791918012507 | 6418273 | OK | 70926 |   |
| L1 | 54 | settle | 1791918010941 | 1791918012537 | 6418273 | OK | 118000 |   |
| L1 | 55 | create | 1791918011185 | 1791918012563 | 6418273 | OK | 191580 |   |
| L1 | 56 | accept | 1791918011419 | 1791918012347 | 6418273 | OK | 70986 |   |
| L1 | 57 | settle | 1791918011509 | 1791918012563 | 6418273 | OK | 118036 |   |
| L1 | 58 | create | 1791918011671 | 1791918012514 | 6418273 | OK | 191472 |   |
| L1 | 59 | accept | 1791918011949 | 1791918014461 | 6418274 | OK | 71202 |   |

… (29,731 more rows in the original file)
