// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.28;

import {IAccessControl} from "@openzeppelin/contracts/access/IAccessControl.sol";
import {IERC20Errors} from "@openzeppelin/contracts/interfaces/draft-IERC6093.sol";
import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {Pausable} from "@openzeppelin/contracts/utils/Pausable.sol";
import {ReentrancyGuard} from "@openzeppelin/contracts/utils/ReentrancyGuard.sol";
import {stdJson} from "forge-std/StdJson.sol";
import {Test} from "forge-std/Test.sol";
import {Vm} from "forge-std/Vm.sol";
import {PayeeRegistry} from "../src/PayeeRegistry.sol";
import {SplitPayout} from "../src/SplitPayout.sol";
import {MockUSDC} from "./mocks/MockUSDC.sol";

// Contracts in this file:
//   SplitPayoutTest           every requirement and every custom error, then the fuzz tests
//   SplitPayoutExamplesTest   the four worked examples in CTD-REQ-031 section 5
//   SplitPayoutAugustTest     the August 2026 parallel-run set, from the fixture file
//   SplitPayoutGasTest        the section 4 gas limit at the batch sizes given in the NatSpec
//   SplitPayoutInvariantTest  R-15 and R-25 under random use
//
// Fixture: test/fixtures/SplitPayout_August.json

/// @dev Deployment, roles and helpers shared by every test contract.
abstract contract SplitPayoutBase is Test {
    MockUSDC internal usdc;
    PayeeRegistry internal registry;
    SplitPayout internal payout;

    address internal admin = makeAddr("admin");
    address internal registrar = makeAddr("registrar");
    address internal ops = makeAddr("royaltyOps");
    address internal poster = makeAddr("poster");
    address internal pauser = makeAddr("pauser");
    address internal treasury = makeAddr("treasury");
    address internal tax = makeAddr("tax");
    address internal anyone = makeAddr("anyone");

    uint32 internal constant A = 1;
    uint32 internal constant B = 2;
    uint32 internal constant C = 3;
    uint32 internal constant STATEMENT = 202608;
    bytes12 internal constant REC = "QZX4T2300117";
    bytes12 internal constant REC_2 = "QZX4T2300118";

    function setUp() public virtual {
        usdc = new MockUSDC();
        registry = new PayeeRegistry(admin, registrar);
        payout = new SplitPayout(IERC20(address(usdc)), registry, admin, treasury, tax);

        vm.startPrank(admin);
        payout.grantRole(payout.ROYALTY_OPS_ROLE(), ops);
        payout.grantRole(payout.POSTER_ROLE(), poster);
        payout.grantRole(payout.PAUSER_ROLE(), pauser);
        vm.stopPrank();

        usdc.mint(treasury, 1_000_000_000_000_000);
        vm.prank(treasury);
        usdc.approve(address(payout), type(uint256).max);

        _setPayee(A, 0, true);
        _setPayee(B, 0, true);
        _setPayee(C, 0, true);
    }

    function _wallet(uint32 payeeId) internal pure returns (address) {
        return address(uint160(0xA0000000) + payeeId);
    }

    function _setPayee(uint32 payeeId, uint16 withholdingBps, bool active) internal {
        vm.prank(registrar);
        registry.setPayee(payeeId, _wallet(payeeId), withholdingBps, active);
    }

    function _shares(uint32 p1, uint16 s1) internal pure returns (SplitPayout.Share[] memory shares) {
        shares = new SplitPayout.Share[](1);
        shares[0] = SplitPayout.Share(p1, s1);
    }

    function _shares(uint32 p1, uint16 s1, uint32 p2, uint16 s2)
        internal
        pure
        returns (SplitPayout.Share[] memory shares)
    {
        shares = new SplitPayout.Share[](2);
        shares[0] = SplitPayout.Share(p1, s1);
        shares[1] = SplitPayout.Share(p2, s2);
    }

    function _shares(uint32 p1, uint16 s1, uint32 p2, uint16 s2, uint32 p3, uint16 s3)
        internal
        pure
        returns (SplitPayout.Share[] memory shares)
    {
        shares = new SplitPayout.Share[](3);
        shares[0] = SplitPayout.Share(p1, s1);
        shares[1] = SplitPayout.Share(p2, s2);
        shares[2] = SplitPayout.Share(p3, s3);
    }

    /// @dev `count` payees numbered from `firstId`, equal shares, with any excess on the first.
    function _evenShares(uint32 firstId, uint256 count)
        internal
        pure
        returns (SplitPayout.Share[] memory shares)
    {
        shares = new SplitPayout.Share[](count);
        for (uint256 i = 0; i < count; ++i) {
            shares[i] = SplitPayout.Share(firstId + uint32(i), uint16(10_000 / count));
        }
        shares[0].shareBps += uint16(10_000 % count);
    }

    function _addSheet(bytes12 isrc, uint32 effectiveFrom, SplitPayout.Share[] memory shares) internal {
        vm.prank(ops);
        payout.addSplitSheet(isrc, effectiveFrom, shares);
    }

    function _advance(uint32 payeeId, uint128 amount, uint16 recoupmentBps) internal {
        vm.prank(ops);
        payout.recordAdvance(payeeId, amount, recoupmentBps);
    }

    function _hold(bytes12 isrc) internal {
        vm.prank(ops);
        payout.placeHold(isrc);
    }

    function _release(bytes12 isrc) internal {
        vm.prank(ops);
        payout.releaseHold(isrc, 20);
    }

    function _open(uint32 statementId, uint32 controlLines, uint128 controlGross) internal {
        vm.prank(poster);
        payout.openStatement(statementId, controlLines, controlGross);
    }

    /// @dev Opens the test statement with controls that no test reaches by accident.
    function _openWide() internal {
        _open(STATEMENT, 1_000_000, 1_000_000_000_000_000);
    }

    function _post(uint32 batchNumber, SplitPayout.Line[] memory lines) internal {
        vm.prank(poster);
        payout.postBatch(STATEMENT, batchNumber, lines);
    }

    function _lines(bytes12 isrc, uint32 usagePeriod, uint128 gross)
        internal
        pure
        returns (SplitPayout.Line[] memory lines)
    {
        lines = new SplitPayout.Line[](1);
        lines[0] = SplitPayout.Line(isrc, usagePeriod, gross);
    }

    function _postOne(uint32 batchNumber, bytes12 isrc, uint32 usagePeriod, uint128 gross) internal {
        _post(batchNumber, _lines(isrc, usagePeriod, gross));
    }

    function _advanceBalance(uint32 payeeId) internal view returns (uint256 balance) {
        (balance,) = payout.advances(payeeId);
    }

    function _expectAllocated(
        bytes12 isrc,
        uint32 payeeId,
        uint32 statementId,
        uint32 lineNumber,
        uint32 usagePeriod,
        uint256[4] memory amounts
    ) internal {
        vm.expectEmit(address(payout));
        emit SplitPayout.Allocated(
            isrc,
            payeeId,
            statementId,
            lineNumber,
            usagePeriod,
            amounts[0],
            amounts[1],
            amounts[2],
            amounts[3]
        );
    }

    function _expectUnauthorized(address account, bytes32 role) internal {
        vm.expectRevert(
            abi.encodeWithSelector(IAccessControl.AccessControlUnauthorizedAccount.selector, account, role)
        );
    }
}

// Stray token whose transfer calls back into sweep. Deployed as Admin in one test, to reach the guard.
contract ReentrantToken is ERC20 {
    SplitPayout private immutable _PAYOUT;

    constructor(SplitPayout payout) ERC20("Reentrant", "RE") {
        _PAYOUT = payout;
        _mint(address(payout), 1);
    }

    function sweepSelf() external {
        _PAYOUT.sweep(IERC20(address(this)));
    }

    function _update(address from, address to, uint256 value) internal override {
        super._update(from, to, value);
        if (from == address(_PAYOUT)) _PAYOUT.sweep(IERC20(address(this)));
    }
}

