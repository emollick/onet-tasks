# oretitle, LakeTitle 2026

Chaincode for channel `orecustody26`, Hyperledger Fabric 2.5. The reasons are in
`LakeTitle_2026_design.docx`.

## What has been run

Compiled, vetted and tested with Go 1.24 against stand-ins for the three Fabric
modules, typed from memory of their published interfaces. **Not compiled against
the real modules, and not run on a peer.** The tests use a small ledger in
`ledger_test.go` that imitates Fabric's commit checks; it is not Fabric. Reading
the caller's certificate (`identify` in `call.go`) has not been run at all.

First: `go mod tidy && go mod vendor && go vet ./... && go test ./...`. The
versions in `go.mod` are from memory too. Commit `go.sum` and `vendor/`.

To repeat the August 14 replay:
`LAKETITLE_EXTRACT=<path to ticket_tx_extract_20250814.csv> go test -run Replay -v`

## Which nodes to send each function to

| Policy | Functions | Send to |
|---|---|---|
| P1 | all not listed below | any two Members (Article 2.3: Erieview, Vermilion, Old River and Huron Line are one) |
| P2 | `giveRelease`, `withdrawRelease`, `recordLapse`; `acceptTitle` and `correctBill` while the bill is encumbered | Lakes Bank and one other |
| P3 | `proposeTerms`, `agreeTerms`, `proposeSettlement`, `agreeSettlement`, `eraseCommercialTerms`, seller Vermilion | Lakes Bank and Erieview (or Vermilion) |
| P4 | the same, seller Nipigon | Erieview and Nipigon |

For P3 and P4 name the endorsing organizations in the client. Never send a
transient field to any other organization.

## Figures that must not be seen

Prices and amounts go in the transient field:

    terms       {"priceUSDPerDryLTUnit":"0.0000","salt":"<64 hex digits>"}
    settlement  {"amountUSD":"0.00","salt":"<64 hex digits>"}

The salt is 32 random bytes, new each time. `readCommercialTerms` must be
**evaluated, never submitted**: a submitted transaction's response is written to
the ledger for every Member.

## Records

A record is written once. A correction is a further record. A pointer names the
one in effect.

| Record (2026 sheet) | Written once | In effect |
|---|---|---|
| Nomination | `NOM_<cargo>` | `CGO_<cargo>` |
| Stockpile | `PLS_<pile>_<n>` | `PILE_<id>` |
| Ticket | `TKT_<scale>_<no>`; correction `TKC_<scale>_<no>_<v>` | `ITK_<cargo or pile>_<scale>_<no>` |
| Loading close | `LCL_<cargo>_<v>` | version in `CGO_` |
| Bill of lading | `BLV_<cargo>_<v>` | `BL_<cargo>` |
| Release | given `RLV_<cargo>_<n>`; ended `RLE_<cargo>_<n>` | `REL_<cargo>` |
| Title transfer | `TRF_<cargo>_<n>`; offers `OFF_<cargo>_<n>_<state>` | Holder in `BL_`; `OFP_<cargo>` |
| Assay | `ASY_<certificate>` | `ASP_<cargo>` |
| Commercial Terms (private) | proposed `TRP_`, agreed `TRM_` | version in `STL_` |
| Settlement and adjustment | private: proposed `SEP_`, agreed `SET_` | `STL_<cargo>`, no amounts |

`SCL_<scale>` is an added record: each scale's owner, direction and first ticket.
