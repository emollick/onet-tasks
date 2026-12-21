# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_renewal\_quotation\_CV-Q-26-0418.pdf

[Open the file](inputs/Corvane_renewal_quotation_CV-Q-26-0418.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
CORVANE SYSTEMS
Blockchain data infrastructure
CV-Q-26-0418. Confidential to Granary Lot Registry, LLC.
Page 1
Renewal Quotation CV-Q-26-0418
Prepared for: Granary Lot Registry, LLC, 358 West Pierpont Avenue, Salt Lake City, UT 84101
Attention: Carolyn Dubois, Director of Platform
Prepared by: Mark Pierce, Account Manager, m.pierce@corvane-systems.com
Date: 5 May 2026. Prices held until 31 May 2026.
Carolyn, thank you for two years on Corvane. Your usage has outgrown the 900M compute units in the
current order, and the new Base volume is most of it. This quotation moves you to the current Scale plan with
a larger monthly allowance. Nothing changes in your integration: endpoints, keys and allow-lists carry over.
1. Price
Item
Current order CV-OF-21877
Renewal, Scale plan
Monthly fee
$1,090
$1,340
Compute units (CU) included per month
900 million
1,100 million
Overage, per million CU, pro rata
$0.95
$0.85
Archive data
Included
Included
Trace and debug methods
Included
Included
Setup fee
None
None
Term
1 July 2025 to 30 June 2026
1 July 2026 to 30 June 2027
Unused CU do not carry over to the next month. Overage is invoiced monthly in arrears. A 6% discount on
the monthly fee applies if the 12 months are paid in advance. Prices exclude tax.
2. Compute unit weights
Effective 1 July 2026. Each JSON-RPC call in a batch is counted on its own. The same weights apply on
every network, mainnet and testnet, and at any block depth. Calls that fail with a 5xx status are not counted.
Method
CU per call
eth_chainId, net_version
0
eth_blockNumber, eth_feeHistory, eth_gasPrice
10
eth_getTransactionReceipt, eth_getTransactionByHash
15
eth_getBlockByNumber, eth_getBlockByHash
16
eth_estimateGas, eth_getTransactionCount, eth_getBalance
20
eth_call
26
eth_sendRawTransaction
40
eth_getLogs
75
corvane_getContractEvents
150
debug_traceTransaction, debug_traceCall
170
trace_block, trace_replayBlockTransactions
480
eth_subscribe (newHeads, logs), per message delivered
10

--- page 2 of 2 ---
CORVANE SYSTEMS
Blockchain data infrastructure
CV-Q-26-0418. Confidential to Granary Lot Registry, LLC.
Page 2
3. Service description, Scale plan
Area
Provision
Networks
31 mainnets including Ethereum, Base and Polygon PoS. Testnets including Ethereum
Sepolia, Base Sepolia and Polygon Amoy.
Archive state
From genesis on Ethereum, Base and Polygon PoS.
Trace and debug
debug_traceTransaction with callTracer and prestateTracer on Ethereum, Base and Polygon
PoS.
eth_getLogs
Up to 10,000 blocks per call with an address filter, or 10,000 results, whichever comes first.
WebSocket
eth_subscribe for newHeads, logs and newPendingTransactions on all mainnets.
Rate limit
500 requests per second across the account. Bursts above this receive HTTP 429.
Keys
Up to 50 API keys. Per-key method allow-list, origin allow-list and IP allow-list.
Regions
Oregon, Virginia, Frankfurt, Singapore.
Compliance
SOC 2 Type II, security and availability. Period 1 January 2025 to 31 December 2025.
4. Service level and support
Monthly uptime commitment: 99.9%, measured per network. Service credits: 10% of the monthly fee below
99.9%, 25% below 99.0%, 50% below 95.0%. Credits are claimed within 30 days of month end.
Severity
Meaning
Hours
First response
1
Production network unavailable
24x7
15 minutes
2
Degraded service, workaround exists
24x7
2 hours
3
Question or minor fault
Business days
1 business day
5. Renewal and term
Under section 9.2 of Order Form CV-OF-21877, the agreement renews for 12 months on 1 July 2026 at the
Scale plan prices above unless either party gives written notice of non-renewal at least 30 days before the
term ends on 30 June 2026. Notice goes to contracts@corvane-systems.com. Email is sufficient.
The renewal term is 12 months and cannot be ended early for convenience. Either party may terminate for
material breach not cured within 30 days.
To accept this quotation, sign the order form we will send through the portal, or do nothing and the renewal
takes effect on 1 July.
```

## Halyard\_proposal\_HN-2026-137.pdf

[Open the file](inputs/Halyard_proposal_HN-2026-137.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Halyard Node Services
Proposal HN-2026-137
Halyard Node Services, Inc., 2140 Larkmoor Street, Denver, CO 80216
Page 1
Proposal HN-2026-137
To: Granary Lot Registry, LLC, Salt Lake City, Utah, for the attention of Carolyn Dubois
From: Silvia Jenkins, Halyard Node Services, Inc., Denver, Colorado, silvia.jenkins@halyardnodes.com
Date: 6 May 2026. Valid through 5 June 2026.
Halyard runs JSON-RPC infrastructure for 14 networks from our own hardware in two US data centers. We
keep the product narrow: standard Ethereum JSON-RPC, no proprietary methods, one credit table that fits
on half a page.
Plans
Team
Business
Monthly fee
$490
$980
Credits included per month
20 million
50 million
Overage, per million credits, pro rata
$22.00
$14.00
Rate limit, whole account
100 requests/s
300 requests/s
Archive state
Ethereum only
All mainnets
Trace and debug
Not available
Included
Uptime commitment
None
99.95% per month
Support
Business hours, email
24x7, phone and shared channel
API keys
5
Unlimited
We recommend Business for Granary. Team does not cover trace or Polygon archive, and it has no uptime
commitment. There is no setup fee. Annual prepayment takes 10% off the monthly fee. Prices exclude tax.
Credits reset each month and do not roll over.
Credits
Call
Credits
Any standard method not listed below (eth_call, eth_getTransactionReceipt,
eth_getBlockByNumber, eth_blockNumber, eth_chainId, eth_sendRawTransaction,
eth_estimateGas and so on)
1
State read at a block more than 128 behind head (archive): eth_call, eth_getBalance,
eth_getStorageAt, eth_getCode, eth_getProof
2
eth_getLogs
2
debug_traceTransaction, debug_traceCall
10
trace_block, debug_traceBlockByNumber
40
WebSocket message delivered
1
Batched calls are counted one by one. Responses with a 4xx or 5xx status are not charged.

--- page 2 of 2 ---
Halyard Node Services
Proposal HN-2026-137
Halyard Node Services, Inc., 2140 Larkmoor Street, Denver, CO 80216
Page 2
Technical schedule, Business plan
Item
Detail
Mainnets
Ethereum, Base, Polygon PoS, Arbitrum One, OP Mainnet, Avalanche C-Chain, BNB Smart
Chain, Gnosis, Linea, Scroll
Testnets
Ethereum Sepolia, Base Sepolia, Arbitrum Sepolia, OP Sepolia
Archive
Full state from genesis on every mainnet listed
Debug
debug_traceTransaction and debug_traceCall with callTracer, prestateTracer and custom tracers,
on Ethereum, Base, Polygon PoS and Arbitrum One
eth_getLogs
Up to 5,000 blocks per call. Address filter required above 500 blocks
WebSocket
eth_subscribe for newHeads and logs on every mainnet. Idle sockets close after 10 minutes
without traffic; clients should reconnect and resubscribe
Keys
One key per application. Each key takes a method allow-list and either an origin or an IP
allow-list
Regions
Hillsboro, Oregon and Ashburn, Virginia. Active-active, automatic failover
Errors
HTTP 429 with Retry-After when over the rate limit
Data handling
Request payload retention as set out in the Halyard privacy policy
Audit
SOC 2 Type II, security and availability. Period 1 October 2024 to 30 September 2025. The next
report is due in December 2026
Service level
99.95% uptime per calendar month, measured per network at our edge. Credits are applied automatically:
10% of the monthly fee below 99.95%, 30% below 99.5%, 100% below 98%.
Severity 1 (a network is down or returning wrong data): first response within 30 minutes, 24x7. Severity 2: 4
hours, 24x7. Severity 3: next business day.
Commercial terms
Initial term 12 months from 1 July 2026. Granary may end the agreement for convenience at any time on 60
days’ written notice, with no fee. After the initial term the agreement continues month to month.
Reference customers are available on request. To proceed, countersign this proposal and return it to the
address above. Keys are issued within two business days.
Silvia Jenkins
Director of Accounts, Halyard Node Services, Inc.
```

## PLT-EB-07\_node\_provider\_evaluation\_basis\_v1.2.docx

[Open the file](inputs/PLT-EB-07_node_provider_evaluation_basis_v1.2.docx) · Word document, 41 KB

| **Document** | **Version** | **Owner**                            | **Approved** |
|--------------|-------------|--------------------------------------|--------------|
| PLT-EB-07    | 1.2         | Carolyn Dubois, Director of Platform | 4 May 2026   |

#### 1. What the node provider does for us

Granary records the lot number and certificate-of-analysis hash for supplement and botanical lots, and serves the public check behind the QR code on the bottle. We do not run our own nodes. Every contract read, anchor transaction and log poll goes through one JSON-RPC provider. The provider is therefore in the path of every QR check.

| **Contract**   | **Network (chain ID)** | **Deployed** | **Deployment block** | **Use**                                                                    |
|----------------|------------------------|--------------|----------------------|----------------------------------------------------------------------------|
| LotRegistry v1 | Polygon PoS (137)      | 22 Sep 2023  | 47,912,338           | Closed to new lots Oct 2025. Still read: lots stay verifiable for 7 years. |
| RootCheckpoint | Ethereum (1)           | 25 Sep 2023  | 18,214,902           | One root posted per day.                                                   |
| LotRegistry v2 | Base (8453)            | 6 Oct 2025   | 36,489,126           | All new lots.                                                              |

The audit-export service reads contract state as it stood at the block where a lot was anchored, so a customer or the FDA can see what the record said on that day.

#### 2. Workload

Request counts by month, network, API key and method are in the usage export for February to April 2026. Counts are individual JSON-RPC calls with batches already unpacked. A WebSocket newHeads entry is one message received. Highest one-second rate seen on each network in that period, with batches unpacked:

| **Network**                         | **Peak requests per second** |
|-------------------------------------|------------------------------|
| Base                                | 58                           |
| Polygon PoS                         | 29                           |
| Ethereum                            | 4                            |
| Combined (the three peaks together) | 91                           |

Forecast rules:

- Baseline is the plain average of the three months, line by line, and stands for March 2026.

- One-off backfills are left out of the baseline. Their API keys start with “backfill-”.

- The indexer key polls once per block, so it follows chain block times and not our business. Hold it flat.

- Everything else grows 3% per month, compounded. July 2026 is month 4 from the baseline and June 2027 is month 15.

- Peak rates grow the same 3% per month. Size for June 2027. No further headroom is needed.

#### 3. Mandatory requirements

Each is pass or fail, per vendor, with the source cited. A requirement is met only if the capability is in production when we sign. Roadmap items do not count. A vendor that fails any one of these cannot be recommended.

| **Ref** | **Requirement**                                                                                                              |
|---------|------------------------------------------------------------------------------------------------------------------------------|
| M1      | Mainnets Base, Polygon PoS and Ethereum, and testnets Base Sepolia (84532) and Polygon Amoy (80002), on one account.         |
| M2      | Archive state (eth_call at a historical block) on all three mainnets, back to each contract’s deployment block in section 1. |
| M3      | debug_traceTransaction with callTracer on Base and Polygon PoS.                                                              |
| M4      | eth_getLogs over a range of at least 2,000 blocks per call, with address filter, on Base and Polygon PoS.                    |
| M5      | WebSocket eth_subscribe for newHeads and logs on all three mainnets.                                                         |
| M6      | Rate limit at or above the June 2027 forecast peak on the plan or tier costed.                                               |
| M7      | Uptime commitment of 99.9% or better per calendar month, with service credits.                                               |
| M8      | SOC 2 Type II report with a period ending on or after 1 July 2025.                                                           |
| M9      | 24x7 support with first response to a Severity 1 within 60 minutes.                                                          |
| M10     | Separate API key per application, each with a method allow-list and an origin or IP allow-list.                              |
| M11     | Request payloads kept no longer than 30 days.                                                                                |
| M12     | Served from at least two US regions with automatic failover.                                                                 |

#### 4. Cost basis

- Term is 12 months, 1 July 2026 to 30 June 2027. US dollars, excluding tax.

- Cost each month separately: plan fee, plus add-ons, plus overage on that month’s forecast volume.

- Use the cheapest plan or tier in the vendor’s quotation that meets section 3. Rate tiers are fixed for the term.

- Use monthly billing prices. Mention prepay discounts but do not build them in.

- Add one-time costs: vendor setup fees, and our own migration hours at \$92 per hour loaded.

- Report the first-year total and the recurring 12-month cost (without one-time costs) separately.

- Cost all three vendors, including any that fail section 3. Where one fails, cost it as quoted.

#### 5. Trial measures

From the probe log of 20 to 26 April. Leave out any runs the trial notes put down to our own side. Leave out probes a vendor refused because it does not hold the data; section 3 deals with that. Everything else counts, including vendor incidents.

| **Ref** | **Measure**    | **Definition**                                                                                                           |
|---------|----------------|--------------------------------------------------------------------------------------------------------------------------|
| T1      | Success rate   | Probes with HTTP 200 and no RPC error, as a share of all probes counted, both networks and all probe types.              |
| T2      | p95 latency    | 95th percentile of latency for successful eth_call probes (latest block), Base and Polygon pooled. Excel PERCENTILE.INC. |
| T3      | Head freshness | Share of successful eth_blockNumber probes where vendor_head is no more than 2 blocks behind ref_head.                   |

#### 6. Scoring

Score only the vendors that pass every mandatory requirement. “Lowest” below means lowest among those vendors. Give trial figures for all three.

| **Ref** | **Criterion**             | **Points** | **Rule**                                                                                                                                                      |
|---------|---------------------------|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1      | First-year total cost     | 35         | 35 x lowest cost / vendor’s cost                                                                                                                              |
| C2      | Success rate (T1)         | 25         | 99.9% or better: 25. 99.5% to under 99.9%: 18. 99.0% to under 99.5%: 10. Below 99.0%: 0                                                                       |
| C3      | p95 latency (T2)          | 15         | 15 x lowest p95 / vendor’s p95                                                                                                                                |
| C4      | Head freshness (T3)       | 10         | 99% or better: 10. 97% to under 99%: 6. Below 97%: 2                                                                                                          |
| C5      | Severity 1 first response | 10         | 15 minutes or less: 10. 30 minutes or less: 7. 60 minutes or less: 4                                                                                          |
| C6      | Portability               | 5          | 5 if our code would use no vendor-specific method and we can end the contract for convenience on 60 days’ notice or less. 3 if only one is true. 0 if neither |

The highest score is the presumed recommendation. The evaluator may recommend otherwise, with reasons, among the vendors that pass section 3.

#### Revision history

| **Version** | **Date**    | **Change**                                                       |
|-------------|-------------|------------------------------------------------------------------|
| 1.0         | 12 Jun 2024 | First issue, used for the Corvane selection.                     |
| 1.1         | 3 Nov 2025  | Base added. Peak rates restated.                                 |
| 1.2         | 4 May 2026  | Indexer held flat in forecast. C6 added. Contract table updated. |

## Quillstone\_offer\_QS-004862.pdf

[Open the file](inputs/Quillstone_offer_QS-004862.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
quillstone
Flat-rate RPC
Offer QS-004862, 5 May 2026
Page 1
Flat-Rate RPC: Offer for Granary Lot Registry
Offer no. QS-004862. Issued 5 May 2026 by Arthur Alexander, Quillstone Infrastructure, Austin, Texas
(arthur.alexander@quillstone-infra.com). Open for 30 days.
No compute units and no credits. You choose a request rate per network and pay one price for it. Send as
many requests as you like up to that rate, any method, any size.
Price per network, per month
Tier
Sustained rate
Price
R25
25 requests/s
$140
R50
50 requests/s
$210
R100
100 requests/s
$320
R200
200 requests/s
$560
R500
500 requests/s
$1,150
Add-on
Price
Archive state
$60 per network per month
Trace and debug methods
$40 per network per month
Account setup, one time
$500
Testnets
Included, see FAQ
Requests above the tier receive HTTP 429. Each network has its own tier. WebSocket messages do not
count toward the rate. Tiers and add-ons are fixed for the order term. Prices exclude tax. Monthly billing by
card or ACH.
Coverage
Network
Archive from
Trace
eth_getLogs range
WebSocket newHeads,
logs
Ethereum
Genesis
Yes
3,000 blocks
Yes
Base
Genesis
Yes
3,000 blocks
Yes
Polygon PoS
Block 60,000,000 (1)
Yes
3,000 blocks
Yes
Arbitrum One
Genesis
Yes
10,000 blocks
Yes
Solana
Not offered
n/a
n/a
n/a
(1) Polygon PoS state before block 60,000,000 (mid-2024) is not held. Blocks, transactions, receipts and
logs are available from genesis.
Trace covers debug_traceTransaction and debug_traceBlockByNumber with callTracer and prestateTracer.

--- page 2 of 2 ---
quillstone
Flat-rate RPC
Offer QS-004862, 5 May 2026
Page 2
Service
Topic
Our commitment
Uptime
99.9% per calendar month. Credit of 5% of monthly fees for each full 0.1% below, up to 50%
Support
Severity 1: 24x7, first response within 60 minutes. Other requests: business days, 8 hours
Locations
Dallas, Texas; Hillsboro, Oregon; Ashburn, Virginia. Traffic moves automatically when a site fails
Payload logs
Kept 24 hours
Assurance
SOC 2 Type II, security and availability. Period 1 April 2025 to 31 March 2026
FAQ
Can I raise my tier? Yes, on a new order form. You cannot lower it during a term.
Which testnets do you run? Ethereum Sepolia, Base Sepolia and Polygon Amoy.
Do you have your own API methods? No. Standard JSON-RPC only.
Can I use more than one key? Yes, up to 25 keys on every account.
What is the term? 12 months. You may cancel on 30 days’ notice after month 3. Before that the remaining
fees to month 3 are due.
To order
Tell us the tier and add-ons for each network and we will send an order form the same day. A start date of 1
July 2026 is available if we have a signed form by 19 June. There is no early access before the start date.
```

## rpc\_usage\_2026-02\_2026-04.csv

[Open the file](inputs/rpc_usage_2026-02_2026-04.csv) · CSV table, 8 KB

| month | network | api\_key | method | block\_tag | requests |
|---|---|---|---|---|---|
| 2026-02 | base-mainnet | verify-web | eth\_call | latest | 13649409 |
| 2026-02 | polygon-mainnet | verify-web | eth\_call | latest | 8163078 |
| 2026-02 | ethereum-mainnet | verify-web | eth\_call | latest | 332546 |
| 2026-02 | base-mainnet | verify-web | eth\_getTransactionReceipt |   | 2013201 |
| 2026-02 | polygon-mainnet | verify-web | eth\_getTransactionReceipt |   | 1282737 |
| 2026-02 | ethereum-mainnet | verify-web | eth\_getTransactionReceipt |   | 39089 |
| 2026-02 | base-mainnet | verify-web | eth\_blockNumber |   | 1450422 |
| 2026-02 | polygon-mainnet | verify-web | eth\_blockNumber |   | 1413467 |
| 2026-02 | base-mainnet | verify-web | eth\_chainId |   | 840493 |
| 2026-02 | polygon-mainnet | verify-web | eth\_chainId |   | 513801 |
| 2026-02 | base-mainnet | anchor-svc | eth\_sendRawTransaction |   | 59177 |
| 2026-02 | base-mainnet | anchor-svc | eth\_estimateGas |   | 58943 |
| 2026-02 | base-mainnet | anchor-svc | eth\_getTransactionCount |   | 61976 |
| 2026-02 | base-mainnet | anchor-svc | eth\_feeHistory |   | 122829 |
| 2026-02 | base-mainnet | anchor-svc | eth\_getTransactionReceipt |   | 234618 |
| 2026-02 | ethereum-mainnet | anchor-svc | eth\_sendRawTransaction |   | 28 |
| 2026-02 | ethereum-mainnet | anchor-svc | eth\_estimateGas |   | 28 |
| 2026-02 | ethereum-mainnet | anchor-svc | eth\_getTransactionReceipt |   | 392 |
| 2026-02 | base-mainnet | indexer | eth\_subscribe:newHeads |   | 1209541 |
| 2026-02 | base-mainnet | indexer | eth\_getLogs |   | 1206498 |
| 2026-02 | base-mainnet | indexer | eth\_getBlockByNumber | latest | 1209078 |
| 2026-02 | polygon-mainnet | indexer | eth\_subscribe:newHeads |   | 1151089 |
| 2026-02 | polygon-mainnet | indexer | eth\_getLogs |   | 1151621 |
| 2026-02 | polygon-mainnet | indexer | eth\_getBlockByNumber | latest | 1151259 |
| 2026-02 | ethereum-mainnet | indexer | eth\_subscribe:newHeads |   | 200465 |
| 2026-02 | ethereum-mainnet | indexer | eth\_getLogs |   | 200180 |
| 2026-02 | ethereum-mainnet | indexer | eth\_getBlockByNumber | latest | 200048 |
| 2026-02 | base-mainnet | audit-export | eth\_call | archive | 220927 |
| 2026-02 | polygon-mainnet | audit-export | eth\_call | archive | 606144 |
| 2026-02 | ethereum-mainnet | audit-export | eth\_call | archive | 18829 |
| 2026-02 | base-mainnet | audit-export | debug\_traceTransaction |   | 16771 |
| 2026-02 | polygon-mainnet | audit-export | debug\_traceTransaction |   | 24366 |
| 2026-02 | base-mainnet | audit-export | corvane\_getContractEvents |   | 28320 |
| 2026-02 | polygon-mainnet | audit-export | corvane\_getContractEvents |   | 53617 |
| 2026-02 | base-sepolia | ci | eth\_call | latest | 139553 |
| 2026-02 | base-sepolia | ci | eth\_sendRawTransaction |   | 19105 |
| 2026-02 | base-sepolia | ci | eth\_getTransactionReceipt |   | 62147 |
| 2026-02 | base-sepolia | ci | eth\_getLogs |   | 16410 |
| 2026-02 | polygon-amoy | ci | eth\_call | latest | 78718 |
| 2026-02 | polygon-amoy | ci | eth\_sendRawTransaction |   | 11305 |
| 2026-02 | polygon-amoy | ci | eth\_getTransactionReceipt |   | 33504 |
| 2026-02 | polygon-amoy | ci | eth\_getLogs |   | 9143 |
| 2026-03 | base-mainnet | verify-web | eth\_call | latest | 14057829 |
| 2026-03 | polygon-mainnet | verify-web | eth\_call | latest | 8558144 |
| 2026-03 | ethereum-mainnet | verify-web | eth\_call | latest | 350617 |
| 2026-03 | base-mainnet | verify-web | eth\_getTransactionReceipt |   | 2098859 |
| 2026-03 | polygon-mainnet | verify-web | eth\_getTransactionReceipt |   | 1353136 |
| 2026-03 | ethereum-mainnet | verify-web | eth\_getTransactionReceipt |   | 41163 |
| 2026-03 | base-mainnet | verify-web | eth\_blockNumber |   | 1501939 |
| 2026-03 | polygon-mainnet | verify-web | eth\_blockNumber |   | 1502338 |
| 2026-03 | base-mainnet | verify-web | eth\_chainId |   | 878750 |
| 2026-03 | polygon-mainnet | verify-web | eth\_chainId |   | 538300 |
| 2026-03 | base-mainnet | anchor-svc | eth\_sendRawTransaction |   | 62066 |
| 2026-03 | base-mainnet | anchor-svc | eth\_estimateGas |   | 61932 |
| 2026-03 | base-mainnet | anchor-svc | eth\_getTransactionCount |   | 64466 |
| 2026-03 | base-mainnet | anchor-svc | eth\_feeHistory |   | 128405 |
| 2026-03 | base-mainnet | anchor-svc | eth\_getTransactionReceipt |   | 243051 |
| 2026-03 | ethereum-mainnet | anchor-svc | eth\_sendRawTransaction |   | 31 |
| 2026-03 | ethereum-mainnet | anchor-svc | eth\_estimateGas |   | 31 |

… (70 more rows in the original file)

## trial\_notes.md

[Open the file](inputs/trial_notes.md) · text, 3 KB

# RPC provider trial, 20-26 April 2026

Anthony Garcia, Platform. Last edit 29 Apr 2026.

## Setup

- One probe host in our production VPC, AWS us-west-2 (Oregon). Same place verify-web runs.
- Every 15 minutes, 672 runs (`run_id` 1 to 672). Each run sends 4 probes to each vendor on Base and on Polygon, so 24 rows per run.
- Corvane was probed on our live account with a separate key. Halyard and Quillstone gave us trial keys on the same plan they quoted.
- Ethereum was left out. Volume there is small.

## Probes

| probe | what it sends |
|---|---|
| eth_blockNumber | plain call |
| eth_call | `getLot(bytes32)` on LotRegistry, `latest` |
| eth_getLogs | LotRegistry address, last 2,000 blocks |
| eth_call_archive | same `getLot` call at a fixed old block: 47,950,000 on Polygon, 36,600,000 on Base |

## Columns

- `http_status` 0 means no HTTP response (timeout or connection failure). Our client timeout is 10,000 ms.
- `rpc_error` is the JSON-RPC error code when the body carried one. Can come with HTTP 200.
- `vendor_head` and `ref_head` are filled on eth_blockNumber rows only. `ref_head` is the highest head seen at that moment across the three vendors and two public endpoints.

## What happened

- **22 Apr, 09:00 to 10:15 UTC, runs 229 to 234.** Our NAT gateway was replaced and the probe host had no way out. All three vendors show status 0 with no latency. Ours, not theirs.
- **24 Apr, 14:00 to 16:00 UTC, runs 441 to 449.** Corvane returned 503 on every Polygon probe. Their status page called it a partial outage on Polygon PoS, 13:52 to 16:07 UTC, bad client release rolled back. Production saw it too: QR checks on Polygon lots failed over to the cached answer. Base was fine.
- **Quillstone, Polygon, eth_call_archive.** `-32000` "historical state not available" on every run. I tried later blocks by hand and it answers from 60,000,000 up.
- Scattered timeouts, 502s and `-32005` (rate limited) on all three. Nothing I could pin on us.

## Migration hours, if we move

Looked at what would change in our repos. Corvane is zero, nothing changes.

| item | Halyard | Quillstone |
|---|---|---|
| Endpoints and keys in Secrets Manager and Terraform, three environments | 6 | 6 |
| audit-export: replace `corvane_getContractEvents` and its tests | 16 | 16 |
| indexer: WebSocket reconnect and resubscribe | 6 | 8 |
| indexer: catch-up chunk size (10,000 blocks now) | 3 | 3 |
| Retry and backoff, error code mapping | 4 | 6 |
| Usage dashboards and alerts | 5 | 5 |
| Parallel run, cutover, rollback test | 4 | 4 |
| **Total** | **44** | **48** |

## corvane_getContractEvents

Corvane's own method. One call returns all events for a contract and topic. Nobody else has it. Our index already knows which blocks to ask for, so each call becomes **five** narrow `eth_getLogs` calls on the same network. The audit-export usage of it on any other vendor should be counted that way.

## trial\_probe\_log\_2026-04-20\_26.csv

[Open the file](inputs/trial_probe_log_2026-04-20_26.csv) · CSV table, 1.2 MB

| ts\_utc | run\_id | vendor | network | probe | http\_status | rpc\_error | latency\_ms | vendor\_head | ref\_head |
|---|---|---|---|---|---|---|---|---|---|
| 2026-04-20T00:00:01Z | 1 | corvane | base-mainnet | eth\_blockNumber | 200 |   | 19 | 44926926 | 44926927 |
| 2026-04-20T00:00:01Z | 1 | corvane | base-mainnet | eth\_call | 200 |   | 65 |   |   |
| 2026-04-20T00:00:02Z | 1 | corvane | base-mainnet | eth\_getLogs | 200 |   | 112 |   |   |
| 2026-04-20T00:00:03Z | 1 | corvane | base-mainnet | eth\_call\_archive | 200 |   | 216 |   |   |
| 2026-04-20T00:00:04Z | 1 | corvane | polygon-mainnet | eth\_blockNumber | 200 |   | 34 | 85412209 | 85412209 |
| 2026-04-20T00:00:04Z | 1 | corvane | polygon-mainnet | eth\_call | 200 |   | 45 |   |   |
| 2026-04-20T00:00:05Z | 1 | corvane | polygon-mainnet | eth\_getLogs | 200 |   | 141 |   |   |
| 2026-04-20T00:00:05Z | 1 | corvane | polygon-mainnet | eth\_call\_archive | 200 |   | 45 |   |   |
| 2026-04-20T00:00:07Z | 1 | halyard | base-mainnet | eth\_blockNumber | 200 |   | 42 | 44926928 | 44926930 |
| 2026-04-20T00:00:07Z | 1 | halyard | base-mainnet | eth\_call | 200 |   | 66 |   |   |
| 2026-04-20T00:00:08Z | 1 | halyard | base-mainnet | eth\_getLogs | 200 |   | 186 |   |   |
| 2026-04-20T00:00:09Z | 1 | halyard | base-mainnet | eth\_call\_archive | 200 |   | 97 |   |   |
| 2026-04-20T00:00:10Z | 1 | halyard | polygon-mainnet | eth\_blockNumber | 200 |   | 51 | 85412209 | 85412211 |
| 2026-04-20T00:00:10Z | 1 | halyard | polygon-mainnet | eth\_call | 200 |   | 66 |   |   |
| 2026-04-20T00:00:11Z | 1 | halyard | polygon-mainnet | eth\_getLogs | 200 |   | 210 |   |   |
| 2026-04-20T00:00:11Z | 1 | halyard | polygon-mainnet | eth\_call\_archive | 200 |   | 159 |   |   |
| 2026-04-20T00:00:13Z | 1 | quillstone | base-mainnet | eth\_blockNumber | 200 |   | 60 | 44926933 | 44926933 |
| 2026-04-20T00:00:13Z | 1 | quillstone | base-mainnet | eth\_call | 200 |   | 61 |   |   |
| 2026-04-20T00:00:14Z | 1 | quillstone | base-mainnet | eth\_getLogs | 200 |   | 137 |   |   |
| 2026-04-20T00:00:14Z | 1 | quillstone | base-mainnet | eth\_call\_archive | 200 |   | 60 |   |   |
| 2026-04-20T00:00:16Z | 1 | quillstone | polygon-mainnet | eth\_blockNumber | 200 |   | 50 | 85412214 | 85412214 |
| 2026-04-20T00:00:16Z | 1 | quillstone | polygon-mainnet | eth\_call | 200 |   | 48 |   |   |
| 2026-04-20T00:00:17Z | 1 | quillstone | polygon-mainnet | eth\_getLogs | 200 |   | 129 |   |   |
| 2026-04-20T00:00:17Z | 1 | quillstone | polygon-mainnet | eth\_call\_archive | 200 | -32000 | 53 |   |   |
| 2026-04-20T00:15:01Z | 2 | corvane | base-mainnet | eth\_blockNumber | 200 |   | 34 | 44927377 | 44927377 |
| 2026-04-20T00:15:01Z | 2 | corvane | base-mainnet | eth\_call | 200 |   | 65 |   |   |
| 2026-04-20T00:15:02Z | 2 | corvane | base-mainnet | eth\_getLogs | 200 |   | 99 |   |   |
| 2026-04-20T00:15:02Z | 2 | corvane | base-mainnet | eth\_call\_archive | 200 |   | 85 |   |   |
| 2026-04-20T00:15:04Z | 2 | corvane | polygon-mainnet | eth\_blockNumber | 200 |   | 38 | 85412637 | 85412637 |
| 2026-04-20T00:15:04Z | 2 | corvane | polygon-mainnet | eth\_call | 200 |   | 59 |   |   |
| 2026-04-20T00:15:05Z | 2 | corvane | polygon-mainnet | eth\_getLogs | 200 |   | 205 |   |   |
| 2026-04-20T00:15:05Z | 2 | corvane | polygon-mainnet | eth\_call\_archive | 200 |   | 125 |   |   |
| 2026-04-20T00:15:07Z | 2 | halyard | base-mainnet | eth\_blockNumber | 200 |   | 101 | 44927380 | 44927380 |
| 2026-04-20T00:15:07Z | 2 | halyard | base-mainnet | eth\_call | 200 |   | 37 |   |   |
| 2026-04-20T00:15:08Z | 2 | halyard | base-mainnet | eth\_getLogs | 200 |   | 121 |   |   |
| 2026-04-20T00:15:08Z | 2 | halyard | base-mainnet | eth\_call\_archive | 200 |   | 113 |   |   |
| 2026-04-20T00:15:10Z | 2 | halyard | polygon-mainnet | eth\_blockNumber | 200 |   | 49 | 85412640 | 85412640 |
| 2026-04-20T00:15:10Z | 2 | halyard | polygon-mainnet | eth\_call | 200 |   | 48 |   |   |
| 2026-04-20T00:15:11Z | 2 | halyard | polygon-mainnet | eth\_getLogs | 200 |   | 140 |   |   |
| 2026-04-20T00:15:11Z | 2 | halyard | polygon-mainnet | eth\_call\_archive | 200 |   | 183 |   |   |
| 2026-04-20T00:15:13Z | 2 | quillstone | base-mainnet | eth\_blockNumber | 200 |   | 33 | 44927382 | 44927383 |
| 2026-04-20T00:15:13Z | 2 | quillstone | base-mainnet | eth\_call | 200 |   | 45 |   |   |
| 2026-04-20T00:15:14Z | 2 | quillstone | base-mainnet | eth\_getLogs | 200 |   | 81 |   |   |
| 2026-04-20T00:15:14Z | 2 | quillstone | base-mainnet | eth\_call\_archive | 200 |   | 82 |   |   |
| 2026-04-20T00:15:16Z | 2 | quillstone | polygon-mainnet | eth\_blockNumber | 200 |   | 62 | 85412643 | 85412643 |
| 2026-04-20T00:15:16Z | 2 | quillstone | polygon-mainnet | eth\_call | 200 |   | 58 |   |   |
| 2026-04-20T00:15:17Z | 2 | quillstone | polygon-mainnet | eth\_getLogs | 200 |   | 54 |   |   |
| 2026-04-20T00:15:18Z | 2 | quillstone | polygon-mainnet | eth\_call\_archive | 200 | -32000 | 41 |   |   |
| 2026-04-20T00:30:01Z | 3 | corvane | base-mainnet | eth\_blockNumber | 200 |   | 55 | 44927827 | 44927827 |
| 2026-04-20T00:30:01Z | 3 | corvane | base-mainnet | eth\_call | 200 |   | 34 |   |   |
| 2026-04-20T00:30:02Z | 3 | corvane | base-mainnet | eth\_getLogs | 200 |   | 186 |   |   |
| 2026-04-20T00:30:03Z | 3 | corvane | base-mainnet | eth\_call\_archive | 200 |   | 151 |   |   |
| 2026-04-20T00:30:04Z | 3 | corvane | polygon-mainnet | eth\_blockNumber | 200 |   | 31 | 85413066 | 85413066 |
| 2026-04-20T00:30:04Z | 3 | corvane | polygon-mainnet | eth\_call | 200 |   | 33 |   |   |
| 2026-04-20T00:30:05Z | 3 | corvane | polygon-mainnet | eth\_getLogs | 200 |   | 163 |   |   |
| 2026-04-20T00:30:05Z | 3 | corvane | polygon-mainnet | eth\_call\_archive | 200 |   | 120 |   |   |
| 2026-04-20T00:30:07Z | 3 | halyard | base-mainnet | eth\_blockNumber | 200 |   | 29 | 44927830 | 44927830 |
| 2026-04-20T00:30:07Z | 3 | halyard | base-mainnet | eth\_call | 200 |   | 100 |   |   |
| 2026-04-20T00:30:08Z | 3 | halyard | base-mainnet | eth\_getLogs | 200 |   | 147 |   |   |

… (16,069 more rows in the original file)

## vendor\_clarifications\_log.xlsx

[Open the file](inputs/vendor_clarifications_log.xlsx) · Excel workbook, 7 KB

**Sheet: Clarifications**

| Node provider evaluation: vendor clarifications log (PLT-2291) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Kept by Christina Cruz. Answers copied from vendor email. Last entry 8 May 2026. |   |   |   |   |   |   |   |
| No. | Asked | Vendor | Req. | Question | Answer | Answered by | Answered |
| 1 | 2026-05-05 | Corvane | M1 | Is Polygon Amoy still supported after the testnet consolidation you announced? | Yes. Base Sepolia and Polygon Amoy are both in production and stay on your account. Same CU weights as mainnet. | Mark Pierce | 2026-05-06 |
| 2 | 2026-05-05 | Corvane | M11 | How long do you keep request bodies? | 7 days for debugging, then deleted. Aggregate counts are kept for billing. | Mark Pierce | 2026-05-06 |
| 3 | 2026-05-05 | Corvane | M12 | Which regions would serve us? | Oregon and Virginia, with automatic failover by health check. | Mark Pierce | 2026-05-06 |
| 4 | 2026-05-06 | Corvane | C6 | Can the renewal include termination for convenience? | Not on the Scale plan. The 12-month term is firm. | Mark Pierce | 2026-05-07 |
| 5 | 2026-05-06 | Halyard | M1 | Your network list shows Base Sepolia but not Amoy. Is Amoy available? | Yes, in production since January. The PDF list is out of date. Testnet requests use the same credits as mainnet. | Silvia Jenkins | 2026-05-06 |
| 6 | 2026-05-06 | Halyard | M11 | The proposal points to your privacy policy for payload retention. What is the period? | 14 days. It can be set to 0 on Business by request, no charge. | Silvia Jenkins | 2026-05-07 |
| 7 | 2026-05-06 | Halyard | M2 | Is an eth\_getLogs call on old blocks charged as archive? | No. eth\_getLogs is 2 credits at any depth. Only state reads older than 128 blocks take the archive weight. | Silvia Jenkins | 2026-05-07 |
| 8 | 2026-05-07 | Halyard | Cost | How is a WebSocket message charged? | 1 credit per message delivered. The subscribe call itself is not charged. | Silvia Jenkins | 2026-05-07 |
| 9 | 2026-05-07 | Halyard | Cost | Can we get keys before 1 July so we can run both in parallel? | Yes. Up to 30 days of onboarding on your plan before the start date, no charge. | Silvia Jenkins | 2026-05-08 |
| 10 | 2026-05-06 | Quillstone | M2 | Polygon archive starts at block 60,000,000. Our contract is at 47,912,338. Can you serve that? | Not today. Full Polygon archive is planned for Q4 2026. I cannot put a date in the order form. | Arthur Alexander | 2026-05-07 |
| 11 | 2026-05-06 | Quillstone | M1 | Are testnets extra? | No. Base Sepolia and Amoy are included at 10 requests per second each. | Arthur Alexander | 2026-05-07 |
| 12 | 2026-05-06 | Quillstone | M10 | Can each key have its own method allow-list? | Yes. Method allow-list and IP allow-list per key, up to 25 keys. | Arthur Alexander | 2026-05-07 |
| 13 | 2026-05-07 | Quillstone | Cost | Is the archive add-on on Polygon reduced, given the shorter history? | No, it is \$60 per network regardless of depth. | Arthur Alexander | 2026-05-08 |
| 14 | 2026-05-04 | All three | M8 | Please send your current SOC 2 report under NDA. | All received and read by Dana Franklin, 7 May. All Type II, security and availability, unqualified opinions. Periods match those stated in the proposals. | D. Franklin (internal) | 2026-05-07 |
