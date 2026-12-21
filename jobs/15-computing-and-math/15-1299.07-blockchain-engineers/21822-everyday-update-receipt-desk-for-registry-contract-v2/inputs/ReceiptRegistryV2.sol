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
