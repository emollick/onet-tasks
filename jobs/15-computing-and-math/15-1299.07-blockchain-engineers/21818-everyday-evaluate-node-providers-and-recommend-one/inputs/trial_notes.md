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
