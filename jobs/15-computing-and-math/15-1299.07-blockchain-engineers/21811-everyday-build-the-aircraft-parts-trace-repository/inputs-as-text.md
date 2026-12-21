# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IPartPedigree.sol

[Open the file](inputs/IPartPedigree.sol) · SOL file, 4 KB

```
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
```

## PartPedigree.abi.json

[Open the file](inputs/PartPedigree.abi.json) · JSON data, 8 KB

```
[
  {
    "type": "function",
    "name": "anchorDocument",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256"
      },
      {
        "name": "docHash",
        "type": "bytes32",
        "internalType": "bytes32"
      },
      {
        "name": "docType",
        "type": "uint8",
        "internalType": "enum IPartPedigree.DocType"
      },
      {
        "name": "docRef",
        "type": "string",
        "internalType": "string"
      }
    ],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "ownerOf",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256"
      }
    ],
    "outputs": [
      {
        "name": "",
        "type": "address",
        "internalType": "address"
      }
    ],
    "stateMutability": "view"
  },
  {
    "type": "function",
    "name": "register",
    "inputs": [
      {
        "name": "to",
        "type": "address",
        "internalType": "address"
      },
      {
        "name": "partNumber",
        "type": "string",
        "internalType": "string"
      },
      {
        "name": "serialNumber",
        "type": "string",
        "internalType": "string"
      },
      {
        "name": "initial",
        "type": "uint8",
        "internalType": "enum IPartPedigree.Status"
      }
    ],
    "outputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256"
      }
    ],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "reidentify",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256"
      },
      {
        "name": "newPartNumber",
        "type": "string",
        "internalType": "string"
      }
    ],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "revokeDocument",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256"
      },
      {
        "name": "docHash",
        "type": "bytes32",
        "internalType": "bytes32"
      },
      {
        "name": "reason",
        "type": "string",
        "internalType": "string"
      }
    ],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "setStatus",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256"
      },
      {
        "name": "newStatus",
        "type": "uint8",
        "internalType": "enum IPartPedigree.Status"
      }
    ],
    "outputs": [],
    "stateMutability": "nonpayable"
  },
  {
    "type": "function",
    "name": "tokenByPartKey",
    "inputs": [
      {
        "name": "partKey",
        "type": "bytes32",
        "internalType": "bytes32"
      }
    ],
    "outputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256"
      }
    ],
    "stateMutability": "view"
  },
  {
    "type": "event",
    "name": "ApprovalForAll",
    "inputs": [
      {
        "name": "owner",
        "type": "address",
        "internalType": "address",
        "indexed": true
      },
      {
        "name": "operator",
        "type": "address",
        "internalType": "address",
        "indexed": true
      },
      {
        "name": "approved",
        "type": "bool",
        "internalType": "bool",
        "indexed": false
      }
    ],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "DocumentAnchored",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256",
        "indexed": true
      },
      {
        "name": "docHash",
        "type": "bytes32",
        "internalType": "bytes32",
        "indexed": true
      },
      {
        "name": "docType",
        "type": "uint8",
        "internalType": "enum IPartPedigree.DocType",
        "indexed": false
      },
      {
        "name": "docRef",
        "type": "string",
        "internalType": "string",
        "indexed": false
      }
    ],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "DocumentRevoked",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256",
        "indexed": true
      },
      {
        "name": "docHash",
        "type": "bytes32",
        "internalType": "bytes32",
        "indexed": true
      },
      {
        "name": "reason",
        "type": "string",
        "internalType": "string",
        "indexed": false
      }
    ],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "PartRegistered",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256",
        "indexed": true
      },
      {
        "name": "partKey",
        "type": "bytes32",
        "internalType": "bytes32",
        "indexed": true
      },
      {
        "name": "registrant",
        "type": "address",
        "internalType": "address",
        "indexed": true
      },
      {
        "name": "partNumber",
        "type": "string",
        "internalType": "string",
        "indexed": false
      },
      {
        "name": "serialNumber",
        "type": "string",
        "internalType": "string",
        "indexed": false
      }
    ],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "PartReidentified",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256",
        "indexed": true
      },
      {
        "name": "oldPartKey",
        "type": "bytes32",
        "internalType": "bytes32",
        "indexed": true
      },
      {
        "name": "newPartKey",
        "type": "bytes32",
        "internalType": "bytes32",
        "indexed": true
      },
      {
        "name": "newPartNumber",
        "type": "string",
        "internalType": "string",
        "indexed": false
      }
    ],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "RoleGranted",
    "inputs": [
      {
        "name": "role",
        "type": "bytes32",
        "internalType": "bytes32",
        "indexed": true
      },
      {
        "name": "account",
        "type": "address",
        "internalType": "address",
        "indexed": true
      },
      {
        "name": "sender",
        "type": "address",
        "internalType": "address",
        "indexed": true
      }
    ],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "StatusChanged",
    "inputs": [
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256",
        "indexed": true
      },
      {
        "name": "oldStatus",
        "type": "uint8",
        "internalType": "enum IPartPedigree.Status",
        "indexed": false
      },
      {
        "name": "newStatus",
        "type": "uint8",
        "internalType": "enum IPartPedigree.Status",
        "indexed": false
      },
      {
        "name": "by",
        "type": "address",
        "internalType": "address",
        "indexed": true
      }
    ],
    "anonymous": false
  },
  {
    "type": "event",
    "name": "Transfer",
    "inputs": [
      {
        "name": "from",
        "type": "address",
        "internalType": "address",
        "indexed": true
      },
      {
        "name": "to",
        "type": "address",
        "internalType": "address",
        "indexed": true
      },
      {
        "name": "tokenId",
        "type": "uint256",
        "internalType": "uint256",
        "indexed": true
      }
    ],
    "anonymous": false
  }
]
```

## chain\_logs\_2026-12-02.json

[Open the file](inputs/chain_logs_2026-12-02.json) · JSON data, 1.6 MB

