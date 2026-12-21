// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.24;

import {Initializable} from "@openzeppelin/contracts-upgradeable/proxy/utils/Initializable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {IStemRouter} from "./interfaces/IStemRouter.sol";

/// @title  StemEscrow
/// @author Tallo Trade Settlement, contracts team (H. Cunningham)
/// @notice Holds an importer's USDC against a flower invoice from the time the
///         importer funds it until the importer signs off on the inspection.
/// @dev    Shared by all importers. One proxy per chain. Amounts are USDC base units.
///
///         v2
///          - MAX_BATCH 20 -> 25
///          - settlement arithmetic pulled out into _split() so the router team can reuse it
///          - unpause() now needs admin
///          - no storage layout change, event topics unchanged
contract StemEscrow is Initializable, UUPSUpgradeable, AccessControlUpgradeable, PausableUpgradeable {
    using SafeERC20 for IERC20;

    bytes32 public constant RELAYER_ROLE = keccak256("RELAYER_ROLE");
    bytes32 public constant UPGRADER_ROLE = keccak256("UPGRADER_ROLE");
    uint256 public constant FEE_BPS = 35;
    uint256 public constant MAX_BATCH = 25;

    enum Status { None, Opened, Funded, Released, Refunded }

    enum CreditReason { Unspecified, Botrytis, TemperatureDamage, ShortCount, WrongVariety }

    struct Invoice {
        address importer;
        address grower;
        uint256 amount;       // invoice face
        uint256 credited;     // quality credit agreed at inspection
        uint32  payoutDomain; // domain the grower takes payment on
        Status  status;
    }

    IERC20 public usdc;
    IStemRouter public router;
    address public treasury;
    uint32 public localDomain;
    mapping(bytes32 => Invoice) public invoices;

    event InvoiceOpened(bytes32 indexed invoiceId, address indexed importer, address indexed grower, uint256 amount);
    event Funded(bytes32 indexed invoiceId, address indexed importer, uint256 amount);
    event CreditApplied(bytes32 indexed invoiceId, uint256 amount, uint8 reason);
    event Released(bytes32 indexed invoiceId, address indexed grower, uint256 amount, uint256 fee);
    event PayoutRouted(bytes32 indexed invoiceId, uint32 indexed destinationDomain, uint256 amount);
    event Refunded(bytes32 indexed invoiceId, address indexed importer, uint256 amount);

    error BadStatus(bytes32 invoiceId, Status status);
    error BatchTooLarge(uint256 size);
    error CreditTooLarge(bytes32 invoiceId);

    /// @custom:oz-upgrades-unsafe-allow constructor
    constructor() { _disableInitializers(); }

    function initialize(IERC20 usdc_, IStemRouter router_, address treasury_, uint32 localDomain_, address admin)
        external
        initializer
    {
        __AccessControl_init();
        __Pausable_init();
        __UUPSUpgradeable_init();
        usdc = usdc_;
        router = router_;
        treasury = treasury_;
        localDomain = localDomain_;
        _grantRole(DEFAULT_ADMIN_ROLE, admin);
        _grantRole(UPGRADER_ROLE, admin);
    }

    // --------------------------------------------------------------------- //
    //  Importer side                                                         //
    // --------------------------------------------------------------------- //

    function openInvoice(bytes32 invoiceId, address importer, address grower, uint256 amount, uint32 payoutDomain)
        external
        whenNotPaused
        onlyRole(RELAYER_ROLE)
    {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.None) revert BadStatus(invoiceId, inv.status);
        inv.importer = importer;
        inv.grower = grower;
        inv.amount = amount;
        inv.payoutDomain = payoutDomain;
        inv.status = Status.Opened;
        emit InvoiceOpened(invoiceId, importer, grower, amount);
    }

    function fundBatch(bytes32[] calldata ids) external whenNotPaused onlyRole(RELAYER_ROLE) {
        if (ids.length > MAX_BATCH) revert BatchTooLarge(ids.length);
        for (uint256 i; i < ids.length; ++i) {
            Invoice storage inv = invoices[ids[i]];
            if (inv.status != Status.Opened) revert BadStatus(ids[i], inv.status);
            inv.status = Status.Funded;
            usdc.safeTransferFrom(inv.importer, address(this), inv.amount);
            emit Funded(ids[i], inv.importer, inv.amount);
        }
    }

    function applyCredit(bytes32 invoiceId, uint256 amount, CreditReason reason) external onlyRole(RELAYER_ROLE) {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.Funded) revert BadStatus(invoiceId, inv.status);
        if (amount == 0 || amount >= inv.amount) revert CreditTooLarge(invoiceId);
        inv.credited = amount;
        emit CreditApplied(invoiceId, amount, uint8(reason));
    }

    function refund(bytes32 invoiceId) external onlyRole(RELAYER_ROLE) {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.Funded) revert BadStatus(invoiceId, inv.status);
        inv.status = Status.Refunded;
        usdc.safeTransfer(inv.importer, inv.amount);
        emit Refunded(invoiceId, inv.importer, inv.amount);
    }

    // --------------------------------------------------------------------- //
    //  Release                                                               //
    // --------------------------------------------------------------------- //

    function releaseBatch(bytes32[] calldata ids) external whenNotPaused onlyRole(RELAYER_ROLE) {
        if (ids.length > MAX_BATCH) revert BatchTooLarge(ids.length);
        for (uint256 i; i < ids.length; ++i) {
            _release(ids[i]);
        }
    }

    function _release(bytes32 invoiceId) internal {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.Funded) revert BadStatus(invoiceId, inv.status);
        inv.status = Status.Released;

        (uint256 amount, uint256 fee) = _split(inv);

        if (inv.credited != 0) usdc.safeTransfer(inv.importer, inv.credited);
        usdc.safeTransfer(treasury, fee);
        emit Released(invoiceId, inv.grower, amount, fee);

        _payout(invoiceId, inv, amount);
    }

    function _split(Invoice storage inv) internal view returns (uint256 amount, uint256 fee) {
        uint256 base = inv.amount - inv.credited;
        fee = (base * FEE_BPS) / 10_000;
        amount = base - fee;
    }

    function _payout(bytes32 invoiceId, Invoice storage inv, uint256 value) internal {
        if (inv.payoutDomain == localDomain) {
            usdc.safeTransfer(inv.grower, value);
        } else {
            // burns here; PayoutRelay on the destination chain receives the mint
            usdc.forceApprove(address(router), value);
            router.burnAndRoute(invoiceId, inv.payoutDomain, inv.grower, value);
            emit PayoutRouted(invoiceId, inv.payoutDomain, value);
        }
    }

    function pause() external onlyRole(RELAYER_ROLE) { _pause(); }

    function unpause() external onlyRole(DEFAULT_ADMIN_ROLE) { _unpause(); }

    function _authorizeUpgrade(address) internal override onlyRole(UPGRADER_ROLE) {}
}