contract SplitPayoutTest is SplitPayoutBase {
    // ---------------------------------------------------------------------------------------------
    // Deployment and house rules
    // ---------------------------------------------------------------------------------------------

    /// @dev House rules 8 and 10. Section 2: wallets and Admin as given.
    function test_Deployment() public view {
        assertEq(address(payout.USDC()), address(usdc));
        assertEq(address(payout.REGISTRY()), address(registry));
        assertEq(payout.treasuryWallet(), treasury);
        assertEq(payout.taxWallet(), tax);
        assertTrue(payout.hasRole(payout.DEFAULT_ADMIN_ROLE(), admin));
        assertFalse(payout.hasRole(payout.DEFAULT_ADMIN_ROLE(), address(this)));
        assertLt(address(payout).code.length, 24_576);
    }

    /// @dev House rule 8.
    function test_RevertWhen_ConstructorAddressIsZero() public {
        bytes memory expected = abi.encodeWithSelector(SplitPayout.InvalidAddress.selector, address(0));
        IERC20 token = IERC20(address(usdc));

        vm.expectRevert(expected);
        new SplitPayout(IERC20(address(0)), registry, admin, treasury, tax);
        vm.expectRevert(expected);
        new SplitPayout(token, PayeeRegistry(address(0)), admin, treasury, tax);
        vm.expectRevert(expected);
        new SplitPayout(token, registry, address(0), treasury, tax);
        vm.expectRevert(expected);
        new SplitPayout(token, registry, admin, address(0), tax);
        vm.expectRevert(expected);
        new SplitPayout(token, registry, admin, treasury, address(0));
    }

    // ---------------------------------------------------------------------------------------------
    // 3.1 Split sheets
    // ---------------------------------------------------------------------------------------------

    /// @dev R-01.
    function test_R01_RecordingIsKeyedByIsrc() public {
        _addSheet("MXA212400311", 202409, _shares(A, 10_000));
        assertEq(payout.splitSheetCount("MXA212400311"), 1);
        assertEq(payout.splitSheetCount("MXA212400312"), 0);
    }

    /// @dev R-01. Hyphenated, lower case, too short, empty.
    function test_RevertWhen_R01IsrcIsMalformed() public {
        bytes12[4] memory bad =
            [bytes12("QZ-X4T-23-00"), bytes12("qzx4t2300117"), bytes12("QZX4T230011"), bytes12(0)];
        for (uint256 i = 0; i < bad.length; ++i) {
            vm.prank(ops);
            vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidIsrc.selector, bad[i]));
            payout.addSplitSheet(bad[i], 202401, _shares(A, 10_000));
        }
    }

    /// @dev R-02, R-26. One payee and ten payees, kept in order.
    function test_R02_SheetListsOneToTenPayeesInOrder() public {
        SplitPayout.Share[] memory one = _shares(A, 10_000);
        vm.expectEmit(address(payout));
        emit SplitPayout.SplitSheetAdded(REC, 202401, 0, one);
        _addSheet(REC, 202401, one);

        for (uint32 i = 0; i < 10; ++i) {
            _setPayee(100 + i, 0, true);
        }
        _addSheet(REC, 202402, _evenShares(100, 10));
        (uint32 effectiveFrom, SplitPayout.Share[] memory stored) = payout.getSplitSheet(REC, 1);
        assertEq(effectiveFrom, 202402);
        assertEq(stored.length, 10);
        for (uint32 i = 0; i < 10; ++i) {
            assertEq(stored[i].payeeId, 100 + i);
            assertEq(stored[i].shareBps, 1_000);
        }
    }

    /// @dev R-02.
    function test_RevertWhen_R02PayeeCountIsOutOfRange() public {
        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidPayeeCount.selector, 0));
        payout.addSplitSheet(REC, 202401, new SplitPayout.Share[](0));

        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidPayeeCount.selector, 11));
        payout.addSplitSheet(REC, 202401, new SplitPayout.Share[](11));
    }

    /// @dev R-02.
    function test_RevertWhen_R02ShareIsZero() public {
        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.ZeroShare.selector, B));
        payout.addSplitSheet(REC, 202401, _shares(A, 10_000, B, 0));
    }

    /// @dev R-02. One basis point under and one over.
    function test_RevertWhen_R02SharesDoNotTotal10000() public {
        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidShareTotal.selector, 9_999));
        payout.addSplitSheet(REC, 202401, _shares(A, 5_000, B, 4_999));

        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidShareTotal.selector, 10_001));
        payout.addSplitSheet(REC, 202401, _shares(A, 5_000, B, 5_001));
    }

    /// @dev R-02.
    function test_RevertWhen_R02PayeeAppearsTwice() public {
        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.DuplicatePayee.selector, A));
        payout.addSplitSheet(REC, 202401, _shares(A, 4_000, B, 2_000, A, 4_000));
    }

    /// @dev R-02, R-20. Payee 999 is not in the registry.
    function test_RevertWhen_R02PayeeIsNotRegistered() public {
        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.PayeeNotRegistered.selector, 999));
        payout.addSplitSheet(REC, 202401, _shares(A, 5_000, 999, 5_000));

        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.PayeeNotRegistered.selector, 999));
        payout.recordAdvance(999, 1, 10_000);
    }

    /// @dev R-03. The first sheet is still readable after an amendment.
    function test_R03_EarlierSheetStaysReadable() public {
        _addSheet(REC, 202401, _shares(A, 5_000, B, 5_000));
        _addSheet(REC, 202607, _shares(A, 7_000, C, 3_000));
        assertEq(payout.splitSheetCount(REC), 2);

        (uint32 effectiveFrom, SplitPayout.Share[] memory stored) = payout.getSplitSheet(REC, 0);
        assertEq(effectiveFrom, 202401);
        assertEq(stored.length, 2);
        assertEq(stored[1].payeeId, B);
        assertEq(stored[1].shareBps, 5_000);
    }

    /// @dev R-03. The same period and an earlier one are both refused.
    function test_RevertWhen_R03AmendmentIsNotLater() public {
        _addSheet(REC, 202607, _shares(A, 10_000));
        uint32[2] memory periods = [uint32(202607), 202606];
        for (uint256 i = 0; i < 2; ++i) {
            vm.prank(ops);
            vm.expectRevert(
                abi.encodeWithSelector(SplitPayout.EffectiveFromNotLater.selector, REC, periods[i], 202607)
            );
            payout.addSplitSheet(REC, periods[i], _shares(B, 10_000));
        }
    }

    /// @dev R-03, R-05. Month 13, month 0 and a transposed MMYYYY.
    function test_RevertWhen_R03PeriodIsNotYearMonth() public {
        uint32[4] memory bad = [uint32(202613), 202600, 82026, 210001];
        for (uint256 i = 0; i < bad.length; ++i) {
            vm.prank(ops);
            vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidPeriod.selector, bad[i]));
            payout.addSplitSheet(REC, bad[i], _shares(A, 10_000));

            vm.prank(poster);
            vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidPeriod.selector, bad[i]));
            payout.openStatement(bad[i], 1, 1);
        }
    }

    /// @dev R-04. Either side of each effective-from, with three sheets.
    function test_R04_LatestSheetNotAfterPeriodApplies() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _addSheet(REC, 202607, _shares(B, 10_000));
        _addSheet(REC, 202610, _shares(C, 10_000));

        uint32[6] memory periods = [uint32(202401), 202606, 202607, 202609, 202610, 209912];
        uint32[6] memory expected = [uint32(202401), 202401, 202607, 202607, 202610, 202610];
        for (uint256 i = 0; i < 6; ++i) {
            (uint32 effectiveFrom,) = payout.getSplitSheetInForce(REC, periods[i]);
            assertEq(effectiveFrom, expected[i]);
        }
    }

    // ---------------------------------------------------------------------------------------------
    // 3.2 Statements
    // ---------------------------------------------------------------------------------------------

    /// @dev R-05, R-08, R-26. Open, post to both totals, close.
    function test_R05_StatementOpensAndCloses() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        vm.expectEmit(address(payout));
        emit SplitPayout.StatementOpened(STATEMENT, 1, 500);
        _open(STATEMENT, 1, 500);
        assertEq(payout.openStatementId(), STATEMENT);

        _postOne(1, REC, 202608, 500);
        vm.expectEmit(address(payout));
        emit SplitPayout.StatementClosed(STATEMENT, 1, 500);
        vm.prank(poster);
        payout.closeStatement(STATEMENT);

        assertEq(payout.openStatementId(), 0);
        SplitPayout.Statement memory statement = payout.getStatement(STATEMENT);
        assertEq(statement.controlLines, 1);
        assertEq(statement.controlGross, 500);
        assertEq(statement.postedLines, 1);
        assertEq(statement.postedGross, 500);
        assertEq(statement.postedBatches, 1);
        assertTrue(statement.closed);
    }

    /// @dev R-05.
    function test_RevertWhen_R05AnotherStatementIsOpen() public {
        _openWide();
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.StatementAlreadyOpen.selector, STATEMENT));
        payout.openStatement(202609, 1, 1);
    }

    /// @dev R-05. A closed ID cannot be opened again.
    function test_RevertWhen_R05StatementIdIsReused() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _open(STATEMENT, 1, 500);
        _postOne(1, REC, 202608, 500);
        vm.startPrank(poster);
        payout.closeStatement(STATEMENT);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.StatementIdUsed.selector, STATEMENT));
        payout.openStatement(STATEMENT, 1, 500);
        vm.stopPrank();
    }

    /// @dev R-05.
    function test_RevertWhen_R05ControlTotalIsZero() public {
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidControlTotals.selector, 0, 5));
        payout.openStatement(STATEMENT, 0, 5);

        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidControlTotals.selector, 5, 0));
        payout.openStatement(STATEMENT, 5, 0);
    }

    /// @dev R-06, R-26. Each batch pulls its own gross from Treasury when it posts.
    function test_R06_BatchPullsExactlyItsOwnGross() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        uint256 treasuryBefore = usdc.balanceOf(treasury);

        vm.expectEmit(address(payout));
        emit SplitPayout.BatchPosted(STATEMENT, 1, 1, 700, 0, 0, 0);
        _postOne(1, REC, 202608, 700);
        assertEq(usdc.balanceOf(address(payout)), 700);
        _postOne(2, REC, 202608, 11);
        assertEq(usdc.balanceOf(address(payout)), 711);
        assertEq(usdc.balanceOf(treasury), treasuryBefore - 711);
        assertEq(payout.getStatement(STATEMENT).postedBatches, 2);
    }

    /// @dev R-06. A repeat and a gap, with no change to what was posted.
    function test_RevertWhen_R06BatchIsOutOfSequence() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        _postOne(1, REC, 202608, 700);
        uint32[3] memory bad = [uint32(0), 1, 3];
        for (uint256 i = 0; i < 3; ++i) {
            vm.prank(poster);
            vm.expectRevert(abi.encodeWithSelector(SplitPayout.BatchOutOfSequence.selector, bad[i], 2));
            payout.postBatch(STATEMENT, bad[i], _lines(REC, 202608, 700));
        }
        assertEq(payout.payeeBalance(A), 700);
    }

    /// @dev R-06. If Treasury has not approved enough, nothing from the batch is recorded.
    function test_RevertWhen_R06TreasuryAllowanceIsShort() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        vm.prank(treasury);
        usdc.approve(address(payout), 699);

        vm.prank(poster);
        vm.expectRevert(
            abi.encodeWithSelector(
                IERC20Errors.ERC20InsufficientAllowance.selector, address(payout), 699, 700
            )
        );
        payout.postBatch(STATEMENT, 1, _lines(REC, 202608, 700));
        assertEq(payout.payeeBalance(A), 0);
        assertEq(payout.totalOwed(), 0);
        assertEq(payout.getStatement(STATEMENT).postedBatches, 0);
    }

    /// @dev R-06. No statement open, the wrong statement, and zero.
    function test_RevertWhen_R06StatementIsNotOpen() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        vm.startPrank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.StatementNotOpen.selector, 0));
        payout.postBatch(0, 1, _lines(REC, 202608, 1));
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.StatementNotOpen.selector, 0));
        payout.closeStatement(0);

        payout.openStatement(STATEMENT, 1, 1);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.StatementNotOpen.selector, 202609));
        payout.postBatch(202609, 1, _lines(REC, 202608, 1));
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.StatementNotOpen.selector, 202609));
        payout.closeStatement(202609);
        vm.stopPrank();
    }

    /// @dev R-06 and section 4. Empty, one line too many, and too many payees.
    function test_RevertWhen_BatchSizeIsOutOfRange() public {
        _openWide();
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidBatchSize.selector, 0));
        payout.postBatch(STATEMENT, 1, new SplitPayout.Line[](0));

        uint256 tooMany = payout.MAX_BATCH_LINES() + 1;
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidBatchSize.selector, tooMany));
        payout.postBatch(STATEMENT, 1, new SplitPayout.Line[](tooMany));

        for (uint32 i = 0; i < 10; ++i) {
            _setPayee(100 + i, 0, true);
        }
        _addSheet(REC, 202401, _evenShares(100, 10));
        uint256 lineCount = payout.MAX_BATCH_ALLOCATIONS() / 10 + 1;
        SplitPayout.Line[] memory lines = new SplitPayout.Line[](lineCount);
        for (uint256 i = 0; i < lineCount; ++i) {
            lines[i] = SplitPayout.Line(REC, 202608, 1_000);
        }
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.TooManyAllocations.selector, lineCount * 10));
        payout.postBatch(STATEMENT, 1, lines);
    }

    /// @dev R-07, R-04. Late usage uses the sheet that was in force for it.
    function test_R07_LateUsageIsAccepted() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _addSheet(REC, 202607, _shares(B, 10_000));
        _openWide();
        _postOne(1, REC, 202606, 400);
        _postOne(2, REC, 202608, 900);
        assertEq(payout.payeeBalance(A), 400);
        assertEq(payout.payeeBalance(B), 900);
    }

    /// @dev R-07. A good first line does not survive a bad second one.
    function test_RevertWhen_R07LineAmountIsZero() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        SplitPayout.Line[] memory lines = new SplitPayout.Line[](2);
        lines[0] = SplitPayout.Line(REC, 202608, 500);
        lines[1] = SplitPayout.Line(REC, 202608, 0);
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.ZeroLineAmount.selector, 2));
        payout.postBatch(STATEMENT, 1, lines);
        assertEq(payout.payeeBalance(A), 0);
        assertEq(usdc.balanceOf(address(payout)), 0);
    }

    /// @dev R-07.
    function test_RevertWhen_R07UsagePeriodIsAfterStatement() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.UsagePeriodAfterStatement.selector, 1, 202609));
        payout.postBatch(STATEMENT, 1, _lines(REC, 202609, 500));
    }

    /// @dev R-07. Month 13 of an earlier year is below the statement ID, so it needs its own check.
    function test_RevertWhen_R07UsagePeriodIsNotYearMonth() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidPeriod.selector, 202513));
        payout.postBatch(STATEMENT, 1, _lines(REC, 202513, 500));
    }

    /// @dev R-07. Usage before the first sheet, and a recording with no sheet at all.
    function test_RevertWhen_R07NoSheetIsInForce() public {
        _addSheet(REC, 202607, _shares(A, 10_000));
        _openWide();
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.NoSheetInForce.selector, REC, 202606));
        payout.postBatch(STATEMENT, 1, _lines(REC, 202606, 500));

        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.NoSheetInForce.selector, REC_2, 202608));
        payout.postBatch(STATEMENT, 1, _lines(REC_2, 202608, 500));
    }

    /// @dev R-07, R-16. A held line is refused too, or the money could never be released.
    function test_RevertWhen_R07HeldLineHasNoSheetInForce() public {
        _addSheet(REC, 202607, _shares(A, 10_000));
        _hold(REC);
        _openWide();
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.NoSheetInForce.selector, REC, 202606));
        payout.postBatch(STATEMENT, 1, _lines(REC, 202606, 500));
    }

    /// @dev R-08.
    function test_RevertWhen_R08ControlLineCountIsExceeded() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _open(STATEMENT, 1, 1_000);
        _postOne(1, REC, 202608, 500);
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.ControlLinesExceeded.selector, 2, 1));
        payout.postBatch(STATEMENT, 2, _lines(REC, 202608, 500));
    }

    /// @dev R-08. One base unit over.
    function test_RevertWhen_R08ControlGrossIsExceeded() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _open(STATEMENT, 2, 1_000);
        _postOne(1, REC, 202608, 500);
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.ControlGrossExceeded.selector, 1_001, 1_000));
        payout.postBatch(STATEMENT, 2, _lines(REC, 202608, 501));
    }

    /// @dev R-08. Gross short by one unit with the lines met, then lines short with the gross met.
    function test_RevertWhen_R08ControlTotalsAreNotMet() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _open(STATEMENT, 1, 1_000);
        _postOne(1, REC, 202608, 999);
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.ControlTotalsNotMet.selector, 1, 999));
        payout.closeStatement(STATEMENT);
    }

    /// @dev R-08. Lines short with the gross met.
    function test_RevertWhen_R08ControlLinesAreNotMet() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _open(STATEMENT, 2, 1_000);
        _postOne(1, REC, 202608, 1_000);
        vm.prank(poster);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.ControlTotalsNotMet.selector, 1, 1_000));
        payout.closeStatement(STATEMENT);
    }

    /// @dev R-08, R-16. A statement of held lines only still closes.
    function test_R08_HeldLinesCountTowardBothTotals() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _hold(REC);
        _open(STATEMENT, 1, 500);
        _postOne(1, REC, 202608, 500);
        vm.prank(poster);
        payout.closeStatement(STATEMENT);
        assertTrue(payout.getStatement(STATEMENT).closed);
    }

    /// @dev R-09. Withdrawal while the statement is still open.
    function test_R09_BatchCanBeWithdrawnOncePosted() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        _postOne(1, REC, 202608, 500);
        payout.withdraw(A);
        assertEq(usdc.balanceOf(_wallet(A)), 500);
        assertEq(payout.openStatementId(), STATEMENT);
    }

    // ---------------------------------------------------------------------------------------------
    // 3.3 Allocation
    // ---------------------------------------------------------------------------------------------

    /// @dev R-10. One base unit among three: the other two round to zero, the first takes it.
    function test_R10_LeftoverGoesToFirstPayee() public {
        _addSheet(REC, 202401, _shares(C, 3_334, A, 3_333, B, 3_333));
        _openWide();
        _postOne(1, REC, 202608, 1);
        assertEq(payout.payeeBalance(C), 1);
        assertEq(payout.payeeBalance(A), 0);
        assertEq(payout.payeeBalance(B), 0);
    }

    /// @dev R-11. Two lines in one batch and two recordings: the second sees the lower balance.
    function test_R11_AdvanceFallsBeforeTheNextLine() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _addSheet(REC_2, 202401, _shares(A, 10_000));
        _advance(A, 1_000, 10_000);
        _openWide();

        SplitPayout.Line[] memory lines = new SplitPayout.Line[](2);
        lines[0] = SplitPayout.Line(REC, 202608, 700);
        lines[1] = SplitPayout.Line(REC_2, 202608, 700);
        _expectAllocated(REC, A, STATEMENT, 1, 202608, [uint256(700), 700, 0, 0]);
        _expectAllocated(REC_2, A, STATEMENT, 2, 202608, [uint256(700), 300, 0, 400]);
        _post(1, lines);
        assertEq(_advanceBalance(A), 0);
        assertEq(payout.payeeBalance(A), 400);
    }

    /// @dev R-11. Recoupment rounds down: half of 33 is 16.
    function test_R11_RecoupmentRoundsDown() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _advance(A, 1_000, 5_000);
        _openWide();
        _postOne(1, REC, 202608, 33);
        assertEq(payout.treasuryBalance(), 16);
        assertEq(payout.payeeBalance(A), 17);
        assertEq(_advanceBalance(A), 984);
    }

    /// @dev R-12.
    function test_R12_RecoupedMoneyIsCreditedToTreasury() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _advance(A, 300, 10_000);
        _openWide();
        _postOne(1, REC, 202608, 500);
        assertEq(payout.treasuryBalance(), 300);
    }

    /// @dev R-13. Tax on the share after recoupment, rounded down: 30% of 199 is 59.
    function test_R13_WithholdingIsOnShareLessRecouped() public {
        _setPayee(A, 3_000, true);
        _addSheet(REC, 202401, _shares(A, 10_000));
        _advance(A, 300, 10_000);
        _openWide();
        _postOne(1, REC, 202608, 499);
        assertEq(payout.taxBalance(), 59);
        assertEq(payout.payeeBalance(A), 140);
    }

    /// @dev R-13. The rate is today's, also for usage from before it changed.
    function test_R13_RateIsTheOneAtAllocation() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        _postOne(1, REC, 202606, 1_000);
        assertEq(payout.taxBalance(), 0);
        _setPayee(A, 2_400, true);
        _postOne(2, REC, 202606, 1_000);
        assertEq(payout.taxBalance(), 240);
    }

    /// @dev R-14. Payable is what is left, and adds to what was there.
    function test_R14_PayableIsCreditedToThePayee() public {
        _setPayee(A, 1_000, true);
        _addSheet(REC, 202401, _shares(A, 10_000));
        _advance(A, 10_000, 5_000);
        _openWide();
        _postOne(1, REC, 202608, 1_000);
        assertEq(payout.payeeBalance(A), 450);
        _postOne(2, REC, 202608, 1_000);
        assertEq(payout.payeeBalance(A), 900);
    }

    /// @dev R-15. Balance equals money owed after each kind of movement.
    function test_R15_BalanceCoversWhatIsOwed() public {
        _setPayee(A, 3_000, true);
        _addSheet(REC, 202401, _shares(A, 5_000, B, 5_000));
        _addSheet(REC_2, 202401, _shares(C, 10_000));
        _advance(B, 100, 10_000);
        _hold(REC_2);
        _openWide();
        _postOne(1, REC, 202608, 1_001);
        _postOne(2, REC_2, 202608, 77);
        _assertOwedInParts();
        payout.withdraw(A);
        _assertOwedInParts();
        payout.withdrawTreasury();
        payout.withdrawTax();
        _release(REC_2);
        _assertOwedInParts();
    }

    function _assertOwedInParts() private view {
        uint256 owed = payout.payeeBalance(A) + payout.payeeBalance(B) + payout.payeeBalance(C);
        owed += payout.treasuryBalance() + payout.taxBalance() + payout.parkedBalance();
        assertEq(payout.totalOwed(), owed);
        assertEq(usdc.balanceOf(address(payout)), owed);
    }

    // ---------------------------------------------------------------------------------------------
    // 3.4 Holds
    // ---------------------------------------------------------------------------------------------

    /// @dev R-16, R-26. Full gross is parked, nothing is taken from it, and earlier money stands.
    function test_R16_HeldLinesAreParkedAtFullGross() public {
        _setPayee(A, 3_000, true);
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        _postOne(1, REC, 202607, 1_000);
        _advance(A, 5_000, 10_000);

        vm.expectEmit(address(payout));
        emit SplitPayout.HoldPlaced(REC);
        _hold(REC);
        assertTrue(payout.isOnHold(REC));

        vm.expectEmit(address(payout));
        emit SplitPayout.LineParked(REC, STATEMENT, 2, 202607, 600);
        _postOne(2, REC, 202607, 600);
        _postOne(3, REC, 202608, 50);
        assertEq(payout.parkedAmount(REC, 202607), 600);
        assertEq(payout.parkedAmount(REC, 202608), 50);
        assertEq(payout.parkedBalance(), 650);
        assertEq(_advanceBalance(A), 5_000);
        assertEq(payout.treasuryBalance(), 0);
        assertEq(payout.taxBalance(), 300);
        assertEq(payout.payeeBalance(A), 700);

        payout.withdraw(A);
        assertEq(usdc.balanceOf(_wallet(A)), 700);
    }

    /// @dev R-16.
    function test_RevertWhen_R16HoldIsNotPossible() public {
        vm.startPrank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.UnknownRecording.selector, REC));
        payout.placeHold(REC);

        payout.addSplitSheet(REC, 202401, _shares(A, 10_000));
        payout.placeHold(REC);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.AlreadyOnHold.selector, REC));
        payout.placeHold(REC);
        vm.stopPrank();
    }

    /// @dev R-17, R-26. An older sheet is replaced by a shorter one. Its neighbor does not change.
    function test_R17_AnySheetCanBeReplacedDuringAHold() public {
        _addSheet(REC, 202401, _shares(A, 4_000, B, 3_000, C, 3_000));
        _addSheet(REC, 202607, _shares(B, 10_000));
        _hold(REC);

        SplitPayout.Share[] memory settled = _shares(C, 10_000);
        vm.expectEmit(address(payout));
        emit SplitPayout.SplitSheetReplaced(REC, 202401, 0, settled);
        vm.prank(ops);
        payout.replaceSplitSheet(REC, 202401, settled);

        assertEq(payout.splitSheetCount(REC), 2);
        (uint32 effectiveFrom, SplitPayout.Share[] memory stored) = payout.getSplitSheet(REC, 0);
        assertEq(effectiveFrom, 202401);
        assertEq(stored.length, 1);
        assertEq(stored[0].payeeId, C);
        (effectiveFrom, stored) = payout.getSplitSheet(REC, 1);
        assertEq(effectiveFrom, 202607);
        assertEq(stored[0].payeeId, B);
    }

    /// @dev R-17. Not on hold, before and after a hold.
    function test_RevertWhen_R17RecordingIsNotOnHold() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        bytes memory expected = abi.encodeWithSelector(SplitPayout.NotOnHold.selector, REC);
        vm.prank(ops);
        vm.expectRevert(expected);
        payout.replaceSplitSheet(REC, 202401, _shares(B, 10_000));

        _hold(REC);
        _release(REC);
        vm.prank(ops);
        vm.expectRevert(expected);
        payout.replaceSplitSheet(REC, 202401, _shares(B, 10_000));

        vm.prank(ops);
        vm.expectRevert(expected);
        payout.releaseHold(REC, 1);
    }

    /// @dev R-17. The period must be an existing effective-from, not just one a sheet covers.
    function test_RevertWhen_R17SheetDoesNotExist() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _hold(REC);
        uint32[2] memory periods = [uint32(202312), 202402];
        for (uint256 i = 0; i < 2; ++i) {
            vm.prank(ops);
            vm.expectRevert(abi.encodeWithSelector(SplitPayout.SheetNotFound.selector, REC, periods[i]));
            payout.replaceSplitSheet(REC, periods[i], _shares(B, 10_000));
        }
    }

    /// @dev R-17, R-02. A settled sheet is checked like any other.
    function test_RevertWhen_R17SettledSheetIsInvalid() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _hold(REC);
        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidShareTotal.selector, 9_000));
        payout.replaceSplitSheet(REC, 202401, _shares(B, 9_000));
    }

    /// @dev R-18. Oldest period first whatever the posting order, each on its own sheet, and the
    ///      advance and rate are those of the release. The advance of 250 covers 202512 and part of
    ///      202607.
    function test_R18_ReleaseRunsOldestFirstAtCurrentTerms() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _addSheet(REC, 202608, _shares(A, 5_000, B, 5_000));
        _hold(REC);
        _openWide();
        _postOne(1, REC, 202608, 400);
        _postOne(2, REC, 202607, 200);
        _postOne(3, REC, 202512, 100);
        _postOne(4, REC, 202607, 100);

        _advance(A, 250, 10_000);
        _setPayee(A, 1_000, true);
        assertEq(payout.oldestParkedPeriod(REC), 202512);

        _expectAllocated(REC, A, 0, 0, 202512, [uint256(100), 100, 0, 0]);
        _expectAllocated(REC, A, 0, 0, 202607, [uint256(300), 150, 15, 135]);
        _expectAllocated(REC, A, 0, 0, 202608, [uint256(200), 0, 20, 180]);
        _expectAllocated(REC, B, 0, 0, 202608, [uint256(200), 0, 0, 200]);
        vm.expectEmit(address(payout));
        emit SplitPayout.ParkedReleased(REC, 3, 800, 250, 35);
        vm.expectEmit(address(payout));
        emit SplitPayout.HoldReleased(REC);
        _release(REC);

        assertFalse(payout.isOnHold(REC));
        assertEq(payout.parkedBalance(), 0);
        assertEq(payout.oldestParkedPeriod(REC), 0);
        assertEq(payout.totalOwed(), 800);
    }

    /// @dev R-18. After release the recording allocates again.
    function test_R18_LinesAllocateAgainAfterRelease() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _hold(REC);
        _release(REC);
        _openWide();
        _postOne(1, REC, 202608, 400);
        assertEq(payout.payeeBalance(A), 400);
        assertEq(payout.parkedBalance(), 0);
    }

    /// @dev R-16, R-18. A second hold on the same period releases only what it parked itself.
    function test_R18_ReleasedMoneyIsNotReleasedTwice() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        _hold(REC);
        _postOne(1, REC, 202607, 400);
        _release(REC);
        assertEq(payout.parkedAmount(REC, 202607), 0);

        _hold(REC);
        _postOne(2, REC, 202607, 50);
        assertEq(payout.parkedAmount(REC, 202607), 50);
        _release(REC);
        assertEq(payout.payeeBalance(A), 450);
        assertEq(payout.totalOwed(), 450);
    }

    /// @dev R-19, R-16, R-17. Thirty periods in two calls. Between them the hold still stands: a new
    ///      line is parked and a sheet can still be corrected.
    function test_R19_LongHoldReleasesInSteps() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _hold(REC);
        _openWide();
        for (uint32 i = 0; i < 30; ++i) {
            uint32 period = 202401 + (i / 12) * 100 + (i % 12);
            _postOne(i + 1, REC, period, 100 + i);
        }
        _release(REC);
        assertTrue(payout.isOnHold(REC));
        assertEq(payout.oldestParkedPeriod(REC), 202509);
        assertEq(payout.payeeBalance(A), 2_190);
        assertEq(payout.parkedBalance(), 1_245);

        _postOne(31, REC, 202608, 41);
        assertEq(payout.parkedBalance(), 1_286);
        vm.prank(ops);
        payout.replaceSplitSheet(REC, 202401, _shares(B, 10_000));
        _release(REC);
        assertFalse(payout.isOnHold(REC));
        assertEq(payout.payeeBalance(A), 2_190);
        assertEq(payout.payeeBalance(B), 1_286);
        assertEq(payout.parkedBalance(), 0);
    }

    /// @dev R-18, R-19. Periods in different words of the bitmap, from the first month to the last.
    function test_R19_OldestPeriodAcrossTheWholeRange() public {
        _addSheet(REC, 200001, _shares(A, 10_000));
        _hold(REC);
        _open(209912, 5, 15);
        uint32[5] memory periods = [uint32(209912), 206401, 202105, 202104, 200001];
        uint32[5] memory order = [uint32(200001), 202104, 202105, 206401, 209912];
        for (uint32 i = 0; i < 5; ++i) {
            vm.prank(poster);
            payout.postBatch(209912, i + 1, _lines(REC, periods[i], i + 1));
        }
        for (uint256 i = 0; i < 5; ++i) {
            assertEq(payout.oldestParkedPeriod(REC), order[i]);
            vm.prank(ops);
            payout.releaseHold(REC, 1);
        }
        assertEq(payout.oldestParkedPeriod(REC), 0);
        assertEq(payout.payeeBalance(A), 15);
    }

    /// @dev R-19 and section 4.
    function test_RevertWhen_R19PeriodLimitIsOutOfRange() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _hold(REC);
        uint256 tooMany = payout.MAX_RELEASE_PERIODS() + 1;
        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidPeriodLimit.selector, 0));
        payout.releaseHold(REC, 0);
        vm.prank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidPeriodLimit.selector, tooMany));
        payout.releaseHold(REC, tooMany);
    }

    // ---------------------------------------------------------------------------------------------
    // 3.5 Advances and withdrawals
    // ---------------------------------------------------------------------------------------------

    /// @dev R-20, R-26. A second advance adds to the balance and resets the rate. No USDC moves.
    function test_R20_AdvanceAddsToBalanceAndSetsRate() public {
        _advance(A, 1_000, 10_000);
        vm.expectEmit(address(payout));
        emit SplitPayout.AdvanceRecorded(A, 500, 1, 1_500);
        _advance(A, 500, 1);
        (uint128 balance, uint16 recoupmentBps) = payout.advances(A);
        assertEq(balance, 1_500);
        assertEq(recoupmentBps, 1);
        assertEq(payout.totalOwed(), 0);
    }

    /// @dev R-20, R-26. The rate survives a write-down.
    function test_R20_AdvanceCanBeWrittenDown() public {
        _advance(A, 1_000, 5_000);
        vm.expectEmit(address(payout));
        emit SplitPayout.AdvanceWrittenDown(A, 400, 600);
        vm.startPrank(ops);
        payout.writeDownAdvance(A, 400);
        (uint128 balance, uint16 recoupmentBps) = payout.advances(A);
        assertEq(balance, 600);
        assertEq(recoupmentBps, 5_000);
        payout.writeDownAdvance(A, 600);
        vm.stopPrank();
        assertEq(_advanceBalance(A), 0);
    }

    /// @dev R-20.
    function test_RevertWhen_R20AdvanceIsInvalid() public {
        vm.startPrank(ops);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.ZeroAdvanceAmount.selector, A));
        payout.recordAdvance(A, 0, 10_000);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidRecoupmentRate.selector, 0));
        payout.recordAdvance(A, 1, 0);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidRecoupmentRate.selector, 10_001));
        payout.recordAdvance(A, 1, 10_001);

        payout.recordAdvance(A, 100, 10_000);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.ZeroAdvanceAmount.selector, A));
        payout.writeDownAdvance(A, 0);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.WriteDownExceedsBalance.selector, A, 101, 100));
        payout.writeDownAdvance(A, 101);
        vm.stopPrank();
    }

    /// @dev R-21, R-26. Anyone can call; the money goes to the registry wallet of that moment.
    function test_R21_AnyoneCanWithdrawToTheRegistryWallet() public {
        _creditA(500);
        address newWallet = makeAddr("newWallet");
        vm.prank(registrar);
        registry.setPayee(A, newWallet, 0, true);

        vm.expectEmit(address(payout));
        emit SplitPayout.PayeeWithdrawn(A, newWallet, 500);
        vm.prank(anyone);
        payout.withdraw(A);
        assertEq(usdc.balanceOf(newWallet), 500);
        assertEq(usdc.balanceOf(_wallet(A)), 0);
        assertEq(usdc.balanceOf(anyone), 0);
        assertEq(payout.payeeBalance(A), 0);
        assertEq(payout.totalOwed(), 0);
    }

    /// @dev R-21. No wallet yet: accrues, cannot be paid, then can once active.
    function test_R21_InactivePayeeAccruesUntilActive() public {
        vm.prank(registrar);
        registry.setPayee(A, address(0), 0, false);
        _creditA(500);
        assertEq(payout.payeeBalance(A), 500);

        vm.expectRevert(abi.encodeWithSelector(SplitPayout.PayeeInactive.selector, A));
        payout.withdraw(A);

        _setPayee(A, 0, true);
        payout.withdraw(A);
        assertEq(usdc.balanceOf(_wallet(A)), 500);
    }

    /// @dev R-21. A second withdrawal finds nothing.
    function test_RevertWhen_R21NothingIsOwed() public {
        _creditA(500);
        payout.withdraw(A);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.NothingToWithdraw.selector, A));
        payout.withdraw(A);
    }

    /// @dev R-21, R-25. Otherwise the payee's balance would turn into surplus that Admin can sweep.
    function test_RevertWhen_R21RegistryWalletIsThisContract() public {
        _creditA(500);
        vm.prank(registrar);
        registry.setPayee(A, address(payout), 0, true);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidAddress.selector, address(payout)));
        payout.withdraw(A);
        assertEq(payout.payeeBalance(A), 500);
    }

    /// @dev R-22. A blocked wallet stops neither posting nor anyone else, and stays owed.
    function test_R22_BlockedWalletAffectsOnlyItself() public {
        _addSheet(REC, 202401, _shares(A, 5_000, B, 5_000));
        _openWide();
        _postOne(1, REC, 202608, 1_000);
        usdc.setBlacklisted(_wallet(A), true);

        vm.expectRevert(abi.encodeWithSelector(MockUSDC.Blacklisted.selector, _wallet(A)));
        payout.withdraw(A);
        assertEq(payout.payeeBalance(A), 500);

        _postOne(2, REC, 202608, 1_000);
        payout.withdraw(B);
        assertEq(usdc.balanceOf(_wallet(B)), 1_000);
        assertEq(payout.payeeBalance(A), 1_000);

        usdc.setBlacklisted(_wallet(A), false);
        payout.withdraw(A);
        assertEq(usdc.balanceOf(_wallet(A)), 1_000);
    }

    /// @dev R-23, R-12, R-13, R-26. Each balance to its own wallet, called by anyone.
    function test_R23_TreasuryAndTaxWithdrawSeparately() public {
        _setPayee(A, 3_000, true);
        _advance(A, 200, 10_000);
        uint256 treasuryBefore = usdc.balanceOf(treasury);
        _creditA(1_200);

        vm.expectEmit(address(payout));
        emit SplitPayout.TreasuryWithdrawn(treasury, 200);
        vm.prank(anyone);
        payout.withdrawTreasury();
        assertEq(usdc.balanceOf(treasury), treasuryBefore - 1_200 + 200);

        vm.expectEmit(address(payout));
        emit SplitPayout.TaxWithdrawn(tax, 300);
        vm.prank(anyone);
        payout.withdrawTax();
        assertEq(usdc.balanceOf(tax), 300);
        assertEq(payout.totalOwed(), 700);
        assertEq(payout.payeeBalance(A), 700);
    }

    /// @dev R-23.
    function test_RevertWhen_R23NothingIsOwedToWallet() public {
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.NothingOwedToWallet.selector, treasury));
        payout.withdrawTreasury();
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.NothingOwedToWallet.selector, tax));
        payout.withdrawTax();
    }

    function _creditA(uint128 gross) private {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _openWide();
        _postOne(1, REC, 202608, gross);
    }

    // ---------------------------------------------------------------------------------------------
    // 3.6 Control
    // ---------------------------------------------------------------------------------------------

    /// @dev R-24. Posting, release and all three withdrawals stop, and resume once Admin lifts it.
    function test_R24_PauseStopsPostingReleaseAndWithdrawals() public {
        _addSheet(REC, 202401, _shares(A, 10_000));
        _addSheet(REC_2, 202401, _shares(B, 10_000));
        _openWide();
        _postOne(1, REC, 202608, 500);
        _hold(REC_2);

        vm.prank(pauser);
        payout.pause();
        bytes memory expected = abi.encodeWithSelector(Pausable.EnforcedPause.selector);
        vm.prank(poster);
        vm.expectRevert(expected);
        payout.postBatch(STATEMENT, 2, _lines(REC, 202608, 1));
        vm.prank(ops);
        vm.expectRevert(expected);
        payout.releaseHold(REC_2, 1);
        vm.expectRevert(expected);
        payout.withdraw(A);
        vm.expectRevert(expected);
        payout.withdrawTreasury();
        vm.expectRevert(expected);
        payout.withdrawTax();

        vm.prank(admin);
        payout.unpause();
        payout.withdraw(A);
        assertEq(usdc.balanceOf(_wallet(A)), 500);
    }

    /// @dev R-24. The Pauser cannot lift a pause, and Admin as such cannot place one.
    function test_RevertWhen_R24PauseRoleIsMissing() public {
        bytes32 pauserRole = payout.PAUSER_ROLE();
        _expectUnauthorized(anyone, pauserRole);
        vm.prank(anyone);
        payout.pause();
        _expectUnauthorized(admin, pauserRole);
        vm.prank(admin);
        payout.pause();

        vm.startPrank(pauser);
        payout.pause();
        _expectUnauthorized(pauser, bytes32(0));
        payout.unpause();
        vm.stopPrank();
    }

    /// @dev Section 2. Every restricted function refuses Admin or a stranger without the role.
    function test_RevertWhen_RoleIsMissing() public {
        bytes32 opsRole = payout.ROYALTY_OPS_ROLE();
        bytes32 posterRole = payout.POSTER_ROLE();
        vm.startPrank(admin);
        _expectUnauthorized(admin, opsRole);
        payout.addSplitSheet(REC, 202401, _shares(A, 10_000));
        _expectUnauthorized(admin, opsRole);
        payout.replaceSplitSheet(REC, 202401, _shares(A, 10_000));
        _expectUnauthorized(admin, opsRole);
        payout.placeHold(REC);
        _expectUnauthorized(admin, opsRole);
        payout.releaseHold(REC, 1);
        _expectUnauthorized(admin, opsRole);
        payout.recordAdvance(A, 1, 1);
        _expectUnauthorized(admin, opsRole);
        payout.writeDownAdvance(A, 1);
        _expectUnauthorized(admin, posterRole);
        payout.openStatement(STATEMENT, 1, 1);
        _expectUnauthorized(admin, posterRole);
        payout.postBatch(STATEMENT, 1, _lines(REC, 202608, 1));
        _expectUnauthorized(admin, posterRole);
        payout.closeStatement(STATEMENT);
        vm.stopPrank();

        vm.startPrank(ops);
        _expectUnauthorized(ops, bytes32(0));
        payout.setTreasuryWallet(ops);
        _expectUnauthorized(ops, bytes32(0));
        payout.setTaxWallet(ops);
        _expectUnauthorized(ops, bytes32(0));
        payout.sweep(IERC20(address(usdc)));
        vm.stopPrank();
    }

    /// @dev Section 2, R-06, R-23. New wallets are used from then on, for pulling and for paying.
    function test_WalletsCanBeChangedByAdmin() public {
        address newTreasury = makeAddr("newTreasury");
        address newTax = makeAddr("newTax");
        usdc.mint(newTreasury, 1_000);
        vm.prank(newTreasury);
        usdc.approve(address(payout), 1_000);

        vm.startPrank(admin);
        vm.expectEmit(address(payout));
        emit SplitPayout.TreasuryWalletChanged(treasury, newTreasury);
        payout.setTreasuryWallet(newTreasury);
        vm.expectEmit(address(payout));
        emit SplitPayout.TaxWalletChanged(tax, newTax);
        payout.setTaxWallet(newTax);
        vm.stopPrank();

        _setPayee(A, 3_000, true);
        _creditA(1_000);
        assertEq(usdc.balanceOf(newTreasury), 0);
        payout.withdrawTax();
        assertEq(usdc.balanceOf(newTax), 300);
    }

    /// @dev Section 2. Zero and the contract itself are refused.
    function test_RevertWhen_NewWalletIsInvalid() public {
        address[2] memory bad = [address(0), address(payout)];
        vm.startPrank(admin);
        for (uint256 i = 0; i < 2; ++i) {
            vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidAddress.selector, bad[i]));
            payout.setTreasuryWallet(bad[i]);
            vm.expectRevert(abi.encodeWithSelector(SplitPayout.InvalidAddress.selector, bad[i]));
            payout.setTaxWallet(bad[i]);
        }
        vm.stopPrank();
    }

    /// @dev R-25, R-15, R-26. Surplus USDC and another token go to Treasury; money owed stays.
    function test_R25_SweepTakesOnlyWhatIsNotOwed() public {
        _creditA(500);
        usdc.mint(address(payout), 70);
        MockUSDC stray = new MockUSDC();
        stray.mint(address(payout), 9);
        uint256 treasuryBefore = usdc.balanceOf(treasury);

        vm.startPrank(admin);
        vm.expectEmit(address(payout));
        emit SplitPayout.Swept(address(usdc), treasury, 70);
        payout.sweep(IERC20(address(usdc)));
        payout.sweep(IERC20(address(stray)));
        vm.stopPrank();

        assertEq(usdc.balanceOf(treasury), treasuryBefore + 70);
        assertEq(stray.balanceOf(treasury), 9);
        assertEq(usdc.balanceOf(address(payout)), 500);
        assertEq(payout.payeeBalance(A), 500);
    }

    /// @dev R-25. With no surplus, Admin gets nothing out.
    function test_RevertWhen_R25NothingIsAboveWhatIsOwed() public {
        _creditA(500);
        vm.prank(admin);
        vm.expectRevert(abi.encodeWithSelector(SplitPayout.NothingToSweep.selector, address(usdc)));
        payout.sweep(IERC20(address(usdc)));
    }

    /// @dev R-25. A stray token that calls back is stopped by the guard, even holding the Admin role.
    function test_RevertWhen_R25SweptTokenReenters() public {
        ReentrantToken token = new ReentrantToken(payout);
        vm.startPrank(admin);
        payout.grantRole(payout.DEFAULT_ADMIN_ROLE(), address(token));
        vm.stopPrank();
        vm.expectRevert(abi.encodeWithSelector(ReentrancyGuard.ReentrancyGuardReentrantCall.selector));
        token.sweepSelf();
    }

    /// @dev R-26. A payee's statement rebuilt from Allocated events alone matches the contract.
    function test_R26_StatementCanBeRebuiltFromEvents() public {
        _setPayee(A, 1_000, true);
        _advance(A, 333, 5_000);
        _addSheet(REC, 202401, _shares(A, 6_000, B, 4_000));
        _addSheet(REC_2, 202401, _shares(B, 2_500, A, 7_500));
        _openWide();

        vm.recordLogs();
        _postOne(1, REC, 202606, 1_001);
        _postOne(2, REC_2, 202608, 77);
        _hold(REC);
        _postOne(3, REC, 202608, 999);
        _release(REC);

        uint256[4] memory sums = _sumAllocated(vm.getRecordedLogs(), A);
        assertEq(sums[0], 601 + 57 + 600);
        assertEq(sums[1], payout.treasuryBalance());
        assertEq(sums[1], 333 - _advanceBalance(A));
        assertEq(sums[2], payout.taxBalance());
        assertEq(sums[3], payout.payeeBalance(A));
        assertEq(sums[0], sums[1] + sums[2] + sums[3]);
    }

    function _sumAllocated(Vm.Log[] memory logs, uint32 payeeId)
        private
        pure
        returns (uint256[4] memory sums)
    {
        for (uint256 i = 0; i < logs.length; ++i) {
            if (logs[i].topics[0] != SplitPayout.Allocated.selector) continue;
            if (uint256(logs[i].topics[2]) != payeeId) continue;
            (,, uint256 grossShare, uint256 recouped, uint256 withheld, uint256 payableAmount) =
                abi.decode(logs[i].data, (uint32, uint32, uint256, uint256, uint256, uint256));
            sums[0] += grossShare;
            sums[1] += recouped;
            sums[2] += withheld;
            sums[3] += payableAmount;
        }
    }

    // ---------------------------------------------------------------------------------------------
    // Fuzz
    // ---------------------------------------------------------------------------------------------

    struct FuzzCase {
        uint256 gross;
        uint256 firstBps;
        uint256 advance;
        uint256 rateBps;
        uint256 taxBps;
        uint256 grossShare;
        uint256 recouped;
        uint256 withheld;
    }

    /// @dev R-10 to R-15. The first payee against the formulas in the requirements, and every unit of
    ///      the line accounted for.
    function testFuzz_R10ToR14_AllocationArithmetic(
        uint256 gross,
        uint256 firstBps,
        uint256 advance,
        uint256 rateBps,
        uint256 taxBps
    ) public {
        FuzzCase memory c;
        c.gross = bound(gross, 1, 1_000_000_000_000);
        c.firstBps = bound(firstBps, 1, 9_998);
        c.advance = bound(advance, 1, 1_000_000_000_000);
        c.rateBps = bound(rateBps, 1, 10_000);
        c.taxBps = bound(taxBps, 0, 10_000);

        _setPayee(A, uint16(c.taxBps), true);
        _advance(A, uint128(c.advance), uint16(c.rateBps));
        _addSheet(REC, 202401, _shares(A, uint16(c.firstBps), B, uint16(9_999 - c.firstBps), C, 1));
        _openWide();
        _postOne(1, REC, 202608, uint128(c.gross));

        uint256 shareB = c.gross * (9_999 - c.firstBps) / 10_000;
        uint256 shareC = c.gross / 10_000;
        c.grossShare = c.gross - shareB - shareC;
        c.recouped = c.grossShare * c.rateBps / 10_000;
        if (c.recouped > c.advance) c.recouped = c.advance;
        c.withheld = (c.grossShare - c.recouped) * c.taxBps / 10_000;

        assertEq(payout.payeeBalance(B), shareB);
        assertEq(payout.payeeBalance(C), shareC);
        assertEq(payout.treasuryBalance(), c.recouped);
        assertEq(payout.taxBalance(), c.withheld);
        assertEq(payout.payeeBalance(A), c.grossShare - c.recouped - c.withheld);
        assertEq(_advanceBalance(A), c.advance - c.recouped);
        assertLe(c.grossShare - c.gross * c.firstBps / 10_000, 2);
        _assertOwedInParts();
    }

    /// @dev R-18. Two parked lines of one period release exactly as one line of their sum.
    function testFuzz_R18_ParkedPeriodReleasesAsOneAmount(uint128 first, uint128 second) public {
        first = uint128(bound(first, 1, 1_000_000_000_000));
        second = uint128(bound(second, 1, 1_000_000_000_000));
        _addSheet(REC, 202401, _shares(A, 3_334, B, 3_333, C, 3_333));
        _hold(REC);
        _openWide();
        _postOne(1, REC, 202607, first);
        _postOne(2, REC, 202607, second);
        _release(REC);

        uint256 total = uint256(first) + second;
        assertEq(payout.payeeBalance(B), total * 3_333 / 10_000);
        assertEq(payout.payeeBalance(C), total * 3_333 / 10_000);
        assertEq(payout.payeeBalance(A), total - 2 * (total * 3_333 / 10_000));
        _assertOwedInParts();
    }

    /// @dev R-04. Monthly sheets for five years: the sheet found is always the one for the month.
    function testFuzz_R04_SheetInForce(uint256 month) public {
        for (uint32 i = 0; i < 60; i += 3) {
            _addSheet(REC, _period(i), _shares(A, 10_000));
        }
        uint32 index = uint32(bound(month, 0, 70));
        uint32 expected = index < 60 ? index - index % 3 : 57;
        (uint32 effectiveFrom,) = payout.getSplitSheetInForce(REC, _period(index));
        assertEq(effectiveFrom, _period(expected));
    }

    function _period(uint32 monthsFrom202001) private pure returns (uint32) {
        return 202001 + (monthsFrom202001 / 12) * 100 + monthsFrom202001 % 12;
    }
}