```
{"chainId":480417,"address":"0xf6b9E65E89e914E70eDd08828dfc726DBE5B9efD","fromBlock":0,"toBlock":2802960,"pulledAt":"2026-12-03T01:00:12Z","logCount":2255,"logs":[
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d","0x0000000000000000000000000000000000000000000000000000000000000000","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e"],"data":"0x","blockNumber":"0x525c6","blockHash":"0x5b881ecd61b3cbe2f3ff6262a8087b36d9cb85fd964d90bdc5b62bc81ab0fe87","blockTimestamp":"0x6998862c","transactionHash":"0xf954d57a7223ddadf8d0b862cdf7647a333c64e4605dde5319bf5e9b68aa89b2","transactionIndex":"0x0","logIndex":"0x0","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d","0x1e10b25b77139d4f4b223bb4a683db5b989409557b6fa1a3cd125b0ee906dffb","0x00000000000000000000000040986feedaefd83ec905c8a7acfb9a456845a1dc","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e"],"data":"0x","blockNumber":"0x525c6","blockHash":"0x5b881ecd61b3cbe2f3ff6262a8087b36d9cb85fd964d90bdc5b62bc81ab0fe87","blockTimestamp":"0x6998862c","transactionHash":"0xf954d57a7223ddadf8d0b862cdf7647a333c64e4605dde5319bf5e9b68aa89b2","transactionIndex":"0x0","logIndex":"0x1","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d","0x1e10b25b77139d4f4b223bb4a683db5b989409557b6fa1a3cd125b0ee906dffb","0x000000000000000000000000431d602503241f60f7c29c253de7282cd0ee23f7","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e"],"data":"0x","blockNumber":"0x525c6","blockHash":"0x5b881ecd61b3cbe2f3ff6262a8087b36d9cb85fd964d90bdc5b62bc81ab0fe87","blockTimestamp":"0x6998862c","transactionHash":"0xf954d57a7223ddadf8d0b862cdf7647a333c64e4605dde5319bf5e9b68aa89b2","transactionIndex":"0x0","logIndex":"0x2","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d","0x1e10b25b77139d4f4b223bb4a683db5b989409557b6fa1a3cd125b0ee906dffb","0x000000000000000000000000ff89599a7e222e4ec9eb658816df107f5894107d","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e"],"data":"0x","blockNumber":"0x525c6","blockHash":"0x5b881ecd61b3cbe2f3ff6262a8087b36d9cb85fd964d90bdc5b62bc81ab0fe87","blockTimestamp":"0x6998862c","transactionHash":"0xf954d57a7223ddadf8d0b862cdf7647a333c64e4605dde5319bf5e9b68aa89b2","transactionIndex":"0x0","logIndex":"0x3","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d","0x1e10b25b77139d4f4b223bb4a683db5b989409557b6fa1a3cd125b0ee906dffb","0x000000000000000000000000d1a23aa3c876dd19c4ba0de259090c486ff17ab3","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e"],"data":"0x","blockNumber":"0x525c6","blockHash":"0x5b881ecd61b3cbe2f3ff6262a8087b36d9cb85fd964d90bdc5b62bc81ab0fe87","blockTimestamp":"0x6998862c","transactionHash":"0xf954d57a7223ddadf8d0b862cdf7647a333c64e4605dde5319bf5e9b68aa89b2","transactionIndex":"0x0","logIndex":"0x4","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d","0x1e10b25b77139d4f4b223bb4a683db5b989409557b6fa1a3cd125b0ee906dffb","0x000000000000000000000000f82a49d9bbafe68ac0536952a9290d4ef73c0426","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e"],"data":"0x","blockNumber":"0x525c6","blockHash":"0x5b881ecd61b3cbe2f3ff6262a8087b36d9cb85fd964d90bdc5b62bc81ab0fe87","blockTimestamp":"0x6998862c","transactionHash":"0xf954d57a7223ddadf8d0b862cdf7647a333c64e4605dde5319bf5e9b68aa89b2","transactionIndex":"0x0","logIndex":"0x5","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d","0x1e10b25b77139d4f4b223bb4a683db5b989409557b6fa1a3cd125b0ee906dffb","0x000000000000000000000000ee966ca33c2bdceacdbf1d934d1c3a088b11ac6a","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e"],"data":"0x","blockNumber":"0x525c6","blockHash":"0x5b881ecd61b3cbe2f3ff6262a8087b36d9cb85fd964d90bdc5b62bc81ab0fe87","blockTimestamp":"0x6998862c","transactionHash":"0xf954d57a7223ddadf8d0b862cdf7647a333c64e4605dde5319bf5e9b68aa89b2","transactionIndex":"0x0","logIndex":"0x6","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d","0x1e10b25b77139d4f4b223bb4a683db5b989409557b6fa1a3cd125b0ee906dffb","0x000000000000000000000000def9643bba8a4cacd4e10a67bed9927b9d400f1a","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e"],"data":"0x","blockNumber":"0x525c6","blockHash":"0x5b881ecd61b3cbe2f3ff6262a8087b36d9cb85fd964d90bdc5b62bc81ab0fe87","blockTimestamp":"0x6998862c","transactionHash":"0xf954d57a7223ddadf8d0b862cdf7647a333c64e4605dde5319bf5e9b68aa89b2","transactionIndex":"0x0","logIndex":"0x7","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d","0x1e10b25b77139d4f4b223bb4a683db5b989409557b6fa1a3cd125b0ee906dffb","0x000000000000000000000000ae8ec37297e31dd327c6ca3f7b1f75a0a64a5415","0x0000000000000000000000007ba17f1be3e534c009a71da4d02a867fee008a0e"],"data":"0x","blockNumber":"0x525c6","blockHash":"0x5b881ecd61b3cbe2f3ff6262a8087b36d9cb85fd964d90bdc5b62bc81ab0fe87","blockTimestamp":"0x6998862c","transactionHash":"0xf954d57a7223ddadf8d0b862cdf7647a333c64e4605dde5319bf5e9b68aa89b2","transactionIndex":"0x0","logIndex":"0x8","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x17307eab39ab6107e8899845ad3d59bd9653f200f220920489ca2b5937696c31","0x0000000000000000000000003dbbaf59cea55afdf0c8c584b8c8402b22b1ec01","0x00000000000000000000000040986feedaefd83ec905c8a7acfb9a456845a1dc"],"data":"0x0000000000000000000000000000000000000000000000000000000000000001","blockNumber":"0x52698","blockHash":"0x9d7708b8ca0092c3e491ba9333c4bafd15444277d043ec1d15d3d0751ab6865d","blockTimestamp":"0x69988e60","transactionHash":"0xc67481cbf629e44452cfe18ae6eed5308fa3201b583e4df03e4f61bfb2505a1c","transactionIndex":"0x0","logIndex":"0x0","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x0000000000000000000000000000000000000000000000000000000000000000","0x000000000000000000000000d1a23aa3c876dd19c4ba0de259090c486ff17ab3","0x0000000000000000000000000000000000000000000000000000000000000001"],"data":"0x","blockNumber":"0x6bab1","blockHash":"0x10e30f0bf2ccbac3104c87cd40db8229cd4fae9a9d9beee3f4dd56a4774ba450","blockTimestamp":"0x69a8575a","transactionHash":"0x51c524df65ebafba0adfede2105cf2e03b2ef1ea3b43a0f4b7e88ae4acf31862","transactionIndex":"0x0","logIndex":"0x0","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xf771029c978d212458b84dc7ce8848bfee5df78d940ea4f0332242aa4679fbfa","0x0000000000000000000000000000000000000000000000000000000000000001","0xced848853a121069d82af994204ef08609373a49470456bd18800ef83a8ceafe","0x000000000000000000000000d1a23aa3c876dd19c4ba0de259090c486ff17ab3"],"data":"0x00000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000080000000000000000000000000000000000000000000000000000000000000000a4331363239314141303200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000954484c2d34353538310000000000000000000000000000000000000000000000","blockNumber":"0x6bab1","blockHash":"0x10e30f0bf2ccbac3104c87cd40db8229cd4fae9a9d9beee3f4dd56a4774ba450","blockTimestamp":"0x69a8575a","transactionHash":"0x51c524df65ebafba0adfede2105cf2e03b2ef1ea3b43a0f4b7e88ae4acf31862","transactionIndex":"0x0","logIndex":"0x1","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xbe978056736fa4b5d6ef48bade11edc88bb6fe9193a2efe99ed9e5b0b41ade9e","0x0000000000000000000000000000000000000000000000000000000000000001","0x000000000000000000000000d1a23aa3c876dd19c4ba0de259090c486ff17ab3"],"data":"0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003","blockNumber":"0x6bab1","blockHash":"0x10e30f0bf2ccbac3104c87cd40db8229cd4fae9a9d9beee3f4dd56a4774ba450","blockTimestamp":"0x69a8575a","transactionHash":"0x51c524df65ebafba0adfede2105cf2e03b2ef1ea3b43a0f4b7e88ae4acf31862","transactionIndex":"0x0","logIndex":"0x2","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6","0x0000000000000000000000000000000000000000000000000000000000000001","0x0b8bf046100d57b0198da70c1489be03d2eef2742173619851858e7f6de50462"],"data":"0x00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000d434e532d4152432d323637333600000000000000000000000000000000000000","blockNumber":"0x6bab1","blockHash":"0x10e30f0bf2ccbac3104c87cd40db8229cd4fae9a9d9beee3f4dd56a4774ba450","blockTimestamp":"0x69a8575a","transactionHash":"0x51c524df65ebafba0adfede2105cf2e03b2ef1ea3b43a0f4b7e88ae4acf31862","transactionIndex":"0x0","logIndex":"0x3","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6","0x0000000000000000000000000000000000000000000000000000000000000001","0xfc9a24d05de428b78faedbc0c6f6eaea03ec016843bafed5034c414bd227b0ed"],"data":"0x00000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000040000000000000000000000000000000000000000000000000000000000000000d434e532d4d43462d323739353300000000000000000000000000000000000000","blockNumber":"0x6bab1","blockHash":"0x10e30f0bf2ccbac3104c87cd40db8229cd4fae9a9d9beee3f4dd56a4774ba450","blockTimestamp":"0x69a8575a","transactionHash":"0x51c524df65ebafba0adfede2105cf2e03b2ef1ea3b43a0f4b7e88ae4acf31862","transactionIndex":"0x0","logIndex":"0x4","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x0000000000000000000000000000000000000000000000000000000000000000","0x000000000000000000000000def9643bba8a4cacd4e10a67bed9927b9d400f1a","0x0000000000000000000000000000000000000000000000000000000000000002"],"data":"0x","blockNumber":"0x6c3b1","blockHash":"0x2ab5319b93f7b2c68bcf7d28eeb06ae5c6cf07c81144acb1c7bb53696b25a3ae","blockTimestamp":"0x69a8b15a","transactionHash":"0x6e7407e5af69f1841aeb03fd79c97aaeb62e81ec185bbdfb62f96416c5a32cc4","transactionIndex":"0x0","logIndex":"0x0","removed":false},

… (the rest is in the original file)
```

