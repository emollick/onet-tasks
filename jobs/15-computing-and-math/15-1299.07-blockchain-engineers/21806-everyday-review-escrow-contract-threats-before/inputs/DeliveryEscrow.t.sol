// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.26;

import {Test} from "forge-std/Test.sol";
import {ERC1967Proxy} from "@openzeppelin/contracts/proxy/ERC1967/ERC1967Proxy.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {DeliveryEscrow} from "../src/DeliveryEscrow.sol";
import {MockUSDC} from "./mocks/MockUSDC.sol";

contract DeliveryEscrowTest is Test {
    DeliveryEscrow escrow;
    MockUSDC usdc;

    address admin = makeAddr("admin");
    address pauser = makeAddr("pauser");
    address buyer = makeAddr("buyer");
    address grower = makeAddr("grower");
    address feeWallet = makeAddr("feeWallet");
    address attestor;
    uint256 attestorPk;

    uint96 constant PRICE = 10_350_000;      // $10.35 / bu
    uint64 constant CONTRACTED = 2_000_000;  // 20,000.00 bu
    uint48 expiry;

    function setUp() public {
        vm.warp(1_770_000_000);
        (attestor, attestorPk) = makeAddrAndKey("attestor");
        usdc = new MockUSDC();

        DeliveryEscrow impl = new DeliveryEscrow();
        ERC1967Proxy proxy =
            new ERC1967Proxy(address(impl), abi.encodeCall(DeliveryEscrow.initialize, (address(usdc), admin)));
        escrow = DeliveryEscrow(address(proxy));
        escrow.initializeV2_3(feeWallet, 0);

        vm.startPrank(admin);
        escrow.grantRole(escrow.PAUSER_ROLE(), pauser);
        escrow.grantRole(escrow.ATTESTOR_ROLE(), attestor);
        escrow.grantRole(escrow.BUYER_ROLE(), buyer);
        vm.stopPrank();

        usdc.mint(buyer, 1_000_000e6);
        vm.prank(buyer);
        usdc.approve(address(escrow), type(uint256).max);
        expiry = uint48(block.timestamp + 120 days);
    }

    // ---- helpers ----

    function _open(uint256 amount) internal returns (uint256 id) {
        vm.startPrank(buyer);
        id = escrow.openContract(grower, PRICE, CONTRACTED, expiry);
        escrow.fund(id, amount);
        vm.stopPrank();
    }

    function _ticket(uint256 id, string memory no, uint64 bu) internal view returns (DeliveryEscrow.Ticket memory t) {
        t.ticketNo = keccak256(abi.encodePacked("CSLT", no));
        t.contractId = id;
        t.netBushels = bu;
        t.payee = grower;
    }

    function _sign(uint256 pk, DeliveryEscrow.Ticket memory t) internal view returns (bytes memory) {
        (uint8 v, bytes32 r, bytes32 s) = vm.sign(pk, escrow.ticketDigest(t));
        return abi.encodePacked(r, s, v);
    }

    // ---- open / fund ----

    function test_OpenAndFund() public {
        uint256 id = _open(207_000e6);
        assertEq(id, 1);
        assertEq(usdc.balanceOf(address(escrow)), 207_000e6);
    }

    // ---- settle ----

    function test_Settle_paysPayee() public {
        uint256 id = _open(207_000e6);
        DeliveryEscrow.Ticket memory t = _ticket(id, "104417", 90_000);
        escrow.settle(t, _sign(attestorPk, t));
        assertEq(usdc.balanceOf(grower), 9_315e6);
    }

    function test_Settle_replay_reverts() public {
        uint256 id = _open(207_000e6);
        DeliveryEscrow.Ticket memory t = _ticket(id, "104417", 90_000);
        bytes memory sig = _sign(attestorPk, t);
        escrow.settle(t, sig);
        vm.expectRevert(abi.encodeWithSelector(DeliveryEscrow.TicketAlreadySettled.selector, t.ticketNo));
        escrow.settle(t, sig);
    }

    function test_Settle_wrongSigner_reverts() public {
        uint256 id = _open(207_000e6);
        (address mallory, uint256 malloryPk) = makeAddrAndKey("mallory");
        DeliveryEscrow.Ticket memory t = _ticket(id, "104417", 90_000);
        bytes memory sig = _sign(malloryPk, t);
        vm.expectRevert(abi.encodeWithSelector(DeliveryEscrow.BadAttestation.selector, mallory));
        escrow.settle(t, sig);
    }

    function test_Settle_overContract_reverts() public {
        uint256 id = _open(207_000e6);
        DeliveryEscrow.Ticket memory t = _ticket(id, "104417", CONTRACTED + 1);
        bytes memory sig = _sign(attestorPk, t);
        vm.expectRevert(abi.encodeWithSelector(DeliveryEscrow.OverContract.selector, id));
        escrow.settle(t, sig);
    }

    function test_Settle_whenPaused_reverts() public {
        uint256 id = _open(207_000e6);
        DeliveryEscrow.Ticket memory t = _ticket(id, "104417", 90_000);
        bytes memory sig = _sign(attestorPk, t);
        vm.prank(pauser);
        escrow.pause();
        vm.expectRevert(PausableUpgradeable.EnforcedPause.selector);
        escrow.settle(t, sig);
    }

    function test_SettleBatch_threeTickets() public {
        uint256 id = _open(207_000e6);
        DeliveryEscrow.Ticket[] memory ts = new DeliveryEscrow.Ticket[](3);
        bytes[] memory sigs = new bytes[](3);
        ts[0] = _ticket(id, "104417", 90_000);
        ts[1] = _ticket(id, "104418", 90_000);
        ts[2] = _ticket(id, "104421", 90_000);
        for (uint256 i = 0; i < 3; ++i) {
            sigs[i] = _sign(attestorPk, ts[i]);
        }
        escrow.settleBatch(ts, sigs);
        assertEq(usdc.balanceOf(grower), 27_945e6);
        assertTrue(escrow.usedTickets(ts[2].ticketNo));
    }

    // ---- deferred ----

    function test_Settle_deferred_recordsOwed() public {
        uint256 id = _open(207_000e6);
        uint48 jan = uint48(block.timestamp + 340 days);
        DeliveryEscrow.Ticket memory t = _ticket(id, "104417", 90_000);
        t.deferUntil = jan;
        escrow.settle(t, _sign(attestorPk, t));
        assertEq(usdc.balanceOf(grower), 0);
        assertEq(escrow.deferredOwed(id, grower, jan), 9_315e6);
    }

    function test_ClaimDeferred_early_reverts() public {
        uint256 id = _open(207_000e6);
        uint48 jan = uint48(block.timestamp + 340 days);
        vm.expectRevert(abi.encodeWithSelector(DeliveryEscrow.NotYetReleased.selector, jan));
        escrow.claimDeferred(id, grower, jan);
    }

    // ---- close ----

    function test_Close_afterExpiry_refundsBuyer() public {
        uint256 id = _open(207_000e6);
        DeliveryEscrow.Ticket memory t = _ticket(id, "104417", 90_000);
        escrow.settle(t, _sign(attestorPk, t));
        vm.warp(uint256(expiry) + 1);
        vm.prank(buyer);
        escrow.closeContract(id);
        assertEq(usdc.balanceOf(buyer), 1_000_000e6 - 9_315e6);
    }

    function test_Close_notBuyer_reverts() public {
        uint256 id = _open(207_000e6);
        vm.warp(uint256(expiry) + 1);
        vm.prank(grower);
        vm.expectRevert(DeliveryEscrow.NotBuyer.selector);
        escrow.closeContract(id);
    }

    function test_Close_beforeExpiry_reverts() public {
        uint256 id = _open(207_000e6);
        vm.prank(buyer);
        vm.expectRevert(abi.encodeWithSelector(DeliveryEscrow.StillRunning.selector, id));
        escrow.closeContract(id);
    }
}
