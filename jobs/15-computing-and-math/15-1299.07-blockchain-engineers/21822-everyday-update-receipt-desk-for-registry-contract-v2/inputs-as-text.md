# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GCR-1243\_registry\_v2\_changes.docx

[Open the file](inputs/GCR-1243_registry_v2_changes.docx) · Word document, 40 KB

GCR-1243 \| Version 1.2, January 9, 2026 \| Sandra Ruiz (product), Billy Andrews (contracts)  
Agreed with Christine Tanaka (billing) and Harold Black (warehouse operations). Goes out as receipt-desk 2.7.0.

#### 1. What is changing

Today a receipt is released whole or not at all, and a lender’s hold freezes all of it. A holder who wants 20 drums out of 80 has to cancel and have the warehouse issue a new receipt for the other 60. Registry v2 lets the holder release part of a receipt, and lets a lender hold a number of units instead of everything.

The contract is ReceiptRegistryV2.sol, tag registry-v2.0.1. It is audited and the interface is frozen.

#### 2. Cutover

1.  Stop receipt-desk. Billy pauses v1.

2.  Billy imports every open v1 receipt into v2. Cancelled receipts are not imported.

3.  Install 2.7.0 and run the database migration.

4.  Start the service. It drains the FireFly queue, v1 listener and v2 listener on the same webhook.

The v1 listener stays on for two weeks. Some v1 events mined just before the pause will reach us after the migration. They always arrive ahead of the imports and have to be applied as what they are: v1 events, whole pounds, whole-receipt holds.

An import event should agree with what we already have. If it does not, the chain wins and we want a warning in the log. A v1 hold has no hold id until its import event gives it one.

Receipts cancelled under v1, before or after the migration, become CLOSED with 0 units remaining. They don’t need release rows.

|                     | **Staging**                                | **Production**                             |
|---------------------|--------------------------------------------|--------------------------------------------|
| Registry v2 address | 0xa47d0e93b5f1286cc3e84a19d7025fbe6c81d43a | 0x5c92fe1b07ad4836b9d3e0f8217ca64d10eb7359 |
| FireFly API name    | receipt-registry-v2                        | receipt-registry-v2                        |

#### 3. Quantities and status

| **Term**  | **Meaning**                                                                         |
|-----------|-------------------------------------------------------------------------------------|
| Issued    | Units on the receipt when it was issued. Never changes.                             |
| Remaining | Issued less everything released.                                                    |
| Held      | Sum of the active holds on the receipt, all lenders.                                |
| Pending   | Units in releases and holds we have submitted and not yet seen confirmed or failed. |
| Available | Remaining, less held, less pending.                                                 |

Status is OPEN (nothing released yet), PARTIAL (some released, some remaining) or CLOSED (nothing remaining). HELD goes away as a status, because being held is now a quantity.

#### 4. Rules

- Release: current holder only. Whole units, at least 1, no more than available. An order reference is required: up to 32 characters, letters, digits and hyphens, stored in capitals. It can’t repeat on the same receipt, counting requests still in flight.

- Hold: any lender, on any receipt with units available. Whole units, at least 1, no more than available. Loan reference required, as now. One lender can have several holds on a receipt.

- Reduce a hold: only the lender that placed it, by up to the units on that hold less any reduction already in flight. The units come free when the reduction is confirmed, not before.

- Transfer: as now. Nothing held and nothing pending. It moves whatever remains.

- While a transfer is pending, nothing else can be requested on the receipt. Releases, holds and reductions can be in flight together as long as the quantities allow.

- With several requests in flight on one receipt, a confirming event settles its own request and no other.

#### 5. Weight

Weights are kept to 0.01 lb from now on. Each release carries its share of the issued net weight: issued net weight × units released ÷ units issued, rounded half up to 0.01 lb. The release that closes the receipt takes whatever weight is left, so the releases always add up to the issued weight. The contract doesn’t work this out. We do.

#### 6. Charges

| **Kind**        | **Amount** | **Charged to**            | **Note**                                                                                            |
|-----------------|------------|---------------------------|-----------------------------------------------------------------------------------------------------|
| issue           | \$4.00     | Warehouse                 | No change                                                                                           |
| transfer        | \$1.50     | New holder                | No change                                                                                           |
| hold            | \$3.00     | Lender                    | No change. Per hold placed, whatever the units                                                      |
| partial_release | \$2.75     | Holder making the release | New. The first release on a receipt is included. A release that closes the receipt is never charged |

Imports and hold reductions are not charged. Charges already raised under v1 stay as they are.

#### 7. Service interface

| **Call**                                  | **Body**                                | **Note**                             |
|-------------------------------------------|-----------------------------------------|--------------------------------------|
| POST /receipts/{no}/releases              | {"units": 20, "orderRef": "SO-8841"}    | New                                  |
| POST /receipts/{no}/holds                 | {"units": 40, "loanRef": "HFC-25-4471"} | Replaces /hold                       |
| POST /receipts/{no}/holds/{holdId}/reduce | {"units": 10}                           | Replaces /hold/release               |
| POST /receipts/{no}/transfer              | {"to": "H-207"}                         | No change                            |
| POST /receipts/{no}/cancel                | none                                    | Keep until March 31, 2026. See below |
| GET /receipts, GET /receipts/{no}         |                                         | New shape, below                     |
| GET /billing?month=                       |                                         | Same shape, with the new kind        |

Accepted requests answer 202 with receiptNo, status and operationId, as now. Refusals keep the error and message format: 403 for the wrong party, 409 when the state of the receipt or the quantity doesn’t allow it, 422 for a bad value. When a quantity is too high, the message should say how many are available.

A receipt reads like this. units, netLb, lenderId and loanRef are gone. Only the desk reads them.