## chain\_logs\_2026-12-09.json

[Open the file](inputs/chain_logs_2026-12-09.json) · JSON data, 65 KB

```
{"chainId":480417,"address":"0xf6b9E65E89e914E70eDd08828dfc726DBE5B9efD","fromBlock":2794320,"toBlock":2863440,"pulledAt":"2026-12-10T01:00:09Z","logCount":85,"logs":[
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x0000000000000000000000000000000000000000000000000000000000000000","0x00000000000000000000000040986feedaefd83ec905c8a7acfb9a456845a1dc","0x00000000000000000000000000000000000000000000000000000000000000f5"],"data":"0x","blockNumber":"0x2ab796","blockHash":"0x03d198158944bd2a8fc85b7dea4b5596f2645a845cf51199fed9ae4ee66ba46b","blockTimestamp":"0x6b10384c","transactionHash":"0x68927868defbc3e5162cef0170496a50fe6971a550e09390b40ab703db7be5e3","transactionIndex":"0x0","logIndex":"0x0","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xf771029c978d212458b84dc7ce8848bfee5df78d940ea4f0332242aa4679fbfa","0x00000000000000000000000000000000000000000000000000000000000000f5","0x6151f9f31901d1215f6886af231ef3acbc19b28be605aa1fab5794d1bac50089","0x00000000000000000000000040986feedaefd83ec905c8a7acfb9a456845a1dc"],"data":"0x00000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000080000000000000000000000000000000000000000000000000000000000000000b4332303633333130302d3200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000094246472d33383435340000000000000000000000000000000000000000000000","blockNumber":"0x2ab796","blockHash":"0x03d198158944bd2a8fc85b7dea4b5596f2645a845cf51199fed9ae4ee66ba46b","blockTimestamp":"0x6b10384c","transactionHash":"0x68927868defbc3e5162cef0170496a50fe6971a550e09390b40ab703db7be5e3","transactionIndex":"0x0","logIndex":"0x1","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xbe978056736fa4b5d6ef48bade11edc88bb6fe9193a2efe99ed9e5b0b41ade9e","0x00000000000000000000000000000000000000000000000000000000000000f5","0x00000000000000000000000040986feedaefd83ec905c8a7acfb9a456845a1dc"],"data":"0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001","blockNumber":"0x2ab796","blockHash":"0x03d198158944bd2a8fc85b7dea4b5596f2645a845cf51199fed9ae4ee66ba46b","blockTimestamp":"0x6b10384c","transactionHash":"0x68927868defbc3e5162cef0170496a50fe6971a550e09390b40ab703db7be5e3","transactionIndex":"0x0","logIndex":"0x2","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6","0x00000000000000000000000000000000000000000000000000000000000000f5","0x0f0d1f0a55c7c77446407cfd55c06f4cbf5c09b8589ec2e6ea3208234eb814c4"],"data":"0x0000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000094432362d30303430370000000000000000000000000000000000000000000000","blockNumber":"0x2ab796","blockHash":"0x03d198158944bd2a8fc85b7dea4b5596f2645a845cf51199fed9ae4ee66ba46b","blockTimestamp":"0x6b10384c","transactionHash":"0x68927868defbc3e5162cef0170496a50fe6971a550e09390b40ab703db7be5e3","transactionIndex":"0x0","logIndex":"0x3","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6","0x00000000000000000000000000000000000000000000000000000000000000f5","0x0759f6c4b6225a18552163cd40012b07a1252a7fd25a29c31969c45fdcc1e196"],"data":"0x0000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000094432362d30303431300000000000000000000000000000000000000000000000","blockNumber":"0x2ab796","blockHash":"0x03d198158944bd2a8fc85b7dea4b5596f2645a845cf51199fed9ae4ee66ba46b","blockTimestamp":"0x6b10384c","transactionHash":"0x68927868defbc3e5162cef0170496a50fe6971a550e09390b40ab703db7be5e3","transactionIndex":"0x0","logIndex":"0x4","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6","0x00000000000000000000000000000000000000000000000000000000000000f5","0xc2fd4c1f8481280c715594e465aa1cded57666d94a0b6be5c2eed57069d23efa"],"data":"0x0000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000094432362d30303434340000000000000000000000000000000000000000000000","blockNumber":"0x2ab796","blockHash":"0x03d198158944bd2a8fc85b7dea4b5596f2645a845cf51199fed9ae4ee66ba46b","blockTimestamp":"0x6b10384c","transactionHash":"0x68927868defbc3e5162cef0170496a50fe6971a550e09390b40ab703db7be5e3","transactionIndex":"0x0","logIndex":"0x5","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x0000000000000000000000000000000000000000000000000000000000000000","0x00000000000000000000000040986feedaefd83ec905c8a7acfb9a456845a1dc","0x00000000000000000000000000000000000000000000000000000000000000f6"],"data":"0x","blockNumber":"0x2ab7f6","blockHash":"0xf0a4d87e1ee74bb885ff45344052e92f9269012045cfc3a262658e7ae75753cd","blockTimestamp":"0x6b103c0c","transactionHash":"0xae53fcb021665da0d241765e102b7712a91ec5998e159af4244ad03d98649d6d","transactionIndex":"0x0","logIndex":"0x0","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xf771029c978d212458b84dc7ce8848bfee5df78d940ea4f0332242aa4679fbfa","0x00000000000000000000000000000000000000000000000000000000000000f6","0x2b453b331dd2e48419f009cd4924141ee64e82a71bd61f7d648915b53be6f3a0","0x00000000000000000000000040986feedaefd83ec905c8a7acfb9a456845a1dc"],"data":"0x00000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000080000000000000000000000000000000000000000000000000000000000000000938302d3137382d3033000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000043433333400000000000000000000000000000000000000000000000000000000","blockNumber":"0x2ab7f6","blockHash":"0xf0a4d87e1ee74bb885ff45344052e92f9269012045cfc3a262658e7ae75753cd","blockTimestamp":"0x6b103c0c","transactionHash":"0xae53fcb021665da0d241765e102b7712a91ec5998e159af4244ad03d98649d6d","transactionIndex":"0x0","logIndex":"0x1","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0xbe978056736fa4b5d6ef48bade11edc88bb6fe9193a2efe99ed9e5b0b41ade9e","0x00000000000000000000000000000000000000000000000000000000000000f6","0x00000000000000000000000040986feedaefd83ec905c8a7acfb9a456845a1dc"],"data":"0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001","blockNumber":"0x2ab7f6","blockHash":"0xf0a4d87e1ee74bb885ff45344052e92f9269012045cfc3a262658e7ae75753cd","blockTimestamp":"0x6b103c0c","transactionHash":"0xae53fcb021665da0d241765e102b7712a91ec5998e159af4244ad03d98649d6d","transactionIndex":"0x0","logIndex":"0x2","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6","0x00000000000000000000000000000000000000000000000000000000000000f6","0x0f0d1f0a55c7c77446407cfd55c06f4cbf5c09b8589ec2e6ea3208234eb814c4"],"data":"0x0000000000000000000000000000000000000000000000000000000000000005000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000094432362d30303430370000000000000000000000000000000000000000000000","blockNumber":"0x2ab7f6","blockHash":"0xf0a4d87e1ee74bb885ff45344052e92f9269012045cfc3a262658e7ae75753cd","blockTimestamp":"0x6b103c0c","transactionHash":"0xae53fcb021665da0d241765e102b7712a91ec5998e159af4244ad03d98649d6d","transactionIndex":"0x0","logIndex":"0x3","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6","0x00000000000000000000000000000000000000000000000000000000000000f6","0x0759f6c4b6225a18552163cd40012b07a1252a7fd25a29c31969c45fdcc1e196"],"data":"0x0000000000000000000000000000000000000000000000000000000000000003000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000094432362d30303431300000000000000000000000000000000000000000000000","blockNumber":"0x2ab7f6","blockHash":"0xf0a4d87e1ee74bb885ff45344052e92f9269012045cfc3a262658e7ae75753cd","blockTimestamp":"0x6b103c0c","transactionHash":"0xae53fcb021665da0d241765e102b7712a91ec5998e159af4244ad03d98649d6d","transactionIndex":"0x0","logIndex":"0x4","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6","0x00000000000000000000000000000000000000000000000000000000000000f6","0xebb20d658d411bb18d999ac06426bb1e978f531f041b095fb59f699e6a3dc804"],"data":"0x0000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000094432362d30303434350000000000000000000000000000000000000000000000","blockNumber":"0x2ab7f6","blockHash":"0xf0a4d87e1ee74bb885ff45344052e92f9269012045cfc3a262658e7ae75753cd","blockTimestamp":"0x6b103c0c","transactionHash":"0xae53fcb021665da0d241765e102b7712a91ec5998e159af4244ad03d98649d6d","transactionIndex":"0x0","logIndex":"0x5","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x594ecbb232748236c9cff8eaaa74e558b0cd4ffa7b7c4ee98b6f9bbd2833f1d7","0x00000000000000000000000000000000000000000000000000000000000000d3","0xa663d94178d7b39afc466fda11478c883344f45868e2f032e4e31cc645438170"],"data":"0x0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001e53657269616c206e756d626572207479706f20696e20426c6f636b2031300000","blockNumber":"0x2ab7f6","blockHash":"0xf0a4d87e1ee74bb885ff45344052e92f9269012045cfc3a262658e7ae75753cd","blockTimestamp":"0x6b103c0c","transactionHash":"0x51985530529a9f91396a21804bd7b4fa8075fb0cb3e0e312a9e8dd4333ed1f16","transactionIndex":"0x1","logIndex":"0x6","removed":false},
{"address":"0xf6b9e65e89e914e70edd08828dfc726dbe5b9efd","topics":["0x7e8ce174441b7056b2345f6e048b89db0b7c1172f780c6935573cfde409e29a6","0x00000000000000000000000000000000000000000000000000000000000000d3","0xbf6e78955c01fabbc2613c1089eef437291dbee4f1692e50b174445d41017529"],"data":"0x0000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000004000000000000000000000000000000000000000000000000000000000000000094432362d30303434380000000000000000000000000000000000000000000000","blockNumber":"0x2ab7f6","blockHash":"0xf0a4d87e1ee74bb885ff45344052e92f9269012045cfc3a262658e7ae75753cd","blockTimestamp":"0x6b103c0c","transactionHash":"0x51985530529a9f91396a21804bd7b4fa8075fb0cb3e0e312a9e8dd4333ed1f16","transactionIndex":"0x1","logIndex":"0x7","removed":false},

… (the rest is in the original file)
```

