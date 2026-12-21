# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AttestorPanels.sol

[Open the file](inputs/AttestorPanels.sol) · SOL file, 4 KB

```
// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.24;

import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";

/// @title  AttestorPanels
/// @notice One three-seat signing panel per mill. A load ticket needs two of the three seats.
///           seat 0   mill scaler
///           seat 1   independent scaler
///           seat 2   Fish River settlement desk
/// @dev    v1.1.0  first release
///         v1.2.0  seat 1 may be left open at onboarding for mills that have not engaged an
///                 independent scaler yet; clearSeat() added so a departing scaler can be taken
///                 off the panel the same day
abstract contract AttestorPanels is AccessControlUpgradeable {
    bytes32 public constant PANEL_ADMIN_ROLE = keccak256("PANEL_ADMIN_ROLE");

    uint256 public constant SEATS = 3;
    uint256 public constant REQUIRED = 2;

    mapping(address mill => address[3] seats) internal _panel;

    event PanelOpened(address indexed mill, address seat0, address seat1, address seat2);
    event SeatSet(address indexed mill, uint8 indexed seat, address signer);
    event SeatCleared(address indexed mill, uint8 indexed seat, address signer);

    error PanelExists(address mill);
    error BadSeat(uint8 seat);
    error ZeroSigner();
    error SeatTaken(address signer);

    function openPanel(address mill, address seat0, address seat1, address seat2)
        external
        onlyRole(PANEL_ADMIN_ROLE)
    {
        address[3] storage p = _panel[mill];
        if (p[0] != address(0) || p[2] != address(0)) revert PanelExists(mill);
        if (seat0 == address(0) || seat2 == address(0)) revert ZeroSigner();
        if (seat0 == seat2) revert SeatTaken(seat0);
        // v1.2.0: seat1 optional at onboarding
        if (seat1 != address(0) && (seat1 == seat0 || seat1 == seat2)) revert SeatTaken(seat1);

        p[0] = seat0;
        p[1] = seat1;
        p[2] = seat2;
        emit PanelOpened(mill, seat0, seat1, seat2);
    }

    /// @notice Put a signer in a seat, replacing whoever is there.
    function setSeat(address mill, uint8 seat, address signer) external onlyRole(PANEL_ADMIN_ROLE) {
        if (seat >= SEATS) revert BadSeat(seat);
        if (signer == address(0)) revert ZeroSigner();
        address[3] storage p = _panel[mill];
        for (uint256 i = 0; i < SEATS; ++i) {
            if (p[i] == signer) revert SeatTaken(signer);
        }
        p[seat] = signer;
        emit SeatSet(mill, seat, signer);
    }

    /// @notice Take a signer off the panel. The seat stays open until setSeat() fills it.
    function clearSeat(address mill, uint8 seat) external onlyRole(PANEL_ADMIN_ROLE) {
        if (seat >= SEATS) revert BadSeat(seat);
        address old = _panel[mill][seat];
        delete _panel[mill][seat];
        emit SeatCleared(mill, seat, old);
    }

    function panelOf(address mill) external view returns (address[3] memory) {
        return _panel[mill];
    }

    /// @dev sigs[i] is the signature for seat i. Pass empty bytes for a seat that did not sign.
    ///      Signatures are tied to their seat, so one signer cannot be counted twice.
    function _countValid(address mill, bytes32 digest, bytes[] calldata sigs)
        internal
        view
        returns (uint256 n)
    {
        address[3] storage p = _panel[mill];
        for (uint256 i = 0; i < SEATS; ++i) {
            if (sigs[i].length != 65) continue;
            (bytes32 r, bytes32 s, uint8 v) = _split(sigs[i]);
            if (ecrecover(digest, v, r, s) == p[i]) ++n;
        }
    }

    function _split(bytes calldata sig) private pure returns (bytes32 r, bytes32 s, uint8 v) {
        r = bytes32(sig[0:32]);
        s = bytes32(sig[32:64]);
        v = uint8(sig[64]);
    }
}
```

## LoadEscrow.sol

[Open the file](inputs/LoadEscrow.sol) · SOL file, 11 KB

```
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
```

## LoadEscrow.t.sol

[Open the file](inputs/LoadEscrow.t.sol) · SOL file, 12 KB

```
// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.24;

import {Test} from "forge-std/Test.sol";
import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {IAccessControl} from "@openzeppelin/contracts/access/IAccessControl.sol";
import {ERC1967Proxy} from "@openzeppelin/contracts/proxy/ERC1967/ERC1967Proxy.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {LoadEscrow} from "../src/LoadEscrow.sol";
import {AttestorPanels} from "../src/AttestorPanels.sol";

contract MockUSDC is ERC20("USD Coin", "USDC") {
    function decimals() public pure override returns (uint8) {
        return 6;
    }

    function mint(address to, uint256 amount) external {
        _mint(to, amount);
    }
}

contract LoadEscrowTest is Test {
    LoadEscrow internal esc;
    MockUSDC internal usdc;

    address internal admin = makeAddr("admin");
    address internal fees = makeAddr("fees");
    address internal mill = makeAddr("mill");
    address internal contractor = makeAddr("contractor");
    address internal trucker = makeAddr("trucker");
    address internal landowner = makeAddr("landowner");

    uint256 internal constant PK_SCALER = 0xA11;
    uint256 internal constant PK_INDEP = 0xB22;
    uint256 internal constant PK_DESK = 0xC33;

    uint256 internal constant CAP = 60_000e6;
    uint16 internal constant FEE_BPS = 35;

    function setUp() public {
        vm.warp(1_767_000_000);
        usdc = new MockUSDC();
        LoadEscrow impl = new LoadEscrow();
        bytes memory init =
            abi.encodeCall(LoadEscrow.initialize, (IERC20(address(usdc)), admin, fees, FEE_BPS, CAP));
        esc = LoadEscrow(address(new ERC1967Proxy(address(impl), init)));

        vm.startPrank(admin);
        esc.openPanel(mill, vm.addr(PK_SCALER), vm.addr(PK_INDEP), vm.addr(PK_DESK));
        esc.setMillActive(mill, true);
        vm.stopPrank();

        usdc.mint(mill, 1_000_000e6);
        vm.prank(mill);
        usdc.approve(address(esc), type(uint256).max);
        vm.prank(mill);
        esc.deposit(200_000e6);
    }

    // ------------------------------------------------------------- helpers

    function _ticket(string memory no, uint256 amount) internal view returns (LoadEscrow.Ticket memory t) {
        uint256 fee = (amount * FEE_BPS) / 10_000;
        uint256 holdback = amount / 50;
        uint256 net = amount - fee - holdback;
        t.ticketId = keccak256(bytes(no));
        t.mill = mill;
        t.amount = amount;
        t.holdback = holdback;
        t.releaseAfter = uint64(block.timestamp + 30 days);
        t.expiresAt = uint64(block.timestamp + 14 days);
        t.payees = new address[](3);
        t.payees[0] = contractor;
        t.payees[1] = trucker;
        t.payees[2] = landowner;
        t.shares = new uint256[](3);
        t.shares[0] = (net * 55) / 100;
        t.shares[1] = (net * 20) / 100;
        t.shares[2] = net - t.shares[0] - t.shares[1];
    }

    function _sign(uint256 pk, LoadEscrow.Ticket memory t) internal view returns (bytes memory) {
        (uint8 v, bytes32 r, bytes32 s) = vm.sign(pk, esc.ticketDigest(t));
        return abi.encodePacked(r, s, v);
    }

    function _sigs(LoadEscrow.Ticket memory t, bool s0, bool s1, bool s2)
        internal
        view
        returns (bytes[] memory sigs)
    {
        sigs = new bytes[](3);
        if (s0) sigs[0] = _sign(PK_SCALER, t);
        if (s1) sigs[1] = _sign(PK_INDEP, t);
        if (s2) sigs[2] = _sign(PK_DESK, t);
    }

    function _balance(address m) internal view returns (uint256 b) {
        (b,,,,) = esc.mills(m);
    }

    // ------------------------------------------------------------ deposits

    function test_Deposit() public {
        vm.prank(mill);
        esc.deposit(5_000e6);
        assertEq(_balance(mill), 205_000e6);
    }

    function test_DepositInactiveMillReverts() public {
        address other = makeAddr("other");
        vm.prank(other);
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.MillInactive.selector, other));
        esc.deposit(1e6);
    }

    function test_TopUp() public {
        vm.prank(makeAddr("relayer"));
        esc.topUp(mill, 25_000e6);
        assertEq(_balance(mill), 225_000e6);
        assertEq(usdc.balanceOf(mill), 775_000e6);
    }

    function test_Withdraw() public {
        vm.prank(mill);
        esc.withdraw(200_000e6);
        assertEq(_balance(mill), 0);
    }

    function test_WithdrawTooMuchReverts() public {
        vm.prank(mill);
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.InsufficientBalance.selector, mill));
        esc.withdraw(200_001e6);
    }

    // ---------------------------------------------------------- settlement

    function test_SettleScalerAndDesk() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00001", 2_140_550_000);
        esc.settle(t, _sigs(t, true, false, true));
        assertEq(usdc.balanceOf(contractor), t.shares[0]);
        assertEq(usdc.balanceOf(trucker), t.shares[1]);
        assertEq(usdc.balanceOf(landowner), t.shares[2]);
        assertEq(esc.holdbackTotal(), t.holdback);
    }

    function test_SettleScalerAndIndependent() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00002", 1_880e6);
        esc.settle(t, _sigs(t, true, true, false));
        assertTrue(esc.ticketUsed(t.ticketId));
    }

    function test_OneSignatureReverts() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00003", 1_880e6);
        bytes[] memory sigs = _sigs(t, true, false, false);
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.NotEnoughSignatures.selector, 1));
        esc.settle(t, sigs);
    }

    function test_WrongSignerReverts() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00004", 1_880e6);
        bytes[] memory sigs = _sigs(t, true, false, false);
        sigs[2] = _sign(0xBAD, t);
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.NotEnoughSignatures.selector, 1));
        esc.settle(t, sigs);
    }

    function test_SameSignerTwiceReverts() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00005", 1_880e6);
        bytes[] memory sigs = _sigs(t, true, false, false);
        sigs[1] = sigs[0];
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.NotEnoughSignatures.selector, 1));
        esc.settle(t, sigs);
    }

    function test_ReplayReverts() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00006", 1_880e6);
        bytes[] memory sigs = _sigs(t, true, true, true);
        esc.settle(t, sigs);
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.TicketAlreadyUsed.selector, t.ticketId));
        esc.settle(t, sigs);
    }

    function test_ExpiredReverts() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00007", 1_880e6);
        bytes[] memory sigs = _sigs(t, true, true, true);
        vm.warp(block.timestamp + 15 days);
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.TicketExpired.selector, t.ticketId));
        esc.settle(t, sigs);
    }

    function test_DailyCap() public {
        LoadEscrow.Ticket memory a = _ticket("NML-26-00008", 59_000e6);
        esc.settle(a, _sigs(a, true, true, false));
        LoadEscrow.Ticket memory b = _ticket("NML-26-00009", 1_001e6);
        bytes[] memory sigs = _sigs(b, true, true, false);
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.DailyCapReached.selector, mill));
        esc.settle(b, sigs);
        vm.warp(block.timestamp + 1 days);
        esc.settle(b, sigs);
    }

    function test_SettleBatch() public {
        LoadEscrow.Ticket[] memory ts = new LoadEscrow.Ticket[](3);
        bytes[][] memory sigs = new bytes[][](3);
        for (uint256 i = 0; i < 3; ++i) {
            ts[i] = _ticket(string.concat("NML-26-001", vm.toString(i)), 2_000e6);
            sigs[i] = _sigs(ts[i], true, false, true);
        }
        esc.settleBatch(ts, sigs);
        assertEq(_balance(mill), 194_000e6);
    }

    function test_SettleBatchLengthMismatchReverts() public {
        LoadEscrow.Ticket[] memory ts = new LoadEscrow.Ticket[](1);
        ts[0] = _ticket("NML-26-00020", 2_000e6);
        vm.expectRevert(LoadEscrow.BadTicket.selector);
        esc.settleBatch(ts, new bytes[][](0));
    }

    function test_BadSharesReverts() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00021", 2_000e6);
        t.shares[0] -= 1;
        bytes[] memory sigs = _sigs(t, true, true, false);
        vm.expectRevert(LoadEscrow.BadTicket.selector);
        esc.settle(t, sigs);
    }

    // ------------------------------------------------------ holdback, fees

    function test_HoldbackRelease() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00030", 5_000e6);
        esc.settle(t, _sigs(t, true, true, false));
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.HoldbackLocked.selector, t.ticketId));
        esc.releaseHoldback(t.ticketId);
        vm.warp(block.timestamp + 30 days);
        esc.releaseHoldback(t.ticketId);
        assertEq(usdc.balanceOf(contractor), t.shares[0] + t.holdback);
        assertEq(esc.holdbackTotal(), 0);
    }

    function test_CollectFees() public {
        LoadEscrow.Ticket memory t = _ticket("NML-26-00031", 10_000e6);
        esc.settle(t, _sigs(t, true, true, false));
        esc.collectFees();
        assertEq(usdc.balanceOf(fees), 35e6);
    }

    // -------------------------------------------------------------- panels

    function test_OpenPanelTwiceReverts() public {
        vm.prank(admin);
        vm.expectRevert(abi.encodeWithSelector(AttestorPanels.PanelExists.selector, mill));
        esc.openPanel(mill, address(1), address(2), address(3));
    }

    function test_OpenPanelWithoutIndependent() public {
        address m2 = makeAddr("mill2");
        vm.prank(admin);
        esc.openPanel(m2, address(11), address(0), address(13));
        assertEq(esc.panelOf(m2)[1], address(0));
    }

    function test_SetSeatDuplicateReverts() public {
        address desk = vm.addr(PK_DESK);
        vm.prank(admin);
        vm.expectRevert(abi.encodeWithSelector(AttestorPanels.SeatTaken.selector, desk));
        esc.setSeat(mill, 1, desk);
    }

    function test_ClearSeat() public {
        vm.prank(admin);
        esc.clearSeat(mill, 0);
        assertEq(esc.panelOf(mill)[0], address(0));

        // the departed scaler no longer counts
        LoadEscrow.Ticket memory t = _ticket("NML-26-00040", 1_500e6);
        bytes[] memory sigs = _sigs(t, true, false, true);
        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.NotEnoughSignatures.selector, 1));
        esc.settle(t, sigs);
    }

    function test_PanelAdminOnly() public {
        bytes32 role = esc.PANEL_ADMIN_ROLE();
        vm.expectRevert(
            abi.encodeWithSelector(IAccessControl.AccessControlUnauthorizedAccount.selector, address(this), role)
        );
        esc.clearSeat(mill, 0);
    }

    // ------------------------------------------------------------ controls

    function test_PauseStopsSettleAndWithdraw() public {
        vm.prank(admin);
        esc.pause();

        LoadEscrow.Ticket memory t = _ticket("NML-26-00050", 1_500e6);
        bytes[] memory sigs = _sigs(t, true, true, false);
        vm.expectRevert(PausableUpgradeable.EnforcedPause.selector);
        esc.settle(t, sigs);

        vm.prank(mill);
        vm.expectRevert(PausableUpgradeable.EnforcedPause.selector);
        esc.withdraw(1e6);
    }

    function test_UpgradeRoleOnly() public {
        address impl = address(new LoadEscrow());
        bytes32 role = esc.UPGRADER_ROLE();
        vm.expectRevert(
            abi.encodeWithSelector(IAccessControl.AccessControlUnauthorizedAccount.selector, address(this), role)
        );
        esc.upgradeToAndCall(impl, "");
    }

    /// @dev Runs against a Base fork so the real proxy state is there before the upgrade.
    function testFork_UpgradeKeepsBalances() public {
        string memory rpc = vm.envOr("BASE_RPC_URL", string(""));
        if (bytes(rpc).length == 0) {
            vm.skip(true);
            return;
        }
        // TODO(dakota): finish once the RPC secret is in CI
    }
}
```