/// @dev CTD-REQ-031 section 5, to the base unit. Payees are lettered A to H as in the document.
contract SplitPayoutExamplesTest is SplitPayoutBase {
    uint32 private constant D = 4;
    uint32 private constant E = 5;
    uint32 private constant F = 6;
    uint32 private constant G = 7;
    uint32 private constant H = 8;

    function setUp() public override {
        super.setUp();
        for (uint32 payeeId = D; payeeId <= H; ++payeeId) {
            _setPayee(payeeId, 0, true);
        }
    }

    /// @dev Example 1. R-10.
    function test_Example1_UnitsLeftOver() public {
        _addSheet(REC, 202401, _shares(A, 3_334, B, 3_333, C, 3_333));
        _openWide();
        _expectAllocated(REC, A, STATEMENT, 1, 202608, [uint256(33_340_001), 0, 0, 33_340_001]);
        _expectAllocated(REC, B, STATEMENT, 1, 202608, [uint256(33_330_000), 0, 0, 33_330_000]);
        _expectAllocated(REC, C, STATEMENT, 1, 202608, [uint256(33_330_000), 0, 0, 33_330_000]);
        _postOne(1, REC, 202608, 100_000_001);
        assertEq(payout.payeeBalance(A), 33_340_001);
        assertEq(payout.payeeBalance(B), 33_330_000);
        assertEq(payout.payeeBalance(C), 33_330_000);
    }

    /// @dev Example 2. R-11, R-12, R-13, R-14.
    function test_Example2_AdvanceRunsOutTaxOnTheRest() public {
        _setPayee(D, 3_000, true);
        _advance(D, 300_250_000, 10_000);
        _addSheet(REC, 202401, _shares(D, 10_000));
        _openWide();
        _expectAllocated(
            REC, D, STATEMENT, 1, 202608, [uint256(812_500_000), 300_250_000, 153_675_000, 358_575_000]
        );
        _postOne(1, REC, 202608, 812_500_000);
        assertEq(payout.payeeBalance(D), 358_575_000);
        assertEq(payout.treasuryBalance(), 300_250_000);
        assertEq(payout.taxBalance(), 153_675_000);
        assertEq(_advanceBalance(D), 0);
    }

    /// @dev Example 3. R-04, R-07, R-11.
    function test_Example3_LateUsageAndHalfRateAdvance() public {
        _addSheet(REC, 202401, _shares(E, 5_000, F, 5_000));
        _addSheet(REC, 202607, _shares(E, 7_000, F, 3_000));
        _advance(F, 1_000_000_000, 5_000);
        _openWide();
        _expectAllocated(REC, E, STATEMENT, 1, 202606, [uint256(120_050_000), 0, 0, 120_050_000]);
        _expectAllocated(REC, F, STATEMENT, 1, 202606, [uint256(120_050_000), 60_025_000, 0, 60_025_000]);
        _postOne(1, REC, 202606, 240_100_000);
        assertEq(payout.payeeBalance(E), 120_050_000);
        assertEq(payout.payeeBalance(F), 60_025_000);
        assertEq(_advanceBalance(F), 939_975_000);
    }

    /// @dev Example 4. R-16, R-17, R-18. H's rate is zero when the lines post and 2,400 on release.
    function test_Example4_ReleaseWithSettledSplit() public {
        _addSheet(REC, 202401, _shares(G, 5_000, H, 5_000));
        _hold(REC);
        _openWide();
        _postOne(1, REC, 202607, 100_000_001);
        _postOne(2, REC, 202607, 50_000_001);
        assertEq(payout.parkedAmount(REC, 202607), 150_000_002);

        vm.prank(ops);
        payout.replaceSplitSheet(REC, 202401, _shares(G, 6_000, H, 4_000));
        _setPayee(H, 2_400, true);

        _expectAllocated(REC, G, 0, 0, 202607, [uint256(90_000_002), 0, 0, 90_000_002]);
        _expectAllocated(REC, H, 0, 0, 202607, [uint256(60_000_000), 0, 14_400_000, 45_600_000]);
        _release(REC);
        assertEq(payout.payeeBalance(G), 90_000_002);
        assertEq(payout.payeeBalance(H), 45_600_000);
        assertEq(payout.taxBalance(), 14_400_000);
        assertEq(payout.parkedBalance(), 0);
    }
}

