// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.20;

/// Turnagain Shareholder Services - record register, v2
/// S. Griffin, 2026-12-09. Interface is frozen for outside review (Jan 8).
/// The contract does not interpret recordId, slotA or slotB. Their meaning
/// is set by the sealing protocol.
contract RecordRegisterV2 {
    struct Entry {
        uint32 version;     // 0 = never recorded
        uint64 recordedAt;  // block time
        bool closed;
        bytes32 slotA;
        bytes32 slotB;
    }

    address public immutable relayer;
    mapping(bytes32 => Entry) private latest;

    event Recorded(
        bytes32 indexed recordId,
        uint32 version,
        bytes32 slotA,
        bytes32 slotB,
        uint64 recordedAt
    );
    event Closed(bytes32 indexed recordId, uint32 lastVersion, uint64 closedAt);

    error NotRelayer();
    error WrongVersion(uint32 expected);
    error RecordClosed();
    error UnknownRecord();

    modifier onlyRelayer() {
        if (msg.sender != relayer) revert NotRelayer();
        _;
    }

    constructor(address relayer_) {
        relayer = relayer_;
    }

    /// First call for a recordId must use version 1. After that, last + 1.
    function record(
        bytes32 recordId,
        uint32 version,
        bytes32 slotA,
        bytes32 slotB
    ) external onlyRelayer {
        Entry storage e = latest[recordId];
        if (e.closed) revert RecordClosed();
        if (version != e.version + 1) revert WrongVersion(e.version + 1);
        e.version = version;
        e.recordedAt = uint64(block.timestamp);
        e.slotA = slotA;
        e.slotB = slotB;
        emit Recorded(recordId, version, slotA, slotB, e.recordedAt);
    }

    /// Final. A closed record takes no further versions.
    function close(bytes32 recordId) external onlyRelayer {
        Entry storage e = latest[recordId];
        if (e.version == 0) revert UnknownRecord();
        if (e.closed) revert RecordClosed();
        e.closed = true;
        emit Closed(recordId, e.version, uint64(block.timestamp));
    }

    /// Returns the latest entry. Older versions are in the event log.
    function current(bytes32 recordId) external view returns (Entry memory) {
        return latest[recordId];
    }
}
