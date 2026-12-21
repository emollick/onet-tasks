# Receipt event export: notes

Daniel Ryan, 4 Nov 2026

**File:** `receipt_events_chippewa_bend.csv`
**Contract:** `GrainReceipt` v1.3.0 at `0x97c2167F75318727F5cb731d5DFaEBCBCb3851D2`, ERC-721, one token per warehouse receipt. Token ID = receipt number.
**Network:** our permissioned Besu network, QBFT, 5-second blocks. Blocks are final when written, so no reorg handling.
**Range:** contract deployment (Aug 2025) through the morning I pulled it, 4 Nov 2026. Everything this customer has ever done is in here, so state at any date can be rebuilt by replay. Order by `block_number`, then `log_index`.

## Reading it

- The indexer pages overlap by a few rows where it resumes, so some rows appear twice, identical. `tx_hash` + `log_index` is the unique key.
- `block_time_utc` is UTC. The co-op works in Central time.
- `bushels` and `remaining` are integers in hundredths of a bushel.
- Addresses are lower case here and checksummed in the reference workbook.

## Events

| Event | What it means |
|---|---|
| `ReceiptIssued` | New receipt. `issueDate` (yyyymmdd) is the date on the receipt itself. For the 2-3 Sept 2025 go-live load that is the original paper date, so it is earlier than the block. |
| `Transfer` | Standard ERC-721. Also fires from the zero address on issue and to the zero address on cancel. The ones in between are real changes of holder. |
| `ReceiptPledged` / `PledgeReleased` | Lien on / lien off. The holder does not change. A pledged receipt is locked: no transfer, delivery or cancel until released. |
| `PartialDelivery` | Part of the grain loaded out. Receipt stays open for `remaining`. |
| `ReceiptCancelled` | Receipt closed for whatever bushels were left on it. `reason`: 1 = loaded out, 2 = settled (sold to the co-op), 3 = voided and replaced. |
| `FacilityRegistered` / `LenderApproved` | Setup, once, Aug 2025. |

Reason 3 is how the elevator fixes a mistake on a receipt. The void and the replacement are in the same transaction. The replacement gets a new number and keeps the original `issueDate`.

## Check

`contract_state_2026-10-31.json` is what the contract itself reported at the last block of October. A replay should land on it exactly.

## Where it runs

Dennis does month-end on `mrl-ops-01`: Python 3.12 with pandas, openpyxl and jinja2, and Node 22. No outbound internet from that box.