/// @dev The August 2026 parallel-run set end to end. The inputs in the fixture are the tabs of
///      Aug2026_parallel_run_set.xlsx in base units. The expected figures were worked out from the
///      workbook with integer arithmetic outside Solidity, so they are a check on the contract and
///      not a copy of its output. SplitPayout_August_results.xlsx holds the same figures.
contract SplitPayoutAugustTest is SplitPayoutBase {
    using stdJson for string;

    struct ExpectedRows {
        uint256[] line;
        uint256[] usagePeriod;
        uint256[] payeeId;
        uint256[] grossShare;
        uint256[] recouped;
        uint256[] withheld;
        uint256[] payableAmount;
    }

    string private _json;
    uint256[] private _payeeIds;
    address[] private _wallets;
    bool[] private _active;

    function setUp() public override {
        super.setUp();
        _json = vm.readFile("test/fixtures/SplitPayout_August.json");
        _loadPayees();
        _loadSheets();
        _loadAdvances();
        string[] memory held = _json.readStringArray(".holds.isrc");
        for (uint256 i = 0; i < held.length; ++i) {
            _hold(bytes12(bytes(held[i])));
        }
    }

    /// @dev R-04 to R-16, R-21 to R-23, R-26. Posts the 32 lines in batches of ten, then checks every
    ///      payee on every line, every payee total, the control totals, the parked money and the
    ///      withdrawals.
    function test_AugustStatement() public {
        uint128 controlGross = uint128(_json.readUint(".control.gross"));
        uint32 lineCount = uint32(_json.readUint(".control.lineCount"));
        assertEq(controlGross, 13_701_325_623);
        assertEq(lineCount, 32);
        assertEq(_payeeIds.length, 18);

        _open(STATEMENT, lineCount, controlGross);
        vm.recordLogs();
        _postLines();
        _checkLines(vm.getRecordedLogs());

        vm.prank(poster);
        payout.closeStatement(STATEMENT);
        assertTrue(payout.getStatement(STATEMENT).closed);
        assertEq(usdc.balanceOf(address(payout)), controlGross);
        assertEq(payout.totalOwed(), controlGross);

        uint256 payable_ = _checkPayees();
        assertEq(payout.treasuryBalance(), _json.readUint(".expectedTotals.recouped"));
        assertEq(payout.taxBalance(), _json.readUint(".expectedTotals.withheld"));
        assertEq(payout.parkedBalance(), _json.readUint(".expectedTotals.parked"));
        assertEq(
            payable_ + payout.treasuryBalance() + payout.taxBalance() + payout.parkedBalance(), controlGross
        );

        _withdrawEverything();
    }

    function _loadPayees() private {
        _payeeIds = _json.readUintArray(".payees.id");
        _wallets = _json.readAddressArray(".payees.wallet");
        _active = _json.readBoolArray(".payees.active");
        uint256[] memory withholding = _json.readUintArray(".payees.withholdingBps");
        vm.startPrank(registrar);
        for (uint256 i = 0; i < _payeeIds.length; ++i) {
            registry.setPayee(uint32(_payeeIds[i]), _wallets[i], uint16(withholding[i]), _active[i]);
        }
        vm.stopPrank();
    }

    /// @dev One fixture row per payee on a sheet. A new ISRC or effective-from starts a new sheet.
    function _loadSheets() private {
        string[] memory isrcs = _json.readStringArray(".sheets.isrc");
        uint256[] memory periods = _json.readUintArray(".sheets.effectiveFrom");
        uint256[] memory ids = _json.readUintArray(".sheets.payeeId");
        uint256[] memory bps = _json.readUintArray(".sheets.shareBps");
        uint256 start = 0;
        while (start < isrcs.length) {
            bytes12 isrc = bytes12(bytes(isrcs[start]));
            uint256 end = start;
            while (end < isrcs.length) {
                if (bytes12(bytes(isrcs[end])) != isrc || periods[end] != periods[start]) break;
                ++end;
            }
            SplitPayout.Share[] memory shares = new SplitPayout.Share[](end - start);
            for (uint256 i = 0; i < shares.length; ++i) {
                shares[i] = SplitPayout.Share(uint32(ids[start + i]), uint16(bps[start + i]));
            }
            _addSheet(isrc, uint32(periods[start]), shares);
            start = end;
        }
    }

    /// @dev One agreement is already recouped in full. A zero balance has nothing to load.
    function _loadAdvances() private {
        uint256[] memory ids = _json.readUintArray(".advances.payeeId");
        uint256[] memory balances = _json.readUintArray(".advances.openBalance");
        uint256[] memory rates = _json.readUintArray(".advances.recoupmentBps");
        for (uint256 i = 0; i < ids.length; ++i) {
            if (balances[i] != 0) _advance(uint32(ids[i]), uint128(balances[i]), uint16(rates[i]));
        }
    }

    function _postLines() private {
        string[] memory isrcs = _json.readStringArray(".lines.isrc");
        uint256[] memory periods = _json.readUintArray(".lines.usagePeriod");
        uint256[] memory gross = _json.readUintArray(".lines.gross");
        uint32 batchNumber = 1;
        for (uint256 start = 0; start < isrcs.length; start += 10) {
            uint256 count = isrcs.length - start < 10 ? isrcs.length - start : 10;
            SplitPayout.Line[] memory lines = new SplitPayout.Line[](count);
            for (uint256 i = 0; i < count; ++i) {
                lines[i] = SplitPayout.Line(
                    bytes12(bytes(isrcs[start + i])), uint32(periods[start + i]), uint128(gross[start + i])
                );
            }
            _post(batchNumber, lines);
            ++batchNumber;
        }
        assertEq(batchNumber, 5);
    }

    /// @dev Walks the events in order against the fixture's rows, both for allocated and parked lines.
    function _checkLines(Vm.Log[] memory logs) private view {
        ExpectedRows memory rows = _readRows();
        uint256[] memory parkedLines = _json.readUintArray(".expectedParked.line");
        uint256[] memory parkedGross = _json.readUintArray(".expectedParked.gross");
        uint256 allocated = 0;
        uint256 parked = 0;
        for (uint256 i = 0; i < logs.length; ++i) {
            if (logs[i].topics[0] == SplitPayout.Allocated.selector) {
                _checkAllocation(logs[i], rows, allocated);
                ++allocated;
            } else if (logs[i].topics[0] == SplitPayout.LineParked.selector) {
                (uint32 line,, uint256 gross) = abi.decode(logs[i].data, (uint32, uint32, uint256));
                assertEq(line, parkedLines[parked]);
                assertEq(gross, parkedGross[parked]);
                ++parked;
            }
        }
        assertEq(allocated, rows.line.length);
        assertEq(parked, parkedLines.length);
    }

    function _readRows() private view returns (ExpectedRows memory rows) {
        rows.line = _json.readUintArray(".expectedAllocations.line");
        rows.usagePeriod = _json.readUintArray(".expectedAllocations.usagePeriod");
        rows.payeeId = _json.readUintArray(".expectedAllocations.payeeId");
        rows.grossShare = _json.readUintArray(".expectedAllocations.grossShare");
        rows.recouped = _json.readUintArray(".expectedAllocations.recouped");
        rows.withheld = _json.readUintArray(".expectedAllocations.withheld");
        rows.payableAmount = _json.readUintArray(".expectedAllocations.payable");
    }

    function _checkAllocation(Vm.Log memory entry, ExpectedRows memory rows, uint256 row) private pure {
        (uint32 line, uint32 usagePeriod, uint256 gross, uint256 recouped, uint256 withheld, uint256 net) =
            abi.decode(entry.data, (uint32, uint32, uint256, uint256, uint256, uint256));
        assertEq(line, rows.line[row]);
        assertEq(usagePeriod, rows.usagePeriod[row]);
        assertEq(uint256(entry.topics[2]), rows.payeeId[row]);
        assertEq(gross, rows.grossShare[row]);
        assertEq(recouped, rows.recouped[row]);
        assertEq(withheld, rows.withheld[row]);
        assertEq(net, rows.payableAmount[row]);
    }

    function _checkPayees() private view returns (uint256 payableTotal) {
        uint256[] memory payables = _json.readUintArray(".expectedPayees.payable");
        uint256[] memory advancesAfter = _json.readUintArray(".expectedPayees.advanceAfter");
        for (uint256 i = 0; i < _payeeIds.length; ++i) {
            assertEq(payout.payeeBalance(uint32(_payeeIds[i])), payables[i]);
            assertEq(_advanceBalance(uint32(_payeeIds[i])), advancesAfter[i]);
            payableTotal += payables[i];
        }
        assertEq(payableTotal, _json.readUint(".expectedTotals.payable"));
    }

    /// @dev R-21, R-23. One payee is inactive, and one is owed nothing because its whole share went to
    ///      its advance. What is left afterwards is the parked money and the inactive payee's balance.
    function _withdrawEverything() private {
        uint256 stillOwed = payout.parkedBalance();
        for (uint256 i = 0; i < _payeeIds.length; ++i) {
            uint32 payeeId = uint32(_payeeIds[i]);
            uint256 owed = payout.payeeBalance(payeeId);
            if (owed == 0) {
                vm.expectRevert(abi.encodeWithSelector(SplitPayout.NothingToWithdraw.selector, payeeId));
                payout.withdraw(payeeId);
            } else if (!_active[i]) {
                vm.expectRevert(abi.encodeWithSelector(SplitPayout.PayeeInactive.selector, payeeId));
                payout.withdraw(payeeId);
                stillOwed += owed;
            } else {
                payout.withdraw(payeeId);
                assertEq(usdc.balanceOf(_wallets[i]), owed);
            }
        }
        payout.withdrawTreasury();
        payout.withdrawTax();
        assertEq(usdc.balanceOf(tax), _json.readUint(".expectedTotals.withheld"));
        assertEq(usdc.balanceOf(address(payout)), stillOwed);
        assertEq(payout.totalOwed(), stillOwed);
    }
}