## erp\_inventory\_2026-12-09.csv

[Open the file](inputs/erp_inventory_2026-12-09.csv) · CSV table, 33 KB

| STOCK\_LINE | PN | DESCRIPTION | SERIAL\_NO | MFR | COND | QTY | UOM | STATUS | WHSE | BIN | LOT | RCVD\_DATE | PO\_NO | UNIT\_COST | SO\_NO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SL103108 | QA07930 | FILTER, LUBE |   |   | NE | 15 | EA | IN STOCK | PHX | A17-1 |   | 10/09/2024 | PO20830 | 30.29 |   |
| SL103109 | 775614c | INTEGRATED DRIVE GENERATOR | 0482 | HSD | RP | 1 | EA | IN STOCK | PHX | B08-2 | 24-06 | 10/11/2024 |   | 20921.27 |   |
| SL103111 | M83461-1-116 | PACKING, PREFORMED |   |   | NE | 89 | EA | SOLD | PHX |   |   | 10/14/2024 | PO21135 | 4.07 | SO39615 |
| SL103112 | 285A1010-114 | PROXIMITY SWITCH EU | d8951 | SMT | OH | 1 | EA | IN STOCK | PHX | B05-1 | 24-06 | 10/14/2024 |   | 2463.79 |   |
| SL103113 | 3876210-4 | APU FUEL CONTROL UNIT | 7288 | HNY | AR | 1 | EA | IN STOCK | PHX | F05-2 | 24-06 | 10/14/2024 |   | 5587.14 |   |
| SL103114 | 80-178-03 | OXYGEN MASK REGULATOR | 5381 | ZOD | OH | 1 | EA | SOLD | GYR |   | 24-06 | 10/14/2024 |   | 444.72 | SO35143 |
| SL103117 | 4081600-904 | FLIGHT MGMT COMPUTER | H1155 | HNY | OH | 1 | EA | IN STOCK | PHX | C01-1 | 24-06 | 10/14/2024 |   | 7911.37 |   |
| SL103118 | ABS0367-030 | CLAMP, V-BAND | N/A |   | NE | 1 | EA | IN STOCK | PHX | A09-5 |   | 10/15/2024 | PO21413 | 0.33 |   |
| SL103119 | 3505910-5 | AIR STARTER | H1926 | HNY | AR | 1 | EA | SOLD | PHX |   | 24-06 | 10/15/2024 |   | 3982.01 | SO34999 |
| SL103120 | 65C31007-12 | HYD PUMP, ENGINE DRIVEN | 9271 | PKR | SV | 1 | EA | SOLD | PHX |   | 24-06 | 10/17/2024 |   | 5982.36 | SO34873 |
| SL103121 | 4081600-904 | FLIGHT MGMT COMPUTER | 0180 | HNY | AR | 1 | EA | IN STOCK | PHX | B10-1 | 24-06 | 10/18/2024 |   | 6949.98 |   |
| SL103124 | 4081600-904 | FLIGHT MGMT COMPUTER | 04328 | HNY | AR | 1 | EA | SOLD | PHX |   | 24-06 | 10/18/2024 |   | 8034.05 | SO35062 |
| SL103125 | 10-62044-3 | CABIN PRESSURE CONTROLLER | 2321 | HNY | SV | 1 | EA | SOLD | PHX |   | 24-06 | 10/18/2024 |   | 2381.72 | SO35188 |
| SL103128 | 3505910-5 | AIR STARTER | 08631 | HNY | RP | 1 | EA | SOLD | PHX |   | 24-06 | 10/21/2024 |   | 7055.68 | SO41043 |
| SL103129 | 3-1598-2 | NOSE WHEEL ASSY | 9445-248 | BFG | AR | 1 | EA | SOLD | PHX |   | 24-06 | 10/21/2024 |   | 861.63 | SO34459 |
| SL103131 | 10-62044-3 | CABIN PRESSURE CONTROLLER | T7917 | HNY | AR | 1 | EA | IN STOCK | PHX | A01-3 | 24-06 | 10/21/2024 |   | 2629.24 |   |
| SL103132 | 622-9352-104 | MODE S TRANSPONDER | 9710-939 | CLN | AR | 1 | EA | IN STOCK | PHX | D14-4 | 24-06 | 10/21/2024 |   | 2307.52 |   |
| SL103134 | 80-178-03 | OXYGEN MASK REGULATOR | T4086 | ZOD | SV | 1 | EA | IN STOCK | PHX | D17-2 | 24-06 | 10/21/2024 |   | 473.77 |   |
| SL103136 | 622-9352-104 | MODE S TRANSPONDER | 9430-305 | CLN | SV | 1 | EA | SOLD | PHX |   | 24-06 | 10/22/2024 |   | 2802.14 | SO35260 |
| SL103139 | 1152688-3 | AIR DATA COMPUTER | 06352 | HNY | AR | 1 | EA | IN STOCK | PHX | C18-3 | 24-06 | 10/24/2024 |   | 3551.36 |   |
| SL103140 | 123400-6 | FUEL QTY PROCESSOR | 0939 | SMT | AR | 1 | EA | IN STOCK | PHX | C13-4 | 24-06 | 10/24/2024 |   | 1992.51 |   |
| SL103141 | MS9321-10 | WASHER, KEY | N/A |   | NE | 146 | EA | IN STOCK | PHX | C16-5 | 24-06 | 10/24/2024 | PO20900 | 31.04 |   |
| SL103142 | 5714200-1005 | RUDDER PCU | 0336-799 | PKR | OH | 1 | EA | SOLD | GYR |   | 24-06 | 10/24/2024 |   | 9554.85 | SO34396 |
| SL103145 | MS29513-017 | PACKING | LOT |   | NE | 238 | EA | IN STOCK | PHX | D05-2 |   | 10/28/2024 | PO21795 | 9.64 |   |
| SL103146 | 69-41868-3 | SEAL, DOOR, AFT CARGO | LOT |   | AR | 3 | EA | IN STOCK | PHX | C12-2 | 24-06 | 10/31/2024 | PO20877 | 18.25 |   |
| SL103148 | 622-9352-104 | MODE S TRANSPONDER | 0084 | CLN | AR | 1 | EA | SOLD | GYR |   | 25-02 | 03/20/2025 |   | 2904.70 | SO40629 |
| SL103149 | 3214552-7 | APU STARTER GENERATOR | 0318-190 | HNY | RP | 1 | EA | SOLD | PHX |   | 25-02 | 03/21/2025 |   | 5434.86 | SO40907 |
| SL103151 | AC9380F4010 | FILTER ELEMENT |   |   | NE | 13 | EA | SOLD | PHX |   |   | 03/24/2025 | PO21895 | 36.69 | SO40196 |
| SL103152 | C16291AA02 | DISPLAY UNIT | T3480 | THL | OH | 1 | EA | SOLD | GYR |   | 25-02 | 03/24/2025 |   | 5971.24 | SO36142 |
| SL103153 | 740188F | INTEGRATED DRIVE GENERATOR | 9729-567 | HSD | AR | 1 | EA | IN STOCK | GYR | B14-4 | 25-02 | 03/24/2025 |   | 25018.67 |   |
| SL103154 | 3505910-5 | AIR STARTER | 8798 | HNY | RP | 1 | EA | SOLD | GYR |   | 25-02 | 03/24/2025 |   | 3236.48 | SO40823 |
| SL103157 | 65C31007-12 | HYD PUMP, ENGINE DRIVEN | 9417-239 | PKR | RP | 1 | EA | SOLD | PHX |   | 25-02 | 03/24/2025 |   | 5003.16 | SO40948 |
| SL103158 | D53110-004 | ELEVATOR AILERON COMPUTER | A8200 | THL | OH | 1 | EA | SOLD | PHX |   | 25-02 | 03/24/2025 |   | 8992.33 | SO40930 |
| SL103159 | 762308B | CSD OIL COOLER | 0539-203 | HSD | OH | 1 | EA | SOLD | GYR |   | 25-02 | 03/24/2025 |   | 1575.61 | SO36007 |
| SL103160 | 3505910-5 | AIR STARTER | HNY-16960 | HNY | OH | 1 | EA | SOLD | PHX |   | 25-02 | 03/26/2025 |   | 6029.50 | SO35818 |
| SL103161 | 7001-1B | ENGINE VIBRATION MONITOR | 0132-503 | VIB | OH | 1 | EA | SOLD | PHX |   | 25-02 | 03/26/2025 |   | 2301.92 | SO40839 |
| SL103162 | 3214552-7 | APU STARTER GENERATOR | 04176 | HNY | AR | 1 | EA | IN STOCK | GYR | C16-3 | 25-02 | 03/28/2025 |   | 6956.53 |   |
| SL103163 | C20633100-2 | MAIN WHEEL ASSY | 9281 | BFG | RP | 1 | EA | SOLD | PHX |   | 25-02 | 03/28/2025 |   | 1776.76 | SO40826 |
| SL103164 | 7512 | LAMP, NAV |   |   | NE | 29 | EA | IN STOCK | PHX | B09-2 | 25-02 | 03/28/2025 | PO21885 | 11.13 |   |
| SL103165 | 65C31007-12 | HYD PUMP, ENGINE DRIVEN | 0344-137 | PKR | SV | 1 | EA | SOLD | PHX |   | 25-02 | 03/31/2025 |   | 4663.37 | SO36646 |
| SL103166 | 421200-1017 | AILERON PCU | T7327 | PKR | SV | 1 | EA | SOLD | PHX |   | 25-02 | 03/31/2025 |   | 6675.91 | SO36484 |
| SL103168 | 3505910-5 | AIR STARTER | 2896 | HNY | SV | 1 | EA | SOLD | GYR |   | 25-02 | 03/31/2025 |   | 4757.08 | SO36511 |
| SL103169 | MS20470AD4-6 | RIVET, SOLID |   |   | NE | 8056 | EA | IN STOCK | PHX | F13-2 |   | 03/31/2025 | PO21582 | 23.48 |   |
| SL103170 | 421200-1017 | AILERON PCU | M7086 | PKR | AR | 1 | EA | IN STOCK | PHX | A07-1 | 25-02 | 03/31/2025 |   | 10591.29 |   |
| SL103171 | 740188F | INTEGRATED DRIVE GENERATOR | HSD-12622 | HSD | AR | 1 | EA | RESERVED | PHX | D16-5 | 25-02 | 03/31/2025 |   | 22174.61 |   |
| SL103172 | 822-0987-011 | WX RADAR R/T | B8746 | CLN | RP | 1 | EA | IN STOCK | PHX | A16-4 | 25-02 | 04/01/2025 |   | 3916.22 |   |
| SL103174 | C16291AA02 | DISPLAY UNIT | 08362 | THL | SV | 1 | EA | SOLD | PHX |   | 25-02 | 04/01/2025 |   | 3509.10 | SO36601 |
| SL103175 | C16291AA02 | DISPLAY UNIT | D1606 | THL | OH | 1 | EA | SOLD | PHX |   | 25-02 | 04/01/2025 |   | 5838.57 | SO35881 |
| SL103176 | 65C31007-12 | HYD PUMP, ENGINE DRIVEN | 09484 | PKR | AR | 1 | EA | IN STOCK | PHX | A17-3 | 25-02 | 04/01/2025 |   | 4904.18 |   |
| SL103177 | 3214552-7 | APU STARTER GENERATOR | B1806 | HNY | OH | 1 | EA | SOLD | PHX |   | 25-02 | 04/01/2025 |   | 10017.87 | SO40991 |
| SL103179 | 740188F | INTEGRATED DRIVE GENERATOR | 0370 | HSD | AR | 1 | EA | SOLD | PHX |   | 25-02 | 04/02/2025 |   | 21374.94 | SO36196 |
| SL103180 | 622-9352-104 | MODE S TRANSPONDER | 08905 | CLN | AR | 1 | EA | IN STOCK | PHX | C04-3 | 25-02 | 04/04/2025 |   | 1549.76 |   |
| SL103181 | MS24665-153 | PIN, COTTER |   |   | NE | 1020 | EA | SOLD | PHX |   | 25-02 | 04/07/2025 | PO21084 | 35.33 | SO39270 |
| SL103182 | 4081600-904 | FLIGHT MGMT COMPUTER | 0655 | HNY | AR | 1 | EA | IN STOCK | PHX | D02-3 | 25-05 | 09/10/2025 |   | 11135.51 |   |
| SL103183 | 3505910-5 | AIR STARTER | 0477 | HNY | OH | 1 | EA | SOLD | PHX |   | 25-05 | 09/11/2025 |   | 3233.87 | SO40992 |
| SL103184 | 233N3210-5 | FLAP/SLAT ELECTRONICS UNIT | 0082 | SMT | AR | 1 | EA | IN STOCK | GYR | A14-5 | 25-05 | 09/11/2025 |   | 5533.15 |   |
| SL103185 | NAS1351N3-12 | SCREW, CAP | LOT |   | NE | 429 | EA | IN STOCK | PHX | E17-1 |   | 09/11/2025 | PO21197 | 35.36 |   |
| SL103187 | 129694-4 | PNEUMATIC PRSOV | 0536-145 | HNY | OH | 1 | EA | IN STOCK | PHX | D02-2 | 25-05 | 09/12/2025 |   | 2812.74 |   |
| SL103190 | 1618M-7 | LANDING LIGHT, RETRACTABLE | 0314-529 | GRM | OH | 1 | EA | SOLD | PHX |   | 25-05 | 09/15/2025 |   | 666.18 | SO37906 |