{"receiptNo": "GCR-0040985", "warehouseId": "W-02", "holder": "H-204",  
"commodity": "FCOJ 65 Brix", "lotNo": "BJ2509-0611", "unitType": "DRUM",  
"unitsIssued": 80, "unitsRemaining": 60, "unitsHeld": 30,  
"unitsPending": 10, "unitsAvailable": 20,  
"netLbIssued": 45713.00, "netLbRemaining": 34284.75, "status": "PARTIAL",  
"holds": \[{"holdId": 12, "lenderId": "L-01", "loanRef": "HFC-25-4471", "units": 30}\],  
"releases": \[{"releaseSeq": 1, "orderRef": "SO-8841", "units": 20,  
"netLb": 11428.25, "releasedBy": "H-204",  
"releasedAt": "2026-01-26T14:20:05Z"}\],  
"pending": \[{"action": "release", "units": 10, "orderRef": "SO-8850"}\],  
"issuedAt": "2025-09-18T13:41:10Z", "closedAt": null}

holds lists active holds only. A lender’s list shows receipts where it has an active hold.

/cancel: the Bartow and Palmetto warehouse systems still call this, and read receiptNo, status and operationId from the answer. Until March 31 it releases everything remaining, with order reference CXL-\<receipt no\>, and still answers PENDING_CANCEL. It is refused if anything is held or pending, as today.

#### 8. Desk

- List: receipt, commodity, lot, issued, remaining, held, available, net weight remaining, status.

- Detail: the same quantities, a table of active holds (lender, loan ref, units) and the release history (number, date, order ref, units, net weight, released by).

- Holder: a release form with units and order ref, which won’t take more than is available. The confirm box says how many units are going and how many will remain. It replaces the cancel button. Transfer stays.

- Lender: a hold form with units and loan ref. A reduce form on each of its own holds, filled in with the full amount.

- Each pending request on its own line with its units, e.g. “Release of 20 DRUM (SO-8841) waiting for confirmation”.

- Forms show only when that party can use them right now.

## ReceiptRegistryV2.sol

[Open the file](inputs/ReceiptRegistryV2.sol) · SOL file, 7 KB

```
// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.19;

/// @title  GCR warehouse receipt registry, version 2
/// @notice A receipt can be released in parts, and lenders hold a number of units on it
///         instead of the whole receipt. Several lenders can hold units on one receipt.
///         Party ids are unchanged. Every write still comes from the operator key.
/// @dev    Tag registry-v2.0.1. Built with viaIR. Audit fixes of 2025-12-11 are in. Interface is frozen.
contract ReceiptRegistryV2 {
    struct Receipt {
        string warehouseId;
        string holder;
        string commodity;
        string lotNo;
        string unitType;
        uint64 netCentiLb;      // hundredths of a pound, for the units issued. Never changes.
        uint32 unitsIssued;     // never changes
        uint32 unitsRemaining;  // 0 means closed
        uint32 unitsHeld;       // sum over this receipt's holds
        uint32 releases;        // last releaseSeq used
    }

    struct Hold {
        string lenderId;
        string loanRef;
        uint32 units;           // 0 means lifted
    }

    address public immutable operator;
    uint32 public lastHoldId;   // one counter for the whole registry, starts at 1
    bool public importing = true;

    mapping(string => Receipt) private receipts;
    mapping(string => mapping(uint32 => Hold)) private holds;
    mapping(string => mapping(string => bool)) private orderRefUsed;

    /// One per open v1 receipt, at cutover. holdId is 0 and lenderId and loanRef are empty
    /// where v1 had no hold. Where it had one, all units are held. No HoldPlaced is emitted
    /// for these.
    event ReceiptImported(string receiptNo, uint32 units, uint64 netCentiLb, string holder,
                          uint32 holdId, string lenderId, string loanRef);
    event ReceiptIssued(string receiptNo, string warehouseId, string holder, string commodity,
                        string lotNo, uint32 units, string unitType, uint64 netCentiLb);
    event ReceiptTransferred(string receiptNo, string from, string to);
    event HoldPlaced(string receiptNo, uint32 holdId, string lenderId, uint32 units,
                     string loanRef);
    /// units is what was lifted now, unitsStillHeld is what is left on this hold.
    event HoldReduced(string receiptNo, uint32 holdId, uint32 units, uint32 unitsStillHeld);
    /// The receipt is closed when unitsRemaining is 0. There is no separate closing event.
    event UnitsReleased(string receiptNo, uint32 releaseSeq, uint32 units,
                        uint32 unitsRemaining, string orderRef, string releasedBy);

    modifier onlyOperator() {
        require(msg.sender == operator, "operator only");
        _;
    }

    constructor(address operator_) { operator = operator_; }

    // --- cutover ---------------------------------------------------------------

    function importReceipt(string calldata receiptNo, Receipt calldata r,
                           string calldata lenderId, string calldata loanRef)
        external onlyOperator
    {
        require(importing, "import closed");
        require(receipts[receiptNo].unitsIssued == 0, "exists");
        receipts[receiptNo] = r;
        uint32 holdId = 0;
        if (bytes(lenderId).length > 0) {
            holdId = ++lastHoldId;
            holds[receiptNo][holdId] = Hold(lenderId, loanRef, r.unitsRemaining);
            receipts[receiptNo].unitsHeld = r.unitsRemaining;
        }
        emit ReceiptImported(receiptNo, r.unitsIssued, r.netCentiLb, r.holder,
                             holdId, lenderId, loanRef);
    }

    function closeImport() external onlyOperator { importing = false; }

    // --- daily use -------------------------------------------------------------

    function issueReceipt(string calldata receiptNo, string calldata warehouseId,
                          string calldata holder, string calldata commodity,
                          string calldata lotNo, uint32 units, string calldata unitType,
                          uint64 netCentiLb) external onlyOperator {
        require(receipts[receiptNo].unitsIssued == 0, "exists");
        require(units > 0, "no units");
        receipts[receiptNo] = Receipt(warehouseId, holder, commodity, lotNo, unitType,
                                      netCentiLb, units, units, 0, 0);
        emit ReceiptIssued(receiptNo, warehouseId, holder, commodity, lotNo, units, unitType,
                           netCentiLb);
    }

    /// Moves whatever remains on the receipt.
    function transferReceipt(string calldata receiptNo, string calldata to) external onlyOperator {
        Receipt storage r = receipts[receiptNo];
        require(r.unitsRemaining > 0, "not open");
        require(r.unitsHeld == 0, "held");
        string memory from = r.holder;
        r.holder = to;
        emit ReceiptTransferred(receiptNo, from, to);
    }

    function placeHold(string calldata receiptNo, string calldata lenderId, uint32 units,
                       string calldata loanRef) external onlyOperator {
        Receipt storage r = receipts[receiptNo];
        require(units > 0 && units <= r.unitsRemaining - r.unitsHeld, "units");
        uint32 holdId = ++lastHoldId;
        holds[receiptNo][holdId] = Hold(lenderId, loanRef, units);
        r.unitsHeld += units;
        emit HoldPlaced(receiptNo, holdId, lenderId, units, loanRef);
    }

    function reduceHold(string calldata receiptNo, uint32 holdId, uint32 units)
        external onlyOperator
    {
        Hold storage h = holds[receiptNo][holdId];
        require(units > 0 && units <= h.units, "units");
        h.units -= units;
        receipts[receiptNo].unitsHeld -= units;
        emit HoldReduced(receiptNo, holdId, units, h.units);
    }

    function releaseUnits(string calldata receiptNo, uint32 units, string calldata orderRef,
                          string calldata releasedBy) external onlyOperator {
        Receipt storage r = receipts[receiptNo];
        require(units > 0 && units <= r.unitsRemaining - r.unitsHeld, "units");
        require(bytes(orderRef).length > 0 && bytes(orderRef).length <= 32, "order ref");
        require(!orderRefUsed[receiptNo][orderRef], "order ref used");
        orderRefUsed[receiptNo][orderRef] = true;
        r.unitsRemaining -= units;
        r.releases += 1;
        emit UnitsReleased(receiptNo, r.releases, units, r.unitsRemaining, orderRef, releasedBy);
    }

    // --- views -----------------------------------------------------------------

    function getReceipt(string calldata receiptNo) external view returns (Receipt memory) {
        return receipts[receiptNo];
    }

    function getHold(string calldata receiptNo, uint32 holdId) external view returns (Hold memory) {
        return holds[receiptNo][holdId];
    }
}
```

