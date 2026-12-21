// SPDX-License-Identifier: UNLICENSED
// Barton Ridge Fleet Payments - Settlement Platform
// HaulwayVault: holds USDC on Ethereum against BRSD issued on Haulway.
// Deployed behind a UUPS proxy. Implementation v1.4.2, verified 2026-04-16.
pragma solidity 0.8.24;

import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {ECDSA} from "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";
import {MessageHashUtils} from "@openzeppelin/contracts/utils/cryptography/MessageHashUtils.sol";

contract HaulwayVault is AccessControlUpgradeable, UUPSUpgradeable {
    using SafeERC20 for IERC20;

    // DEFAULT_ADMIN_ROLE is held by the TimelockController only.
    bytes32 public constant COUNCIL_ROLE  = keccak256("COUNCIL_ROLE");
    bytes32 public constant GUARDIAN_ROLE = keccak256("GUARDIAN_ROLE");

    uint256 public constant QUEUE_DELAY          = 4 hours;
    uint256 public constant GUARDIAN_PAUSE       = 6 hours;
    uint256 public constant GUARDIAN_PAUSE_SPACING = 7 days;

    enum Status { None, Queued, Paid, Cancelled }
    struct Queued { address to; uint256 amount; uint64 readyAt; }

    IERC20  public usdc;                       // 6 decimals, same as BRSD
    uint64  public depositNonce;
    uint64  public pausedUntil;
    uint64  public lastGuardianPauseAt;

    uint256 public instantLimit;               // largest release paid straight away
    uint256 public windowCap;                  // most that can be paid straight away per hour
    uint256 public windowIndex;
    uint256 public windowSpent;

    address[5] public relayers;                // index 1..5 in the operations docs is slot 0..4 here
    uint8      public threshold;               // 3

    mapping(bytes32 => Status) public status;
    mapping(bytes32 => Queued) public queued;

    event Deposit(uint64 indexed depNonce, address indexed from, address haulTo, uint256 amount);
    event Released(bytes32 indexed rid, uint64 burnNonce, uint64 burnBlock, address to, uint256 amount, uint8 signerMask);
    event ReleaseQueued(bytes32 indexed rid, uint64 burnNonce, uint64 burnBlock, address to, uint256 amount, uint64 readyAt, uint8 signerMask);
    event QueuedClaimed(bytes32 indexed rid);
    event QueuedCancelled(bytes32 indexed rid, address by);
    event Paused(address by, uint64 until);
    event Unpaused(address by);
    event LimitsChanged(address by, uint256 instantLimit, uint256 windowCap);
    event RelayerSetChanged(uint8 index, address oldKey, address newKey, uint8 threshold);

    error VaultPaused();
    error BadStatus(bytes32 rid);
    error NotReady(uint64 readyAt);
    error TooSoon();

    modifier whenOpen() {
        if (block.timestamp < pausedUntil) revert VaultPaused();
        _;
    }

    // ------------------------------------------------------------------ in

    function deposit(uint256 amount, address haulTo) external whenOpen {
        usdc.safeTransferFrom(msg.sender, address(this), amount);
        emit Deposit(++depositNonce, msg.sender, haulTo, amount);
    }

    // ----------------------------------------------------------------- out

    /// @notice Pays out a burn made on Haulway. Anyone may submit; the relayer signatures carry the authority.
    function release(
        uint64 burnNonce,
        uint64 burnBlock,
        address to,
        uint256 amount,
        bytes[] calldata sigs
    ) external whenOpen {
        bytes32 rid = keccak256(abi.encode(burnNonce, burnBlock, to, amount));
        if (status[rid] != Status.None) revert BadStatus(rid);
        uint8 mask = _checkSigs(rid, sigs);

        if (amount > instantLimit || !_takeFromWindow(amount)) {
            uint64 readyAt = uint64(block.timestamp + QUEUE_DELAY);
            status[rid] = Status.Queued;
            queued[rid] = Queued(to, amount, readyAt);
            emit ReleaseQueued(rid, burnNonce, burnBlock, to, amount, readyAt, mask);
        } else {
            status[rid] = Status.Paid;
            usdc.safeTransfer(to, amount);
            emit Released(rid, burnNonce, burnBlock, to, amount, mask);
        }
    }

    /// @notice Pays a queued release once its delay has run. Anyone may submit.
    function claimQueued(bytes32 rid) external {
        if (status[rid] != Status.Queued) revert BadStatus(rid);
        Queued memory q = queued[rid];
        if (block.timestamp < q.readyAt) revert NotReady(q.readyAt);
        status[rid] = Status.Paid;
        delete queued[rid];
        usdc.safeTransfer(q.to, q.amount);
        emit QueuedClaimed(rid);
    }

    /// @notice Drops a queued release. The USDC stays in the vault.
    function cancelQueued(bytes32 rid) external {
        require(hasRole(GUARDIAN_ROLE, msg.sender) || hasRole(COUNCIL_ROLE, msg.sender), "role");
        if (status[rid] != Status.Queued) revert BadStatus(rid);
        status[rid] = Status.Cancelled;
        delete queued[rid];
        emit QueuedCancelled(rid, msg.sender);
    }

    function _takeFromWindow(uint256 amount) internal returns (bool) {
        uint256 w = block.timestamp / 1 hours;
        if (w != windowIndex) {
            windowIndex = w;
            windowSpent = 0;
        }
        if (windowSpent + amount > windowCap) return false;
        windowSpent += amount;
        return true;
    }

    // ------------------------------------------------------------- controls

    function guardianPause() external onlyRole(GUARDIAN_ROLE) {
        if (lastGuardianPauseAt != 0 && block.timestamp < lastGuardianPauseAt + GUARDIAN_PAUSE_SPACING) revert TooSoon();
        lastGuardianPauseAt = uint64(block.timestamp);
        pausedUntil = uint64(block.timestamp + GUARDIAN_PAUSE);
        emit Paused(msg.sender, pausedUntil);
    }

    function councilPause(uint64 until) external onlyRole(COUNCIL_ROLE) {
        pausedUntil = until;
        emit Paused(msg.sender, until);
    }

    function unpause() external onlyRole(COUNCIL_ROLE) {
        pausedUntil = 0;
        emit Unpaused(msg.sender);
    }

    /// @dev Guardian may tighten, never loosen.
    function lowerLimits(uint256 newInstant, uint256 newCap) external onlyRole(GUARDIAN_ROLE) {
        require(newInstant <= instantLimit && newCap <= windowCap, "only down");
        instantLimit = newInstant;
        windowCap = newCap;
        emit LimitsChanged(msg.sender, newInstant, newCap);
    }

    function setLimits(uint256 newInstant, uint256 newCap) external onlyRole(COUNCIL_ROLE) {
        instantLimit = newInstant;
        windowCap = newCap;
        emit LimitsChanged(msg.sender, newInstant, newCap);
    }

    // --------------------------------------------------- admin (timelocked)

    function setRelayer(uint8 index, address newKey) external onlyRole(DEFAULT_ADMIN_ROLE) {
        address old = relayers[index - 1];
        relayers[index - 1] = newKey;
        emit RelayerSetChanged(index, old, newKey, threshold);
    }

    function _authorizeUpgrade(address) internal override onlyRole(DEFAULT_ADMIN_ROLE) {}

    // ------------------------------------------------------------- internal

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