… (241 more rows and more columns in the original file)

## repository\_requirements.docx

[Open the file](inputs/repository_requirements.docx) · Word document, 39 KB

Estrella Aero Material, Inc., Phoenix. Written by Emma Henry (Quality) with Fatima Pena (Records), Ronald Taylor (Sales) and Jack Cox (IT). Agreed December 8, 2026.

#### 1. Why

To answer one trace question today we open a block explorer, the ERP and the scan folder, and match by eye. We want one database that holds all three, keyed so a part, its owner and its paper line up.

#### 2. What goes in

| **Source**             | **File**                    | **How it arrives each Wednesday night**                                                                                           |
|------------------------|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Pedigree contract      | chain_logs\_\<date\>.json   | Raw event logs from our node. Each pull starts 24 hours before the last one ended, so consecutive files overlap. Keep every pull. |
| ERP inventory          | erp_inventory\_\<date\>.csv | Full export. Replaces the previous one.                                                                                           |
| Scan store             | scan_index\_\<date\>.csv    | Full export, one row per filed PDF. APPLIES_TO is a stock line or a teardown lot. Replaces the previous one.                      |
| Wallet and member list | wallets.xlsx                | Kept by hand by Mason Shaw. Same file name every time.                                                                            |

- **Platform.** SQLite, one file, on the IT file server. The loader writes once a week; about six people read through DB Browser and Excel.