## receipt-desk-2.6.3.zip

[Open the file](inputs/receipt-desk-2.6.3.zip) · ZIP archive, 23 KB

```
receipt-desk-2.6.3/.gitignore  (25 bytes)
receipt-desk-2.6.3/CHANGELOG.md  (606 bytes)
receipt-desk-2.6.3/README.md  (2,296 bytes)
receipt-desk-2.6.3/client/api.js  (1,299 bytes)
receipt-desk-2.6.3/client/desk.css  (1,516 bytes)
receipt-desk-2.6.3/client/desk.js  (2,679 bytes)
receipt-desk-2.6.3/client/index.html  (706 bytes)
receipt-desk-2.6.3/client/view.js  (3,855 bytes)
receipt-desk-2.6.3/config/production.json  (558 bytes)
receipt-desk-2.6.3/config/staging.json  (537 bytes)
receipt-desk-2.6.3/contracts/ReceiptRegistryV1.sol  (3,803 bytes)
receipt-desk-2.6.3/server/__init__.py  (22 bytes)
receipt-desk-2.6.3/server/app.py  (9,001 bytes)
receipt-desk-2.6.3/server/events.py  (4,959 bytes)
receipt-desk-2.6.3/server/gateway.py  (2,219 bytes)
receipt-desk-2.6.3/server/migrate.py  (1,300 bytes)
receipt-desk-2.6.3/server/migrations/001_init.sql  (1,694 bytes)
receipt-desk-2.6.3/server/migrations/002_pending_tx.sql  (496 bytes)
receipt-desk-2.6.3/server/rules.py  (2,354 bytes)
receipt-desk-2.6.3/server/store.py  (3,725 bytes)
receipt-desk-2.6.3/tests/__init__.py  (0 bytes)
receipt-desk-2.6.3/tests/client/view.test.mjs  (1,574 bytes)
receipt-desk-2.6.3/tests/helpers.py  (1,733 bytes)
receipt-desk-2.6.3/tests/test_api.py  (2,665 bytes)
receipt-desk-2.6.3/tests/test_events.py  (2,359 bytes)
receipt-desk-2.6.3/tools/__init__.py  (0 bytes)
receipt-desk-2.6.3/tools/replay.py  (1,110 bytes)
```

## staging\_2026-01-12.db

[Open the file](inputs/staging_2026-01-12.db) · SQLite database, 116 KB

**Table: parties** (16 rows)

| party\_id | name | kind |
|---|---|---|
| W-01 | Causeway Cold Storage | WAREHOUSE |
| W-02 | Bartow Juice Storage | WAREHOUSE |
| W-04 | Palmetto Reefer Terminal | WAREHOUSE |
| W-05 | Plant City Freezer Company | WAREHOUSE |
| H-118 | Peace Creek Citrus Processors | HOLDER |
| H-131 | Alafia Juice Company | HOLDER |
| H-204 | Ridge Line Growers Cooperative | HOLDER |
| H-207 | Brennan &amp; Sosa Food Trading | HOLDER |
| H-215 | Southland Poultry Export | HOLDER |
| H-226 | Little Manatee Berry Farms | HOLDER |
| H-240 | Costa Verde Seafood Importers | HOLDER |
| H-251 | Northbay Beverage Ingredients | HOLDER |
| H-262 | Dockside Protein Brokers | HOLDER |
| L-01 | Hillsborough Farm Credit | LENDER |
| L-03 | First Polk Bank &amp; Trust | LENDER |

