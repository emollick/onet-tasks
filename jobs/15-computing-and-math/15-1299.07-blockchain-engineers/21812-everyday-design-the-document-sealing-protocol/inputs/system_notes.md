# System notes for the sealing protocol

Sanjay Griffin, Dec 9, 2026

## Ledger

- Permissioned Besu, QBFT, 5 nodes: 2 ours, 1 each at Ptarmigan Bay, Sand Island and Caribou Crossing.
- Every node operator can read every transaction and event, forever.
- All writes go through one relayer account of ours, so the sender address says nothing about who filed.
- v1 was plain. One real-shaped v1 event (test data):

```
Registered(
  docHash:       sha256 of the PDF
  shareholderNo: "10472"
  docType:       "TD"
  fileName:      "TSS-26-0141_stock_will.pdf"
)
```

- v2 is in `RecordRegisterV2.sol`. It gives you `recordId`, `version`, `slotA` and `slotB`. Tell me exactly what bytes go in `recordId` and the two slots. The interface is frozen, so please fit the design to it.
- v1 entries stay on the old contract. Moving them is a separate job.

## Where things live

| Store | What it is | Limits | Deletes |
|---|---|---|---|
| File host | S3-type bucket, outside vendor | 5 GB per object. Their staff can see object names, sizes and times | We can delete the live copy. Their backups go back 400 days or more and we can't purge them |
| Key shelf | Postgres table in our office | 8 KB per row, as many rows per document as you like | Delete a row and it is gone from our nightly backups after 30 days |
| Case system | Our matter database, desk and IT only | Takes a 32-byte record ID next to the doc no. | Not affected |

- Clients at the corporations and law offices reach all three stores and a ledger node through our API. The API hands a signed-in user the record ID, sealed file and key rows for documents they are listed on.
- IT can see who is listed on a document. That is fine. IT must not be able to open one, or swap something without the reader noticing.

## Cards

- YubiKey 5, PIV. Two P-256 keys per card: slot 9D for ECDH, slot 9C for ECDSA. The recovery card has 9D only.
- The card does raw ECDH (you get the 32-byte x-coordinate back) and signs a digest we give it. Everything else happens in the client. Private keys never leave the card.
- No other curves and no RSA. All cards are already issued.
- Card register: public keys, holder, status, issue date and lost date, if any. Barbara checks each key fingerprint with the holder in person or by phone, then signs off the register. Her card is there if you want the register file signed. Clients load it at start-up.

## Desk client

- Python 3.11 or later with the `cryptography` package. Nothing else for crypto. Standard constructions only please, nothing home-made.
- For the reference code just fake the ledger, the stores and the cards in memory. Follow the version and close rules in the contract. I'll wire in the real ones.

## Test vectors

- One JSON file. My client tests will read it and have to land on the same bytes, so I need every input, including the values that would normally be random. Mark those clearly.
- Cover all six walkthrough steps in `pilot_register.xlsx`, using the keys in `test_cards.json` and the PDFs in `sample_documents.zip`. Don't paste the PDFs in, a SHA-256 and the file name will do. For sealed files a SHA-256 and the length are enough.
- If signatures come out different each run, store one and say so. I'll verify it instead of matching it.
- Include the ones that must be refused, not just the ones that work.