## ci-run-418.log

[Open the file](inputs/ci-run-418.log) · log, 7 KB

```
Run 418   contracts-ci   pull_request #61   head 15a5484   base v1.3.0
Triggered by dakota-ortega   Fri 10 Apr 2026 19:44:02 UTC   runner ubuntu-24.04

=== forge build ===
[⠊] Compiling...
[⠒] Compiling 71 files with Solc 0.8.24
[⠢] Solc 0.8.24 finished in 6.18s
Compiler run successful!

=== forge test -vv ===
Ran 29 tests for test/LoadEscrow.t.sol:LoadEscrowTest
[PASS] test_BadSharesReverts() (gas: 330749)
[PASS] test_ClearSeat() (gas: 409501)
[PASS] test_CollectFees() (gas: 283722)
[PASS] test_DailyCap() (gas: 228055)
[PASS] test_Deposit() (gas: 160634)
[PASS] test_DepositInactiveMillReverts() (gas: 185593)
[PASS] test_ExpiredReverts() (gas: 91373)
[PASS] test_HoldbackRelease() (gas: 265380)
[PASS] test_OneSignatureReverts() (gas: 351602)
[PASS] test_OpenPanelTwiceReverts() (gas: 331123)
[PASS] test_OpenPanelWithoutIndependent() (gas: 405036)
[PASS] test_PanelAdminOnly() (gas: 130370)
[PASS] test_PauseStopsSettleAndWithdraw() (gas: 263124)
[PASS] test_ReplayReverts() (gas: 378597)
[PASS] test_SameSignerTwiceReverts() (gas: 411302)
[PASS] test_SetSeatDuplicateReverts() (gas: 109441)
[PASS] test_SettleBatch() (gas: 286715)
[PASS] test_SettleBatchLengthMismatchReverts() (gas: 176821)
[PASS] test_SettleScalerAndDesk() (gas: 324989)
[PASS] test_SettleScalerAndIndependent() (gas: 309557)
[PASS] test_TopUp() (gas: 170395)
[PASS] test_UpgradeRoleOnly() (gas: 176304)
[PASS] test_VoidAdminOnly() (gas: 212786)
[PASS] test_VoidedTicketReverts() (gas: 114913)
[PASS] test_VoidedTicketRevertsInBatch() (gas: 146168)
[PASS] test_Withdraw() (gas: 157429)
[PASS] test_WithdrawTooMuchReverts() (gas: 353430)
[PASS] test_WrongSignerReverts() (gas: 397554)
[SKIP] testFork_UpgradeKeepsBalances() (gas: 0)
Suite result: ok. 28 passed; 0 failed; 1 skipped; finished in 14.92ms (61.07ms CPU time)

Ran 1 test suite in 18.40ms (14.92ms CPU time): 28 tests passed, 0 failed, 1 skipped (29 total tests)

=== forge coverage --report summary ===
| File                   | % Lines         | % Statements    | % Branches     | % Funcs         |
|------------------------|-----------------|-----------------|----------------|-----------------|
| src/AttestorPanels.sol | 100.00% (40/40) | 100.00% (46/46) | 72.73% (8/11)  | 100.00% (7/7)   |
| src/LoadEscrow.sol     | 96.47% (82/85)  | 97.20% (104/107)| 86.67% (13/15) | 88.24% (15/17)  |
| Total                  | 97.60% (122/125)| 98.04% (150/153)| 80.77% (21/26) | 91.67% (22/24)  |
Threshold: lines >= 95%   OK

=== slither . --filter-paths "lib|test" --triage-mode ===
Triage comments are from slither.db.json (D. Ortega, last updated 2026-04-10).

[01] arbitrary-send-erc20   Impact: High   Confidence: High
  LoadEscrow._credit(address,uint256) (src/LoadEscrow.sol#147-154) uses arbitrary from in transferFrom:
    usdc.safeTransferFrom(mill,address(this),amount) (src/LoadEscrow.sol#150)
  Reached from LoadEscrow.topUp(address,uint256) (src/LoadEscrow.sol#143-145)
  triage: False positive. Money can only go into that same mill's balance.

[02] reentrancy-no-eth   Impact: Medium   Confidence: Medium
  Reentrancy in LoadEscrow._credit(address,uint256) (src/LoadEscrow.sol#147-154):
    External calls: usdc.safeTransferFrom(mill,address(this),amount)
    State variables written after the call(s): m.balance += amount; m.deposited += amount
  triage: False positive. nonReentrant on both callers, USDC has no hooks.

[03] reentrancy-events   Impact: Low   Confidence: Medium
  Reentrancy in LoadEscrow._settle(LoadEscrow.Ticket,bytes[]) (src/LoadEscrow.sol#186-221): event Settled emitted after external call(s)
  triage: Accepted. Event order only.

[04] incorrect-equality   Impact: Medium   Confidence: High
  LoadEscrow.releaseHoldback(bytes32) (src/LoadEscrow.sol#224-231) uses a dangerous strict equality: h.amount == 0
  triage: False positive. Existence check.

[05] uninitialized-local   Impact: Medium   Confidence: Medium
  LoadEscrow._settle(LoadEscrow.Ticket,bytes[]).paid (src/LoadEscrow.sol#213) is a local variable never initialized
  triage: False positive. Starts at zero.

[06] missing-zero-check   Impact: Low   Confidence: Medium
  LoadEscrow.initialize(...).feeRecipient_ (src/LoadEscrow.sol#113) lacks a zero-check on feeRecipient = feeRecipient_
  triage: Accepted. Set once, value checked by hand.

[07] calls-loop   Impact: Low   Confidence: Medium
  LoadEscrow._settle(LoadEscrow.Ticket,bytes[]) (src/LoadEscrow.sol#186-221) has external calls inside a loop: usdc.safeTransfer(t.payees[i],t.shares[i]) (src/LoadEscrow.sol#216)
  triage: Accepted. A blocked payee fails its own batch, rerun without that ticket.

[08] timestamp   Impact: Low   Confidence: Medium
  LoadEscrow.settle(LoadEscrow.Ticket,bytes[]) (src/LoadEscrow.sol#170-176) uses timestamp for comparisons: total > dailyCap
  triage: Accepted. Seconds do not matter here.

[09] timestamp   Impact: Low   Confidence: Medium
  LoadEscrow._settle(LoadEscrow.Ticket,bytes[]) (src/LoadEscrow.sol#186-221) uses timestamp for comparisons: block.timestamp > t.expiresAt
  triage: Accepted. Seconds do not matter here.

[10] timestamp   Impact: Low   Confidence: Medium
  LoadEscrow.releaseHoldback(bytes32) (src/LoadEscrow.sol#224-231) uses timestamp for comparisons: block.timestamp < h.releaseAfter
  triage: Accepted. Seconds do not matter here.

[11] costly-loop   Impact: Informational   Confidence: Medium
  LoadEscrow.settleBatch(LoadEscrow.Ticket[],bytes[][]) (src/LoadEscrow.sol#179-184) has costly operations inside a loop: feesAccrued += fee
  triage: Accepted.

[12] cyclomatic-complexity   Impact: Informational   Confidence: High
  LoadEscrow._settle(LoadEscrow.Ticket,bytes[]) (src/LoadEscrow.sol#186-221) has a high cyclomatic complexity (13)
  triage: Accepted.

[13] unused-state   Impact: Informational   Confidence: High
  LoadEscrow.__gap (src/LoadEscrow.sol#84) is never used in LoadEscrow
  triage: Expected. Storage gap.

[14] naming-convention   Impact: Informational   Confidence: High
  Variable LoadEscrow.__gap (src/LoadEscrow.sol#84) is not in mixedCase
  triage: Ignored.

[15] solc-version   Impact: Informational   Confidence: High
  Version constraint 0.8.24 is used by 2 files, check known issues
  triage: Ignored.

[16] dead-code   Impact: Informational   Confidence: Medium
  AccessControlUpgradeable._setRoleAdmin(bytes32,bytes32) is never used and should be removed
  triage: Ignored. Library.

16 result(s) found: 1 high, 3 medium, 6 low, 6 informational. 0 untriaged.

=== artifacts ===
LoadEscrow.json, AttestorPanels.json uploaded (head 15a5484)

=== deploy-implementation (manual, environment: base-mainnet) ===
Approved by dakota-ortega   Fri 10 Apr 2026 20:09:51 UTC
env: DEPLOYER_PK=***   BASE_RPC_URL=(not set, using public endpoint)
forge create src/LoadEscrow.sol:LoadEscrow --broadcast
Deployer: 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98
Deployed to: 0x41670463C3739b39d63a7b6574b584bDc947Cb81

All checks have passed
```