… (1 more rows in the original file)

**Table: receipts** (60 rows)

| receipt\_no | warehouse\_id | holder | commodity | lot\_no | units | unit\_type | net\_lb | status | lender\_id | loan\_ref | issued\_at | cancelled\_at | updated\_at |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GCR-0041133 | W-02 | H-131 | NFC Orange Juice | BJ2510-0432 | 96 | DRUM | 44763 | OPEN |   |   | 2025-10-06T18:31:05Z |   | 2025-12-02T19:50:00Z |
| GCR-0041134 | W-05 | H-226 | Frozen Strawberries | PC2510-0631 | 70 | DRUM | 29546 | HELD | L-04 | TCF/25/0323 | 2025-10-08T20:21:05Z |   | 2025-10-14T17:24:45Z |
| GCR-0041135 | W-02 | H-204 | NFC Orange Juice | BJ2510-0434 | 48 | DRUM | 22510 | HELD | L-03 | FPB-70253 | 2025-10-09T16:55:25Z |   | 2025-12-02T19:25:05Z |
| GCR-0041138 | W-05 | H-226 | Frozen Strawberries | PC2510-0637 | 105 | DRUM | 44603 | OPEN |   |   | 2025-10-13T13:37:55Z |   | 2026-01-02T20:18:05Z |
| GCR-0041140 | W-01 | H-262 | Frozen Leg Quarters | CW2510-0707 | 1950 | CTN | 64442 | CANCELLED |   |   | 2025-10-14T12:41:05Z | 2025-11-14T19:03:55Z | 2025-11-14T19:03:55Z |
| GCR-0041143 | W-02 | H-131 | NFC Orange Juice | BJ2510-0440 | 96 | DRUM | 44875 | HELD | L-03 | FPB-70231 | 2025-10-15T15:54:10Z |   | 2025-10-17T12:54:55Z |
| GCR-0041147 | W-02 | H-251 | FCOJ 65 Brix | BJ2510-0448 | 160 | DRUM | 91842 | HELD | L-03 | FPB-70244 | 2025-10-16T19:13:45Z |   | 2025-11-04T18:00:05Z |
| GCR-0041150 | W-01 | H-204 | Grapefruit Conc 58 Brix | CW2510-0715 | 36 | DRUM | 19873 | HELD | L-04 | TCF/25/0350 | 2025-10-20T14:23:50Z |   | 2025-10-30T13:02:15Z |
| GCR-0041152 | W-01 | H-251 | Grapefruit Conc 58 Brix | CW2510-0718 | 60 | DRUM | 33153 | CANCELLED |   |   | 2025-10-20T20:17:15Z | 2025-12-30T19:06:20Z | 2025-12-30T19:06:20Z |
| GCR-0041154 | W-01 | H-240 | Shrimp HLSO 16/20 | CW2510-0726 | 400 | CTN | 15936 | HELD | L-04 | TCF/25/0337 | 2025-10-21T14:46:10Z |   | 2025-10-27T17:03:50Z |
| GCR-0041158 | W-05 | H-226 | Frozen Strawberries | PC2510-0645 | 35 | DRUM | 14925 | HELD | L-03 | FPB-70258 | 2025-10-22T20:20:15Z |   | 2025-12-09T21:06:15Z |
| GCR-0041161 | W-02 | H-131 | NFC Orange Juice | BJ2510-0451 | 48 | DRUM | 22474 | OPEN |   |   | 2025-10-23T17:06:15Z |   | 2026-01-12T15:42:20Z |
| GCR-0041163 | W-05 | H-226 | Frozen Strawberries | PC2510-0648 | 105 | DRUM | 44729 | CANCELLED |   |   | 2025-10-23T17:29:45Z | 2025-11-06T14:11:35Z | 2025-11-06T14:11:35Z |
| GCR-0041166 | W-01 | H-251 | FCOJ 65 Brix | CW2510-0731 | 40 | DRUM | 22794 | HELD | L-03 | FPB-70263 | 2025-10-27T17:15:30Z |   | 2025-12-31T13:49:55Z |
| GCR-0041168 | W-04 | H-207 | Shrimp HLSO 16/20 | PR2510-0516 | 800 | CTN | 31932 | CANCELLED |   |   | 2025-10-28T13:21:15Z | 2025-12-05T21:07:40Z | 2025-12-05T21:07:40Z |

… (45 more rows in the original file)

**Table: events** (114 rows)

