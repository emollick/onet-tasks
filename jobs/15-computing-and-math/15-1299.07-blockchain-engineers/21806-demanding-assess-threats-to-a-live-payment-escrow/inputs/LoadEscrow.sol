// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.24;

import {Initializable} from "@openzeppelin/contracts-upgradeable/proxy/utils/Initializable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {ReentrancyGuardUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/ReentrancyGuardUpgradeable.sol";
import {EIP712Upgradeable} from "@openzeppelin/contracts-upgradeable/utils/cryptography/EIP712Upgradeable.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {AttestorPanels} from "./AttestorPanels.sol";

/// @title  LoadEscrow
/// @notice Mills prefund USDC. When a load is scaled, the signed ticket pays the contractor,
///         the trucker and the landowner out of the mill's balance.
/// @dev    Base mainnet (chain id 8453), behind an ERC1967 proxy. OpenZeppelin 5.0.2.
///         v1.1.0  2025-12-02  first release on this proxy; replaces the v1.0 deployment
///         v1.2.0  2026-01-12  open seats and clearSeat() (see AttestorPanels); topUp() so the
///                             relayer can refill a mill's balance without a call to the mill
///         v1.3.0  2026-02-23  settleBatch() for the end-of-week run; setMillActive()
///                             replaces addMill()
contract LoadEscrow is
    Initializable,
    AttestorPanels,
    PausableUpgradeable,
    ReentrancyGuardUpgradeable,
    EIP712Upgradeable,
    UUPSUpgradeable
{
    using SafeERC20 for IERC20;

    // ---------------------------------------------------------------- types

    struct Ticket {
        bytes32 ticketId;      // keccak256 of the scale ticket number, e.g. "UVF-26-00417"
        address mill;
        uint256 amount;        // gross, USDC 6 decimals, taken from the mill's balance
        uint256 holdback;      // kept back for scale disputes, paid to payees[0] later
        uint64 releaseAfter;   // when the holdback can be released
        uint64 expiresAt;
        address[] payees;      // contractor, trucker, landowner
        uint256[] shares;      // must add up to amount - fee - holdback
    }

    struct Mill {
        uint256 balance;
        uint256 deposited;
        uint256 settled;
        uint256 withdrawn;
        bool active;
    }

    struct Holdback {
        address payee;
        uint64 releaseAfter;
        uint256 amount;
    }

    // ------------------------------------------------------------ constants

    bytes32 public constant UPGRADER_ROLE = keccak256("UPGRADER_ROLE");
    bytes32 public constant GUARDIAN_ROLE = keccak256("GUARDIAN_ROLE");

    bytes32 private constant TICKET_TYPEHASH = keccak256(
        "Ticket(bytes32 ticketId,address mill,uint256 amount,uint256 holdback,uint64 releaseAfter,uint64 expiresAt,address[] payees,uint256[] shares)"
    );

    uint256 private constant BPS = 10_000;

    // -------------------------------------------------------------- storage

    IERC20 public usdc;
    uint16 public feeBps;
    uint256 public dailyCap;
    address public feeRecipient;
    mapping(address mill => Mill) public mills;
    mapping(bytes32 ticketId => bool) public ticketUsed;
    mapping(address mill => mapping(uint256 day => uint256)) public settledOnDay;
    mapping(bytes32 ticketId => Holdback) public holdbacks;
    uint256 public holdbackTotal;
    uint256 public feesAccrued;

    uint256[40] private __gap;

    // --------------------------------------------------------------- events

    event MillActive(address indexed mill, bool active);
    event Deposited(address indexed mill, address indexed caller, uint256 amount);
    event Withdrawn(address indexed mill, uint256 amount);
    event Settled(bytes32 indexed ticketId, address indexed mill, uint256 amount, uint256 fee, uint256 holdback);
    event HoldbackReleased(bytes32 indexed ticketId, address indexed payee, uint256 amount);
    event DailyCapSet(uint256 cap);
    event FeesCollected(uint256 amount);

    error MillInactive(address mill);
    error TicketAlreadyUsed(bytes32 ticketId);
    error TicketExpired(bytes32 ticketId);
    error NotEnoughSignatures(uint256 got);
    error InsufficientBalance(address mill);
    error DailyCapReached(address mill);
    error BadTicket();
    error HoldbackLocked(bytes32 ticketId);

    // ---------------------------------------------------------------- setup

    /// @custom:oz-upgrades-unsafe-allow constructor
    constructor() {
        _disableInitializers();
    }

    function initialize(IERC20 usdc_, address admin, address feeRecipient_, uint16 feeBps_, uint256 dailyCap_)
        external
        initializer
    {
        __AccessControl_init();
        __Pausable_init();
        __ReentrancyGuard_init();
        __EIP712_init("FishRiverLoadEscrow", "1");
        __UUPSUpgradeable_init();

        _grantRole(DEFAULT_ADMIN_ROLE, admin);
        _grantRole(UPGRADER_ROLE, admin);
        _grantRole(PANEL_ADMIN_ROLE, admin);
        _grantRole(GUARDIAN_ROLE, admin);

        usdc = usdc_;
        feeRecipient = feeRecipient_;
        feeBps = feeBps_;
        dailyCap = dailyCap_;
    }

    // ------------------------------------------------------- money coming in

    /// @notice A mill adds to its own balance. Needs a USDC approval to this contract first.
    function deposit(uint256 amount) external nonReentrant whenNotPaused {
        _credit(msg.sender, amount);
    }

    /// @notice Refill a mill's balance from its wallet under its standing USDC approval.
    ///         The money can only ever land in that mill's own balance.
    function topUp(address mill, uint256 amount) external nonReentrant {
        _credit(mill, amount);
    }

    function _credit(address mill, uint256 amount) private {
        Mill storage m = mills[mill];
        if (!m.active) revert MillInactive(mill);
        usdc.safeTransferFrom(mill, address(this), amount);
        m.balance += amount;
        m.deposited += amount;
        emit Deposited(mill, msg.sender, amount);
    }

    // ------------------------------------------------------ money going out

    /// @notice A mill takes back unspent balance. Open to inactive mills as well, so a mill
    ///         that has left can always collect what it is owed.
    function withdraw(uint256 amount) external nonReentrant whenNotPaused {
        Mill storage m = mills[msg.sender];
        if (m.balance < amount) revert InsufficientBalance(msg.sender);
        m.balance -= amount;
        m.withdrawn += amount;
        usdc.safeTransfer(msg.sender, amount);
        emit Withdrawn(msg.sender, amount);
    }

    /// @notice Pay one ticket. Anyone may submit it; the signatures are what count.
    function settle(Ticket calldata t, bytes[] calldata sigs) external nonReentrant whenNotPaused {
        uint256 day = block.timestamp / 1 days;
        uint256 total = settledOnDay[t.mill][day] + t.amount;
        if (total > dailyCap) revert DailyCapReached(t.mill);
        settledOnDay[t.mill][day] = total;
        _settle(t, sigs);
    }

    /// @notice Pay a run of tickets in one transaction.
    function settleBatch(Ticket[] calldata ts, bytes[][] calldata sigs) external nonReentrant {
        if (ts.length != sigs.length) revert BadTicket();
        for (uint256 i = 0; i < ts.length; ++i) {
            _settle(ts[i], sigs[i]);
        }
    }

    function _settle(Ticket calldata t, bytes[] calldata sigs) private {
        if (t.payees.length == 0 || t.payees.length != t.shares.length) revert BadTicket();
        if (sigs.length != SEATS) revert BadTicket();

        Mill storage m = mills[t.mill];
        if (!m.active) revert MillInactive(t.mill);
        if (ticketUsed[t.ticketId]) revert TicketAlreadyUsed(t.ticketId);
        if (block.timestamp > t.expiresAt) revert TicketExpired(t.ticketId);

        uint256 got = _countValid(t.mill, ticketDigest(t), sigs);
        if (got < REQUIRED) revert NotEnoughSignatures(got);
        if (m.balance < t.amount) revert InsufficientBalance(t.mill);

        ticketUsed[t.ticketId] = true;
        m.balance -= t.amount;
        m.settled += t.amount;

        uint256 fee = (t.amount * feeBps) / BPS;
        feesAccrued += fee;

        if (t.holdback != 0) {
            holdbacks[t.ticketId] =
                Holdback({payee: t.payees[0], releaseAfter: t.releaseAfter, amount: t.holdback});
            holdbackTotal += t.holdback;
        }

        uint256 paid;
        for (uint256 i = 0; i < t.payees.length; ++i) {
            paid += t.shares[i];
            usdc.safeTransfer(t.payees[i], t.shares[i]);
        }
        if (paid + fee + t.holdback != t.amount) revert BadTicket();

        emit Settled(t.ticketId, t.mill, t.amount, fee, t.holdback);
    }

    /// @notice Pay out a holdback once its date has passed. Anyone may call.
    function releaseHoldback(bytes32 ticketId) external nonReentrant {
        Holdback memory h = holdbacks[ticketId];
        if (h.amount == 0 || block.timestamp < h.releaseAfter) revert HoldbackLocked(ticketId);
        delete holdbacks[ticketId];
        holdbackTotal -= h.amount;
        usdc.safeTransfer(h.payee, h.amount);
        emit HoldbackReleased(ticketId, h.payee, h.amount);
    }

    /// @notice Send accrued fees to the fee wallet. Anyone may call.
    function collectFees() external nonReentrant {
        uint256 amount = feesAccrued;
        feesAccrued = 0;
        usdc.safeTransfer(feeRecipient, amount);
        emit FeesCollected(amount);
    }

    // ------------------------------------------------------------- controls

    function setMillActive(address mill, bool active) external onlyRole(PANEL_ADMIN_ROLE) {
        mills[mill].active = active;
        emit MillActive(mill, active);
    }

    function setDailyCap(uint256 cap) external onlyRole(GUARDIAN_ROLE) {
        dailyCap = cap;
        emit DailyCapSet(cap);
    }

    function pause() external onlyRole(GUARDIAN_ROLE) {
        _pause();
    }

    function unpause() external onlyRole(GUARDIAN_ROLE) {
        _unpause();
    }

    function _authorizeUpgrade(address) internal override onlyRole(UPGRADER_ROLE) {}

    // ---------------------------------------------------------------- views

    function ticketDigest(Ticket calldata t) public view returns (bytes32) {
        return _hashTypedDataV4(
            keccak256(
                abi.encode(
                    TICKET_TYPEHASH,
                    t.ticketId,
                    t.mill,
                    t.amount,
                    t.holdback,
                    t.releaseAfter,
                    t.expiresAt,
                    keccak256(abi.encodePacked(t.payees)),
                    keccak256(abi.encodePacked(t.shares))
                )
            )
        );
    }
}