/// @dev Section 4 at the sizes stated in the contract's NatSpec. setUp runs as its own transaction, so
///      each test starts with every storage slot cold. Payees are all new and all have an advance and
///      a withholding rate, which is the dearest case.
contract SplitPayoutGasTest is SplitPayoutBase {
    uint256 private constant GAS_LIMIT = 10_000_000;
    uint32 private constant FIRST_PAYEE = 1_000;

    function setUp() public override {
        super.setUp();
        for (uint32 i = 0; i < 200; ++i) {
            _setPayee(FIRST_PAYEE + i, 1_500, true);
            _advance(FIRST_PAYEE + i, 1_000_000_000, 5_000);
        }
        for (uint32 i = 0; i < 60; ++i) {
            _addSheet(_isrc("QZAAA", i), 202401, _evenShares(FIRST_PAYEE + i * 3, 3));
            // 40 lines of three payees and 20 of four: 60 lines and 200 allocations together.
            uint32 count = i < 40 ? 3 : 4;
            uint32 first = i < 40 ? i * 3 : 120 + (i - 40) * 4;
            _addSheet(_isrc("QZBBB", i), 202401, _evenShares(FIRST_PAYEE + first, count));
        }
        for (uint32 i = 0; i < 20; ++i) {
            _addSheet(_isrc("QZCCC", i), 202401, _evenShares(FIRST_PAYEE + i * 10, 10));
        }
        for (uint32 i = 0; i < 20; ++i) {
            _addSheet(REC, _period(i), _evenShares(FIRST_PAYEE + i * 10, 10));
        }
        for (uint32 i = 0; i < 60; ++i) {
            _addSheet(_isrc("QZDDD", i), 202401, _shares(A, 10_000));
            _hold(_isrc("QZDDD", i));
        }
        _openWide();
        _hold(REC);
        for (uint32 i = 0; i < 20; ++i) {
            _postOne(i + 1, REC, _period(i), 9_999_999);
        }
    }

    /// @dev Section 4. 60 lines of three payees.
    function test_Gas_FullBatchOfThreePayeeLines() public {
        _postAndMeasure("QZAAA", 60);
        assertGt(payout.payeeBalance(FIRST_PAYEE + 179), 0);
    }

    /// @dev Section 4. 20 lines of ten payees.
    function test_Gas_FullBatchOfTenPayeeLines() public {
        _postAndMeasure("QZCCC", 20);
        assertGt(payout.payeeBalance(FIRST_PAYEE + 199), 0);
    }

    /// @dev Section 4. Both batch limits reached at once.
    function test_Gas_BatchAtBothLimits() public {
        _postAndMeasure("QZBBB", 60);
        assertGt(payout.payeeBalance(FIRST_PAYEE + 199), 0);
    }

    /// @dev Section 4, R-16. 60 lines on hold, each parking its first money.
    function test_Gas_FullBatchOfHeldLines() public {
        _postAndMeasure("QZDDD", 60);
    }

    /// @dev Section 4, R-19. 20 periods, each with a sheet of ten other payees.
    function test_Gas_LongestReleaseStep() public {
        vm.prank(ops);
        uint256 before = gasleft();
        payout.releaseHold(REC, 20);
        uint256 used = before - gasleft();
        assertLt(used + 21_000 + 68 * 16, GAS_LIMIT);
        assertFalse(payout.isOnHold(REC));
    }

    function _postAndMeasure(bytes5 prefix, uint32 count) private {
        SplitPayout.Line[] memory lines = new SplitPayout.Line[](count);
        for (uint32 i = 0; i < count; ++i) {
            lines[i] = SplitPayout.Line(_isrc(prefix, i), 202608, 9_999_999);
        }
        uint256 intrinsic = _intrinsicGas(abi.encodeCall(payout.postBatch, (STATEMENT, 21, lines)));
        vm.prank(poster);
        uint256 before = gasleft();
        payout.postBatch(STATEMENT, 21, lines);
        uint256 used = before - gasleft();
        assertLt(used + intrinsic, GAS_LIMIT);
    }

    /// @dev What a transaction pays before execution: 21,000, and 4 or 16 per byte of calldata.
    function _intrinsicGas(bytes memory data) private pure returns (uint256 total) {
        total = 21_000;
        for (uint256 i = 0; i < data.length; ++i) {
            total += data[i] == 0 ? 4 : 16;
        }
    }

    function _isrc(bytes5 prefix, uint32 number) private pure returns (bytes12 isrc) {
        uint256 digits = 0;
        uint256 rest = number;
        for (uint256 i = 0; i < 7; ++i) {
            digits |= (48 + rest % 10) << (8 * i);
            rest /= 10;
        }
        return bytes12(prefix) | bytes12(uint96(digits));
    }

    function _period(uint32 monthsFrom202401) private pure returns (uint32) {
        return 202401 + (monthsFrom202401 / 12) * 100 + monthsFrom202401 % 12;
    }
}