- **Loader.** Python 3. Standard library plus openpyxl only; that is all Jack has on the box, and it has no route to the node or the internet. Takes the folder of drop files as an argument.

- **Re-runs.** Running the loader twice on the same files must leave the same contents. A new chain pull adds to what is there.

- **Everything in the log files is kept,** including other members’ parts and contract events we do not report on. Keep the original topics and data so we can decode again later.

- **Unit cost stays out.** Customer auditors will get read access in the spring.

#### 3. Matching and terms

- **Part.** A part number and serial number together. Serials repeat across part numbers. The contract stores both in upper case with spaces removed (see IPartPedigree.sol); the ERP is keyed by hand. Show the ERP text as it was keyed, match on the cleaned form.

- **Current part number.** After a re-identification the ERP line carries the new number. Match on the number the token has now.

- **Bulk lines.** ERP lines with serial blank, N/A or LOT are hardware. Load them; they are never on chain and never an exception.

- **Current stock line.** A part we sold and bought back has two lines. The one with the latest RCVD_DATE is current.

- **Open and closed.** A line is closed if its status is SOLD or SCRAP. Anything else is open.

- **Ours.** The token is held by any wallet listed under ESA, retired ones included.

- **Unknown wallets.** Some parts have been sold on to holders who are not on the wallet list. Show the address.

- **Live document.** Anchored and not revoked.

- **Times.** Store UTC, show Phoenix time.

#### 4. Views

Please use these names; the Excel workbooks will point at them. Extra columns are fine.

| **View**         | **One row per**                                                | **Must show**                                                                                                                                                                                                                   |
|------------------|----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| part_current     | token, ours or not                                             | token ID, current part number, serial, holder address and company, ours yes/no, chain status, current stock line with its ERP status, condition, warehouse, bin and lot, time of last chain event                               |
| part_history     | chain event that concerns a token                              | token ID, part number, serial, time, block, transaction hash, event name, plain-English detail (who to whom, status from and to, which document). In the order it happened on chain. This is what Ronald prints for a customer. |
| document_check   | anchored document, per token                                   | token ID, stock line, document type, reference, hash, time anchored, live or revoked, whether the hash is in the scan index and under which file name                                                                           |
| unanchored_scans | scan index row whose hash has never been anchored to any token | document ID, type, what it applies to, file name, date scanned                                                                                                                                                                  |
| exceptions       | problem found (section 5)                                      | code, stock line, token ID, part number, serial, document reference where there is one, short detail                                                                                                                            |

#### 5. Exception codes

Quality works this list every Thursday morning. A part can appear under more than one code.

| **Code**          | **When**                                                                                                              |
|-------------------|-----------------------------------------------------------------------------------------------------------------------|
| NOT_REGISTERED    | Current line is open and no token matches the part.                                                                   |
| OWNER_MISMATCH    | Current line is open, but the token is not ours.                                                                      |
| TRANSFER_PENDING  | Current line is SOLD, but the token is still ours.                                                                    |
| SCRAP_NOT_POSTED  | Current line is SCRAP, but chain status is not Scrapped.                                                              |
| NO_STOCK_LINE     | Token is ours and no ERP line matches the part.                                                                       |
| NO_RELEASE_CERT   | Current line is open in condition NE, OH, RP or SV, a token matches, and the token has no live 8130-3 or EASA Form 1. |
| HASH_NOT_IN_INDEX | Token is ours and a live document on it has a hash that is not in the scan index. One row per token and document.     |

#### 6. Questions it has to answer

- How many parts do we hold on chain, and how many are in each chain status?

- Who has held this serial, from when to when, and what paper came with it?

- Which teardown report and non-incident statement cover this part, and which other parts do they cover?

- Which parts did we sell to a given customer, and has title moved for each?

- Is the PDF in the scan store the same file that was anchored?

## scan\_index\_2026-12-09.csv

[Open the file](inputs/scan_index_2026-12-09.csv) · CSV table, 60 KB

