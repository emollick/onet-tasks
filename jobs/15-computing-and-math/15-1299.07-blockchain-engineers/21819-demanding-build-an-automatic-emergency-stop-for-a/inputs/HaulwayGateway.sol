// SPDX-License-Identifier: UNLICENSED
// Barton Ridge Fleet Payments - Settlement Platform
// HaulwayGateway: the Haulway end of the bridge, and the bank redemption desk.
// Implementation v1.3.0, verified 2026-04-16.
pragma solidity 0.8.24;

import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {ECDSA} from "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";
import {MessageHashUtils} from "@openzeppelin/contracts/utils/cryptography/MessageHashUtils.sol";
import {SettlementDollar} from "./SettlementDollar.sol";

contract HaulwayGateway is AccessControlUpgradeable, UUPSUpgradeable {
    // DEFAULT_ADMIN_ROLE is held by the Haulway TimelockController only.
    bytes32 public constant COUNCIL_ROLE  = keccak256("COUNCIL_ROLE");
    bytes32 public constant GUARDIAN_ROLE = keccak256("GUARDIAN_ROLE");
    bytes32 public constant OPERATOR_ROLE = keccak256("OPERATOR_ROLE");

    SettlementDollar public brsd;
    uint64  public burnNonce;
    uint64  public redemptionNonce;
    uint256 public flatFee;                    // 4.00 BRSD
    bool    public mintPaused;

    address[5] public relayers;
    uint8      public threshold;               // 3
    mapping(bytes32 => bool) public minted;

    event Minted(uint64 indexed depNonce, uint64 depBlock, bytes32 depTx, address to, uint256 amount, uint8 signerMask);
    event CouncilMint(string ref, address to, uint256 amount);
    event BurnToEthereum(uint64 indexed burnNonce, address indexed from, address ethTo, uint256 amount, uint256 fee);
    event BankRedemption(uint64 indexed ref, address indexed from, uint256 amount, string acctToken);
    event MintPaused(address by);
    event MintResumed(address by);
    event RelayerSetChanged(uint8 index, address oldKey, address newKey, uint8 threshold);

    /// @notice Issues BRSD against a deposit on Ethereum.
    function mint(
        uint64 depNonce,
        uint64 depBlock,
        bytes32 depTx,
        address to,
        uint256 amount,
        bytes[] calldata sigs
    ) external {
        require(!mintPaused, "mint paused");
        bytes32 mid = keccak256(abi.encode(depNonce, depBlock, depTx, to, amount));
        require(!minted[mid], "seen");
        uint8 mask = _checkSigs(mid, sigs);
        minted[mid] = true;
        brsd.mint(to, amount);
        emit Minted(depNonce, depBlock, depTx, to, amount, mask);
    }

    /// @notice Issues BRSD against USDC that Treasury has sent to the vault directly.
    function councilMint(string calldata ref, address to, uint256 amount) external onlyRole(COUNCIL_ROLE) {
        brsd.mint(to, amount);
        emit CouncilMint(ref, to, amount);
    }

    /// @notice Burns BRSD for USDC on Ethereum. The vault pays amount less fee.
    function burnToEthereum(uint256 amount, address ethTo) external {
        require(amount > flatFee, "amount");
        brsd.burnFrom(msg.sender, amount);
        emit BurnToEthereum(++burnNonce, msg.sender, ethTo, amount, flatFee);
    }

    /// @notice Burns BRSD for dollars in a bank account on file. Treasury Operations builds the ACH file from this event.
    function redeemToBank(uint256 amount, string calldata acctToken) external {
        brsd.burnFrom(msg.sender, amount);
        emit BankRedemption(++redemptionNonce, msg.sender, amount, acctToken);
    }

    function pauseMint() external onlyRole(GUARDIAN_ROLE) {
        mintPaused = true;
        emit MintPaused(msg.sender);
    }

    function resumeMint() external onlyRole(OPERATOR_ROLE) {
        mintPaused = false;
        emit MintResumed(msg.sender);
    }

    function setRelayer(uint8 index, address newKey) external onlyRole(DEFAULT_ADMIN_ROLE) {
        address old = relayers[index - 1];
        relayers[index - 1] = newKey;
        emit RelayerSetChanged(index, old, newKey, threshold);
    }

    function _authorizeUpgrade(address) internal override onlyRole(DEFAULT_ADMIN_ROLE) {}

    function _checkSigs(bytes32 id, bytes[] calldata sigs) internal view returns (uint8 mask) {
        bytes32 digest = MessageHashUtils.toEthSignedMessageHash(
            keccak256(abi.encode(block.chainid, address(this), id))
        );
        uint8 n;
        for (uint256 i = 0; i < sigs.length; i++) {
            address who = ECDSA.recover(digest, sigs[i]);
            for (uint8 j = 0; j < 5; j++) {
                if (relayers[j] == who && (mask & (uint8(1) << j)) == 0) {
                    mask |= uint8(1) << j;
                    n++;
                }
            }
        }
        require(n >= threshold, "sigs");
    }

    uint256[40] private __gap;
}