## contract-transactions.csv

[Open the file](inputs/contract-transactions.csv) · CSV table, 75 KB

| block | time\_utc | tx\_hash | status | caller | caller\_label | contract | contract\_address | function | decoded\_args | revert\_reason |
|---|---|---|---|---|---|---|---|---|---|---|
| 38949252 | 2025-12-02 15:04:11 | 0x72e5ba1e8d9b52cb2c439b330535af3f37c706df737ce6cf50e6b446294b105c | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | (contract creation) |   | CREATE | TimelockController -&gt; 0xE324B976765c5148Acd13Cb381069dFFF7741Dac; minDelay=259200; proposers=\[0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3\]; executors=\[0x0000000000000000000000000000000000000000\]; admin=0x0000000000000000000000000000000000000000 |   |
| 38949415 | 2025-12-02 15:09:37 | 0x6d331207127eb0a71f7de5af12ed561ae5c5028d8e27d2079aac306f608e3e62 | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | (contract creation) |   | CREATE | LoadEscrow v1.1.0 implementation -&gt; 0xCa1b674D641B820b589289654cb37dD2a0417a64 |   |
| 38949489 | 2025-12-02 15:12:05 | 0x8329e46b07b84e2cf4a409d77d83eaee38ce16f15cd3e3c6ada6b3b7effa7d1d | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | (contract creation) |   | CREATE | ERC1967Proxy -&gt; 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7; implementation=0xCa1b674D641B820b589289654cb37dD2a0417a64; initialize(usdc=0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913, admin=0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98, feeRecipient=0x965Bf2249de8247de5237eebca0B999439b88b38, feeBps=35, … |   |
| 38949596 | 2025-12-02 15:15:39 | 0xaf90ed7139081084488b1a78edf5c8f8a0c2cfe0008da98b5c753dae3b06bb95 | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | grantRole | role=0x189ab7a9244df0848122154315af71fe140f3db0fe014031783b0946b8c9d2e3 (UPGRADER\_ROLE); account=0xE324B976765c5148Acd13Cb381069dFFF7741Dac |   |
| 38949662 | 2025-12-02 15:17:52 | 0xf3d5fae0cc7d3a3373f76f2d782063c9553a5a015c8b3139ee0673011f3bcc89 | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | grantRole | role=0x3f71961509fa1ca0d8c816f40abf68a6ce7c8f349f11298e1f0a12d6d5e71b19 (PANEL\_ADMIN\_ROLE); account=0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 |   |
| 38949692 | 2025-12-02 15:18:52 | 0x2427c37b477b8267eca6ca2e97a123431cd3e223aade91864a2a8f410a6eb1fc | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | grantRole | role=0x55435dd261a4b9b3364963f7738a7a662ad9c84396d64be3365284bb7f0a5041 (GUARDIAN\_ROLE); account=0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 |   |
| 38991149 | 2025-12-03 14:20:46 | 0x98f9c197e09cbe08970e79cefaa41858651101efa02849e6017b0a671884e3c1 | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | openPanel | mill=0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b; seat0=0xE21e23EDb3F59015475568FF4E9480CC634D95e8; seat1=0x08614250D0c99B658F0E8575e0261A7cd6DF4178; seat2=0x3f4730e3281Fa6922548219Bc352fFef248b9eC3 |   |
| 38991159 | 2025-12-03 14:21:05 | 0xba2c7a8c8f1e17e4fc4256e3ef42bea7dbce400163a398183259bf29c7de2050 | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | addMill | mill=0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b |   |
| 38991217 | 2025-12-03 14:23:02 | 0xd5550fa9be9ca5c4218f08645e94d1f88aa35b042e0cc808198716683f9ad619 | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | openPanel | mill=0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F; seat0=0x84626b3C51E75B7cEe5172bA433a8d741d721396; seat1=0x25f5694E1d88a8aC1bcc77425cFce69a2CE8E028; seat2=0x3f4730e3281Fa6922548219Bc352fFef248b9eC3 |   |
| 38991270 | 2025-12-03 14:24:47 | 0xe839e764ad2e97b427b6cd3ce21f100574bd34d95404c5cde1eda74834acc85b | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | addMill | mill=0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F |   |
| 38991318 | 2025-12-03 14:26:24 | 0x0f2752ed8095b39d470e9f633a1f184798264e4b565489e44bcc53038e398380 | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | openPanel | mill=0xC86A0ec68501cf6282dB58a6c4968792C6c54010; seat0=0x652677f9aBB47a7De4C59f7056e9E6d9bf877dc9; seat1=0x4cde8410841C756ba5B80e6474734A3e1B4BF571; seat2=0x3f4730e3281Fa6922548219Bc352fFef248b9eC3 |   |
| 38991345 | 2025-12-03 14:27:18 | 0x6b8f8deed13d47d87da79a59c7c5d641962ac9ca5ffd6337dadb6c181e1bef6e | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | addMill | mill=0xC86A0ec68501cf6282dB58a6c4968792C6c54010 |   |
| 38991417 | 2025-12-03 14:29:42 | 0xfe2771963f6f1d0798db7cfc4c3ecb88bdf062c28b5dd3dc05adaf90b0db312d | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | openPanel | mill=0x706D13727bcc8EefE7302B03573514d6c27751b6; seat0=0xB499c27D59DDE6Ad49b93599f4CBD9be18637E53; seat1=0x973BbBCA8008E197786Df9d0A2A9bE8d5394B3C2; seat2=0x3f4730e3281Fa6922548219Bc352fFef248b9eC3 |   |
| 38991455 | 2025-12-03 14:30:57 | 0x8f3f172686a57e36ac580a7a93f2dcd32234028c2f225e68dc473e7fc8bed9c8 | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | addMill | mill=0x706D13727bcc8EefE7302B03573514d6c27751b6 |   |
| 39030769 | 2025-12-04 12:21:26 | 0x6d9b5c5494e8d3e5edbf8a9704b8e8ce2165ed2f3607af03d97653c37e753661 | success | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | Nine Mile Lumber Co. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=75000.00 |   |
| 39031393 | 2025-12-04 12:42:13 | 0xbf842c3c6b07a0c2cf69da908be40a3fb9ccfe77e154f8b48debabefa8413b1e | success | 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=25000.00 |   |
| 39036250 | 2025-12-04 15:24:08 | 0x6c462056e40cbe995287ced1852de5ccf2172f88ec51d020902b737d181caa9d | success | 0xC86A0ec68501cf6282dB58a6c4968792C6c54010 | Soldier Pond Cedar Works | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=15000.00 |   |
| 39037407 | 2025-12-04 16:02:41 | 0xa8ef5e51256d01032d0983e579e49244560a1a91cce0bc72c649fe9315a2ee0a | success | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | Nine Mile Lumber Co. | LoadEscrow v1.0 proxy | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | withdraw | amount=8412.77 |   |
| 39041831 | 2025-12-04 18:30:09 | 0x4557dfc04711e1b7408662d3785f4730ac1d7ef7af17c85891321c961b006120 | success | 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | LoadEscrow v1.0 proxy | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | withdraw | amount=2950.00 |   |
| 39074631 | 2025-12-05 12:43:29 | 0x28eca811d1724b1ba1ba6689f70dc13fc0c13a850b58b2586b16860e8a6c9823 | success | 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=25000.00 |   |
| 39075471 | 2025-12-05 13:11:29 | 0xcb712331fa135db9e0ac3d841912848fd11ff6fb83e63c17dbb856a1b5c265c9 | success | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | LoadEscrow v1.0 proxy | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | withdraw | amount=6108.34 |   |
| 39085246 | 2025-12-05 18:37:20 | 0x88efe612db7c0c18aba3310158d1b4a734b8d6d199e0e586ee89f949ca010568 | success | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=22500.00 |   |
| 39202998 | 2025-12-08 12:02:23 | 0x8d627da1706ca73b2cc234248afa9f796c197f5f28ff1aefb1e2b9588d661409 | success | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=22500.00 |   |
| 39216457 | 2025-12-08 19:31:01 | 0xbea0862b5944ba156d48c0729849a27e31210ebe34e10375b1a7c386ae6062e2 | success | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | Nine Mile Lumber Co. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=60000.00 |   |
| 39254564 | 2025-12-09 16:41:16 | 0x3235628d6e467c09ac41772e20ca7ed16b9f995afa3d933a7f5c34a4e01f0223 | success | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=22500.00 |   |
| 39295100 | 2025-12-10 15:12:28 | 0x66181ddcf3748d4f06dd17b8e820aae9f4b8e0876fb3c3de350c228dfe2fb94f | success | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=22500.00 |   |
| 39389557 | 2025-12-12 19:41:02 | 0xaf895cd969ec330cb9998b579b04d9824d8641d8f4caf2edbf34252034759c10 | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | revokeRole | role=0x189ab7a9244df0848122154315af71fe140f3db0fe014031783b0946b8c9d2e3 (UPGRADER\_ROLE); account=0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 |   |
| 39389627 | 2025-12-12 19:43:22 | 0x839744bc7e7a508331e3d383a9bc7b8617d8cef4a45b421cbbf32a3bc507d88e | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | revokeRole | role=0x3f71961509fa1ca0d8c816f40abf68a6ce7c8f349f11298e1f0a12d6d5e71b19 (PANEL\_ADMIN\_ROLE); account=0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 |   |
| 39389646 | 2025-12-12 19:44:00 | 0x3fe12144ba18b8d3b6ee68c7c2ca40266ecdced3fb450a6bac8fd44c4852f02d | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | revokeRole | role=0x55435dd261a4b9b3364963f7738a7a662ad9c84396d64be3365284bb7f0a5041 (GUARDIAN\_ROLE); account=0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 |   |
| 39389744 | 2025-12-12 19:47:15 | 0xe42fbfeaf4cac1813b3483839e267a5d6b005a68b7e8e5163c51254eccd2c845 | failed | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | renounceRole | role=0x0000000000000000000000000000000000000000000000000000000000000000 (DEFAULT\_ADMIN\_ROLE); callerConfirmation=0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | AccessControlBadConfirmation() |
| 39552664 | 2025-12-16 14:17:56 | 0xa98957fb95de893dcefd043eeee7afcee71442814c9a06df673753ca1166666f | success | 0xC86A0ec68501cf6282dB58a6c4968792C6c54010 | Soldier Pond Cedar Works | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=15000.00 |   |
| 39560650 | 2025-12-16 18:44:07 | 0x2365b3003df63fa77e96990a332a47bf57f8f855ee7beda6f79e9890d3861e10 | success | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | Nine Mile Lumber Co. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=80000.00 |   |
| 39646229 | 2025-12-18 18:16:45 | 0xf12586029971a8c4fdf6e93a98117965f7495050efb330bf03261ce4e84753df | success | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | Nine Mile Lumber Co. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=80000.00 |   |
| 39681979 | 2025-12-19 14:08:26 | 0x8fdb8fcef4d568221c482374deea4dbd3001fede7aad67479295fd7d4aaa174d | success | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | Nine Mile Lumber Co. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=75000.00 |   |
| 39822965 | 2025-12-22 20:27:58 | 0xe70916f9c6264d880b5492ffdc9f55c92460175e358785718b0827cb5b0772d9 | success | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | Nine Mile Lumber Co. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=80000.00 |   |
| 39852234 | 2025-12-23 12:43:35 | 0x97a7c93cc29ff27e6691761cf5a828138ffea3fe610a0edb5a035e7b58e9cbd5 | success | 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=25000.00 |   |
| 39939228 | 2025-12-25 13:03:23 | 0xaad152086d17eead6a4bc423bec15f977c3a3f22ca7871cdfccb1c983b3ebf1d | success | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=22500.00 |   |
| 39986969 | 2025-12-26 15:34:45 | 0x86d393701bbc1416bd893ee66d0a3b1674171d4190356f13dd67e49a7ec77ad1 | success | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=22500.00 |   |
| 39988546 | 2025-12-26 16:27:20 | 0xd9df5c17494c6d81076113af4dbd931196c1a1556b09df52c5fb0184d2aa0820 | success | 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=25000.00 |   |
| 40111819 | 2025-12-29 12:56:26 | 0x1ec73fe735e72aa8a77fcd14061c23eb1320f6f0439a90f8822c4ded4f2538b9 | success | 0xC86A0ec68501cf6282dB58a6c4968792C6c54010 | Soldier Pond Cedar Works | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=15000.00 |   |
| 40118801 | 2025-12-29 16:49:10 | 0x2d6ec95ecdcecc160e230dc2981ccbbc9da824f5754bbf63818f3b01b780a9be | success | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=22500.00 |   |
| 40213188 | 2025-12-31 21:15:24 | 0x007623d3626f1f48b472cbc5a3b0730c95f6f01523125a305554c1ad15662295 | success | 0x024F45b1d630150285Da5492C0B4D02e57008fcc | Relayer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | collectFees |   |   |
| 40401214 | 2026-01-05 05:42:56 | 0x1ef1172355d90bb7db0fe14d57953489f9a28cbf7ee919502f366c700610c927 | success | 0x024F45b1d630150285Da5492C0B4D02e57008fcc | Relayer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0x803ea554758e01fbe5c7a8535b2e5076823e3aebbf8d31148008604bfdce751b |   |
| 40460326 | 2026-01-06 14:33:20 | 0x48b36bc2388c1154ab427fb3b334abb47c4955258b9e661a0e467590ba264efd | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | setDailyCap | cap=60000000000 |   |
| 40464796 | 2026-01-06 17:02:20 | 0x04cd8d5f3310d2b72ab01ded63ef38282e5c5c3d891fa6a1ba678b14e8b74828 | success | 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=25000.00 |   |
| 40471715 | 2026-01-06 20:52:58 | 0xbd7e92cbbf5249fe8ace9fe04b779a36a4aa493eddb908f3ed13a5e215e83854 | success | 0x024F45b1d630150285Da5492C0B4D02e57008fcc | Relayer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0x6ea6625cdb97aff81db09994006abf5d518476afa5a79cad655b1b821a0a9e56 |   |
| 40502235 | 2026-01-07 13:50:18 | 0x197cf674cf0ae5a104ab475abded6360be0f9f38a71f84ea6d8a7e65d99715a3 | success | 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | deposit | amount=25000.00 |   |
| 40511646 | 2026-01-07 19:04:00 | 0x0bc10bf50bf4bddf39fea90acdef09f6d54285d652de0357bc98a26f1a10d636 | success | 0x5F3f0B0925e3a4E17B30D02FC196d9d51D74D1eF |   | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0x0c200484fb797fe38fc8bf7d925ec34ef463e4616a8196cf1bff972e70cd8cff |   |
| 40512739 | 2026-01-07 19:40:26 | 0xdb7fe61d0976721caea44f37478c8fd37251df5234eca709ae139f00a5c59127 | success | 0x6e4c81e0B3E3Bc76b775783F81CA83aDF2495935 |   | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0x0383b3b54671458441bb23bb9c89fa037a301c559faa29e39f653c65f59d12fa |   |
| 40524863 | 2026-01-08 02:24:33 | 0x15c8bfb31ab7de7ba4d82282447ac082c934a603158fa17a7e5a779083489dd6 | success | 0x024F45b1d630150285Da5492C0B4D02e57008fcc | Relayer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0x3ff242f927e4da2dc4f1f79be21468d3e0597b4c08e9cae4f97547ed658d3d03 |   |
| 40534685 | 2026-01-08 07:51:57 | 0xcbce24cf62019917e07cf2b40fb59253aa36f8c71f807d0e7bb45b09edb97b43 | success | 0x024F45b1d630150285Da5492C0B4D02e57008fcc | Relayer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0x520c560ca35cffb6376daa92661b0ceb575885e57f80c571631f8efb42b8a234 |   |
| 40547592 | 2026-01-08 15:02:11 | 0x34040402e7bf5cb4211747be056740b11ac8c07b0e96e77117d440c176b17a31 | success | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Deployer | (contract creation) |   | CREATE | LoadEscrow v1.2.0 implementation -&gt; 0xA6B16ED7f1ce95833B8A500795B1BD4D83Fc8DA7 |   |
| 40550220 | 2026-01-08 16:29:47 | 0xeacac70bbadd1ddfbff2c3f3bc411960acc6edf4f8d33245fa6402abcc260563 | success | 0xDbb9b1dB5F53E28Dc301811Ee2400cDfefaFaf90 |   | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0x4276d5414ea9b0ab4daffaa5503833630e32548db4652f9a213a22b8b9e8c82b |   |
| 40552343 | 2026-01-08 17:40:33 | 0xd2672b1f1542909d30c616296ebd004aff82201e41e5b0a394f1728febb01ce8 | success | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | Safe 2/3 | TimelockController | 0xE324B976765c5148Acd13Cb381069dFFF7741Dac | schedule | id=0x9e969a91184311c33666f225f298d9fdd1e90c561d08be75cb2c0c3e3e7203ee; target=0x23B1e325D5069d28fA4596B06cA4130171a5bBd7; value=0; data=upgradeToAndCall(0xA6B16ED7f1ce95833B8A500795B1BD4D83Fc8DA7, 0x); predecessor=0x0; salt=0x338d4b44c1542b8d927b27e517d71f95ebcc60c39cdaa9f94ae980b1bebad544; … |   |
| 40575175 | 2026-01-09 06:21:37 | 0xf0d62d5e0cacfaf3f9923dcd8ff52b6ffa618f388a269f26751a3797595fc92d | success | 0xbf1db1cd453da23D6cDFd0a358680E39Df185e3e |   | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0xd1dd4293cd7b3ab88b668d9c0f33aa88892733ccee425a04580392260d88a4ee |   |
| 40575938 | 2026-01-09 06:47:04 | 0x5284fb81f47cad4df494791f46cd846b45420d3c1a2a6add2697208acbba4b05 | success | 0x8852aC72806F753F42475a327c57b0CA4233FA61 |   | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0xcae0b4d588e14d5ccd3244fd6df3c742ef8c0e358cce0c0a3bac30b871967910 |   |
| 40632838 | 2026-01-10 14:23:44 | 0xd5fc2a0ccf602042ea485ce6ec2358bdd31562686f18956b99963fcaaeced68a | success | 0x3f9D4e0a197455A6ff0937cb3D83C5ECC05C70Eb |   | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0x1849083899446a9fca2e06106435fc268a3fdb5d306ece2032e8460cf1cdc76e |   |
| 40709789 | 2026-01-12 09:08:45 | 0x9170c20ea8afd43c656a7acf7cdef0fcbd9a088f7648d3173378cd9dd14ca475 | success | 0x024F45b1d630150285Da5492C0B4D02e57008fcc | Relayer | LoadEscrow proxy | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | releaseHoldback | ticketId=0xe19a727479523a22c15038e86230b30600ff71397dea942286ab4edb4556e5e9 |   |
| 40718702 | 2026-01-12 14:05:51 | 0x46c6a62980a6ffd8296e48a5196a5903fd8dce8ce75c2850905de56b3bacaf4a | success | 0x024F45b1d630150285Da5492C0B4D02e57008fcc | Relayer | TimelockController | 0xE324B976765c5148Acd13Cb381069dFFF7741Dac | execute | id=0x9e969a91184311c33666f225f298d9fdd1e90c561d08be75cb2c0c3e3e7203ee; target=0x23B1e325D5069d28fA4596B06cA4130171a5bBd7; value=0; data=upgradeToAndCall(0xA6B16ED7f1ce95833B8A500795B1BD4D83Fc8DA7, 0x) |   |

… (194 more rows in the original file)

## kennebec-review-KLA-25-118.pdf

[Open the file](inputs/kennebec-review-KLA-25-118.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
KLA-25-118   Fish River Load Settlement LLC
Page 1
Kennebec Ledger Assurance
Smart contract review, Hallowell, Maine
26 November 2025
Report KLA-25-118
Stephanie Shaw
Fish River Load Settlement LLC
Eagle Lake, Maine
Re: LoadEscrow v1.1.0, final report after fixes
We reviewed the LoadEscrow contracts between 10 and 21 November 2025 and checked your fixes on
25 November. This letter is the final report. It replaces the draft of 21 November.
1. Scope
Two Solidity files at tag v1.1.0: src/AttestorPanels.sol and src/LoadEscrow.sol, 241 lines together. One
reviewer, eight days, reading by hand plus Slither 0.10.4. Out of scope: the v1.0 pilot contract,
deployment scripts, the relayer, the Safe and timelock configuration, key storage, and any later change to
the two files.
2. How the code works, as we read it
Each mill has a panel of three signers, set with openPanel(). The function requires three signers that are
all different and none of them zero. setSeat() can replace a signer but cannot remove one. A ticket is paid
when two of the three have signed it.
Money leaves a mill's balance in two ways: the mill calls withdraw(), or a signed ticket goes through
settle(). settle() enforces the daily cap and stops when the contract is paused. Money enters only when
the mill itself calls deposit().
Ticket digests follow EIP-712 and include the chain id and the contract address. A ticket id can be used
once.
3. Findings
ID
Severity
Finding
Status
A-1
Medium
Shares were not required to add up to the ticket amount. Dust could be
left uncredited.
Fixed, confirmed 25 Nov
A-2
Medium
releaseHoldback() deleted the record after the transfer instead of
before.
Fixed, confirmed 25 Nov
A-3
Low
A ticket signed in error cannot be cancelled. It stays payable until it
expires.
Open, accepted for launch
A-4
Low
ecrecover is used without rejecting high-s signatures. A second valid
signature can be made from the first. Ticket ids are single use, so it
cannot pay twice.
Acknowledged
A-5
Info
The daily cap uses UTC days, so two caps can be spent either side of 8
p.m. Eastern daylight time.
Acknowledged
A-6
Info
Admin roles start with the deployer. Move them to the Safe and
timelock and renounce before taking real money.
Client to do at launch

--- page 2 of 2 ---
KLA-25-118   Fish River Load Settlement LLC
Page 2
4. Conclusion
With A-1 and A-2 fixed we found nothing in v1.1.0 that would let an outsider take funds, provided two
of three panel signers are honest and the admin roles are moved as described in A-6.
5. Follow-up reviews
A follow-up review of changed code takes ten business days from the day we receive a frozen commit.
Our next opening is Monday, 11 May 2026 (updated 6 April 2026 at your request; all other text
unchanged). The fee is $9,800. We do not review a moving branch, and a change after the freeze restarts
the ten days.
This report describes the code at one tag on one date. It is not a guarantee and it does not cover
operations.
Principal reviewer, for Kennebec Ledger Assurance
```

## key-register.xlsx

[Open the file](inputs/key-register.xlsx) · Excel workbook, 11 KB

**Sheet: Keys**

| Fish River Load Settlement LLC: key register, rev. 9, updated 30 March 2026 (N. Gilbert) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ID | Used for | Address | Holder | Where the key lives | Master fingerprint | Derivation path | Backup | Status |
| K-01 | Contract deployer | 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98 | Dakota Ortega (Linh Lee to Feb 2026) | BUILD-02 keystore; GitHub Actions secret DEPLOYER\_PK | single key | n/a | Keystore password in the office password manager | Retired 12 Dec 2025, admin renounced. Used only to publish new implementations. |
| K-02 | Safe owner 1 | 0x162CeddEc480785389c9b9a0e968A4aae259c26F | Stephanie Shaw | LGR-1 | 5d0c91e7 | m/44'/60'/0'/0/0 | Envelope 1, office safe | Active |
| K-03 | Safe owner 2 | 0x428CBcdd13595ff633E808BE4a8c6752E2F58d05 | Nicole Gilbert | LGR-2 | 5d0c91e7 | m/44'/60'/1'/0/0 | Envelope 1, office safe | Active |
| K-04 | Safe owner 3 | 0xb03966A2Bd0F5121787B11b7B6452F94e1378b34 | Reggie Walsh | TRZ-1 | a94e2b60 | m/44'/60'/0'/0/0 | Steel plate, Reggie's house | Active |
| K-05 | Settlement desk signer, seat 2 for every mill | 0x3f4730e3281Fa6922548219Bc352fFef248b9eC3 | Tammy Brooks | SRV-01 /opt/relayer/.env (RELAYER\_MNEMONIC) | b82f4410 | m/44'/60'/0'/0/0 | Envelope 3, office safe | Active. Relayer signs automatically once the count matches the scale house email. |
| K-06 | Relayer gas wallet | 0x024F45b1d630150285Da5492C0B4D02e57008fcc | Dakota Ortega | SRV-01 /opt/relayer/.env (RELAYER\_MNEMONIC) | b82f4410 | m/44'/60'/0'/0/1 | Envelope 3, office safe | Active. No contract roles. |
| K-07 | Fee wallet | 0x965Bf2249de8247de5237eebca0B999439b88b38 | Nicole Gilbert | Custody account, receive address only | custodian | n/a | n/a | Active |
| K-11 | Nine Mile Lumber Co., seat 0 | 0xE21e23EDb3F59015475568FF4E9480CC634D95e8 | Randy Perkins, yard scaler | mill device, not recorded | not recorded |   | Mill | Active |
| K-12 | Nine Mile Lumber Co., seat 1 | 0x08614250D0c99B658F0E8575e0261A7cd6DF4178 | Aroostook Scaling Service | Scaler's own Ledger | 3f7719cd | m/44'/60'/0'/0/0 | Scaler | Active |
| K-13 | Machias Stream Stud LLC, seat 0 | 0x84626b3C51E75B7cEe5172bA433a8d741d721396 | Scale house lead | mill device, not recorded | not recorded |   | Mill | Active |
| K-14 | Machias Stream Stud LLC, seat 1 | 0x25f5694E1d88a8aC1bcc77425cFce69a2CE8E028 | Aroostook Scaling Service | Scaler's own phone wallet | 71be0c3d | m/44'/60'/0'/0/0 | Scaler | Removed 18 Feb 2026, scaling contract ended. Replacement to come. |
| K-15 | Upper Valley Fiber Co., seat 0 | 0xFDCE2506c337ecB791972f437EA4ABA4942eFf36 | Woodyard scaler | mill device, not recorded | not recorded |   | Mill | Removed 27 Mar 2026, retired at the end of the winter haul. Mill to name someone. |
| K-16 | Soldier Pond Cedar Works, seat 0 | 0x652677f9aBB47a7De4C59f7056e9E6d9bf877dc9 | Owner, scales his own yard | mill device, not recorded | not recorded |   | Mill | Active |
| K-17 | Soldier Pond Cedar Works, seat 1 | 0x4cde8410841C756ba5B80e6474734A3e1B4BF571 | Independent scaler, St. Francis | Desk wallet | b82f4410 | m/44'/60'/0'/0/7 | Envelope 3, office safe | Active. He has a flip phone. Tammy made the address 3 Dec and signs when he calls the count in. |
| K-18 | Portage Veneer Inc., seat 0 | 0xB499c27D59DDE6Ad49b93599f4CBD9be18637E53 | Heather Scott, log buyer | mill device, not recorded | not recorded |   | Mill | Active |
| K-19 | Portage Veneer Inc., seat 1 | 0x973BbBCA8008E197786Df9d0A2A9bE8d5394B3C2 | Independent scaler, Ashland | Scaler's own phone wallet | e60a92b1 | m/44'/60'/0'/0/0 | Scaler | Removed 30 Jan 2026, lost phone |
| K-20 | Portage Veneer Inc., seat 1 | 0x5d5CfEadf4AAf28057466C45d176Cf52ECD33F25 | Independent scaler, Ashland | Scaler's own Ledger | c2d5587a | m/44'/60'/0'/0/0 | Scaler | Active from 9 Feb 2026 |
| K-21 | Big Machias Pellet LLC, seat 0 | 0x0442A30f67e9035c10298F1A35B31625BAAB34Bc | Fuel yard manager | mill device, not recorded | not recorded |   | Mill | Active |

**Sheet: Devices**

| Tag | What it is | Serial | Kept | Set up | Notes |
|---|---|---|---|---|---|
| LGR-1 | Ledger Nano X | 0C2N-44871 | Stephanie, on her person | 2025-12-01 | New seed written at setup, recovery sheet in envelope 1. |
| LGR-2 | Ledger Nano X | 0C2N-45106 | Nicole, locked desk drawer | 2025-12-01 | Set up from the envelope 1 sheet so either one works if the other dies. Second account added for Nicole. |
| TRZ-1 | Trezor Safe 3 | TS3-90422 | Reggie, at home | 2025-12-01 | Own seed. |
| BUILD-02 | Dell desktop, Ubuntu | FRLS-0014 | Back office | 2025-08-11 | Foundry, deployer keystore. Disk encrypted. |
| SRV-01 | Small server, Ubuntu | FRLS-0011 | Under the front counter | 2025-08-04 | Relayer, snapshot tool. Disk not encrypted. Nightly copy of /opt and /home to the shared cloud drive. |
| LLEE-LT | Linh Lee's own laptop |   | Returned to Linh | 2025-08-04 | v1.0 was deployed from here in September before BUILD-02 was set up for it. |

**Sheet: Accounts**

| System | Account | Person | Access | Last used | Notes |
|---|---|---|---|---|---|
| GitHub, contracts repo (private) | sshaw-frls | Stephanie Shaw | Admin | 2026-01-09 |   |
| GitHub, contracts repo (private) | dakota-ortega | Dakota Ortega | Admin | 2026-04-10 |   |
| GitHub, contracts repo (private) | llee-dev | Linh Lee | Write | 2026-02-26 | Contract ended 27 Feb 2026 |
| GitHub, contracts repo (private) | rwalsh-frls | Reggie Walsh | Read | 2025-11-20 |   |
| GitHub Actions | DEPLOYER\_PK |   | Repository secret | 2026-04-10 | No environment protection on the free plan. Any workflow on any branch can read it. |
| SRV-01 ssh | dakota | Dakota Ortega | sudo | 2026-04-13 |   |
| SRV-01 ssh | linh | Linh Lee | sudo | 2026-02-25 | Key still in authorized\_keys |
| SRV-01 console | desk | Tammy Brooks | user | 2026-04-13 | Shared login, front counter |
| Shared cloud drive | office | Everyone | Full | 2026-04-13 | One password for the office, changed Nov 2025 |
| Safe web app | n/a | Owners | Signs with device |   |   |
| RPC provider | frls-prod | Dakota Ortega | API key | 2026-04-13 | Read and send, no custody |

**Sheet: Changes**

| Rev | Date | By | Change |
|---|---|---|---|
| 1 | 2025-08-12 | L. Lee | First list |
| 2 | 2025-09-15 | L. Lee | v1.0 live, deployer added |
| 3 | 2025-12-01 | N. Gilbert | Ledgers and Trezor in, Safe owners added |
| 4 | 2025-12-04 | N. Gilbert | Seats for the first four mills |
| 5 | 2025-12-15 | N. Gilbert | Deployer marked retired per Linh |
| 6 | 2026-01-23 | N. Gilbert | Upper Valley and Big Machias seats |
| 7 | 2026-02-10 | N. Gilbert | Portage Veneer seat 1 replaced. Big Machias seat 1 sent to the Safe 5 Feb, address still to be added here |
| 8 | 2026-02-27 | N. Gilbert | Linh finished. Machias Stream seat 1 out |
| 9 | 2026-03-30 | N. Gilbert | Upper Valley seat 0 out |

## operations-runbook.docx

[Open the file](inputs/operations-runbook.docx) · Word document, 39 KB

#### Operations runbook

Load escrow on Base. Version 6, 27 February 2026. Written by Linh Lee, kept by Dakota Ortega.

##### 1. What the system does

A mill keeps a USDC balance in the LoadEscrow contract. When a load crosses the scale, the ticket is signed and the contract pays the contractor, the trucker and the landowner from that balance, less a 35 basis point fee and a 2% holdback for scale disputes. We settled a little over 1,900 loads between December and the end of February.

##### 2. Contracts

| Contract                | Address                                    | Notes                                                                 |
|-------------------------|--------------------------------------------|-----------------------------------------------------------------------|
| LoadEscrow (proxy)      | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | v1.3.0 since 23 February. Holds all mill balances.                    |
| TimelockController      | 0xE324B976765c5148Acd13Cb381069dFFF7741Dac | Three-day delay. The only address that can upgrade LoadEscrow.        |
| Safe                    | 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3 | 2 of 3: Stephanie, Nicole, Reggie.                                    |
| LoadEscrow v1.0 (proxy) | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | Pilot contract, September to December 2025. Retired, balance is zero. |
| USDC                    | 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 | Circle, 6 decimals.                                                   |

##### 3. Who can do what

| Role               | Held by                                    | Used for                           |
|--------------------|--------------------------------------------|------------------------------------|
| DEFAULT_ADMIN_ROLE | Safe. Deployer renounced 12 December 2025. | Granting and removing roles        |
| UPGRADER_ROLE      | Timelock                                   | Upgrades                           |
| PANEL_ADMIN_ROLE   | Safe                                       | Panels, switching a mill on or off |
| GUARDIAN_ROLE      | Safe                                       | Pause, daily cap                   |

No single person can move mill money. Every admin action needs two of the three Safe owners, and every ticket needs two of three panel signatures.

##### 4. Signing a ticket

1\. The scale house enters the load and the scaler signs (seat 0).

2\. If the mill has an independent scaler, they can sign as well (seat 1).

3\. The settlement desk checks the count against the scale house email and the relayer signs (seat 2).

4\. The relayer sends the ticket with settle(). On Fridays anything left over goes in one settleBatch().

When a scaler leaves, the Safe calls clearSeat() the same day. Filling the seat can wait until the mill names someone.

##### 5. Funding

Mills approve LoadEscrow to draw USDC from their wallet once, at onboarding. The relayer calls topUp() when a balance runs low. A mill that would rather do it by hand calls deposit().

##### 6. Limits

The daily cap is \$60,000 per mill per UTC day, raised from \$40,000 on 6 January. Whatever goes wrong, a mill cannot lose more than that in a day. Our loss reserve is \$150,000.

##### 7. Upgrades

1\. Merge to main with tests green and coverage at 95% or better.

2\. Publish the new implementation from the manual job in CI.

3\. Two Safe owners schedule the upgrade on the timelock.

4\. After three days the relayer picks it up. Its hourly job executes anything on the timelock that is ready, so nobody has to remember.

To stop an upgrade before then, the Safe calls cancel() on the timelock with the operation id.

##### 8. Emergency

If anything looks wrong, pause first and ask questions after. Two Safe owners call pause(). All payments stop until unpause(). We drilled this on 15 January and had it paused and running again in under five minutes.

Then call Stephanie, then the mills. Do not post about it in the mill group chat.

##### 9. People leaving

- Collect hardware, change shared passwords, remove from GitHub and SRV-01.

- Nicole updates the key register.

- Dakota confirms here: L. Lee, last day 27 February 2026. Confirmed: \_\_\_\_

##### Revision history

| Version | Date        | Change                          |
|---------|-------------|---------------------------------|
| 1       | 18 Sep 2025 | Pilot                           |
| 2       | 4 Dec 2025  | New contract, Safe and timelock |
| 3       | 15 Dec 2025 | Roles table after the handover  |
| 4       | 16 Jan 2026 | topUp(), pause drill, daily cap |
| 5       | 23 Feb 2026 | settleBatch()                   |
| 6       | 27 Feb 2026 | Handover to Dakota              |

## pr-61.patch

[Open the file](inputs/pr-61.patch) · PATCH file, 5 KB

```
From 15a54847ab6fdaa602db600c772420ab843788a7 Mon Sep 17 00:00:00 2001
From: Dakota Ortega <dakota@fishriversettlement.com>
Date: Fri, 10 Apr 2026 15:42:19 -0400
Subject: [PATCH] A-3: void a ticket that was signed in error (#61)

Closes the last open item in the Kennebec review.

- voidTicket() for PANEL_ADMIN_ROLE, checked in _settle so settle() and
  settleBatch() both refuse a voided ticket
- new mapping goes after _panel, nothing existing moves
- 3 new tests, full suite green

Deploy: implementation built from this commit, upgrade goes through the
timelock the usual way.
---
 src/AttestorPanels.sol  | 12 ++++++++++++
 src/LoadEscrow.sol      |  3 +++
 test/LoadEscrow.t.sol   | 30 ++++++++++++++++++++++++++++++
 3 files changed, 45 insertions(+)

diff --git a/src/AttestorPanels.sol b/src/AttestorPanels.sol
index 7c02588..988b79a 100644
--- a/src/AttestorPanels.sol
+++ b/src/AttestorPanels.sol
@@ -12,6 +12,8 @@
 ///         v1.2.0  seat 1 may be left open at onboarding for mills that have not engaged an
 ///                 independent scaler yet; clearSeat() added so a departing scaler can be taken
 ///                 off the panel the same day
+///         v1.4.0  voidTicket() so a ticket signed in error can be cancelled before it is paid
+///                 (Kennebec A-3)
 abstract contract AttestorPanels is AccessControlUpgradeable {
     bytes32 public constant PANEL_ADMIN_ROLE = keccak256("PANEL_ADMIN_ROLE");
 
@@ -20,9 +22,13 @@
 
     mapping(address mill => address[3] seats) internal _panel;
 
+    // v1.4.0: added after the existing variable, so _panel keeps its slot
+    mapping(bytes32 ticketId => bool) public ticketVoided;
+
     event PanelOpened(address indexed mill, address seat0, address seat1, address seat2);
     event SeatSet(address indexed mill, uint8 indexed seat, address signer);
     event SeatCleared(address indexed mill, uint8 indexed seat, address signer);
+    event TicketVoided(bytes32 indexed ticketId);
 
     error PanelExists(address mill);
     error BadSeat(uint8 seat);
@@ -66,6 +72,12 @@
         emit SeatCleared(mill, seat, old);
     }
 
+    /// @notice Cancel a ticket that was signed in error. Cannot be undone.
+    function voidTicket(bytes32 ticketId) external onlyRole(PANEL_ADMIN_ROLE) {
+        ticketVoided[ticketId] = true;
+        emit TicketVoided(ticketId);
+    }
+
     function panelOf(address mill) external view returns (address[3] memory) {
         return _panel[mill];
     }
diff --git a/src/LoadEscrow.sol b/src/LoadEscrow.sol
index ee45e52..e8ac826 100644
--- a/src/LoadEscrow.sol
+++ b/src/LoadEscrow.sol
@@ -19,6 +19,7 @@
 ///                             relayer can refill a mill's balance without a call to the mill
 ///         v1.3.0  2026-02-23  settleBatch() for the end-of-week run; setMillActive()
 ///                             replaces addMill()
+///         v1.4.0              voided tickets are refused (Kennebec A-3)
 contract LoadEscrow is
     Initializable,
     AttestorPanels,
@@ -95,6 +96,7 @@
     error MillInactive(address mill);
     error TicketAlreadyUsed(bytes32 ticketId);
     error TicketExpired(bytes32 ticketId);
+    error TicketIsVoid(bytes32 ticketId);
     error NotEnoughSignatures(uint256 got);
     error InsufficientBalance(address mill);
     error DailyCapReached(address mill);
@@ -188,6 +190,7 @@
         Mill storage m = mills[t.mill];
         if (!m.active) revert MillInactive(t.mill);
         if (ticketUsed[t.ticketId]) revert TicketAlreadyUsed(t.ticketId);
+        if (ticketVoided[t.ticketId]) revert TicketIsVoid(t.ticketId);
         if (block.timestamp > t.expiresAt) revert TicketExpired(t.ticketId);
 
         uint256 got = _countValid(t.mill, ticketDigest(t), sigs);
diff --git a/test/LoadEscrow.t.sol b/test/LoadEscrow.t.sol
index fd79d9e..168bb4a 100644
--- a/test/LoadEscrow.t.sol
+++ b/test/LoadEscrow.t.sol
@@ -227,6 +227,36 @@
         esc.settle(t, sigs);
     }
 
+    // -------------------------------------------------------- void tickets
+
+    function test_VoidedTicketReverts() public {
+        LoadEscrow.Ticket memory t = _ticket("NML-26-00025", 2_000e6);
+        bytes[] memory sigs = _sigs(t, true, true, false);
+        vm.prank(admin);
+        esc.voidTicket(t.ticketId);
+        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.TicketIsVoid.selector, t.ticketId));
+        esc.settle(t, sigs);
+    }
+
+    function test_VoidedTicketRevertsInBatch() public {
+        LoadEscrow.Ticket[] memory ts = new LoadEscrow.Ticket[](1);
+        bytes[][] memory sigs = new bytes[][](1);
+        ts[0] = _ticket("NML-26-00026", 2_000e6);
+        sigs[0] = _sigs(ts[0], true, true, false);
+        vm.prank(admin);
+        esc.voidTicket(ts[0].ticketId);
+        vm.expectRevert(abi.encodeWithSelector(LoadEscrow.TicketIsVoid.selector, ts[0].ticketId));
+        esc.settleBatch(ts, sigs);
+    }
+
+    function test_VoidAdminOnly() public {
+        bytes32 role = esc.PANEL_ADMIN_ROLE();
+        vm.expectRevert(
+            abi.encodeWithSelector(IAccessControl.AccessControlUnauthorizedAccount.selector, address(this), role)
+        );
+        esc.voidTicket(keccak256("NML-26-00027"));
+    }
+
     // ------------------------------------------------------ holdback, fees
 
     function test_HoldbackRelease() public {
-- 
2.43.0
```

## season-plan-2026.xlsx

[Open the file](inputs/season-plan-2026.xlsx) · Excel workbook, 8 KB

**Sheet: Mills**

| Spring 2026 season plan, draft 3 (R. Walsh, 9 April 2026) |   |   |   |   |   |
|---|---|---|---|---|---|
| Mill | Town | Mill wallet (USDC) | Started | Contact | Notes |
| Nine Mile Lumber Co. | Ashland | 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | 2025-09-15 | Treasurer | Pilot mill. Biggest account. |
| Machias Stream Stud LLC | Masardis | 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | 2025-09-17 | Office manager | Wants a set approval amount, not open-ended. Renews each season. |
| Upper Valley Fiber Co. | Madawaska | 0xC20178A431914956eDd6F3a99A4Cae43C15ED949 | 2026-01-20 | Treasurer | Keeps its whole wood account in this wallet. No independent scaler engaged yet. |
| Soldier Pond Cedar Works | Wallagrass | 0xC86A0ec68501cf6282dB58a6c4968792C6c54010 | 2025-10-02 | Owner |   |
| Portage Veneer Inc. | Portage Lake | 0x706D13727bcc8EefE7302B03573514d6c27751b6 | 2025-09-29 | Controller | Set approval amount. |
| Big Machias Pellet LLC | Ashland | 0xe566ab74baaab7cc858eb6596292099e1D1a8e2f | 2025-10-06 | General manager | In the fall pilot, sat out December, back 22 January. Turned off its approval in March and now funds by deposit(). |

**Sheet: Forecast**

| Expected gross ticket value by week, USD |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Week of | Nine Mile Lumber Co. | Machias Stream Stud LLC | Upper Valley Fiber Co. | Soldier Pond Cedar Works | Portage Veneer Inc. | Big Machias Pellet LLC | Total |
| 2026-05-18 | 84000 | 44000 | 70000 | 12000 | 34000 | 18000 | 262000 |
| 2026-05-25 | 79000 | 42000 | 66000 | 11000 | 33000 | 17000 | 248000 |
| 2026-06-01 | 90000 | 47000 | 75000 | 13000 | 37000 | 19000 | 281000 |
| 2026-06-08 | 93000 | 49000 | 78000 | 13000 | 38000 | 20000 | 291000 |
| 2026-06-15 | 95000 | 48000 | 80000 | 14000 | 39000 | 20000 | 296000 |
| 2026-06-22 | 94000 | 50000 | 79000 | 14000 | 38000 | 21000 | 296000 |
| Assumes each mill funds its full week on Monday morning. Payments run through the week as tickets are signed, with the batch run on Friday. |   |   |   |   |   |   |   |
| Holdback stays at 2% of gross. Winter holdback stays in the contract until the 30 June count. Holdback on tickets from 18 May on stays until 30 September. |   |   |   |   |   |   |   |
| Fee stays at 35 basis points, collected when Nicole runs collectFees. |   |   |   |   |   |   |   |
| If the contract is down we can pay by ACH through the credit union as we did before September. Two business days to land, \$60,000 a day limit on our account. |   |   |   |   |   |   |   |

**Sheet: Calendar**

| Dates | What | Who |
|---|---|---|
| 11 to 21 April | At camp, no signal. Trezor is at the house. | Reggie |
| Every Mon to Wed | In the office, on BUILD-02. Not reachable Thu and Fri (other job). | Dakota |
| Every Tue to Thu | In the office | Nicole |
| 13 to 24 April | In the office every day | Stephanie, Tammy |
| About 1 May | State and town road postings start coming off | Everyone |
| 11 May | First day Kennebec can start a follow-up review, if the code is frozen by then | Dakota |
| 18 May | Mills reopen yards, first tickets | Everyone |
| 25 May | Memorial Day, office and credit union closed | Everyone |
| 30 June | Winter holdback count and release | Nicole, Tammy |

## snapshot-44664127.json

[Open the file](inputs/snapshot-44664127.json) · JSON data, 7 KB

```
{
  "tool": "tools/snapshot.ts 0.4.1",
  "chain": "base-mainnet",
  "chainId": 8453,
  "block": 44664127,
  "timestamp": 1776117601,
  "timeUtc": "2026-04-13T22:00:01Z",
  "warnings": [
    "panelOf(address): not in bundled ABI (v1.1.0), skipped",
    "hasRole(bytes32,address): membership not enumerable, skipped"
  ],
  "loadEscrow": {
    "proxy": "0x23B1e325D5069d28fA4596B06cA4130171a5bBd7",
    "implementation": "0x3b686a212FE3328cF3F9907d72f8F7cf80077c65",
    "version": "1.3.0",
    "paused": false,
    "usdc": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    "feeBps": 35,
    "dailyCap": "60000000000",
    "feeRecipient": "0x965Bf2249de8247de5237eebca0B999439b88b38",
    "mills": {
      "0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b": {
        "balance": "118420550000",
        "deposited": "1485000000000",
        "settled": "1321579450000",
        "withdrawn": "45000000000",
        "active": true
      },
      "0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F": {
        "balance": "64905100000",
        "deposited": "562500000000",
        "settled": "497594900000",
        "withdrawn": "0",
        "active": true
      },
      "0xC20178A431914956eDd6F3a99A4Cae43C15ED949": {
        "balance": "37212680001",
        "deposited": "670000000001",
        "settled": "632787320000",
        "withdrawn": "0",
        "active": true
      },
      "0xC86A0ec68501cf6282dB58a6c4968792C6c54010": {
        "balance": "21770400000",
        "deposited": "150000000000",
        "settled": "122029600000",
        "withdrawn": "6200000000",
        "active": true
      },
      "0x706D13727bcc8EefE7302B03573514d6c27751b6": {
        "balance": "52066000000",
        "deposited": "475000000000",
        "settled": "410434000000",
        "withdrawn": "12500000000",
        "active": true
      },
      "0xe566ab74baaab7cc858eb6596292099e1D1a8e2f": {
        "balance": "12480920000",
        "deposited": "140000000000",
        "settled": "127519080000",
        "withdrawn": "0",
        "active": true
      }
    },
    "holdbackTotal": "31240180000",
    "feesAccrued": "1912440000",
    "rawStorage": {
      "0": "0x0000000000000000000000000000000000000000000000000000000000000000",
      "1": "0x000000000000000000000023833589fcd6edb6e08f4c7c32d4f71b54bda02913",
      "2": "0x0000000000000000000000000000000000000000000000000000000df8475800",
      "3": "0x000000000000000000000000965bf2249de8247de5237eebca0b999439b88b38",
      "4": "0x0000000000000000000000000000000000000000000000000000000000000000",
      "5": "0x0000000000000000000000000000000000000000000000000000000000000000",
      "6": "0x0000000000000000000000000000000000000000000000000000000000000000",
      "7": "0x0000000000000000000000000000000000000000000000000000000000000000",
      "8": "0x00000000000000000000000000000000000000000000000000000007460f5120",
      "9": "0x0000000000000000000000000000000000000000000000000000000071fd84c0",
      "10": "0x0000000000000000000000000000000000000000000000000000000000000000",
      "11": "0x0000000000000000000000000000000000000000000000000000000000000000"
    }
  },
  "loadEscrowV10": {
    "proxy": "0xcF1567982A8619BbD6325787c3F5f27FD2e9523A",
    "implementation": "0xB559D0feeE4FaA90D83102b1bB4B1c52E1F41381",
    "version": "1.0.0",
    "proxyType": "UUPS, _authorizeUpgrade onlyOwner (OwnableUpgradeable)",
    "owner": "0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98",
    "paused": false,
    "usdc": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
  },
  "timelock": {
    "address": "0xE324B976765c5148Acd13Cb381069dFFF7741Dac",
    "minDelay": 259200,
    "constructor": {
      "proposers": [
        "0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3"
      ],
      "executors": [
        "0x0000000000000000000000000000000000000000"
      ],
      "admin": "0x0000000000000000000000000000000000000000"
    },
    "operations": [
      {
        "id": "0x9e969a91184311c33666f225f298d9fdd1e90c561d08be75cb2c0c3e3e7203ee",
        "target": "0x23B1e325D5069d28fA4596B06cA4130171a5bBd7",
        "value": "0",
        "data": "0x4f1ef286000000000000000000000000a6b16ed7f1ce95833b8a500795b1bd4d83fc8da700000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000000",
        "predecessor": "0x0000000000000000000000000000000000000000000000000000000000000000",
        "salt": "0x338d4b44c1542b8d927b27e517d71f95ebcc60c39cdaa9f94ae980b1bebad544",
        "state": "Done",
        "readyTimestamp": 1
      },
      {
        "id": "0xecf713ba17bb454f68d958fc4ef6ae330b838f86831219c3a8f06f9e4bc98507",
        "target": "0x23B1e325D5069d28fA4596B06cA4130171a5bBd7",
        "value": "0",
        "data": "0x4f1ef2860000000000000000000000003b686a212fe3328cf3f9907d72f8f7cf80077c6500000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000000",
        "predecessor": "0x0000000000000000000000000000000000000000000000000000000000000000",
        "salt": "0xf4602130e544c843edb4b9bcf6b94a99fae7370b96a95c0cd86d405587dc2f48",
        "state": "Done",
        "readyTimestamp": 1
      },
      {
        "id": "0xa4aa7412d062e9021a14fd49eb83277159752489c26dea50a49eed7978f5cd19",
        "target": "0x23B1e325D5069d28fA4596B06cA4130171a5bBd7",
        "value": "0",
        "data": "0x4f1ef28600000000000000000000000041670463c3739b39d63a7b6574b584bdc947cb8100000000000000000000000000000000000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000000",
        "predecessor": "0x0000000000000000000000000000000000000000000000000000000000000000",
        "salt": "0x8f931d5b7d029a341f93f94adaea20bd2d110637f8edaf5506430c0809a16e22",
        "state": "Waiting",
        "readyTimestamp": 1776370807
      }
    ]
  },
  "safe": {
    "address": "0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3",
    "version": "1.4.1",
    "threshold": 2,
    "owners": [
      "0x162CeddEc480785389c9b9a0e968A4aae259c26F",
      "0x428CBcdd13595ff633E808BE4a8c6752E2F58d05",
      "0xb03966A2Bd0F5121787B11b7B6452F94e1378b34"
    ],
    "modules": [],
    "guard": "0x0000000000000000000000000000000000000000",
    "nonce": 26
  },
  "usdcBalanceOf": {
    "0x23B1e325D5069d28fA4596B06cA4130171a5bBd7": "340008270001",
    "0xcF1567982A8619BbD6325787c3F5f27FD2e9523A": "0",
    "0xE324B976765c5148Acd13Cb381069dFFF7741Dac": "0",
    "0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3": "0",
    "0x965Bf2249de8247de5237eebca0B999439b88b38": "18840226115",
    "0x024F45b1d630150285Da5492C0B4D02e57008fcc": "0",
    "0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98": "0",
    "0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b": "402118900000",
    "0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F": "88240000000",
    "0xC20178A431914956eDd6F3a99A4Cae43C15ED949": "611874329999",
    "0xC86A0ec68501cf6282dB58a6c4968792C6c54010": "9315270000",
    "0x706D13727bcc8EefE7302B03573514d6c27751b6": "240500000000",
    "0xe566ab74baaab7cc858eb6596292099e1D1a8e2f": "156033710000"
  },
  "externallyOwned": {
    "0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98": {
      "nonce": 61,
      "ethWei": "41822017344210991"
    },
    "0x024F45b1d630150285Da5492C0B4D02e57008fcc": {
      "nonce": 2731,
      "ethWei": "96110544387120044"
    },
    "0x3f4730e3281Fa6922548219Bc352fFef248b9eC3": {
      "nonce": 0,
      "ethWei": "0"
    }
  }
}
```

## usdc-approvals.csv

[Open the file](inputs/usdc-approvals.csv) · CSV table, 4 KB

| owner | owner\_label | spender | spender\_label | last\_approval\_utc | last\_approval\_tx | last\_approved\_raw | allowance\_now\_raw |
|---|---|---|---|---|---|---|---|
| 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | Nine Mile Lumber Co. | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | LoadEscrow v1.0 | 2025-09-15 14:02:09 | 0xb336ddc45d5f5f6f253edc9d5588276508ffc889fb58f7453a89fa84b0a351f6 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 |
| 0xD4357E66779E0f3aeDb99E1bA3bfbc0db51A144b | Nine Mile Lumber Co. | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | LoadEscrow | 2025-12-03 17:41:55 | 0xc65f1d971b97c113bad2069c85933d3da8e01133673f194b4735319de9efde0f | 115792089237316195423570985008687907853269984665640564039457584007913129639935 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 |
| 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | LoadEscrow v1.0 | 2025-09-17 18:12:01 | 0x6a2916af6c27a7c371696d9a710742c8448425c33778030aa54a4ded7490ed87 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 |
| 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F | Machias Stream Stud LLC | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | LoadEscrow | 2025-12-03 19:03:27 | 0x031244a05233ff37eea37b5dc477f673f6f46362dfee7b145f15f1dafa4b5c78 | 600000000000 | 37500000000 |
| 0xC20178A431914956eDd6F3a99A4Cae43C15ED949 | Upper Valley Fiber Co. | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | LoadEscrow | 2026-01-21 15:30:43 | 0xabf2945b53c51a69caf4f5c4911004524b5f683e43baa114acd8caf1f0a0ed5f | 115792089237316195423570985008687907853269984665640564039457584007913129639935 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 |
| 0xC86A0ec68501cf6282dB58a6c4968792C6c54010 | Soldier Pond Cedar Works | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | LoadEscrow v1.0 | 2025-10-02 13:08:35 | 0x004709fffbcab72c3159cb6fdd9cc7c828f4582dd4899b19c218a271be21a365 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 |
| 0xC86A0ec68501cf6282dB58a6c4968792C6c54010 | Soldier Pond Cedar Works | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | LoadEscrow | 2025-12-04 12:55:19 | 0x9952b3292aac85ffbe4f136aeb19e940b88478682ec3c532be839970aef1d586 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 |
| 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | LoadEscrow v1.0 | 2025-09-29 16:45:03 | 0xcc7bada1730fc34ee9c3d577126eea33d58c7699845cd871fb409b92f59d7b22 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 |
| 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | LoadEscrow | 2025-12-03 21:20:11 | 0x8a1a0012ff710732b89c806f7e4d7b811df67269fc333cc1236020841c6a3882 | 500000000000 | 25000000000 |
| 0x706D13727bcc8EefE7302B03573514d6c27751b6 | Portage Veneer Inc. | 0x000000000022D473030F116dDEE9F6B43aC78BA3 | Permit2 | 2025-08-06 15:19:47 | 0x2228f92ced51418c30e1c55677f604dc8af98c56e89cce66f01c4fd61d83da43 | 0 | 0 |
| 0xe566ab74baaab7cc858eb6596292099e1D1a8e2f | Big Machias Pellet LLC | 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A | LoadEscrow v1.0 | 2025-10-06 14:37:21 | 0xc2e44b6aac7098ac8a6cc562f7f6b0dac2cde2e3d54537b9022b48e8893fec68 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 | 115792089237316195423570985008687907853269984665640564039457584007913129639935 |
| 0xe566ab74baaab7cc858eb6596292099e1D1a8e2f | Big Machias Pellet LLC | 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7 | LoadEscrow | 2026-03-23 21:02:33 | 0x97e1575dbc6ac0272d36350ddb2f4e2c46efcbef1f025fde97ba665b3f16b726 | 0 | 0 |
| 0x965Bf2249de8247de5237eebca0B999439b88b38 | FRLS fee wallet | 0x000000000022D473030F116dDEE9F6B43aC78BA3 | Permit2 | 2026-01-09 15:40:13 | 0x782bcc261180b4b0bb4ba5c50a146deb29312c55f513b368e25e73e04d9f3db6 | 2500000000 | 0 |