| DOC\_ID | DOC\_TYPE | APPLIES\_TO | FILE\_NAME | PAGES | SCANNED | SCANNED\_BY | SHA256 |
|---|---|---|---|---|---|---|---|
| D26-00001 | NIS | LOT 25-02 | NIS\_LOT25-02.pdf | 5 | 2026-03-05 11:57 | FP | C2DAB149A4995DB686148ECF96AEF5545B3CB3AB9E9AF96FAB632127CBD3BA40 |
| D26-00002 | NIS | LOT 26-01 | NIS\_LOT26-01.pdf | 4 | 2026-03-06 08:57 | FP | 971DA8D28F624D72B3691079E4360B5F7980AB80C86BC6C40D427A4F409CC3D8 |
| D26-00003 | NIS | LOT 25-05 | NIS\_LOT25-05.pdf | 4 | 2026-03-06 11:26 | FP | 7DDF6D5D6B93422A263370C0B57550E69D9191A3917B0EAC20521506E09B51A2 |
| D26-00004 | TDR | LOT 26-01 | TDR\_LOT26-01.pdf | 72 | 2026-03-09 07:03 | FP | 47796E189A12DCE03412BA9FC7988D67F6FBE559FD5AD614818B6B521D3B4C52 |
| D26-00005 | TDR | LOT 25-02 | TDR\_LOT25-02.pdf | 42 | 2026-03-09 07:17 | FP | 95D342660A11F118AE1A6A5887EAF861B7D363574AF2385C24153B4A56703D56 |
| D26-00006 | ATA106 | SL103158 | ATA106\_SL103158.pdf | 1 | 2026-03-09 08:54 | FP | 583BA8173EDDA5A054346F7C7B8EFEE2BDE69891C68D281C63B1AE0669921AA0 |
| D26-00007 | TDR | LOT 25-05 | TDR\_LOT25-05.pdf | 50 | 2026-03-09 09:28 | MS | 7B3F74187C9DB22FAD88D8A557DB40D304AE4ADB23996CEF3FB415E09182E9F2 |
| D26-00008 | ATA106 | SL103251 | ATA106\_SL103251.pdf | 2 | 2026-03-09 09:54 | FP | 20856F680DF5467C96BBBA268DC438894E6532757B7A2365E363AA235FD6ED07 |
| D26-00009 | NIS | LOT 24-06 | NIS\_LOT24-06.pdf | 4 | 2026-03-09 12:43 | FP | 0B60E1C54D5D27400ECAF09ADDCF7424C9EB2406142CE49DAB1DD4174598E461 |
| D26-00010 | ATA106 | SL103247 | ATA106\_SL103247.pdf | 2 | 2026-03-09 12:44 | FP | 80E8EC8E32039F9AF4B76F5CF2710D0772E34ADB496DCBA397E6B4FD59896918 |
| D26-00011 | ATA106 | SL103172 | ATA106\_SL103172.pdf | 2 | 2026-03-09 15:26 | FP | E26A123F59B6FDA7F7D47BB37FB980D6F67D6D22475EA667AB1CF61EBA56BC11 |
| D26-00012 | ATA106 | SL103249 | ATA106\_SL103249.pdf | 1 | 2026-03-09 15:48 | FP | 90B9C04750A121031D7320133CD0CC6FA40A02AA7F5C6FE51972E8F1BDA963CD |
| D26-00013 | ATA106 | SL103254 | ATA106\_SL103254.pdf | 1 | 2026-03-09 16:07 | MS | 51F36D90A5C3A403568135F9642635FBD1EE40D877B2F34092378952E18CF292 |
| D26-00014 | ATA106 | SL103245 | ATA106\_SL103245.pdf | 1 | 2026-03-09 16:10 | FP | 8C14E14CD1659FACEDC4ECEAF1225B40CDFD850B10933FC2A1D40BA1011EF0D0 |
| D26-00015 | ATA106 | SL103257 | ATA106\_SL103257.pdf | 2 | 2026-03-09 16:24 | FP | A175DF86167EA80EB3B4CEDA3FDA2A9C68B661CB224EE3F7791463C1AD9A9837 |
| D26-00016 | ATA106 | SL103182 | ATA106\_SL103182.pdf | 1 | 2026-03-10 10:23 | FP | 95104DB5A73B2B6C9AC1090C3ABDF5C176F4A8C604BC7280978F2B542FD3CEED |
| D26-00017 | ATA106 | SL103163 | ATA106\_SL103163.pdf | 2 | 2026-03-10 13:23 | FP | 635F2DC9318F1EED961FCAABFE74809683C444CFFCB7C906117A7C4055D3C537 |
| D26-00018 | ATA106 | SL103260 | ATA106\_SL103260.pdf | 2 | 2026-03-10 14:25 | FP | B4D648A8A8D52D977E5FC290B0AD64703CBAC15E939B945CFEC74ADB8E45A2FD |
| D26-00019 | ATA106 | SL103246 | ATA106\_SL103246.pdf | 1 | 2026-03-10 15:14 | MS | 482DFDACA387A34A066BEFF4F47A6B4C6D6EAE094A4D5A1AC45DF6A3418EF629 |
| D26-00020 | ATA106 | SL103204 | ATA106\_SL103204.pdf | 2 | 2026-03-10 16:25 | FP | E96ED37E3402C51418FF1482A29D062ED34E31C44BD87B0D3012E1CC336CC288 |
| D26-00021 | ATA106 | SL103162 | ATA106\_SL103162.pdf | 2 | 2026-04-29 08:20 | MS | FED89BF318B69BEC384FF0AC40412CB772C122E5CFAC8CED1AF1FC5D5E156090 |
| D26-00022 | ATA106 | SL103267 | ATA106\_SL103267.pdf | 1 | 2026-03-11 08:47 | MS | DFE16B9FE0727B113468E04278F5C10510EB72723050F61D4C2B0F0840C91CFE |
| D26-00023 | ATA106 | SL103157 | ATA106\_SL103157.pdf | 2 | 2026-03-11 09:35 | FP | 6040471CC9C1216BCB62ABAECEA3B00F8B13E1102449D04AE366EA0AE38B62BB |
| D26-00024 | TDR | LOT 24-06 | TDR\_LOT24-06.pdf | 67 | 2026-03-11 10:46 | MS | ADBC0A1D2D3E700427D1EC6B05ED4410AE04A7986E35B6369EC07BA0CB943E7B |
| D26-00025 | ATA106 | SL103261 | ATA106\_SL103261.pdf | 1 | 2026-03-11 11:28 | FP | B28970E0AFCE9CCD2A01C9794F2D801CE4D1E50A292EB6F71871046FAB117252 |
| D26-00026 | ATA106 | SL103184 | ATA106\_SL103184.pdf | 2 | 2026-03-11 11:40 | MS | 7931815752F34BCA62C9D5F36C7453F9C84CDFBD7D9B4FB8B3A98C6CE7A404E9 |
| D26-00027 | ATA106 | SL103256 | ATA106\_SL103256.pdf | 1 | 2026-03-11 12:24 | FP | 7EE94771D599365874EAE82DA728E92BB186E251D7307157773C13A4E8A8FAB2 |
| D26-00028 | ATA106 | SL103134 | ATA106\_SL103134.pdf | 1 | 2026-03-11 14:05 | FP | AFA9637A8231C93FDA08779F56943E87B40320DE91E4800976D4B3B3D112F058 |
| D26-00029 | ATA106 | SL103121 | ATA106\_SL103121.pdf | 1 | 2026-03-11 15:49 | MS | B1CEFCEB4229A87026F6A94372E1843D64B271E018B164419F114FCEF9819943 |
| D26-00030 | ATA106 | SL103253 | ATA106\_SL103253.pdf | 2 | 2026-03-11 16:48 | FP | 5575E5ACFC2415E66F3839F974BCC2FE388BBA6ED77145B08AF24171CFCC3DE2 |
| D26-00031 | ATA106 | SL103248 | ATA106\_SL103248.pdf | 2 | 2026-03-11 17:14 | FP | D8EED1177F3BA56A4A2E31868C97C5C7F5F01468B0CED3908BF4CA5319FF6363 |
| D26-00032 | ATA106 | SL103153 | ATA106\_SL103153.pdf | 1 | 2026-03-11 17:27 | MS | FBEEFDBDB1CBA5E4EF1127AC81BE43DF69059C34DFB925AC7FD2CE1360FEFB60 |
| D26-00033 | ATA106 | SL103278 | ATA106\_SL103278.pdf | 1 | 2026-03-12 11:17 | MS | 1886EA4141BA54448FEC8E9DCAA5CEAB1A0CB4928057F9C1DF5C7CE6AF16AB60 |
| D26-00034 | ATA106 | SL103269 | ATA106\_SL103269.pdf | 2 | 2026-03-12 12:26 | FP | 4A4A07C3E7C8DD4E95CB35B8F30C66EB14A94E2044270FC528E805784FBA53C6 |
| D26-00035 | ATA106 | SL103225 | ATA106\_SL103225.pdf | 2 | 2026-03-12 15:18 | MS | F5C9F672D844287E2CF799A3B7BC764ADDB0DDED23D786391F9BD8BD2D3DFDCF |
| D26-00036 | ATA106 | SL103276 | ATA106\_SL103276.pdf | 1 | 2026-03-12 15:58 | MS | FEDB1495033AD3424C0353A1EEFAFD3BABFD3F37A6E95370E76A209CE63ED04E |
| D26-00037 | ATA106 | SL103240 | ATA106\_SL103240.pdf | 1 | 2026-03-13 07:36 | MS | 0670FA4D7E7B033A0BDEECCC7EFEF4C5B183769BB1E55D7BF2F891CBEF4C4151 |
| D26-00038 | ATA106 | SL103275 | ATA106\_SL103275.pdf | 1 | 2026-03-13 09:47 | FP | 02FC23B864017ACF6B8C073BCE743B19FC670997DD372370EA29C4345B7784B0 |
| D26-00039 | ATA106 | SL103263 | ATA106\_SL103263.pdf | 2 | 2026-03-13 11:32 | FP | D413DDEAFCD7FF47296C9E74225618A72EC34F27F1134F0ABE209E514F794A06 |
| D26-00040 | ATA106 | SL103193 | ATA106\_SL103193.pdf | 1 | 2026-03-13 15:06 | FP | BD71D0422BE9182FAC8F3D42F19D053A05C104FFFBF4FAF21B5D0F36EE50770B |
| D26-00041 | ATA106 | SL103274 | ATA106\_SL103274.pdf | 2 | 2026-03-13 15:40 | MS | 84AEA0683FFE8E42CCC83FCD61932D32835E7343B3C408C798A5C90630E4BF62 |
| D26-00042 | ATA106 | SL103272 | ATA106\_SL103272.pdf | 2 | 2026-03-16 08:28 | FP | B274542EB2427AFE13758DF77D34C86D735AE0411BBF9333BAFF10B1BB3E0D73 |
| D26-00043 | ATA106 | SL103176 | ATA106\_SL103176.pdf | 1 | 2026-03-16 09:39 | FP | F2AEF94BF7351AF356AC93A28ACC350974BF0C5B3BCEA17883EFD23A347E0EFE |
| D26-00044 | ATA106 | SL103154 | ATA106\_SL103154.pdf | 2 | 2026-03-16 09:46 | FP | 62B4E763C7669F1AE169389AA48FCB12534EDE1BB1A59CD5C15300876CE13FF1 |
| D26-00045 | ATA106 | SL103285 | ATA106\_SL103285.pdf | 1 | 2026-03-16 12:04 | MS | 47702C4A8F1A78A242FD0A1FE4D662FAEF5BE824CDA5786817DFE41ED9F3D4EC |
| D26-00046 | ATA106 | SL103262 | ATA106\_SL103262.pdf | 1 | 2026-03-16 14:12 | FP | 69A5D36207F19D4FE48D33A8C7E2A4C3C23A3DAFD02ED9BE776ED25711BB8087 |
| D26-00047 | ATA106 | SL103283 | ATA106\_SL103283.pdf | 1 | 2026-03-16 14:48 | MS | A8A5E8C2BE303A409006BC44860DC57F6D04467FA0B56FF6C94B5E5BFDD68839 |
| D26-00048 | ATA106 | SL103266 | ATA106\_SL103266.pdf | 1 | 2026-03-16 14:49 | FP | B3FB46AA99A77051CA332A23DC77C22FB0C32C3E602BFFFE2A74D57D0CBF8E48 |
| D26-00049 | ATA106 | SL103277 | ATA106\_SL103277.pdf | 1 | 2026-03-16 16:57 | FP | D70FF7E7E638816BFE544FF84925FD425C3DC547E327FC7533B877A70AE6FDB7 |
| D26-00050 | ATA106 | SL103109 | ATA106\_SL103109.pdf | 1 | 2026-04-22 16:44 | FP | 68A03E457DDB092DAB7D1FB7494D7EACB2C3F64F9A88921AFF142724D92A379B |
| D26-00051 | ATA106 | SL103132 | ATA106\_SL103132.pdf | 1 | 2026-03-17 14:26 | FP | FB23FF0B133A5A312280A3B99872180FB22778CCE685550A64B71E29BBA4663C |
| D26-00052 | ATA106 | SL103238 | ATA106\_SL103238.pdf | 2 | 2026-03-17 14:35 | FP | EC41B86C3697DCDE9CE37CBC7CD516542FD3DC2D985BDFC449DD92FD905EF87C |
| D26-00053 | ATA106 | SL103284 | ATA106\_SL103284.pdf | 1 | 2026-03-17 14:41 | FP | A30DE4FDA146D8B5E7886451254BFDBCCE04A338440A88190146C481DB88F26C |
| D26-00054 | ATA106 | SL103241 | ATA106\_SL103241.pdf | 1 | 2026-05-06 09:33 | FP | 598DD3FDA728BEA6CB29574AFA4AFDDEA5DB444194982B536AD5211243ECA874 |
| D26-00055 | ATA106 | SL103183 | ATA106\_SL103183.pdf | 2 | 2026-03-18 16:21 | FP | CFB2B6A7C6FC6AEF939B4F2774C3DDE1651EF4C05E93B5F15C6EE75351E3374B |
| D26-00056 | ATA106 | SL103208 | ATA106\_SL103208.pdf | 1 | 2026-03-19 10:16 | FP | 8903DE1136EDCADB207F8400C84F0FC10122BA2859FC3F8CC6DFDE06945D5E47 |
| D26-00057 | ATA106 | SL103187 | ATA106\_SL103187.pdf | 1 | 2026-03-20 10:52 | FP | 20029CAB4A1674F5B9993BA2C3EB3C8A95A0DC3AAD922FFD3097375CD7CBCBA5 |
| D26-00058 | ATA106 | SL103128 | ATA106\_SL103128.pdf | 1 | 2026-03-23 11:54 | MS | 6DD10E3CC7BB77CA891DAC930081D1CF4041FD642022D946DDB7710B55BEEACB |
| D26-00059 | ATA106 | SL103112 | ATA106\_SL103112.pdf | 1 | 2026-03-23 13:03 | FP | F71A7E925DB01035AD37CC5F20998C0FA7DAB71A41DCCFA04506477544B204F3 |

