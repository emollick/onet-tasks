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
