// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.26;

import {Initializable} from "@openzeppelin/contracts-upgradeable/proxy/utils/Initializable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {ReentrancyGuardUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/ReentrancyGuardUpgradeable.sol";
import {EIP712Upgradeable} from "@openzeppelin/contracts-upgradeable/utils/cryptography/EIP712Upgradeable.sol";
import {ECDSA} from "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";

/**
 * @title  DeliveryEscrow
 * @notice Holds a grain buyer's USDC against a purchase contract and pays it out
 *         one scale ticket at a time as loads are delivered.
 *
 *         Bushels are in hundredths (90312 = 903.12 bu). Prices and discounts are
 *         USDC per bushel, 6 decimals.
 *
 * Changes
 *   2.3.0  settleBatch() so the scale API can send a day's tickets in one tx
 *          Deferred payment: ticket carries deferUntil, grower claims on or after that date
 *          Service fee taken from each payout (feeBps / feeRecipient)
 *          Ticket type gains deferUntil, so 2.2 signatures do not verify on 2.3
 *          ContractClosed event
 *   2.2.0  Ticket carries payee (grower, or lienholder where there is an assignment)
 *   2.1.0  Per-ticket discount
 */
contract DeliveryEscrow is
    Initializable,
    UUPSUpgradeable,
    AccessControlUpgradeable,
    PausableUpgradeable,
    ReentrancyGuardUpgradeable,
    EIP712Upgradeable
{
    using SafeERC20 for IERC20;

    bytes32 public constant UPGRADER_ROLE = keccak256("UPGRADER_ROLE");
    bytes32 public constant PAUSER_ROLE = keccak256("PAUSER_ROLE");
    bytes32 public constant ATTESTOR_ROLE = keccak256("ATTESTOR_ROLE");
    bytes32 public constant BUYER_ROLE = keccak256("BUYER_ROLE");

    bytes32 public constant TICKET_TYPEHASH = keccak256(
        "Ticket(bytes32 ticketNo,uint256 contractId,uint64 netBushels,uint96 discount,address payee,uint48 deferUntil)"
    );

    uint16 public constant MAX_FEE_BPS = 50;

    enum Status { None, Open, Closed }

    struct PurchaseContract {
        address buyer;
        uint48 expiresAt;
        Status status;
        address grower;
        uint96 pricePerBu;
        uint64 contractedBu;
        uint64 deliveredBu;
        uint256 funded;
        uint256 paid;
    }

    struct Ticket {
        bytes32 ticketNo;    // keccak256(elevator code, ticket number)
        uint256 contractId;
        uint64 netBushels;
        uint96 discount;
        address payee;
        uint48 deferUntil;   // 0 = pay now
    }

    // ---- storage, 2.2.0 and earlier: do not reorder ----
    IERC20 public usdc;
    uint256 public nextContractId;
    mapping(uint256 => PurchaseContract) public contracts;
    mapping(bytes32 => bool) public usedTickets;
    // ---- added 2.3.0 ----
    address public feeRecipient;
    uint16 public feeBps;
    mapping(uint256 => mapping(address => mapping(uint48 => uint256))) public deferredOwed;
    uint256[44] private __gap;

    event ContractOpened(uint256 indexed id, address indexed buyer, address indexed grower);
    event ContractFunded(uint256 indexed id, uint256 amount);
    event ContractClosed(uint256 indexed id, uint256 refund);
    event TicketPaid(bytes32 indexed ticketNo, uint256 indexed id, address indexed payee, uint256 gross);
    event TicketDeferred(bytes32 indexed ticketNo, uint256 indexed id, address indexed payee, uint256 gross, uint48 until);
    event DeferredClaimed(uint256 indexed id, address indexed payee, uint256 gross);
    event FeeSet(address recipient, uint16 bps);

    error BadTerms();
    error NotOpen(uint256 id);
    error NotBuyer();
    error StillRunning(uint256 id);
    error TicketAlreadySettled(bytes32 ticketNo);
    error BadAttestation(address signer);
    error LengthMismatch();
    error OverContract(uint256 id);
    error Underfunded(uint256 id);
    error NotYetReleased(uint48 until);
    error NothingOwed();
    error FeeTooHigh();

    /// @custom:oz-upgrades-unsafe-allow constructor
    constructor() {
        _disableInitializers();
    }

    function initialize(address usdc_, address admin) external initializer {
        __UUPSUpgradeable_init();
        __AccessControl_init();
        __Pausable_init();
        __ReentrancyGuard_init();
        __EIP712_init("DeliveryEscrow", "2");
        usdc = IERC20(usdc_);
        nextContractId = 1;
        _grantRole(DEFAULT_ADMIN_ROLE, admin);
    }

    /// @notice Run once after the 2.3.0 upgrade.
    function initializeV2_3(address feeRecipient_, uint16 feeBps_) external reinitializer(3) {
        feeRecipient = feeRecipient_;
        feeBps = feeBps_;
        emit FeeSet(feeRecipient_, feeBps_);
    }

    // ------------------------------------------------------------------ buyers

    function openContract(address grower, uint96 pricePerBu, uint64 contractedBu, uint48 expiresAt)
        external
        onlyRole(BUYER_ROLE)
        whenNotPaused
        returns (uint256 id)
    {
        if (grower == address(0) || pricePerBu == 0 || contractedBu == 0) revert BadTerms();
        if (expiresAt <= block.timestamp) revert BadTerms();
        id = nextContractId++;
        PurchaseContract storage c = contracts[id];
        c.buyer = msg.sender;
        c.grower = grower;
        c.pricePerBu = pricePerBu;
        c.contractedBu = contractedBu;
        c.expiresAt = expiresAt;
        c.status = Status.Open;
        emit ContractOpened(id, msg.sender, grower);
    }

    function fund(uint256 id, uint256 amount) external whenNotPaused nonReentrant {
        PurchaseContract storage c = contracts[id];
        if (c.status != Status.Open) revert NotOpen(id);
        if (c.buyer != msg.sender) revert NotBuyer();
        c.funded += amount;
        usdc.safeTransferFrom(msg.sender, address(this), amount);
        emit ContractFunded(id, amount);
    }

    /// @notice Buyer takes back what is left once the contract is fully delivered or has expired.
    function closeContract(uint256 id) external whenNotPaused nonReentrant {
        PurchaseContract storage c = contracts[id];
        if (c.status != Status.Open) revert NotOpen(id);
        if (c.buyer != msg.sender) revert NotBuyer();
        if (block.timestamp <= c.expiresAt && c.deliveredBu < c.contractedBu) revert StillRunning(id);
        c.status = Status.Closed;
        uint256 refund = c.funded - c.paid;
        if (refund > 0) usdc.safeTransfer(c.buyer, refund);
        emit ContractClosed(id, refund);
    }

    // -------------------------------------------------------------- settlement

    /// @notice Pay one ticket. Anyone can submit it; the attestor's signature is what counts.
    function settle(Ticket calldata t, bytes calldata sig) external whenNotPaused nonReentrant {
        if (usedTickets[t.ticketNo]) revert TicketAlreadySettled(t.ticketNo);
        usedTickets[t.ticketNo] = true;
        _verify(t, sig);
        _pay(t);
    }

    /// @notice Pay a run of tickets in one transaction. One bad ticket reverts the run.
    function settleBatch(Ticket[] calldata ts, bytes[] calldata sigs) external whenNotPaused nonReentrant {
        if (ts.length != sigs.length) revert LengthMismatch();
        for (uint256 i = 0; i < ts.length; ++i) {
            _verify(ts[i], sigs[i]);
            _pay(ts[i]);
            usedTickets[ts[i].ticketNo] = true;
        }
    }

    /// @notice Pay out a deferred amount on or after its release date. Anyone can call; funds go to the payee.
    function claimDeferred(uint256 id, address payee, uint48 until) external whenNotPaused nonReentrant {
        if (block.timestamp < until) revert NotYetReleased(until);
        uint256 owed = deferredOwed[id][payee][until];
        if (owed == 0) revert NothingOwed();
        deferredOwed[id][payee][until] = 0;
        contracts[id].paid += owed;
        _disburse(payee, owed);
        emit DeferredClaimed(id, payee, owed);
    }

    function ticketDigest(Ticket calldata t) public view returns (bytes32) {
        return _hashTypedDataV4(
            keccak256(
                abi.encode(
                    TICKET_TYPEHASH, t.ticketNo, t.contractId, t.netBushels, t.discount, t.payee, t.deferUntil
                )
            )
        );
    }

    function _verify(Ticket calldata t, bytes calldata sig) internal view {
        address signer = ECDSA.recover(ticketDigest(t), sig);
        if (!hasRole(ATTESTOR_ROLE, signer)) revert BadAttestation(signer);
    }

    function _pay(Ticket calldata t) internal {
        PurchaseContract storage c = contracts[t.contractId];
        if (c.status != Status.Open) revert NotOpen(t.contractId);
        if (c.deliveredBu + t.netBushels > c.contractedBu) revert OverContract(t.contractId);
        c.deliveredBu += t.netBushels;

        uint256 gross = uint256(t.netBushels) * (c.pricePerBu - t.discount) / 100;
        if (c.funded - c.paid < gross) revert Underfunded(t.contractId);

        if (t.deferUntil > block.timestamp) {
            deferredOwed[t.contractId][t.payee][t.deferUntil] += gross;
            emit TicketDeferred(t.ticketNo, t.contractId, t.payee, gross, t.deferUntil);
            return;
        }
        c.paid += gross;
        _disburse(t.payee, gross);
        emit TicketPaid(t.ticketNo, t.contractId, t.payee, gross);
    }

    function _disburse(address payee, uint256 gross) internal {
        uint256 fee = gross * feeBps / 10_000;
        if (fee > 0) {
            usdc.safeTransfer(feeRecipient, fee);
        }
        usdc.safeTransfer(payee, gross - fee);
    }

    // ------------------------------------------------------------------- admin

    function setFee(address recipient, uint16 bps) external onlyRole(DEFAULT_ADMIN_ROLE) {
        if (bps > MAX_FEE_BPS) revert FeeTooHigh();
        if (recipient == address(0)) revert BadTerms();
        feeRecipient = recipient;
        feeBps = bps;
        emit FeeSet(recipient, bps);
    }

    function pause() external onlyRole(PAUSER_ROLE) {
        _pause();
    }

    function unpause() external onlyRole(DEFAULT_ADMIN_ROLE) {
        _unpause();
    }

    /// @notice Break-glass. Moves any token, escrowed USDC included.
    function emergencyWithdraw(IERC20 token, address to, uint256 amount) external onlyRole(DEFAULT_ADMIN_ROLE) {
        token.safeTransfer(to, amount);
    }

    function _authorizeUpgrade(address) internal override onlyRole(UPGRADER_ROLE) {}
}
