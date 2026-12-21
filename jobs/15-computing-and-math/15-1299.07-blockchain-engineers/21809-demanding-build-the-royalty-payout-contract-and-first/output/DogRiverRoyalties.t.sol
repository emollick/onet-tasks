// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.28;

import {Test} from "forge-std/Test.sol";
import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {ECDSA} from "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";
import {DogRiverRoyalties} from "../src/DogRiverRoyalties.sol";

contract MockUSDC is ERC20 {
    constructor() ERC20("USD Coin", "USDC") {}

    function mint(address to, uint256 amount) external {
        _mint(to, amount);
    }
}

/// Stands in for a Safe: it has code, and it approves signatures made by its signer (ERC-1271).
contract MockSafe {
    address public signer;

    constructor(address signer_) {
        signer = signer_;
    }

    function isValidSignature(bytes32 hash, bytes calldata signature) external view returns (bytes4) {
        return ECDSA.recover(hash, signature) == signer ? bytes4(0x1626ba7e) : bytes4(0xffffffff);
    }
}

/// All names, wallets and amounts here are made up.
contract DogRiverRoyaltiesTest is Test {
    MockUSDC internal usdc;
    MockSafe internal safe;
    MockSafe internal churchSafe;
    DogRiverRoyalties internal pay;

    bytes32 internal constant ID = "ST-TEST-01";
    bytes32 internal constant ID2 = "ST-TEST-02";
    bytes32 internal constant ANN = keccak256("ann");
    bytes32 internal constant BEN = keccak256("ben");
    bytes32 internal constant CAL = keccak256("cal");
    uint256 internal constant ANN_KEY = 0xA11;
    uint256 internal constant CAL_KEY = 0xCA1;

    address internal annWallet;
    address internal hotWallet = address(0x1107);
    address internal circle = address(0xC1C1E);

    function setUp() public {
        vm.warp(1_778_000_000);
        usdc = new MockUSDC();
        safe = new MockSafe(address(0));
        churchSafe = new MockSafe(vm.addr(CAL_KEY));
        pay = new DogRiverRoyalties(IERC20(address(usdc)), address(safe), 1095 days);
        annWallet = vm.addr(ANN_KEY);

        // Ann and Ben share a wallet. Cal is a contract wallet.
        bytes32[] memory payees = new bytes32[](3);
        address[] memory wallets = new address[](3);
        payees[0] = ANN;
        payees[1] = BEN;
        payees[2] = CAL;
        wallets[0] = annWallet;
        wallets[1] = annWallet;
        wallets[2] = address(churchSafe);
        vm.prank(address(safe));
        pay.registerWallets(payees, wallets);
    }

    // ---------------------------------------------------------------- helpers

    function _line(bytes32 id, bytes32 payee) internal pure returns (DogRiverRoyalties.Line memory) {
        uint256 amount = payee == ANN ? 100e6 : payee == BEN ? 50e6 : 25e6;
        return DogRiverRoyalties.Line({statementId: id, payee: payee, amount: amount, salt: keccak256(abi.encode(id, payee))});
    }

    function _pair(bytes32 a, bytes32 b) internal pure returns (bytes32) {
        return a < b ? keccak256(abi.encode(a, b)) : keccak256(abi.encode(b, a));
    }

    function _leaf(bytes32 id, bytes32 payee) internal pure returns (bytes32) {
        DogRiverRoyalties.Line memory l = _line(id, payee);
        return keccak256(bytes.concat(keccak256(abi.encode(l.statementId, l.payee, l.amount, l.salt))));
    }

    function _root(bytes32 id) internal pure returns (bytes32) {
        return _pair(_pair(_leaf(id, ANN), _leaf(id, BEN)), _leaf(id, CAL));
    }

    function _proof(bytes32 id, bytes32 payee) internal pure returns (bytes32[] memory proof) {
        if (payee == CAL) {
            proof = new bytes32[](1);
            proof[0] = _pair(_leaf(id, ANN), _leaf(id, BEN));
        } else {
            proof = new bytes32[](2);
            proof[0] = payee == ANN ? _leaf(id, BEN) : _leaf(id, ANN);
            proof[1] = _leaf(id, CAL);
        }
    }

    function _post(bytes32 id) internal {
        vm.prank(address(safe));
        pay.postStatement(id, _root(id), 175e6, 3, block.timestamp + 7 days, bytes32("workbook"));
    }

    function _postFundAndReachOpening() internal {
        _post(ID);
        usdc.mint(address(pay), 175e6);
        vm.warp(block.timestamp + 7 days);
    }

    function _sign(uint256 key, bytes32 payee, uint256 deadline) internal view returns (bytes memory) {
        DogRiverRoyalties.Line memory l = _line(ID, payee);
        bytes32 domain = keccak256(
            abi.encode(
                keccak256("EIP712Domain(string name,string version,uint256 chainId,address verifyingContract)"),
                keccak256("DogRiverRoyalties"),
                keccak256("1"),
                block.chainid,
                address(pay)
            )
        );
        bytes32 message = keccak256(abi.encode(pay.COLLECT_TYPEHASH(), l.statementId, l.payee, l.amount, deadline));
        (uint8 v, bytes32 r, bytes32 s) = vm.sign(key, keccak256(abi.encodePacked(hex"1901", domain, message)));
        return abi.encodePacked(r, s, v);
    }

    // ------------------------------------------------------------- collecting

    function test_everyoneCollects_sharedWalletStaysSeparate_thenFullyPaid() public {
        _postFundAndReachOpening();
        vm.prank(annWallet);
        pay.collect(_line(ID, ANN), _proof(ID, ANN)); // the first collection opens the statement
        assertEq(usdc.balanceOf(annWallet), 100e6);
        assertEq(pay.outstanding(ID), 75e6);

        vm.prank(annWallet);
        pay.collect(_line(ID, BEN), _proof(ID, BEN));
        assertEq(usdc.balanceOf(annWallet), 150e6);
        assertFalse(pay.isFullyPaid(ID));

        vm.prank(address(churchSafe));
        pay.collect(_line(ID, CAL), _proof(ID, CAL));
        assertTrue(pay.isFullyPaid(ID));
        assertEq(pay.reserved(), 0);
        assertEq(usdc.balanceOf(address(pay)), 0);
    }

    function test_signedCollection_sentByHotWallet() public {
        _postFundAndReachOpening();
        uint256 deadline = block.timestamp + 1 hours;
        bytes memory annSignature = _sign(ANN_KEY, ANN, deadline);
        vm.prank(hotWallet);
        pay.collectWithSignature(_line(ID, ANN), _proof(ID, ANN), deadline, annSignature);
        assertEq(usdc.balanceOf(annWallet), 100e6);
        assertEq(usdc.balanceOf(hotWallet), 0);

        bytes memory calSignature = _sign(CAL_KEY, CAL, deadline);
        vm.prank(hotWallet);
        pay.collectWithSignature(_line(ID, CAL), _proof(ID, CAL), deadline, calSignature);
        assertEq(usdc.balanceOf(address(churchSafe)), 25e6);
    }

    function test_badOrExpiredSignatureIsRefused() public {
        _postFundAndReachOpening();
        uint256 deadline = block.timestamp + 1 hours;
        bytes memory wrongKey = _sign(CAL_KEY, ANN, deadline);
        vm.expectRevert(DogRiverRoyalties.BadSignature.selector);
        pay.collectWithSignature(_line(ID, ANN), _proof(ID, ANN), deadline, wrongKey);

        bytes memory good = _sign(ANN_KEY, ANN, deadline);
        vm.warp(deadline + 1);
        vm.expectRevert(DogRiverRoyalties.SignatureExpired.selector);
        pay.collectWithSignature(_line(ID, ANN), _proof(ID, ANN), deadline, good);
    }

    function test_cannotCollectTwice_orWrongAmount_orFromAnotherWallet() public {
        _postFundAndReachOpening();
        vm.prank(hotWallet);
        vm.expectRevert(DogRiverRoyalties.NotAllowed.selector);
        pay.collect(_line(ID, ANN), _proof(ID, ANN));

        DogRiverRoyalties.Line memory l = _line(ID, ANN);
        l.amount = 101e6;
        vm.prank(annWallet);
        vm.expectRevert(DogRiverRoyalties.LineNotOnStatement.selector);
        pay.collect(l, _proof(ID, ANN));

        vm.prank(annWallet);
        pay.collect(_line(ID, ANN), _proof(ID, ANN));
        vm.prank(annWallet);
        vm.expectRevert(
            abi.encodeWithSelector(
                DogRiverRoyalties.LineAlreadySettled.selector, DogRiverRoyalties.LineStatus.Collected
            )
        );
        pay.collect(_line(ID, ANN), _proof(ID, ANN));
    }

    function test_earlierStatementsStayCollectable() public {
        _postFundAndReachOpening();
        pay.openStatement(ID);
        _post(ID2);
        usdc.mint(address(pay), 175e6);
        vm.warp(block.timestamp + 100 days);
        vm.prank(annWallet);
        pay.collect(_line(ID2, ANN), _proof(ID2, ANN));
        vm.prank(annWallet);
        pay.collect(_line(ID, ANN), _proof(ID, ANN));
        assertEq(usdc.balanceOf(annWallet), 200e6);
        assertEq(pay.reserved(), 150e6);
        assertTrue(pay.isSolvent());
    }

    // ---------------------------------------------------------------- opening

    function test_doesNotOpenEarlyOrUnfunded() public {
        _post(ID);
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.StatementNotOpen.selector, ID));
        pay.openStatement(ID);
        usdc.mint(address(pay), 174e6);
        vm.warp(block.timestamp + 7 days);
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.NotFundedYet.selector, 1e6));
        pay.openStatement(ID);
        usdc.mint(address(pay), 1e6);
        pay.openStatement(ID);
        assertEq(pay.reserved(), 175e6);
        assertEq(pay.committed(), 0);
    }

    function test_reviewCannotBeShorterThanSevenDays() public {
        vm.prank(address(safe));
        vm.expectRevert(DogRiverRoyalties.BadOpeningTime.selector);
        pay.postStatement(ID, _root(ID), 175e6, 3, block.timestamp + 7 days - 1, bytes32(0));
    }

    // ------------------------------------------------ corrections before opening

    function test_oneLineCanBeTakenOut_othersUnaffected() public {
        _post(ID);
        vm.prank(address(safe));
        pay.withdrawLine(_line(ID, BEN), _proof(ID, BEN));
        usdc.mint(address(pay), 175e6);
        vm.prank(address(safe));
        pay.returnSurplus(circle);
        assertEq(usdc.balanceOf(circle), 50e6);

        vm.warp(block.timestamp + 7 days);
        vm.prank(annWallet);
        vm.expectRevert(
            abi.encodeWithSelector(
                DogRiverRoyalties.LineAlreadySettled.selector, DogRiverRoyalties.LineStatus.Withdrawn
            )
        );
        pay.collect(_line(ID, BEN), _proof(ID, BEN));
        vm.prank(annWallet);
        pay.collect(_line(ID, ANN), _proof(ID, ANN));
        vm.prank(address(churchSafe));
        pay.collect(_line(ID, CAL), _proof(ID, CAL));
        assertTrue(pay.isFullyPaid(ID));
    }

    function test_cancelAndRepostUnderNextNumber() public {
        _post(ID);
        vm.prank(address(safe));
        pay.cancelStatement(ID);
        assertEq(pay.committed(), 0);
        vm.prank(address(safe));
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.StatementNumberUsed.selector, ID));
        pay.postStatement(ID, _root(ID), 175e6, 3, block.timestamp + 7 days, bytes32(0));
        _post(ID2);
        assertEq(pay.committed(), 175e6);
    }

    // ------------------------------------------------------- final once opened

    function test_afterOpening_ownerCannotChangeOrTakeBack() public {
        _postFundAndReachOpening();
        pay.openStatement(ID);

        vm.startPrank(address(safe));
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.StatementIsFinal.selector, ID));
        pay.cancelStatement(ID);
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.StatementIsFinal.selector, ID));
        pay.withdrawLine(_line(ID, ANN), _proof(ID, ANN));
        vm.expectRevert(DogRiverRoyalties.NoSurplus.selector);
        pay.returnSurplus(circle);
        vm.stopPrank();
    }

    function test_turnOverOnlyAfterHoldingPeriod() public {
        _postFundAndReachOpening();
        pay.openStatement(ID);
        uint256 endsAt = block.timestamp + 1095 days;
        vm.warp(endsAt - 1);
        vm.prank(address(safe));
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.HoldingPeriodNotOver.selector, endsAt));
        pay.turnOver(_line(ID, CAL), _proof(ID, CAL), circle);

        vm.warp(endsAt);
        vm.prank(address(safe));
        pay.turnOver(_line(ID, CAL), _proof(ID, CAL), circle);
        assertEq(usdc.balanceOf(circle), 25e6);
        assertEq(pay.totalOpened(), pay.totalCollected() + pay.totalTurnedOver() + pay.reserved());
    }

    // ---------------------------------------------------------------- wallets

    function test_walletChangeTakesSevenDays_andMoneyFollows() public {
        _postFundAndReachOpening();
        address newWallet = address(0xBEEF);
        vm.prank(address(safe));
        pay.proposeWalletChange(ANN, newWallet);
        uint256 dueAt = block.timestamp + 7 days;
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.ChangeNotDueYet.selector, dueAt));
        pay.completeWalletChange(ANN);

        vm.warp(dueAt);
        pay.completeWalletChange(ANN);
        vm.prank(annWallet);
        vm.expectRevert(DogRiverRoyalties.NotAllowed.selector);
        pay.collect(_line(ID, ANN), _proof(ID, ANN));
        vm.prank(newWallet);
        pay.collect(_line(ID, ANN), _proof(ID, ANN));
        assertEq(usdc.balanceOf(newWallet), 100e6);
    }

    function test_clientCanRefuseWalletChange_strangerCannot() public {
        vm.prank(address(safe));
        pay.proposeWalletChange(ANN, address(0xBEEF));
        vm.prank(hotWallet);
        vm.expectRevert(DogRiverRoyalties.NotAllowed.selector);
        pay.cancelWalletChange(ANN);
        vm.prank(annWallet);
        pay.cancelWalletChange(ANN);
        vm.warp(block.timestamp + 8 days);
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.NoChangePending.selector, ANN));
        pay.completeWalletChange(ANN);
        assertEq(pay.walletOf(ANN), annWallet);
    }

    // -------------------------------------------------------------- ownership

    function test_ownerMustBeAContract() public {
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.NotAContract.selector, annWallet));
        new DogRiverRoyalties(IERC20(address(usdc)), annWallet, 1095 days);
        vm.prank(address(safe));
        vm.expectRevert(abi.encodeWithSelector(DogRiverRoyalties.NotAContract.selector, annWallet));
        pay.transferOwnership(annWallet);
        vm.prank(address(safe));
        vm.expectRevert(DogRiverRoyalties.OwnerCannotBeRemoved.selector);
        pay.renounceOwnership();
    }

    function test_onlyOwnerCanPost() public {
        vm.prank(annWallet);
        vm.expectRevert();
        pay.postStatement(ID, bytes32(uint256(1)), 1, 1, block.timestamp + 7 days, bytes32(0));
    }
}
