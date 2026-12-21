// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

/// @title What the scale-house gateway and the member portal already call and listen for
/// @notice Agreed with L. Davis, 2 October 2026. TicketSettlement must implement this as it
///         stands. Everything else on the contract (agreements, disputes, voids, deposits,
///         credits, reads) has no caller yet and is for the implementer to lay out.
/// @dev Amounts are in settlement dollar units (6 decimals). Weights are in pounds.
interface ITicketSettlement {
    enum TicketStatus {
        None, // never recorded
        Recorded, // in review, or past review and waiting to be settled
        Disputed, // at least one dispute standing
        Settled,
        Void
    }

    /// Product codes: 1 PPW, 2 PCNS, 3 PST, 4 HPW, 5 HST.
    struct TicketInput {
        bytes32 agreementNo; // ASCII, left-aligned, e.g. "26-0388"
        bytes32 ticketNo; // ASCII, left-aligned, exactly as printed, leading zeros kept
        uint8 product;
        uint32 grossLb;
        uint32 tareLb;
        uint32 deductLb;
        uint64 scaledAt; // Unix seconds
        bytes32 imageHash; // SHA-256 of the scanned ticket
        bytes32 replaces; // ticketNo of the void ticket this one replaces, else 0
    }

    event TicketRecorded(
        bytes32 indexed ticketKey,
        bytes32 indexed agreementNo,
        uint32 indexed millNo,
        bytes32 ticketNo,
        uint256 charge,
        uint64 reviewEndsAt,
        bytes32 imageHash,
        bytes32 replaces
    );
    event TicketDisputed(bytes32 indexed ticketKey, uint32 indexed memberNo, uint8 reason);
    event DisputeWithdrawn(bytes32 indexed ticketKey, uint32 indexed memberNo);
    event TicketVoided(bytes32 indexed ticketKey, uint8 reason);
    event TicketSettled(
        bytes32 indexed ticketKey,
        bytes32 indexed agreementNo,
        uint256 toLandowner,
        uint256 toLogger,
        uint256 toForester
    );

    /// @notice Called by the gateway with the mill's scale key. The mill is the agreement's mill.
    function recordTicket(TicketInput calldata ticket) external returns (bytes32 ticketKey);

    /// @notice Called by the portal's nightly job, up to 100 keys at a time.
    /// @return settledCount how many of the keys were settled by this call
    function settle(bytes32[] calldata ticketKeys) external returns (uint256 settledCount);

    /// @notice keccak256(abi.encode(millNo, ticketNo))
    function ticketKeyOf(uint32 millNo, bytes32 ticketNo) external pure returns (bytes32);

    function statusOf(bytes32 ticketKey) external view returns (TicketStatus);
}