| block\_number | log\_index | address | name | receipt\_no | occurred\_at | tx\_hash | output |
|---|---|---|---|---|---|---|---|
| 8471173 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041133 | 2025-10-06T18:31:05Z | 0xd1b381d0f9c70b9d8d91e8a7d29f0c4df3d3c65cdcb3cb5c3d5766ddf4e397cd | {"receiptNo": "GCR-0041133", "warehouseId": "W-02", "holder": "H-131", "commodity": "NFC Orange Juice", "lotNo": "BJ2510-0432", "units": "96", "unitType": "DRUM", "netLb": "44763"} |
| 8507053 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041134 | 2025-10-08T20:21:05Z | 0xf7b9535309f8855a0c397a9376083b44cca5cdb69b65fd0cfdabbbaeebbb2a76 | {"receiptNo": "GCR-0041134", "warehouseId": "W-05", "holder": "H-226", "commodity": "Frozen Strawberries", "lotNo": "PC2510-0631", "units": "70", "unitType": "DRUM", "netLb": "29546"} |
| 8521865 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041135 | 2025-10-09T16:55:25Z | 0xc3ba033a27ea8ccc149ff7b99942e88087467abd62c29df8c2bb4ac1391fe5bb | {"receiptNo": "GCR-0041135", "warehouseId": "W-02", "holder": "H-204", "commodity": "NFC Orange Juice", "lotNo": "BJ2510-0434", "units": "48", "unitType": "DRUM", "netLb": "22510"} |
| 8588615 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041138 | 2025-10-13T13:37:55Z | 0x1ac6ec2e087a9831f2ab4bd499e485f34d28dc14e1205e0dfac2208d225291d0 | {"receiptNo": "GCR-0041138", "warehouseId": "W-05", "holder": "H-226", "commodity": "Frozen Strawberries", "lotNo": "PC2510-0637", "units": "105", "unitType": "DRUM", "netLb": "44603"} |
| 8591193 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptTransferred | GCR-0041133 | 2025-10-13T17:12:45Z | 0x664ee0f77720174de908823bae43c14013b8bc131bc70f15dd396e2e4c00d3ea | {"receiptNo": "GCR-0041133", "from": "H-131", "to": "H-251"} |
| 8605213 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041140 | 2025-10-14T12:41:05Z | 0x3d42901fd28b8eed485ad6855a113b1209f6cf10f415974eb63d6eae48c4e210 | {"receiptNo": "GCR-0041140", "warehouseId": "W-01", "holder": "H-215", "commodity": "Frozen Leg Quarters", "lotNo": "CW2510-0707", "units": "1950", "unitType": "CTN", "netLb": "64442"} |
| 8608617 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | HoldPlaced | GCR-0041134 | 2025-10-14T17:24:45Z | 0xcc6fd4cab83d9a473f15797695f6fcf89fcdfef8b0d2301a5dd098aeb4dc7ac2 | {"receiptNo": "GCR-0041134", "lenderId": "L-04", "loanRef": "TCF/25/0323"} |
| 8624810 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041143 | 2025-10-15T15:54:10Z | 0xb9b80670c8a745ace4a86ef6ab459b4a9c677dae559797de5c5049d6b0788058 | {"receiptNo": "GCR-0041143", "warehouseId": "W-02", "holder": "H-131", "commodity": "NFC Orange Juice", "lotNo": "BJ2510-0440", "units": "96", "unitType": "DRUM", "netLb": "44875"} |
| 8640310 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | HoldPlaced | GCR-0041133 | 2025-10-16T13:25:50Z | 0xa9957eda5172692c33ddab85466f9bb99350618e560c043ac7aca78800e461ce | {"receiptNo": "GCR-0041133", "lenderId": "L-03", "loanRef": "FPB-70229"} |
| 8644485 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041147 | 2025-10-16T19:13:45Z | 0xa9ae9e76cf4831621aeaac17ee42dc57518b1a2925b959c4b7716c99a3de3fff | {"receiptNo": "GCR-0041147", "warehouseId": "W-02", "holder": "H-204", "commodity": "FCOJ 65 Brix", "lotNo": "BJ2510-0448", "units": "160", "unitType": "DRUM", "netLb": "91842"} |
| 8657219 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | HoldPlaced | GCR-0041143 | 2025-10-17T12:54:55Z | 0xed6a77a1740baac0dfba7fadb8795d2ba16df52db2cfcb7435babd8fb4109aed | {"receiptNo": "GCR-0041143", "lenderId": "L-03", "loanRef": "FPB-70231"} |
| 8659525 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptTransferred | GCR-0041140 | 2025-10-17T16:07:05Z | 0xf482cb65e49c1c458d166cd50f9cf9a3634bcfdf9e42cebf6827f330f052e36f | {"receiptNo": "GCR-0041140", "from": "H-215", "to": "H-262"} |
| 8710126 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041150 | 2025-10-20T14:23:50Z | 0xc34c57dbe12397afbd8f474c744036f4d0cccec22c027b5e427d425ae513c2ad | {"receiptNo": "GCR-0041150", "warehouseId": "W-01", "holder": "H-204", "commodity": "Grapefruit Conc 58 Brix", "lotNo": "CW2510-0715", "units": "36", "unitType": "DRUM", "netLb": "19873"} |
| 8714367 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041152 | 2025-10-20T20:17:15Z | 0x38c1ddce0723b8e4eab53af1ddf17f0c39e49219c8b32cdf3c5099ed1f27a8de | {"receiptNo": "GCR-0041152", "warehouseId": "W-01", "holder": "H-118", "commodity": "Grapefruit Conc 58 Brix", "lotNo": "CW2510-0718", "units": "60", "unitType": "DRUM", "netLb": "33153"} |
| 8727674 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041154 | 2025-10-21T14:46:10Z | 0x36e03b65a729e3eb43e6543389b964d2d61828ee5631563a7db8be606f546a8e | {"receiptNo": "GCR-0041154", "warehouseId": "W-01", "holder": "H-240", "commodity": "Shrimp HLSO 16/20", "lotNo": "CW2510-0726", "units": "400", "unitType": "CTN", "netLb": "15936"} |

… (99 more rows in the original file)

**Table: charges** (100 rows)

| charge\_id | receipt\_no | party\_id | kind | amount\_cents | charged\_on | block\_number | log\_index |
|---|---|---|---|---|---|---|---|
| 1 | GCR-0041133 | W-02 | issue | 400 | 2025-10-06 | 8471173 | 0 |
| 2 | GCR-0041134 | W-05 | issue | 400 | 2025-10-08 | 8507053 | 0 |
| 3 | GCR-0041135 | W-02 | issue | 400 | 2025-10-09 | 8521865 | 0 |
| 4 | GCR-0041138 | W-05 | issue | 400 | 2025-10-13 | 8588615 | 0 |
| 5 | GCR-0041133 | H-251 | transfer | 150 | 2025-10-13 | 8591193 | 0 |
| 6 | GCR-0041140 | W-01 | issue | 400 | 2025-10-14 | 8605213 | 0 |
| 7 | GCR-0041134 | L-04 | hold | 300 | 2025-10-14 | 8608617 | 0 |
| 8 | GCR-0041143 | W-02 | issue | 400 | 2025-10-15 | 8624810 | 0 |
| 9 | GCR-0041133 | L-03 | hold | 300 | 2025-10-16 | 8640310 | 0 |
| 10 | GCR-0041147 | W-02 | issue | 400 | 2025-10-16 | 8644485 | 0 |
| 11 | GCR-0041143 | L-03 | hold | 300 | 2025-10-17 | 8657219 | 0 |
| 12 | GCR-0041140 | H-262 | transfer | 150 | 2025-10-17 | 8659525 | 0 |
| 13 | GCR-0041150 | W-01 | issue | 400 | 2025-10-20 | 8710126 | 0 |
| 14 | GCR-0041152 | W-01 | issue | 400 | 2025-10-20 | 8714367 | 0 |
| 15 | GCR-0041154 | W-01 | issue | 400 | 2025-10-21 | 8727674 | 0 |