/// @dev Random use of every function that touches money. Amounts are kept in range so that most calls
///      succeed; those that do not are reverted and ignored.
contract SplitPayoutHandler is SplitPayoutBase {
    uint32 public constant PAYEES = 6;

    uint32 public nextBatch = 1;
    uint256 public pulled;
    uint256 public paidOut;
    uint256 public donated;
    uint256 public swept;

    /// @dev Payments that did not arrive in full. A failed assertion in here would only revert the call,
    ///      which the runner ignores, so the invariant checks this count instead.
    uint256 public shortPayments;

    bytes12[3] private _recs =
        [bytes12("QZX4T2300117"), bytes12("QZX4T2300118"), bytes12("QZX4T2300121")];

    constructor() {
        SplitPayoutBase.setUp();
        for (uint32 i = 1; i <= PAYEES; ++i) {
            _setPayee(i, uint16(i * 500), true);
        }
        _addSheet(_recs[0], 202401, _shares(1, 3_334, 2, 3_333, 3, 3_333));
        _addSheet(_recs[1], 202401, _shares(4, 10_000));
        _addSheet(_recs[1], 202607, _shares(4, 4_500, 5, 5_500));
        _addSheet(_recs[2], 202401, _shares(6, 9_999, 1, 1));
        _open(202608, type(uint32).max, type(uint128).max);
    }

    function token() external view returns (MockUSDC) {
        return usdc;
    }

    function target() external view returns (SplitPayout) {
        return payout;
    }

    function post(uint256 rec, uint256 month, uint256 gross1, uint256 gross2) external {
        SplitPayout.Line[] memory lines = new SplitPayout.Line[](2);
        uint32 period = uint32(bound(month, 202601, 202608));
        lines[0] = SplitPayout.Line(_rec(rec), period, uint128(bound(gross1, 1, 1_000_000_000)));
        lines[1] = SplitPayout.Line(_rec(rec / 3), 202608, uint128(bound(gross2, 1, 100)));
        vm.prank(poster);
        payout.postBatch(202608, nextBatch, lines);
        ++nextBatch;
        pulled += uint256(lines[0].gross) + lines[1].gross;
    }

    function placeHold(uint256 rec) external {
        _hold(_rec(rec));
    }

    function release(uint256 rec, uint256 maxPeriods) external {
        vm.prank(ops);
        payout.releaseHold(_rec(rec), bound(maxPeriods, 1, 4));
    }

    function settleSheet(uint256 rec, uint256 first, uint256 shareBps) external {
        uint32 payeeId = uint32(bound(first, 1, PAYEES - 1));
        uint16 bps = uint16(bound(shareBps, 1, 9_999));
        vm.prank(ops);
        payout.replaceSplitSheet(_rec(rec), 202401, _shares(payeeId, bps, payeeId + 1, 10_000 - bps));
    }

    function recordAdvance(uint256 payee, uint256 amount, uint256 rate) external {
        _advance(_payee(payee), uint128(bound(amount, 1, 2_000_000_000)), uint16(bound(rate, 1, 10_000)));
    }

    function writeDown(uint256 payee, uint256 amount) external {
        uint32 payeeId = _payee(payee);
        uint128 part = uint128(bound(amount, 1, _advanceBalance(payeeId) + 1));
        vm.prank(ops);
        payout.writeDownAdvance(payeeId, part);
    }

    function changePayee(uint256 payee, uint256 withholding, bool active, bool blocked) external {
        uint32 payeeId = _payee(payee);
        _setPayee(payeeId, uint16(bound(withholding, 0, 10_000)), active);
        usdc.setBlacklisted(_wallet(payeeId), blocked);
    }

    /// @dev Also checks R-21: the payee's wallet gains exactly what the balance loses.
    function withdraw(uint256 payee) external {
        uint32 payeeId = _payee(payee);
        uint256 owed = payout.payeeBalance(payeeId);
        uint256 walletBefore = usdc.balanceOf(_wallet(payeeId));
        payout.withdraw(payeeId);
        if (usdc.balanceOf(_wallet(payeeId)) != walletBefore + owed) ++shortPayments;
        paidOut += owed;
    }

    function withdrawTreasury() external {
        uint256 owed = payout.treasuryBalance();
        payout.withdrawTreasury();
        paidOut += owed;
    }

    function withdrawTax() external {
        uint256 owed = payout.taxBalance();
        payout.withdrawTax();
        paidOut += owed;
    }

    function donate(uint256 amount) external {
        uint256 value = bound(amount, 1, 1_000_000);
        usdc.mint(address(payout), value);
        donated += value;
    }

    function sweep() external {
        uint256 surplus = donated - swept;
        uint256 before = usdc.balanceOf(treasury);
        vm.prank(admin);
        payout.sweep(IERC20(address(usdc)));
        if (usdc.balanceOf(treasury) != before + surplus) ++shortPayments;
        swept += surplus;
    }

    function _rec(uint256 seed) private view returns (bytes12) {
        return _recs[seed % 3];
    }

    function _payee(uint256 seed) private pure returns (uint32) {
        return uint32(seed % PAYEES) + 1;
    }
}

