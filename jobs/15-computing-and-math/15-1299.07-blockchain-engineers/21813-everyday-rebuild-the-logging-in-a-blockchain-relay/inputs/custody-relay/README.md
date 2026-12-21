# custody-relay

Takes rail car handoff messages and records them on the CustodyLedger contract
on the RailTrace network (Besu, QBFT, 2 s blocks, zero gas price). One instance,
in a container on the Charleston cluster. Image is `python:3.13-slim` and
standard library only; a new package needs an image request, which is about
two weeks, so we don't.

Parties: CCBL Belle Works, CCIN Institute Works, GNRR Gauley & New River
Railroad, OVMD Ohio Valley Midland, PTPL Point Pleasant Liquid Terminal,
MRSL Marmet Rail Services, HWTS Huntington Water Treatment Supply. GNRR and
OVMD also run relays of their own against the same contract.

## What happens to a message

One JSON object per line is appended to the inbox file by the MFT job. For each:

1. Parse and validate. Anything malformed goes to the dead letter file, `invalid`.
2. If the `handoff_ref` is already `confirmed` or `pending`, skip it. The
   railroads resend a lot. A `reverted` or `dead` one may be sent again.
3. Dry run with `eth_estimateGas`. If the contract says no, status `reverted`
   and we stop. The sending party has to fix it and resend, usually under the same ref.
4. Get a nonce, send through Web3signer, retry on failure. If the signer never
   takes it: dead letter, `signer`.
5. Poll for the receipt. Status 1 is `confirmed`, status 0 is `reverted` (Besu
   runs with `--revert-reason-enabled`, so the receipt has `revertReason`).
   QBFT blocks are final, so there are no confirmations to count.
6. No receipt in time: `pending`. The sweep looks again every health interval
   and after `MAX_SWEEPS` gives up: dead letter, `no receipt`.

Anything unexpected: dead letter, `error`. Support replays the dead letter file by hand.

## Message fields

| Field | Notes | Classification |
|---|---|---|
| message_id | Set by SAP and the EDI gateway. The terminal app (source `TERMINAL`) doesn't send one | Internal |
| source | SAP, EDI, TERMINAL | Internal |
| handoff_ref | Unique per handoff, our key and the contract's | Internal |
| waybill, car_id | | Internal |
| event_type, from_party, to_party, occurred_at | | Internal |
| location | 9 digit SPLC of where the car is | Restricted, transport security |
| un_number, load_status, seal_numbers | | Restricted, transport security |
| handler_name, handler_badge, handler_phone | Person who signed for the car | Personal |
| remarks | Free text, people type anything | treat as Personal |

Transaction hashes, block numbers, contract and relay addresses are Internal.
`docHash` on chain is SHA-256 over the message as it arrived, so don't add to or
change the message before `encode()`.

Hold codes on the contract: 1 inspection, 2 customer dispute, 3 regulatory.

## Settings

Environment variables, all with defaults at the top of `relay.py`.

| | Production | |
|---|---|---|
| NODE_URL, SIGNER_URL, SIGNER_TOKEN | from the vault | signer wants a bearer token |
| RELAY_ENV | prod | dev, test or prod |
| RECEIPT_TIMEOUT / RECEIPT_POLL | 30 / 1 | seconds |
| SIGNER_TRIES / SIGNER_BACKOFF | 4 / 2 | backoff doubles |
| HEALTH_EVERY | 60 | health check and sweep |
| STALL_AFTER | 20 | seconds without a new block |
| MAX_SWEEPS | 10 | |

Whatever is written to stdout or stderr is picked up by the cluster's log
collector and lands in Splunk.

## Running it on a laptop

    python devnode.py &
    rm -f state.db deadletter.jsonl
    SIGNER_TOKEN=dev-token RECEIPT_TIMEOUT=2.5 RECEIPT_POLL=0.1 SIGNER_BACKOFF=0.1 \
    HEALTH_EVERY=1 STALL_AFTER=2 MAX_SWEEPS=4 \
    python relay.py --inbox sample_handoffs.jsonl --once

About 20 seconds for the 40 lines. Restart `devnode.py` for each fresh run, it
holds the ledger in memory. The sample is made up in the shape of 8 September's traffic
and includes most of what goes wrong in real life.