… (85 more rows in the original file)

**Table: pending\_tx** (57 rows)

| operation\_id | receipt\_no | action | requested\_by | created\_at | state |
|---|---|---|---|---|---|
| a3a059fb-a349-424f-916c-11208cf46ead | GCR-0041133 | transfer | H-131 | 2025-10-13T17:12:41Z | CONFIRMED |
| ac937407-0e83-4a8d-b0d5-289ac3188a40 | GCR-0041134 | hold | L-04 | 2025-10-14T17:24:41Z | CONFIRMED |
| ae146ba0-57ba-410a-83be-c846f0dd40ea | GCR-0041133 | hold | L-03 | 2025-10-16T13:25:42Z | CONFIRMED |
| 26692a3d-34ce-493b-9c3b-2e69e76687e0 | GCR-0041143 | hold | L-03 | 2025-10-17T12:54:50Z | CONFIRMED |
| ed005e38-2077-4261-a0b3-258e12b6caf5 | GCR-0041140 | transfer | H-215 | 2025-10-17T16:06:58Z | CONFIRMED |
| 9399e070-fb8b-4184-8994-5bae6450a855 | GCR-0041138 | hold | L-01 | 2025-10-21T15:07:28Z | CONFIRMED |
| fb94c8d2-0aec-4ffa-ace9-4a75af85ed5c | GCR-0041147 | transfer | H-204 | 2025-10-22T17:48:30Z | CONFIRMED |
| 6d0c16fd-4b7c-4d9b-a0ab-a8b0fa789f61 | GCR-0041133 | release\_hold | L-03 | 2025-10-22T20:06:11Z | CONFIRMED |
| 6d79a326-cb6f-4a25-b2d4-0176c3f94835 | GCR-0041154 | hold | L-04 | 2025-10-27T17:03:43Z | CONFIRMED |
| c9d29108-e24f-41c0-b36a-c146e785848b | GCR-0041150 | hold | L-04 | 2025-10-30T13:02:08Z | CONFIRMED |
| 842648ff-46cb-4196-80e7-3c3f4a7a8a1d | GCR-0041147 | hold | L-03 | 2025-11-04T17:59:56Z | CONFIRMED |
| d884a13a-0c51-46bf-84c3-a285447e8527 | GCR-0041163 | cancel | H-226 | 2025-11-06T14:11:32Z | CONFIRMED |
| ac7b7f58-54bf-4b85-ab65-57d00a97e273 | GCR-0041188 | hold | L-03 | 2025-11-07T18:52:38Z | CONFIRMED |
| 1fe9db4d-2326-4306-bb33-4496410fa640 | GCR-0041168 | transfer | H-240 | 2025-11-11T16:28:12Z | CONFIRMED |
| 4c1f0b56-a4a1-4f09-9096-ebf832bbcf60 | GCR-0041184 | hold | L-03 | 2025-11-11T17:19:49Z | CONFIRMED |

… (42 more rows in the original file)

## staging\_v2\_events\_2026-01-13.ndjson

[Open the file](inputs/staging_v2_events_2026-01-13.ndjson) · NDJSON file, 90 KB