contract SplitPayoutInvariantTest is Test {
    SplitPayoutHandler private _handler;
    SplitPayout private _payout;
    MockUSDC private _usdc;

    function setUp() public {
        _handler = new SplitPayoutHandler();
        _payout = _handler.target();
        _usdc = _handler.token();

        bytes4[] memory selectors = new bytes4[](12);
        selectors[0] = SplitPayoutHandler.post.selector;
        selectors[1] = SplitPayoutHandler.placeHold.selector;
        selectors[2] = SplitPayoutHandler.release.selector;
        selectors[3] = SplitPayoutHandler.settleSheet.selector;
        selectors[4] = SplitPayoutHandler.recordAdvance.selector;
        selectors[5] = SplitPayoutHandler.writeDown.selector;
        selectors[6] = SplitPayoutHandler.changePayee.selector;
        selectors[7] = SplitPayoutHandler.withdraw.selector;
        selectors[8] = SplitPayoutHandler.withdrawTreasury.selector;
        selectors[9] = SplitPayoutHandler.withdrawTax.selector;
        selectors[10] = SplitPayoutHandler.donate.selector;
        selectors[11] = SplitPayoutHandler.sweep.selector;
        targetSelector(FuzzSelector({addr: address(_handler), selectors: selectors}));
        targetContract(address(_handler));
    }

    /// @dev R-15. The USDC held covers payees, Treasury, Tax and parked money.
    function invariant_R15_Solvency() public view {
        uint256 owed = _payout.treasuryBalance() + _payout.taxBalance() + _payout.parkedBalance();
        for (uint32 i = 1; i <= _handler.PAYEES(); ++i) {
            owed += _payout.payeeBalance(i);
        }
        assertEq(_payout.totalOwed(), owed);
        assertGe(_usdc.balanceOf(address(_payout)), owed);
    }

    /// @dev R-06, R-21, R-25. Money comes in only by posting or by mistake and goes out only by
    ///      withdrawal or sweep, to the unit.
    function invariant_R25_EveryUnitIsAccountedFor() public view {
        assertEq(_handler.shortPayments(), 0);
        assertEq(_payout.totalOwed(), _handler.pulled() - _handler.paidOut());
        assertEq(
            _usdc.balanceOf(address(_payout)), _payout.totalOwed() + _handler.donated() - _handler.swept()
        );
    }
}
