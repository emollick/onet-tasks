// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.24;

/// @title  PartPedigree (interface, v1.3)
/// @notice One ERC-721 token per serialized aircraft part. Shared by the members of the
///         Western Parts Pedigree Network. The token follows title to the part, not its location:
///         a part out at a repair station stays with its owner.
/// @dev    Network: permissioned Besu (QBFT), chainId 480417, 10 s blocks, final on inclusion.
///         Proxy:   0xf6b9E65E89e914E70eDd08828dfc726DBE5B9efD
///         Genesis: 2026-01-12 15:00:00 UTC
interface IPartPedigree {

    enum Status {
        None,         // 0  only ever the "from" side of the first StatusChanged
        AsRemoved,    // 1
        InRepair,     // 2
        Serviceable,  // 3
        Installed,    // 4
        Scrapped      // 5
    }

    enum DocType {
        Other,               // 0
        FAA_8130_3,          // 1
        EASA_Form1,          // 2
        TeardownReport,      // 3
        ShopReport,          // 4
        NonIncident,         // 5
        MaterialCert_ATA106  // 6
    }

    /// @notice Emitted once per token, in the same transaction as the mint.
    /// @param  partKey      keccak256(bytes(partNumber + "|" + serialNumber))
    /// @param  partNumber   Upper case, all spaces removed. Hyphens and leading zeros are kept.
    /// @param  serialNumber Same treatment as partNumber.
    /// topic0 0xf771029c978d212458b84dc7ce8848bfee5df78d940ea4f0332242aa4679fbfa
    event PartRegistered(
        uint256 indexed tokenId,
        bytes32 indexed partKey,
        address indexed registrant,
        string  partNumber,
        string  serialNumber
    );

    /// @notice The part was modified and re-plated under a new part number. Serial number does not change.
    /// topic0 0x551ff4bb2e3bbf44b8ea9dc9f041fc3a3cde0c713b1ec4c970e9fb4c3f6e2b1b
    event PartReidentified(
        uint256 indexed tokenId,
        bytes32 indexed oldPartKey,
        bytes32 indexed newPartKey,
        string  newPartNumber
    );

    /// topic0 0xbe978056736fa4b5d6ef48bade11edc88bb6fe9193a2efe99ed9e5b0b41ade9e
    event StatusChanged(
        uint256 indexed tokenId,
        Status  oldStatus,
        Status  newStatus,
        address indexed by
    );

    /// @param docHash SHA-256 of the PDF, byte for byte.
    /// @param docRef  Free text, the anchoring member's own document number.
    /// @dev   The same docHash may be anchored to many tokens (a teardown report, a certificate
    ///        listing two serials). Once per token; a revoked hash cannot be anchored again.
    /// topic0 0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6
    event DocumentAnchored(
        uint256 indexed tokenId,
        bytes32 indexed docHash,
        DocType docType,
        string  docRef
    );

    /// topic0 0x594ecbb232748236c9cff8eaaa74e558b0cd4ffa7b7c4ee98b6f9bbd2833f1d7
    event DocumentRevoked(
        uint256 indexed tokenId,
        bytes32 indexed docHash,
        string  reason
    );

    /// ERC-721. Mint is a Transfer from the zero address.
    /// topic0 0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef
    event Transfer(address indexed from, address indexed to, uint256 indexed tokenId);

    /// ERC-721
    /// topic0 0x17307eab39ab6107e8899845ad3d59bd9653f200f220920489ca2b5937696c31
    event ApprovalForAll(address indexed owner, address indexed operator, bool approved);

    /// OpenZeppelin AccessControl
    /// topic0 0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d
    event RoleGranted(bytes32 indexed role, address indexed account, address indexed sender);

    function register(address to, string calldata partNumber, string calldata serialNumber, Status initial) external returns (uint256 tokenId);
    function reidentify(uint256 tokenId, string calldata newPartNumber) external;
    function setStatus(uint256 tokenId, Status newStatus) external;
    function anchorDocument(uint256 tokenId, bytes32 docHash, DocType docType, string calldata docRef) external;
    function revokeDocument(uint256 tokenId, bytes32 docHash, string calldata reason) external;
    function ownerOf(uint256 tokenId) external view returns (address);
    function tokenByPartKey(bytes32 partKey) external view returns (uint256 tokenId);
}