… (405 more rows in the original file)

## wallets.xlsx

[Open the file](inputs/wallets.xlsx) · Excel workbook, 8 KB

**Sheet: Wallets**

| ADDRESS | ORG\_ID | LABEL | ROLE | ADDED | RETIRED | NOTES |
|---|---|---|---|---|---|---|
| 0x40986FEeDAefD83Ec905c8a7AcFB9A456845A1dC | ESA | Receiving | Mints and takes delivery | 2026-02-20 |   |   |
| 0x3dbBaF59cEA55afdf0c8c584B8C8402B22B1EC01 | ESA | Inventory 1 | Stock | 2026-02-20 | 2026-08-14 | Retired at key rotation 8/14. Stragglers still on it are ours. |
| 0x7420eBedbd340489724A82BFa4a8287871C15Fcf | ESA | Inventory 2 | Stock | 2026-08-12 |   | Hardware signer, replaces Inventory 1 |
| 0x431d602503241f60f7c29C253dE7282CD0EE23f7 | PRA | Primary | Member | 2026-02-17 |   |   |
| 0xFf89599A7E222E4Ec9eB658816df107F5894107D | TAS | Primary | Member | 2026-02-26 |   |   |
| 0xd1A23aA3C876dD19c4BA0dE259090c486FF17Ab3 | CNS | Primary | Member | 2026-02-17 |   |   |
| 0xF82a49D9bBaFe68aC0536952A9290d4Ef73c0426 | LBA | Primary | Member | 2026-02-20 |   |   |
| 0xE314de5842fa34aDFF72462077426da63Dd5417a | GMA | Primary | Member | 2026-02-24 |   |   |
| 0xA3a4fdb475Aba80Ac05f0797712FF954749a92B5 | TSA | Primary | Member | 2026-02-26 |   |   |
| 0x0E11B00Fd209A3CF7352C58D09bfaEf76e62c767 | HPR | Primary | Member | 2026-02-17 |   |   |
| 0xeE966Ca33C2bdceacDbF1d934D1C3A088b11Ac6A | BKA | Primary | Member | 2026-02-26 |   |   |
| 0xDEF9643bbA8a4cAcD4E10a67beD9927b9D400f1a | SVC | Primary | Member | 2026-02-26 |   |   |
| 0xfb0F23b995A7e7c45a5AB532Cde0Ad5c33054AE7 | NOR | Primary | Member | 2026-06-09 |   |   |
| 0xae8Ec37297e31Dd327C6cA3F7B1f75A0A64A5415 | OKL | Primary | Member | 2026-02-24 |   |   |
| 0xEBE36250C1dBc1Bb9B5B0606311b468B47461a40 | JTL | Primary | Member | 2026-06-09 |   |   |
| 0x6eDB2A8006d7414e6C3dA3b8444f1F7efC013cA9 | GMA | Heavy check, MOB | Member | 2026-07-15 |   | Second wallet, same company |
| 0x7Ba17F1BE3e534c009A71da4d02a867FEe008A0e | WPPN | Network admin | Operator | 2026-01-12 |   | Grants registrant rights. Never holds parts |

**Sheet: Organizations**

| ORG\_ID | NAME | TYPE | CERT\_NO | LOCATION | ERP\_CUST |
|---|---|---|---|---|---|
| ESA | Estrella Aero Material, Inc. | Parts distributor |   | Phoenix, AZ |   |
| PRA | Painted Rock Airmotive, LLC | Repair station | P7KR418Y | Chandler, AZ | PAINRK |
| TAS | Tres Alamos Aircraft Salvage | Teardown |   | Marana, AZ | TRESAL |
| CNS | Cascade Narrowbody Spares, Inc. | Parts distributor |   | Everett, WA | CASCNB |
| LBA | Lone Butte Avionics | Repair station | L8BR207X | Mesa, AZ | LONEBU |
| GMA | Gulf Meridian Airways | Air carrier | GMDA881F | Mobile, AL | GULFME |
| TSA | Tri-Summit Air Cargo | Air carrier | TSQA309C | Wilmington, OH | TRISUM |
| HPR | High Plains Regional Airlines | Air carrier | HPRA552K | Wichita, KS | HIPLNS |
| BKA | Breakwater Aero Support Ltd. | Parts distributor |   | Shannon, Ireland | BRKWTR |
| SVC | Sun Valley Component Services | Repair station | S4VR966Y | Phoenix, AZ | SUNVAL |
| NOR | Norteño Aeropartes S.A. de C.V. | Parts distributor |   | Querétaro, Mexico | NORTEA |
| OKL | Okaloosa Landing Gear &amp; Hydraulics | Repair station | O3KR714Y | Crestview, FL | OKALAN |
| JTL | Jetline Leasing Partners | Lessor |   | Scottsdale, AZ | JETLNE |
| WPPN | Western Parts Pedigree Network | Consortium |   | Phoenix, AZ |   |