```
{"id": "4083182a-d5a9-4c43-8fe6-546237ce11ac", "sequence": 48396, "type": "blockchain_event_received", "namespace": "default", "reference": "0c7ff0f5-b011-42c6-8fd9-a76f9a1ad5ca", "created": "2026-01-12T22:36:21.454147330Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "0c7ff0f5-b011-42c6-8fd9-a76f9a1ad5ca", "source": "ethereum", "namespace": "default", "name": "ReceiptIssued", "listener": "8f98d955-8d5e-4e8b-af0e-2560696c46da", "protocolId": "000010167556/000000/000000", "output": {"receiptNo": "GCR-0041262", "warehouseId": "W-04", "holder": "H-215", "commodity": "Frozen Leg Quarters", "lotNo": "PR2601-0541", "units": "1300", "unitType": "CTN", "netLb": "42818"}, "info": {"address": "0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90", "blockNumber": "10167556", "logIndex": "0", "transactionIndex": "0x0", "transactionHash": "0x4b89e90082515c3bc6e69cdeb93f53f0011d365f1afb9c1903dd8c4019b86719", "subId": "sb-8f98d955-8d5e-4e8b-af0e-2560696c46da"}, "timestamp": "2026-01-12T22:36:20Z", "tx": {"type": ""}}}
{"id": "65f69a24-8462-4b0a-84e3-b4e777eb544f", "sequence": 48399, "type": "blockchain_event_received", "namespace": "default", "reference": "bb68248f-2fcd-407a-8c9a-701cb76d71bb", "created": "2026-01-12T22:41:06.343583800Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "bb68248f-2fcd-407a-8c9a-701cb76d71bb", "source": "ethereum", "namespace": "default", "name": "HoldPlaced", "listener": "8f98d955-8d5e-4e8b-af0e-2560696c46da", "protocolId": "000010167613/000000/000000", "output": {"receiptNo": "GCR-0041169", "lenderId": "L-03", "loanRef": "FPB-70284"}, "info": {"address": "0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90", "blockNumber": "10167613", "logIndex": "0", "transactionIndex": "0x0", "transactionHash": "0x9e69bd61f99df1aabd0fc0bafc7a2167b1b1ae6f1d540189a37a64bf695f843e", "subId": "sb-8f98d955-8d5e-4e8b-af0e-2560696c46da"}, "timestamp": "2026-01-12T22:41:05Z", "tx": {"type": ""}}}
{"id": "3214861b-a5c3-4ce6-9834-56009514f8cb", "sequence": 48402, "type": "blockchain_event_received", "namespace": "default", "reference": "8a54d057-4ff0-4baa-9c8a-82b620ad6b9a", "created": "2026-01-12T22:47:41.851964700Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "8a54d057-4ff0-4baa-9c8a-82b620ad6b9a", "source": "ethereum", "namespace": "default", "name": "ReceiptCancelled", "listener": "8f98d955-8d5e-4e8b-af0e-2560696c46da", "protocolId": "000010167692/000000/000000", "output": {"receiptNo": "GCR-0041191", "by": "H-204"}, "info": {"address": "0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90", "blockNumber": "10167692", "logIndex": "0", "transactionIndex": "0x0", "transactionHash": "0x96fef9a548a13c516694043b7dd032f6a7ce1106806d1293d9163eed0c6d6f9a", "subId": "sb-8f98d955-8d5e-4e8b-af0e-2560696c46da"}, "timestamp": "2026-01-12T22:47:40Z", "tx": {"type": ""}}}
{"id": "97b71860-6a82-4cfd-8b08-07e60bda2c05", "sequence": 48405, "type": "blockchain_event_received", "namespace": "default", "reference": "c7563503-971c-4174-b8bd-16ecc3d31942", "created": "2026-01-13T00:04:11.435451046Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "c7563503-971c-4174-b8bd-16ecc3d31942", "source": "ethereum", "namespace": "default", "name": "ReceiptImported", "listener": "e853f6e4-ca8a-42e8-b369-5b084f11ad16", "protocolId": "000010168610/000000/000000", "output": {"receiptNo": "GCR-0041133", "units": "96", "netCentiLb": "4476300", "holder": "H-131", "holdId": "0", "lenderId": "", "loanRef": ""}, "info": {"address": "0xa47d0e93b5f1286cc3e84a19d7025fbe6c81d43a", "blockNumber": "10168610", "logIndex": "0", "transactionIndex": "0x0", "transactionHash": "0x442f303d35c6dc4da13a8539077c1d41484024baae226ac19b0b646cf243f91d", "subId": "sb-e853f6e4-ca8a-42e8-b369-5b084f11ad16"}, "timestamp": "2026-01-13T00:04:10Z", "tx": {"type": ""}}}
{"id": "675f1ea0-3c99-4ea6-983e-697b1969cb01", "sequence": 48407, "type": "blockchain_event_received", "namespace": "default", "reference": "5bbc17cb-8996-46ce-836a-b517ec961b51", "created": "2026-01-13T00:04:11.488116509Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "5bbc17cb-8996-46ce-836a-b517ec961b51", "source": "ethereum", "namespace": "default", "name": "ReceiptImported", "listener": "e853f6e4-ca8a-42e8-b369-5b084f11ad16", "protocolId": "000010168610/000001/000001", "output": {"receiptNo": "GCR-0041134", "units": "70", "netCentiLb": "2954600", "holder": "H-226", "holdId": "1", "lenderId": "L-04", "loanRef": "TCF/25/0323"}, "info": {"address": "0xa47d0e93b5f1286cc3e84a19d7025fbe6c81d43a", "blockNumber": "10168610", "logIndex": "1", "transactionIndex": "0x1", "transactionHash": "0x2c5bec0cfea41bd85c7961d31875edd13554a426ea6dd70f6ee65bf33b738dd1", "subId": "sb-e853f6e4-ca8a-42e8-b369-5b084f11ad16"}, "timestamp": "2026-01-13T00:04:10Z", "tx": {"type": ""}}}
{"id": "e725a63a-4d1a-4a4a-a48d-0a12c455ae18", "sequence": 48409, "type": "blockchain_event_received", "namespace": "default", "reference": "d3583424-265c-40cd-a817-f3b90af6c517", "created": "2026-01-13T00:04:11.506303078Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "d3583424-265c-40cd-a817-f3b90af6c517", "source": "ethereum", "namespace": "default", "name": "ReceiptImported", "listener": "e853f6e4-ca8a-42e8-b369-5b084f11ad16", "protocolId": "000010168610/000002/000002", "output": {"receiptNo": "GCR-0041135", "units": "48", "netCentiLb": "2251000", "holder": "H-204", "holdId": "2", "lenderId": "L-03", "loanRef": "FPB-70253"}, "info": {"address": "0xa47d0e93b5f1286cc3e84a19d7025fbe6c81d43a", "blockNumber": "10168610", "logIndex": "2", "transactionIndex": "0x2", "transactionHash": "0x843bf79b9203e2de8a867bcfb0eacd6c87b02231c372a83b023064928be58f5a", "subId": "sb-e853f6e4-ca8a-42e8-b369-5b084f11ad16"}, "timestamp": "2026-01-13T00:04:10Z", "tx": {"type": ""}}}
{"id": "9b9c996c-0bf2-409b-aa87-e9a222c7b70e", "sequence": 48412, "type": "blockchain_event_received", "namespace": "default", "reference": "a448dfee-f6ac-4648-bb21-23582a0a7840", "created": "2026-01-13T00:04:11.393307417Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "a448dfee-f6ac-4648-bb21-23582a0a7840", "source": "ethereum", "namespace": "default", "name": "ReceiptImported", "listener": "e853f6e4-ca8a-42e8-b369-5b084f11ad16", "protocolId": "000010168610/000003/000003", "output": {"receiptNo": "GCR-0041138", "units": "105", "netCentiLb": "4460300", "holder": "H-226", "holdId": "0", "lenderId": "", "loanRef": ""}, "info": {"address": "0xa47d0e93b5f1286cc3e84a19d7025fbe6c81d43a", "blockNumber": "10168610", "logIndex": "3", "transactionIndex": "0x3", "transactionHash": "0x5b5b5c9a4d5fdf895a89d82ce1cfe5f8e08e31dbdd93cc21ec4c45ab988b8366", "subId": "sb-e853f6e4-ca8a-42e8-b369-5b084f11ad16"}, "timestamp": "2026-01-13T00:04:10Z", "tx": {"type": ""}}}
{"id": "74eb12d3-4532-40b0-acc1-ef9185d5862f", "sequence": 48415, "type": "blockchain_event_received", "namespace": "default", "reference": "2ff5ec23-0e0e-4cd4-9488-5f4849c6cd98", "created": "2026-01-13T00:04:11.619120844Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "2ff5ec23-0e0e-4cd4-9488-5f4849c6cd98", "source": "ethereum", "namespace": "default", "name": "ReceiptImported", "listener": "e853f6e4-ca8a-42e8-b369-5b084f11ad16", "protocolId": "000010168610/000004/000004", "output": {"receiptNo": "GCR-0041143", "units": "96", "netCentiLb": "4487500", "holder": "H-131", "holdId": "3", "lenderId": "L-03", "loanRef": "FPB-70231"}, "info": {"address": "0xa47d0e93b5f1286cc3e84a19d7025fbe6c81d43a", "blockNumber": "10168610", "logIndex": "4", "transactionIndex": "0x4", "transactionHash": "0x135832e9b06fcb18d3beaad283129db864e00b20da90f08fbc81febecb7f0215", "subId": "sb-e853f6e4-ca8a-42e8-b369-5b084f11ad16"}, "timestamp": "2026-01-13T00:04:10Z", "tx": {"type": ""}}}
{"id": "94dd5da7-4fdc-4069-bed5-6a9e345b6127", "sequence": 48416, "type": "blockchain_event_received", "namespace": "default", "reference": "4825a832-369c-4f27-b78f-8bfb6b75e192", "created": "2026-01-13T00:04:21.710448548Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "4825a832-369c-4f27-b78f-8bfb6b75e192", "source": "ethereum", "namespace": "default", "name": "ReceiptImported", "listener": "e853f6e4-ca8a-42e8-b369-5b084f11ad16", "protocolId": "000010168612/000000/000000", "output": {"receiptNo": "GCR-0041147", "units": "160", "netCentiLb": "9184200", "holder": "H-251", "holdId": "4", "lenderId": "L-03", "loanRef": "FPB-70244"}, "info": {"address": "0xa47d0e93b5f1286cc3e84a19d7025fbe6c81d43a", "blockNumber": "10168612", "logIndex": "0", "transactionIndex": "0x0", "transactionHash": "0x9dc4c7aa4031df3e1294458b177013bf8d8d6eee8fdb2980d0170bf8f7a54bab", "subId": "sb-e853f6e4-ca8a-42e8-b369-5b084f11ad16"}, "timestamp": "2026-01-13T00:04:20Z", "tx": {"type": ""}}}
{"id": "5e46d474-f5d6-44f7-b54a-f865a27e6296", "sequence": 48419, "type": "blockchain_event_received", "namespace": "default", "reference": "2d7f6db9-b41d-4f8d-ad77-02e0cebc2efd", "created": "2026-01-13T00:04:21.155327250Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "2d7f6db9-b41d-4f8d-ad77-02e0cebc2efd", "source": "ethereum", "namespace": "default", "name": "ReceiptImported", "listener": "e853f6e4-ca8a-42e8-b369-5b084f11ad16", "protocolId": "000010168612/000001/000001", "output": {"receiptNo": "GCR-0041150", "units": "36", "netCentiLb": "1987300", "holder": "H-204", "holdId": "5", "lenderId": "L-04", "loanRef": "TCF/25/0350"}, "info": {"address": "0xa47d0e93b5f1286cc3e84a19d7025fbe6c81d43a", "blockNumber": "10168612", "logIndex": "1", "transactionIndex": "0x1", "transactionHash": "0xf1b67ad74a805c90f5766d400a33d361cd9640b47af7b6e980a84aef14c08dda", "subId": "sb-e853f6e4-ca8a-42e8-b369-5b084f11ad16"}, "timestamp": "2026-01-13T00:04:20Z", "tx": {"type": ""}}}
{"id": "e9e4729b-461c-42cb-895f-bb7869899a69", "sequence": 48420, "type": "blockchain_event_received", "namespace": "default", "reference": "2d4e870a-1b10-47eb-bfd4-5686f6e9a392", "created": "2026-01-13T00:04:21.220209710Z", "subscription": {"namespace": "default", "name": "receipt-desk"}, "blockchainEvent": {"id": "2d4e870a-1b10-47eb-bfd4-5686f6e9a392", "source": "ethereum", "namespace": "default", "name": "ReceiptImported", "listener": "e853f6e4-ca8a-42e8-b369-5b084f11ad16", "protocolId": "000010168612/000002/000002", "output": {"receiptNo": "GCR-0041154", "units": "400", "netCentiLb": "1593600", "holder": "H-240", "holdId": "6", "lenderId": "L-04", "loanRef": "TCF/25/0337"}, "info": {"address": "0xa47d0e93b5f1286cc3e84a19d7025fbe6c81d43a", "blockNumber": "10168612", "logIndex": "2", "transactionIndex": "0x2", "transactionHash": "0x26b7ee4044788a7bb894ad1f93df9dc85744d45cdb5d61fe0163daca7362b16e", "subId": "sb-e853f6e4-ca8a-42e8-b369-5b084f11ad16"}, "timestamp": "2026-01-13T00:04:20Z", "tx": {"type": ""}}}

… (the rest is in the original file)
```
