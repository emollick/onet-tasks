// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {OwnableUpgradeable} from "@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol";
import {ECDSA} from "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";

/// @title GrainSettlement V2
/// @notice Upgrade in place of GrainSettlementV1 (CN-2026-07). Storage is append-only from V1.
///         New in V2: cUSD, more than one payee on an order, more than one payment on a
///         ticket, batches, held payouts.
contract GrainSettlementV2 is UUPSUpgradeable, OwnableUpgradeable {
    // ---------------------------------------------------------------- V1 types

    struct SettlementOrderV1 {
        bytes32 ticketId;
        address grower;
        address payee;
        uint256 gross;
        uint256 checkoff;
        uint256 nonce;
        uint256 deadline;
    }

    struct Settlement {
        address grower;
        address payee;
        uint256 gross;
        uint256 checkoff;
        uint8 state; // 0 none, 1 paid, 2 void
    }

    // ---------------------------------------------------------------- V2 types

    struct Payee {
        address payee;
        uint16 bps;
    }

    struct SettlementOrder {
        bytes32 ticketId;
        address grower;
        Payee[] payees;
        uint256 gross;
        uint256 checkoff;
        uint256 nonce;
        uint64 deadline;
        bytes32 site;
    }

    struct Leg {
        address grower;
        address payee;
        uint256 gross;
        uint256 checkoff;
        uint8 state; // 1 paid, 2 void, 3 held
    }

    bytes32 internal constant DOMAIN_TYPEHASH = keccak256(
        "EIP712Domain(string name,string version,uint256 chainId,address verifyingContract)"
    );
    bytes32 internal constant ORDER_V1_TYPEHASH = keccak256(
        "SettlementOrder(bytes32 ticketId,address grower,address payee,uint256 gross,uint256 checkoff,uint256 nonce,uint256 deadline)"
    );
    bytes32 internal constant PAYEE_TYPEHASH = keccak256("Payee(address payee,uint16 bps)");
    bytes32 internal constant ORDER_TYPEHASH = keccak256(
        "SettlementOrder(bytes32 ticketId,address grower,Payee[] payees,uint256 gross,uint256 checkoff,uint256 nonce,uint64 deadline,bytes32 site)Payee(address payee,uint16 bps)"
    );

    uint256 internal constant V1_SCALE = 1e12; // 18-decimal order amounts to 6
    uint256 public constant LEGACY_SUNSET = 1796083200;

    // ---------------------------------------------------------------- storage (V1 order, do not touch)

    IERC20 public token;
    address public treasury;
    mapping(address => bool) public siteSigner;
    mapping(address => mapping(uint256 => bool)) public usedNonce;
    mapping(bytes32 => Settlement) public settlements;

    // ---------------------------------------------------------------- storage added in V2

    IERC20 public cusd; // 6 decimals
    mapping(bytes32 => Leg[]) internal _legs;

    event SettlementPosted(
        bytes32 indexed ticketId, address grower, address indexed payee, uint256 gross, uint256 checkoff
    );
    event SettlementVoided(bytes32 indexed ticketId, address indexed payee, uint256 amount);
    event PayoutHeld(bytes32 indexed ticketId, address indexed payee, uint256 amount);
    event HeldReleased(bytes32 indexed ticketId, address indexed payee, uint256 amount);

    function initializeV2(IERC20 cusd_) external reinitializer(2) {
        cusd = cusd_;
    }

    function setSite(address signer, bool ok) external onlyOwner {
        siteSigner[signer] = ok;
    }

    // ---------------------------------------------------------------- settle

    /// @notice 2.x elevator orders. Same selector and signature as V1.
    function settle(SettlementOrderV1 calldata o, bytes calldata sig) external {
        require(block.timestamp < LEGACY_SUNSET, "LEGACY_CLOSED");
        require(block.timestamp < o.deadline, "EXPIRED");
        require(o.gross > o.checkoff, "AMOUNT");
        _spend(keccak256(abi.encodePacked(hex"1901", _domainSeparator("1"), _hashV1(o))), sig, o.nonce);
        _pay(o.ticketId, o.grower, o.payee, o.gross / V1_SCALE, o.checkoff / V1_SCALE);
    }

    function settle(SettlementOrder calldata o, bytes calldata sig) public {
        require(block.timestamp < o.deadline, "EXPIRED");
        require(o.gross > o.checkoff, "AMOUNT");
        _spend(keccak256(abi.encodePacked(hex"1901", _domainSeparator("2"), _hash(o))), sig, o.nonce);

        uint256 n = o.payees.length;
        uint256 grossLeft = o.gross;
        uint256 checkoffLeft = o.checkoff;
        uint256 bps;
        address prev;
        for (uint256 i; i < n; ++i) {
            Payee calldata p = o.payees[i];
            require(p.payee > prev, "PAYEE_ORDER");
            require(p.bps != 0, "PAYEE_BPS");
            prev = p.payee;
            bps += p.bps;
            uint256 g = i == n - 1 ? grossLeft : o.gross * p.bps / 10_000;
            uint256 c = i == n - 1 ? checkoffLeft : o.checkoff * p.bps / 10_000;
            grossLeft -= g;
            checkoffLeft -= c;
            _pay(o.ticketId, o.grower, p.payee, g, c);
        }
        require(bps == 10_000, "PAYEE_BPS");
    }

    function settleBatch(SettlementOrder[] calldata os, bytes[] calldata sigs) external {
        require(os.length == sigs.length, "LENGTH");
        for (uint256 i; i < os.length; ++i) settle(os[i], sigs[i]);
    }

    function _pay(bytes32 ticketId, address grower, address payee, uint256 gross, uint256 checkoff) internal {
        uint256 net = gross - checkoff;
        emit SettlementPosted(ticketId, grower, payee, gross, checkoff);
        bool sent = _tryTransfer(payee, net);
        _legs[ticketId].push(Leg(grower, payee, gross, checkoff, sent ? 1 : 3));
        if (!sent) emit PayoutHeld(ticketId, payee, net);
    }

    /// @dev cUSD reverts for a wallet the custodian has not cleared. One payee that isn't
    ///      cleared must not stop the others, so the leg is held and the money stays put.
    function _tryTransfer(address to, uint256 amount) internal returns (bool) {
        try cusd.transferFrom(treasury, to, amount) returns (bool ok) {
            return ok;
        } catch {
            return false;
        }
    }

    function releaseHeld(bytes32 ticketId, uint256 i) external {
        Leg storage l = _legs[ticketId][i];
        require(l.state == 3, "NOT_HELD");
        l.state = 1;
        uint256 net = l.gross - l.checkoff;
        emit HeldReleased(ticketId, l.payee, net);
        require(cusd.transferFrom(treasury, l.payee, net), "TRANSFER");
    }

    // ---------------------------------------------------------------- void

    function voidSettlement(bytes32 ticketId) external onlyOwner {
        Settlement storage s = settlements[ticketId];
        if (s.state == 1) {
            s.state = 2;
            uint256 amount = s.gross - s.checkoff;
            emit SettlementVoided(ticketId, s.payee, amount);
            require(token.transferFrom(s.payee, treasury, amount), "TRANSFER");
            return;
        }
        Leg[] storage ls = _legs[ticketId];
        uint256 hit;
        for (uint256 i; i < ls.length; ++i) {
            Leg storage l = ls[i];
            if (l.state == 2) continue;
            bool paid = l.state == 1;
            l.state = 2;
            uint256 net = l.gross - l.checkoff;
            emit SettlementVoided(ticketId, l.payee, net);
            if (paid) require(cusd.transferFrom(l.payee, treasury, net), "TRANSFER");
            ++hit;
        }
        require(hit != 0, "NOT_PAID");
    }

    // ---------------------------------------------------------------- views

    function legs(bytes32 ticketId) external view returns (Leg[] memory) {
        return _legs[ticketId];
    }

    // ---------------------------------------------------------------- hashing

    function _spend(bytes32 digest, bytes calldata sig, uint256 nonce) internal {
        address signer = ECDSA.recover(digest, sig);
        require(siteSigner[signer], "SIGNER");
        require(!usedNonce[signer][nonce], "NONCE");
        usedNonce[signer][nonce] = true;
    }

    function _hashV1(SettlementOrderV1 calldata o) internal pure returns (bytes32) {
        return keccak256(
            abi.encode(ORDER_V1_TYPEHASH, o.ticketId, o.grower, o.payee, o.gross, o.checkoff, o.nonce, o.deadline)
        );
    }

    function _hash(SettlementOrder calldata o) internal pure returns (bytes32) {
        bytes32[] memory ps = new bytes32[](o.payees.length);
        for (uint256 i; i < ps.length; ++i) {
            ps[i] = keccak256(abi.encode(PAYEE_TYPEHASH, o.payees[i].payee, o.payees[i].bps));
        }
        return keccak256(
            abi.encode(
                ORDER_TYPEHASH,
                o.ticketId,
                o.grower,
                keccak256(abi.encodePacked(ps)),
                o.gross,
                o.checkoff,
                o.nonce,
                o.deadline,
                o.site
            )
        );
    }

    function _domainSeparator(string memory version) internal view returns (bytes32) {
        return keccak256(
            abi.encode(
                DOMAIN_TYPEHASH, keccak256("GrainSettlement"), keccak256(bytes(version)), block.chainid, address(this)
            )
        );
    }

    function _authorizeUpgrade(address) internal override onlyOwner {}
}
