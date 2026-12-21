// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

import {Test} from "forge-std/Test.sol";
import {IMemberRegistry, ISettlementDollar} from "../src/interfaces/INetworkContracts.sol";
import {ITicketSettlement} from "../src/interfaces/ITicketSettlement.sol";
import {TicketSettlement} from "../src/TicketSettlement.sol";

// ----------------------------------------------------------------------------------------------------------- Stand-ins

/// Stand-in for the Member Registry, with setters for the changes the tests need.
contract MockRegistry is IMemberRegistry {
    struct Member {
        Kind kind;
        bool suspended;
        address main;
        address scaleKey;
    }

    mapping(uint32 memberNo => Member) private _members;
    mapping(address account => uint32) private _byMain;

    function add(uint32 memberNo, Kind kind, address main, address scaleKey) external {
        _members[memberNo] = Member({kind: kind, suspended: false, main: main, scaleKey: scaleKey});
        _byMain[main] = memberNo;
    }

    function setSuspended(uint32 memberNo, bool suspended) external {
        _members[memberNo].suspended = suspended;
    }

    function setMain(uint32 memberNo, address main) external {
        _byMain[_members[memberNo].main] = 0;
        _members[memberNo].main = main;
        _byMain[main] = memberNo;
    }

    function setScaleKey(uint32 memberNo, address scaleKey) external {
        _members[memberNo].scaleKey = scaleKey;
    }

    function memberOf(address account) external view returns (uint32) {
        return _byMain[account];
    }

    function mainAddressOf(uint32 memberNo) external view returns (address) {
        return _members[memberNo].main;
    }

    function scaleKeyOf(uint32 millNo) external view returns (address) {
        return _members[millNo].scaleKey;
    }

    function kindOf(uint32 memberNo) external view returns (Kind) {
        return _members[memberNo].kind;
    }

    function isActive(uint32 memberNo) external view returns (bool) {
        return _members[memberNo].kind != Kind.None && !_members[memberNo].suspended;
    }

    function isScaleKey(uint32 millNo, address key) external view returns (bool) {
        return key != address(0) && _members[millNo].scaleKey == key;
    }
}

/// Stand-in for the settlement dollar. Behaves as its interface says, unless told to report failure.
contract MockDollar is ISettlementDollar {
    uint8 public override decimals = 6;
    bool public reportsFailure;
    mapping(address account => uint256) public override balanceOf;
    mapping(address owner => mapping(address spender => uint256)) public override allowance;

    function setDecimals(uint8 value) external {
        decimals = value;
    }

    function setReportsFailure(bool value) external {
        reportsFailure = value;
    }

    function mint(address to, uint256 value) external {
        balanceOf[to] += value;
        emit Transfer(address(0), to, value);
    }

    function approve(address spender, uint256 value) external returns (bool) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }

    function transfer(address to, uint256 value) external returns (bool) {
        return _move(msg.sender, to, value);
    }

    function transferFrom(address from, address to, uint256 value) external returns (bool) {
        allowance[from][msg.sender] -= value;
        return _move(from, to, value);
    }

    function _move(address from, address to, uint256 value) private returns (bool) {
        if (reportsFailure) return false;
        balanceOf[from] -= value;
        balanceOf[to] += value;
        emit Transfer(from, to, value);
        return true;
    }
}

// ------------------------------------------------------------------------------------------------------- Common set-up

abstract contract SettlementFixture is Test {
    uint32 internal constant OPERATOR = 1000;
    uint32 internal constant MILL = 1104;
    uint32 internal constant OTHER_MILL = 1109;
    uint32 internal constant LANDOWNER = 2031;
    uint32 internal constant OTHER_LANDOWNER = 2044;
    uint32 internal constant LOGGER = 3007;
    uint32 internal constant FORESTER = 4002;

    uint8 internal constant PPW = 1;
    uint8 internal constant PCNS = 2;
    uint8 internal constant PST = 3;
    uint8 internal constant HPW = 4;

    bytes32 internal constant AGREEMENT = "26-0388";
    bytes32 internal constant NO_FORESTER = "26-0421";
    bytes32 internal constant OTHER_AGREEMENT = "26-0389";
    bytes32 internal constant IMAGE = keccak256("scan");

    uint256 internal constant CENT = 10_000;
    uint256 internal constant DOLLAR = 1_000_000;
    uint256 internal constant START = 1_790_000_000;

    MockRegistry internal registry;
    MockDollar internal dollar;
    TicketSettlement internal settlement;

    function _deploy() internal {
        registry = new MockRegistry();
        dollar = new MockDollar();
        registry.add(OPERATOR, IMemberRegistry.Kind.Operator, makeAddr("operator"), address(0));
        registry.add(MILL, IMemberRegistry.Kind.Mill, makeAddr("mill"), makeAddr("scale key"));
        registry.add(OTHER_MILL, IMemberRegistry.Kind.Mill, makeAddr("other mill"), makeAddr("other scale key"));
        registry.add(LANDOWNER, IMemberRegistry.Kind.Landowner, makeAddr("landowner"), address(0));
        registry.add(OTHER_LANDOWNER, IMemberRegistry.Kind.Landowner, makeAddr("other landowner"), address(0));
        registry.add(LOGGER, IMemberRegistry.Kind.Logger, makeAddr("logger"), address(0));
        registry.add(FORESTER, IMemberRegistry.Kind.Forester, makeAddr("forester"), address(0));
        settlement = new TicketSettlement(registry, dollar, OPERATOR);
    }

    /// Three agreements at the rates of the example in C6: two with an 8% forester, one for each mill, and one without.
    function _openAll() internal {
        _open(AGREEMENT, MILL, FORESTER, 800);
        _acceptAll(AGREEMENT, MILL);
        _open(NO_FORESTER, MILL, 0, 0);
        _acceptAll(NO_FORESTER, MILL);
        _open(OTHER_AGREEMENT, OTHER_MILL, FORESTER, 800);
        _acceptAll(OTHER_AGREEMENT, OTHER_MILL);
    }

    function _main(uint32 memberNo) internal view returns (address) {
        return registry.mainAddressOf(memberNo);
    }

    function _scaleKey(uint32 millNo) internal returns (address) {
        return makeAddr(millNo == MILL ? "scale key" : "other scale key");
    }

    function _as(uint32 memberNo) internal {
        vm.prank(_main(memberNo));
    }

    function _terms(bytes32 agreementNo, uint32 millNo, uint32 foresterNo, uint16 feeBps)
        internal
        pure
        returns (TicketSettlement.AgreementTerms memory)
    {
        return TicketSettlement.AgreementTerms({
            agreementNo: agreementNo,
            millNo: millNo,
            landownerNo: LANDOWNER,
            loggerNo: LOGGER,
            foresterNo: foresterNo,
            foresterFeeBps: feeBps
        });
    }

    function _rate(uint8 product, uint256 stumpageRate, uint256 cutAndHaulRate)
        internal
        pure
        returns (TicketSettlement.ProductRate memory)
    {
        return TicketSettlement.ProductRate({
            product: product,
            stumpageRate: stumpageRate,
            cutAndHaulRate: cutAndHaulRate
        });
    }

    /// Pine chip-n-saw at $16.40 and $22.75, pine pulpwood at $6.25 and $21.50.
    function _rates() internal pure returns (TicketSettlement.ProductRate[] memory rates) {
        rates = new TicketSettlement.ProductRate[](2);
        rates[0] = _rate(PCNS, 1_640 * CENT, 2_275 * CENT);
        rates[1] = _rate(PPW, 625 * CENT, 2_150 * CENT);
    }

    function _open(bytes32 agreementNo, uint32 millNo, uint32 foresterNo, uint16 feeBps) internal {
        _as(OPERATOR);
        settlement.openAgreement(_terms(agreementNo, millNo, foresterNo, feeBps), _rates());
    }

    function _acceptAll(bytes32 agreementNo, uint32 millNo) internal {
        _as(millNo);
        settlement.acceptAgreement(agreementNo);
        _as(LANDOWNER);
        settlement.acceptAgreement(agreementNo);
        _as(LOGGER);
        settlement.acceptAgreement(agreementNo);
    }

    function _close(bytes32 agreementNo) internal {
        _as(OPERATOR);
        settlement.closeAgreement(agreementNo);
    }

    /// The load in the example in C6: net 52,340 lb of pine chip-n-saw.
    function _ticket(bytes32 agreementNo, bytes32 ticketNo)
        internal
        view
        returns (ITicketSettlement.TicketInput memory)
    {
        return ITicketSettlement.TicketInput({
            agreementNo: agreementNo,
            ticketNo: ticketNo,
            product: PCNS,
            grossLb: 80_000,
            tareLb: 27_360,
            deductLb: 300,
            scaledAt: uint64(block.timestamp - 300),
            imageHash: IMAGE,
            replaces: 0
        });
    }

    function _send(ITicketSettlement.TicketInput memory ticket) internal returns (bytes32) {
        vm.prank(registry.scaleKeyOf(MILL));
        return settlement.recordTicket(ticket);
    }

    function _record(bytes32 ticketNo) internal returns (bytes32) {
        return _send(_ticket(AGREEMENT, ticketNo));
    }

    function _replace(bytes32 agreementNo, bytes32 ticketNo, bytes32 replaces) internal returns (bytes32) {
        ITicketSettlement.TicketInput memory ticket = _ticket(agreementNo, ticketNo);
        ticket.replaces = replaces;
        return _send(ticket);
    }

    function _key(uint32 millNo, bytes32 ticketNo) internal pure returns (bytes32) {
        return keccak256(abi.encode(millNo, ticketNo));
    }

    function _dispute(uint32 memberNo, bytes32 ticketKey) internal {
        _as(memberNo);
        settlement.disputeTicket(ticketKey, 1);
    }

    function _withdrawDispute(uint32 memberNo, bytes32 ticketKey) internal {
        _as(memberNo);
        settlement.withdrawDispute(ticketKey);
    }

    function _void(bytes32 ticketKey) internal {
        _as(MILL);
        settlement.voidTicket(ticketKey, 1);
    }

    function _settle(bytes32 ticketKey) internal returns (uint256) {
        bytes32[] memory ticketKeys = new bytes32[](1);
        ticketKeys[0] = ticketKey;
        vm.prank(makeAddr("anyone"));
        return settlement.settle(ticketKeys);
    }

    function _fund(uint32 millNo, uint256 amount) internal {
        address main = _main(millNo);
        dollar.mint(main, amount);
        vm.prank(main);
        dollar.approve(address(settlement), amount);
        vm.prank(main);
        settlement.payDeposit(amount);
    }

    function _assertStatus(bytes32 ticketKey, ITicketSettlement.TicketStatus expected) internal view {
        assertEq(uint256(settlement.statusOf(ticketKey)), uint256(expected));
    }
}

// ---------------------------------------------------------------------------------------------------- Rules, both ways

contract TicketSettlementTest is SettlementFixture {
    // Charge and credits of the example in C6.
    uint256 private constant CHARGE = 102_456 * CENT;
    uint256 private constant TO_LANDOWNER = 39_485 * CENT;
    uint256 private constant TO_LOGGER = 59_537 * CENT;
    uint256 private constant TO_FORESTER = 3_434 * CENT;

    function setUp() public {
        vm.warp(START);
        _deploy();
        _openAll();
    }

    // ---- Wiring

    function test_wiring_isWhatWasGiven() public view {
        assertEq(address(settlement.registry()), address(registry));
        assertEq(address(settlement.settlementDollar()), address(dollar));
        assertEq(settlement.operatorNo(), OPERATOR);
        assertEq(settlement.deployedAtBlock(), block.number);
    }

    function test_wiring_isAnnounced() public {
        vm.expectEmit();
        emit TicketSettlement.SettlementDeployed(address(registry), address(dollar), OPERATOR);
        new TicketSettlement(registry, dollar, OPERATOR);
    }

    function test_wiring_refusesWrongOperatorOrDecimals() public {
        vm.expectRevert(TicketSettlement.InvalidWiring.selector);
        new TicketSettlement(registry, dollar, MILL);

        dollar.setDecimals(18);
        vm.expectRevert(TicketSettlement.InvalidWiring.selector);
        new TicketSettlement(registry, dollar, OPERATOR);
    }

    // ---- C1 Parties

    function test_C1_1_newMainAddressKeepsAgreementsAndMoney() public {
        bytes32 ticketKey = _record("1");
        _fund(MILL, CHARGE);
        address oldAddress = _main(LANDOWNER);
        address newAddress = makeAddr("landowner, new address");
        registry.setMain(LANDOWNER, newAddress);

        vm.prank(oldAddress);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotAMember.selector, oldAddress));
        settlement.disputeTicket(ticketKey, 1);

        _dispute(LANDOWNER, ticketKey);
        _withdrawDispute(LANDOWNER, ticketKey);
        skip(72 hours);
        assertEq(_settle(ticketKey), 1);

        vm.prank(oldAddress);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotAMember.selector, oldAddress));
        settlement.withdrawCredit(TO_LANDOWNER);

        _as(LANDOWNER);
        settlement.withdrawCredit(TO_LANDOWNER);
        assertEq(dollar.balanceOf(newAddress), TO_LANDOWNER);
        assertEq(dollar.balanceOf(oldAddress), 0);
    }

    function test_C1_1_newScaleKeyReplacesOld() public {
        address oldKey = _scaleKey(MILL);
        registry.setScaleKey(MILL, makeAddr("new scale key"));

        ITicketSettlement.TicketInput memory ticket = _ticket(AGREEMENT, "1");
        vm.prank(oldKey);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotTheScaleKey.selector, MILL, oldKey));
        settlement.recordTicket(ticket);

        vm.prank(makeAddr("new scale key"));
        settlement.recordTicket(ticket);
    }

    function test_C1_2_suspendedMemberCannotBeNamed() public {
        uint32[4] memory parties = [MILL, LANDOWNER, LOGGER, FORESTER];
        for (uint256 i = 0; i < parties.length; ++i) {
            registry.setSuspended(parties[i], true);
            _as(OPERATOR);
            vm.expectRevert(abi.encodeWithSelector(TicketSettlement.MemberSuspended.selector, parties[i]));
            settlement.openAgreement(_terms("NEW", MILL, FORESTER, 800), _rates());
            registry.setSuspended(parties[i], false);
        }
        _open("NEW", MILL, FORESTER, 800);
    }

    function test_C1_2_suspendedMemberCannotAccept() public {
        _open("NEW", MILL, FORESTER, 800);
        registry.setSuspended(LOGGER, true);
        _as(LOGGER);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.MemberSuspended.selector, LOGGER));
        settlement.acceptAgreement("NEW");

        registry.setSuspended(LOGGER, false);
        _acceptAll("NEW", MILL);
    }

    function test_C1_2_suspendedMillCannotRecord() public {
        registry.setSuspended(MILL, true);
        _refuseTicket(_ticket(AGREEMENT, "1"), abi.encodeWithSelector(TicketSettlement.MemberSuspended.selector, MILL));

        registry.setSuspended(MILL, false);
        _record("1");
    }

    function test_C1_2_suspensionHasNoOtherEffect() public {
        bytes32 first = _record("1");
        bytes32 second = _record("2");
        registry.setSuspended(LANDOWNER, true);
        registry.setSuspended(LOGGER, true);
        registry.setSuspended(FORESTER, true);
        bytes32 third = _record("3"); // the mill is in good standing, so it still records
        registry.setSuspended(MILL, true);

        _fund(MILL, 3 * CHARGE);
        _dispute(LANDOWNER, first);
        _withdrawDispute(LANDOWNER, first);
        _void(second);
        skip(72 hours);
        assertEq(_settle(first), 1);
        assertEq(_settle(third), 1);

        _as(LANDOWNER);
        settlement.withdrawCredit(2 * TO_LANDOWNER);
        _as(LOGGER);
        settlement.withdrawCredit(2 * TO_LOGGER);
        _as(FORESTER);
        settlement.withdrawCredit(2 * TO_FORESTER);
        _as(MILL);
        settlement.withdrawDeposit(CHARGE);
        assertEq(dollar.balanceOf(address(settlement)), 0);
    }

    function test_C1_2_suspendedOperatorKeepsItsPowers() public {
        registry.setSuspended(OPERATOR, true);
        _open("NEW", MILL, FORESTER, 800);
        _close("NEW");
    }

    // ---- C2 Tract agreements

    function test_C2_1_operatorOpens() public {
        _as(OPERATOR);
        vm.expectEmit(address(settlement));
        emit TicketSettlement.AgreementOpened("NEW", MILL, LANDOWNER, LOGGER, FORESTER, 1_500);
        vm.expectEmit(address(settlement));
        emit TicketSettlement.ProductRateSet("NEW", PCNS, 1_640 * CENT, 2_275 * CENT);
        vm.expectEmit(address(settlement));
        emit TicketSettlement.ProductRateSet("NEW", PPW, 625 * CENT, 2_150 * CENT);
        settlement.openAgreement(_terms("NEW", MILL, FORESTER, 1_500), _rates());

        TicketSettlement.Agreement memory agreement = settlement.agreementOf("NEW");
        assertEq(agreement.millNo, MILL);
        assertEq(agreement.landownerNo, LANDOWNER);
        assertEq(agreement.loggerNo, LOGGER);
        assertEq(agreement.foresterNo, FORESTER);
        assertEq(agreement.foresterFeeBps, 1_500);
        assertEq(agreement.openedAt, START);
        assertEq(agreement.closedAt, 0);
        TicketSettlement.Rate memory rate = settlement.rateOf("NEW", PPW);
        assertTrue(rate.covered);
        assertEq(rate.stumpageRate, 625 * CENT);
        assertEq(rate.cutAndHaulRate, 2_150 * CENT);
        assertFalse(settlement.rateOf("NEW", PST).covered);
    }

    function test_C2_1_onlyOperatorOpens() public {
        _as(MILL);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotTheOperator.selector, MILL));
        settlement.openAgreement(_terms("NEW", MILL, FORESTER, 800), _rates());

        address stranger = makeAddr("stranger");
        vm.prank(stranger);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotAMember.selector, stranger));
        settlement.openAgreement(_terms("NEW", MILL, FORESTER, 800), _rates());
    }

    function test_C2_1_feeLimits() public {
        _refuseTerms(
            _terms("NEW", MILL, FORESTER, 1_501),
            abi.encodeWithSelector(TicketSettlement.InvalidForesterFee.selector, 1_501)
        );
        _refuseTerms(
            _terms("NEW", MILL, 0, 1), abi.encodeWithSelector(TicketSettlement.InvalidForesterFee.selector, 1)
        );
        _open("NEW", MILL, FORESTER, 1_500);
        _open("NEW2", MILL, FORESTER, 0);
        _open("NEW3", MILL, 0, 0);
    }

    function test_C2_1_partiesMustBeOfTheRightKind() public {
        TicketSettlement.AgreementTerms memory terms = _terms("NEW", LOGGER, FORESTER, 800);
        _refuseKind(terms, LOGGER, IMemberRegistry.Kind.Mill);
        terms = _terms("NEW", MILL, FORESTER, 800);
        terms.landownerNo = LOGGER;
        _refuseKind(terms, LOGGER, IMemberRegistry.Kind.Landowner);
        terms.landownerNo = LANDOWNER;
        terms.loggerNo = 9999; // unknown to the registry
        _refuseKind(terms, 9999, IMemberRegistry.Kind.Logger);
        terms.loggerNo = LOGGER;
        terms.foresterNo = LANDOWNER;
        _refuseKind(terms, LANDOWNER, IMemberRegistry.Kind.Forester);
    }

    function test_C2_1_productsAndRates() public {
        TicketSettlement.ProductRate[] memory rates = new TicketSettlement.ProductRate[](0);
        _refuseRates(rates, abi.encodeWithSelector(TicketSettlement.NoProducts.selector));

        rates = new TicketSettlement.ProductRate[](1);
        rates[0] = _rate(0, CENT, CENT);
        _refuseRates(rates, abi.encodeWithSelector(TicketSettlement.InvalidProduct.selector, 0));
        rates[0] = _rate(6, CENT, CENT);
        _refuseRates(rates, abi.encodeWithSelector(TicketSettlement.InvalidProduct.selector, 6));
        rates[0] = _rate(PST, CENT + 1, CENT);
        _refuseRates(rates, abi.encodeWithSelector(TicketSettlement.RateNotInCents.selector, PST));
        rates[0] = _rate(PST, CENT, CENT / 2);
        _refuseRates(rates, abi.encodeWithSelector(TicketSettlement.RateNotInCents.selector, PST));

        rates = new TicketSettlement.ProductRate[](2);
        rates[0] = _rate(HPW, CENT, CENT);
        rates[1] = _rate(HPW, 2 * CENT, CENT);
        _refuseRates(rates, abi.encodeWithSelector(TicketSettlement.InvalidProduct.selector, HPW));
    }

    function test_C2_2_millLandownerAndLoggerMustEachAccept() public {
        _open("NEW", MILL, FORESTER, 800);
        ITicketSettlement.TicketInput memory ticket = _ticket("NEW", "1");
        bytes memory refusal = abi.encodeWithSelector(TicketSettlement.NotFullyAccepted.selector, bytes32("NEW"));
        uint32[3] memory parties = [LOGGER, MILL, LANDOWNER];
        for (uint256 i = 0; i < parties.length; ++i) {
            _refuseTicket(ticket, refusal);
            _as(parties[i]);
            vm.expectEmit(address(settlement));
            emit TicketSettlement.AgreementAccepted("NEW", parties[i]);
            settlement.acceptAgreement("NEW");
        }
        _send(ticket);
    }

    function test_C2_2_noOneElseAccepts() public {
        _open("NEW", MILL, FORESTER, 800);
        uint32[4] memory others = [FORESTER, OTHER_MILL, OTHER_LANDOWNER, OPERATOR];
        for (uint256 i = 0; i < others.length; ++i) {
            _as(others[i]);
            vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotAParty.selector, bytes32("NEW"), others[i]));
            settlement.acceptAgreement("NEW");
        }
        _acceptAll("NEW", MILL);
        uint32[3] memory parties = [MILL, LANDOWNER, LOGGER];
        for (uint256 i = 0; i < parties.length; ++i) {
            _as(parties[i]);
            vm.expectRevert(
                abi.encodeWithSelector(TicketSettlement.AlreadyAccepted.selector, bytes32("NEW"), parties[i])
            );
            settlement.acceptAgreement("NEW");
        }
        _as(MILL);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.UnknownAgreement.selector, bytes32("NONE")));
        settlement.acceptAgreement("NONE");
    }

    function test_C2_3_numbersAreNeverReused() public {
        bytes memory refusal = abi.encodeWithSelector(TicketSettlement.AgreementNumberUsed.selector, AGREEMENT);
        _refuseTerms(_terms(AGREEMENT, MILL, FORESTER, 500), refusal);
        _close(AGREEMENT);
        _refuseTerms(_terms(AGREEMENT, MILL, FORESTER, 500), refusal);
        assertEq(settlement.agreementOf(AGREEMENT).foresterFeeBps, 800);

        _refuseTerms(
            _terms(0, MILL, FORESTER, 500), abi.encodeWithSelector(TicketSettlement.AgreementNumberMissing.selector)
        );
    }

    function test_C2_4_onlyOperatorCloses() public {
        _as(MILL);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotTheOperator.selector, MILL));
        settlement.closeAgreement(AGREEMENT);

        _as(OPERATOR);
        vm.expectEmit(address(settlement));
        emit TicketSettlement.AgreementClosed(AGREEMENT);
        settlement.closeAgreement(AGREEMENT);
        assertEq(settlement.agreementOf(AGREEMENT).closedAt, START);

        _as(OPERATOR);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.AgreementIsClosed.selector, AGREEMENT));
        settlement.closeAgreement(AGREEMENT);
    }

    function test_C2_4_closedAgreementTakesOnlyReplacements() public {
        bytes32 first = _record("1");
        bytes32 second = _record("2");
        _fund(MILL, 2 * CHARGE);
        _close(AGREEMENT);

        _refuseTicket(
            _ticket(AGREEMENT, "3"), abi.encodeWithSelector(TicketSettlement.AgreementIsClosed.selector, AGREEMENT)
        );

        // Tickets already recorded run their course, and a void one is replaced.
        _dispute(LOGGER, first);
        _withdrawDispute(LOGGER, first);
        _void(second);
        bytes32 replacement = _replace(AGREEMENT, "2-R1", "2");
        skip(72 hours);
        assertEq(_settle(first), 1);
        assertEq(_settle(replacement), 1);
    }

    function test_C2_4_closedAgreementCannotBeAccepted() public {
        _open("NEW", MILL, FORESTER, 800);
        _close("NEW");
        _as(MILL);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.AgreementIsClosed.selector, bytes32("NEW")));
        settlement.acceptAgreement("NEW");
    }

    // ---- C3 Recording

    function test_C3_1_recordsWhatWasGiven() public {
        ITicketSettlement.TicketInput memory ticket = _ticket(AGREEMENT, "0094130");
        bytes32 ticketKey = _key(MILL, "0094130");
        assertEq(settlement.ticketKeyOf(MILL, "0094130"), ticketKey);
        _assertStatus(ticketKey, ITicketSettlement.TicketStatus.None);

        vm.prank(registry.scaleKeyOf(MILL));
        vm.expectEmit(address(settlement));
        emit ITicketSettlement.TicketRecorded(
            ticketKey, AGREEMENT, MILL, "0094130", CHARGE, uint64(START + 72 hours), IMAGE, 0
        );
        vm.expectEmit(address(settlement));
        emit TicketSettlement.TicketParticulars(ticketKey, PCNS, 80_000, 27_360, 300, uint64(START - 300));
        assertEq(settlement.recordTicket(ticket), ticketKey);

        _assertStatus(ticketKey, ITicketSettlement.TicketStatus.Recorded);
        _assertParticulars(ticketKey);
    }

    function test_C3_1_onlyTheMillsOwnScaleKeyRecords() public {
        ITicketSettlement.TicketInput memory ticket = _ticket(AGREEMENT, "1");
        address[3] memory callers = [_main(MILL), _scaleKey(OTHER_MILL), _main(OPERATOR)];
        for (uint256 i = 0; i < callers.length; ++i) {
            vm.prank(callers[i]);
            vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotTheScaleKey.selector, MILL, callers[i]));
            settlement.recordTicket(ticket);
        }
        _send(ticket);
    }

    function test_C3_1_scaleKeyHasNoOtherPower() public {
        bytes32 ticketKey = _record("1");
        _open("NEW", MILL, FORESTER, 800);
        _fund(MILL, 2 * CHARGE);
        address key = _scaleKey(MILL);
        bytes memory refusal = abi.encodeWithSelector(TicketSettlement.NotAMember.selector, key);

        vm.startPrank(key);
        vm.expectRevert(refusal);
        settlement.acceptAgreement("NEW");
        vm.expectRevert(refusal);
        settlement.voidTicket(ticketKey, 1);
        vm.expectRevert(refusal);
        settlement.disputeTicket(ticketKey, 1);
        vm.expectRevert(refusal);
        settlement.withdrawDispute(ticketKey);
        vm.expectRevert(refusal);
        settlement.payDeposit(1);
        vm.expectRevert(refusal);
        settlement.withdrawDeposit(1);
        vm.expectRevert(refusal);
        settlement.withdrawCredit(1);
        vm.expectRevert(refusal);
        settlement.closeAgreement(AGREEMENT);
        vm.stopPrank();
    }

    function test_C3_1_refusesMissingParticulars() public {
        ITicketSettlement.TicketInput memory ticket = _ticket(AGREEMENT, 0);
        _refuseTicket(ticket, abi.encodeWithSelector(TicketSettlement.MissingParticulars.selector));
        ticket = _ticket(AGREEMENT, "1");
        ticket.imageHash = 0;
        _refuseTicket(ticket, abi.encodeWithSelector(TicketSettlement.MissingParticulars.selector));
        ticket = _ticket(AGREEMENT, "1");
        ticket.scaledAt = 0;
        _refuseTicket(ticket, abi.encodeWithSelector(TicketSettlement.MissingParticulars.selector));
        ticket = _ticket("NONE", "1");
        _refuseTicket(ticket, abi.encodeWithSelector(TicketSettlement.UnknownAgreement.selector, bytes32("NONE")));
    }

    function test_C3_2_netWeightMustBeMoreThanZero() public {
        ITicketSettlement.TicketInput memory ticket = _ticket(AGREEMENT, "1");
        ticket.deductLb = ticket.grossLb - ticket.tareLb;
        bytes memory refusal = abi.encodeWithSelector(TicketSettlement.NoNetWeight.selector, 80_000, 27_360, 52_640);
        _refuseTicket(ticket, refusal);
        // Tare and deduction that together pass the top of a uint32.
        ticket.tareLb = type(uint32).max;
        ticket.deductLb = 10;
        _refuseTicket(
            ticket, abi.encodeWithSelector(TicketSettlement.NoNetWeight.selector, ticket.grossLb, type(uint32).max, 10)
        );
        ticket.tareLb = 0;
        ticket.deductLb = ticket.grossLb - 1;
        _send(ticket);
    }

    function test_C3_2_productMustBeCovered() public {
        ITicketSettlement.TicketInput memory ticket = _ticket(AGREEMENT, "1");
        ticket.product = PST;
        _refuseTicket(ticket, abi.encodeWithSelector(TicketSettlement.ProductNotCovered.selector, AGREEMENT, PST));
        ticket.product = PPW;
        _send(ticket);
    }

    function test_C3_3_aMillUsesANumberOnce() public {
        bytes32 ticketKey = _record("1");
        bytes memory refusal = abi.encodeWithSelector(TicketSettlement.TicketNumberUsed.selector, ticketKey);
        _refuseTicket(_ticket(AGREEMENT, "1"), refusal);
        _refuseTicket(_ticket(NO_FORESTER, "1"), refusal);
        _void(ticketKey);
        _refuseTicket(_ticket(AGREEMENT, "1"), refusal);

        // Another mill may have the same number, and leading zeros make a different one.
        vm.prank(_scaleKey(OTHER_MILL));
        assertTrue(settlement.recordTicket(_ticket(OTHER_AGREEMENT, "1")) != ticketKey);
        _record("01");
    }

    function test_C3_4_recordingCommitsWithoutADeposit() public {
        bytes32 first = _record("1");
        _record("2");
        assertEq(settlement.depositOf(MILL), 0);
        assertEq(settlement.committedOf(MILL), 2 * CHARGE);
        assertEq(settlement.withdrawableDepositOf(MILL), 0);

        _void(first);
        assertEq(settlement.committedOf(MILL), CHARGE);
        _fund(MILL, CHARGE);
        skip(72 hours);
        _settle(_key(MILL, "2"));
        assertEq(settlement.committedOf(MILL), 0);
        assertEq(settlement.depositOf(MILL), 0);
    }

    // ---- C4 Review, dispute and correction

    function test_C4_1_lastSecondOfReview() public {
        bytes32 ticketKey = _record("1");
        _fund(MILL, CHARGE);
        vm.warp(START + 72 hours - 1);
        assertEq(_settle(ticketKey), 0);
        _dispute(LOGGER, ticketKey);
        _withdrawDispute(LOGGER, ticketKey);

        vm.warp(START + 72 hours);
        _as(LOGGER);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.ReviewEnded.selector, ticketKey, START + 72 hours));
        settlement.disputeTicket(ticketKey, 1);
        assertEq(_settle(ticketKey), 1);
    }

    function test_C4_1_reviewRunsFromRecordingNotScaling() public {
        ITicketSettlement.TicketInput memory ticket = _ticket(AGREEMENT, "1");
        ticket.scaledAt = uint64(START - 5 days);
        bytes32 ticketKey = _send(ticket);
        _fund(MILL, CHARGE);
        assertEq(_settle(ticketKey), 0);
        _dispute(LANDOWNER, ticketKey);
    }

    function test_C4_1_whoMayDispute() public {
        bytes32 ticketKey = _record("1");
        uint32[3] memory parties = [LANDOWNER, LOGGER, FORESTER];
        for (uint256 i = 0; i < parties.length; ++i) {
            _as(parties[i]);
            vm.expectEmit(address(settlement));
            emit ITicketSettlement.TicketDisputed(ticketKey, parties[i], uint8(i + 1));
            settlement.disputeTicket(ticketKey, uint8(i + 1));
        }
        uint32[4] memory others = [MILL, OTHER_MILL, OTHER_LANDOWNER, OPERATOR];
        for (uint256 i = 0; i < others.length; ++i) {
            _as(others[i]);
            vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotAParty.selector, AGREEMENT, others[i]));
            settlement.disputeTicket(ticketKey, 1);
        }
    }

    /// Member number 0 means both "no forester" and "not a member". The two must not meet.
    function test_C4_1_strangerIsNotTheAbsentForester() public {
        bytes32 ticketKey = _send(_ticket(NO_FORESTER, "1"));
        address stranger = makeAddr("stranger");
        vm.prank(stranger);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotAMember.selector, stranger));
        settlement.disputeTicket(ticketKey, 1);
        _as(FORESTER);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotAParty.selector, NO_FORESTER, FORESTER));
        settlement.disputeTicket(ticketKey, 1);
    }

    function test_C4_1_C4_3_reasonCodes() public {
        bytes32 ticketKey = _record("1");
        uint8[2] memory wrong = [0, 6];
        for (uint256 i = 0; i < wrong.length; ++i) {
            bytes memory refusal = abi.encodeWithSelector(TicketSettlement.InvalidReason.selector, wrong[i]);
            _as(LOGGER);
            vm.expectRevert(refusal);
            settlement.disputeTicket(ticketKey, wrong[i]);
            _as(MILL);
            vm.expectRevert(refusal);
            settlement.voidTicket(ticketKey, wrong[i]);
        }
        _as(LOGGER);
        settlement.disputeTicket(ticketKey, 5);
        _as(MILL);
        settlement.voidTicket(ticketKey, 5);
    }

    function test_C4_2_heldUntilEachHasWithdrawn() public {
        bytes32 ticketKey = _record("1");
        _fund(MILL, CHARGE);
        _dispute(LANDOWNER, ticketKey);
        _dispute(LOGGER, ticketKey);
        _as(LOGGER);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.AlreadyDisputed.selector, ticketKey, LOGGER));
        settlement.disputeTicket(ticketKey, 2);
        _as(FORESTER);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NoStandingDispute.selector, ticketKey, FORESTER));
        settlement.withdrawDispute(ticketKey);

        skip(80 hours);
        assertEq(_settle(ticketKey), 0);
        _withdrawDispute(LANDOWNER, ticketKey);
        _assertStatus(ticketKey, ITicketSettlement.TicketStatus.Disputed);
        assertEq(_settle(ticketKey), 0);

        _as(LOGGER);
        vm.expectEmit(address(settlement));
        emit ITicketSettlement.DisputeWithdrawn(ticketKey, LOGGER);
        settlement.withdrawDispute(ticketKey);
        _assertStatus(ticketKey, ITicketSettlement.TicketStatus.Recorded);
        // The 72 hours are not restarted, so it settles at once.
        assertEq(_settle(ticketKey), 1);
    }

    function test_C4_2_withdrawalDoesNotShortenReview() public {
        bytes32 ticketKey = _record("1");
        _fund(MILL, CHARGE);
        _dispute(LOGGER, ticketKey);
        skip(10 hours);
        _withdrawDispute(LOGGER, ticketKey);
        assertEq(_settle(ticketKey), 0);
        _dispute(LOGGER, ticketKey); // the same party may dispute again within the 72 hours
        _withdrawDispute(LOGGER, ticketKey);
        vm.warp(START + 72 hours);
        assertEq(_settle(ticketKey), 1);
    }

    function test_C4_3_millVoidsAtAnyTimeBeforeSettlement() public {
        bytes32 recorded = _record("1");
        bytes32 disputed = _record("2");
        bytes32 late = _record("3");
        _dispute(LOGGER, disputed);

        _as(MILL);
        vm.expectEmit(address(settlement));
        emit ITicketSettlement.TicketVoided(recorded, 4);
        settlement.voidTicket(recorded, 4);
        _void(disputed);
        skip(30 days);
        _void(late);

        _assertStatus(recorded, ITicketSettlement.TicketStatus.Void);
        _assertStatus(disputed, ITicketSettlement.TicketStatus.Void);
        _assertStatus(late, ITicketSettlement.TicketStatus.Void);
        assertEq(settlement.ticketOf(recorded).voidReason, 4);
        assertEq(settlement.committedOf(MILL), 0);
        _assertParticulars(recorded);
    }

    function test_C4_3_onlyTheMillVoids() public {
        bytes32 ticketKey = _record("1");
        uint32[4] memory others = [LANDOWNER, LOGGER, OTHER_MILL, OPERATOR];
        for (uint256 i = 0; i < others.length; ++i) {
            _as(others[i]);
            vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotTheMill.selector, ticketKey, others[i]));
            settlement.voidTicket(ticketKey, 1);
        }
    }

    function test_C4_3_voidTicketTakesNoFurtherAction() public {
        bytes32 ticketKey = _record("1");
        _dispute(LOGGER, ticketKey);
        _void(ticketKey);
        _fund(MILL, CHARGE);
        _refuseAllActions(ticketKey, ITicketSettlement.TicketStatus.Void);
        skip(72 hours);
        assertEq(_settle(ticketKey), 0);
    }

    function test_C4_4_aVoidTicketIsReplacedOnce() public {
        bytes32 original = _record("1");
        bytes memory refusal = abi.encodeWithSelector(TicketSettlement.CannotReplace.selector, original);

        // Not void yet.
        _refuseReplacement(AGREEMENT, "1-R1", "1", refusal);
        _void(original);
        // On another agreement of the same mill.
        _refuseReplacement(NO_FORESTER, "1-R1", "1", refusal);
        // Never recorded, or recorded by another mill.
        _refuseReplacement(
            AGREEMENT, "9-R1", "9", abi.encodeWithSelector(TicketSettlement.CannotReplace.selector, _key(MILL, "9"))
        );

        skip(100 hours);
        bytes32 replacement = _replace(AGREEMENT, "1-R1", "1");
        assertEq(settlement.ticketOf(original).replacedBy, bytes32("1-R1"));
        assertEq(settlement.ticketOf(replacement).replaces, bytes32("1"));
        // It has its own 72 hours.
        assertEq(settlement.ticketOf(replacement).reviewEndsAt, START + 172 hours);
        _dispute(LOGGER, replacement);

        _refuseReplacement(AGREEMENT, "1-R2", "1", refusal);
        // The replacement is a ticket like any other: void it and it may be replaced in turn.
        _void(replacement);
        _replace(AGREEMENT, "1-R2", "1-R1");
    }

    function test_C4_5_settledTicketIsFinal() public {
        bytes32 ticketKey = _record("1");
        _fund(MILL, 2 * CHARGE);
        skip(72 hours);
        assertEq(_settle(ticketKey), 1);
        _refuseAllActions(ticketKey, ITicketSettlement.TicketStatus.Settled);
        assertEq(_settle(ticketKey), 0);
        assertEq(settlement.depositOf(MILL), CHARGE);
        _refuseReplacement(
            AGREEMENT, "1-R1", "1", abi.encodeWithSelector(TicketSettlement.CannotReplace.selector, ticketKey)
        );
    }

    // ---- C5 Deposits and settlement

    function test_C5_1_onlyAMillPaysIn() public {
        _as(LOGGER);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.WrongKind.selector, LOGGER, IMemberRegistry.Kind.Mill));
        settlement.payDeposit(DOLLAR);
        _as(MILL);
        vm.expectRevert(TicketSettlement.ZeroAmount.selector);
        settlement.payDeposit(0);

        address main = _main(MILL);
        dollar.mint(main, DOLLAR);
        vm.startPrank(main);
        dollar.approve(address(settlement), DOLLAR);
        vm.expectEmit(address(settlement));
        emit TicketSettlement.DepositPaid(MILL, main, DOLLAR);
        settlement.payDeposit(DOLLAR);
        vm.stopPrank();
        assertEq(settlement.depositOf(MILL), DOLLAR);
        assertEq(settlement.depositOf(OTHER_MILL), 0);
        assertEq(dollar.balanceOf(address(settlement)), DOLLAR);
    }

    function test_C5_1_millTakesBackOnlyWhatIsNotCommitted() public {
        _record("1");
        _fund(MILL, CHARGE + 5 * DOLLAR);
        assertEq(settlement.withdrawableDepositOf(MILL), 5 * DOLLAR);

        _as(MILL);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.ExceedsAvailable.selector, 5 * DOLLAR + 1, 5 * DOLLAR));
        settlement.withdrawDeposit(5 * DOLLAR + 1);
        _as(MILL);
        vm.expectRevert(TicketSettlement.ZeroAmount.selector);
        settlement.withdrawDeposit(0);

        address main = _main(MILL);
        vm.prank(main);
        vm.expectEmit(address(settlement));
        emit TicketSettlement.DepositWithdrawn(MILL, main, 5 * DOLLAR);
        settlement.withdrawDeposit(5 * DOLLAR);
        assertEq(dollar.balanceOf(main), 5 * DOLLAR);
        assertEq(settlement.depositOf(MILL), CHARGE);
        assertEq(settlement.withdrawableDepositOf(MILL), 0);
    }

    function test_C5_2_passesOverWhatCannotBeSettled() public {
        bytes32 early;
        bytes32[] memory ticketKeys = new bytes32[](8);
        ticketKeys[0] = _key(MILL, "never recorded");
        ticketKeys[1] = _record("disputed");
        ticketKeys[2] = _record("void");
        ticketKeys[3] = _record("good");
        ticketKeys[4] = ticketKeys[3]; // the same ticket twice
        ticketKeys[5] = _recordForOtherMill("no deposit");
        ticketKeys[7] = _record("also good");
        _dispute(FORESTER, ticketKeys[1]);
        _void(ticketKeys[2]);
        skip(72 hours);
        early = _record("early");
        ticketKeys[6] = early;
        _fund(MILL, 10 * CHARGE);

        vm.prank(makeAddr("anyone"));
        vm.expectEmit(address(settlement));
        emit ITicketSettlement.TicketSettled(ticketKeys[3], AGREEMENT, TO_LANDOWNER, TO_LOGGER, TO_FORESTER);
        assertEq(settlement.settle(ticketKeys), 2);

        _assertStatus(ticketKeys[1], ITicketSettlement.TicketStatus.Disputed);
        _assertStatus(ticketKeys[2], ITicketSettlement.TicketStatus.Void);
        _assertStatus(ticketKeys[3], ITicketSettlement.TicketStatus.Settled);
        _assertStatus(ticketKeys[5], ITicketSettlement.TicketStatus.Recorded);
        _assertStatus(early, ITicketSettlement.TicketStatus.Recorded);
        _assertStatus(ticketKeys[7], ITicketSettlement.TicketStatus.Settled);
        assertEq(settlement.depositOf(MILL), 8 * CHARGE);
        assertEq(settlement.settle(new bytes32[](0)), 0);
    }

    function test_C5_3_inFullOrNotAtAll() public {
        bytes32 large = _record("1");
        ITicketSettlement.TicketInput memory ticket = _ticket(AGREEMENT, "2");
        ticket.grossLb = ticket.tareLb + ticket.deductLb + 2_000; // one ton
        bytes32 small = _send(ticket);
        _fund(MILL, CHARGE - 1);
        skip(72 hours);

        assertEq(_settle(large), 0);
        _assertStatus(large, ITicketSettlement.TicketStatus.Recorded);
        assertEq(settlement.depositOf(MILL), CHARGE - 1);
        assertEq(settlement.creditOf(LOGGER), 0);

        // A smaller one behind it is not held up, and the first settles when the deposit is made good.
        assertEq(_settle(small), 1);
        assertEq(_settle(large), 0);
        _fund(MILL, 3_915 * CENT + 1);
        assertEq(_settle(large), 1);
        assertEq(settlement.depositOf(MILL), 0);
    }

    function test_C5_3_oneMillsDepositNeverPaysForAnother() public {
        bytes32 ticketKey = _record("1");
        _fund(OTHER_MILL, 10 * CHARGE);
        skip(72 hours);
        assertEq(_settle(ticketKey), 0);
        assertEq(settlement.depositOf(OTHER_MILL), 10 * CHARGE);
    }

    function test_C5_4_membersDrawInPartOrInFull() public {
        bytes32 ticketKey = _record("1");
        _fund(MILL, CHARGE);
        skip(72 hours);
        _settle(ticketKey);

        address main = _main(LOGGER);
        vm.startPrank(main);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.ExceedsAvailable.selector, TO_LOGGER + 1, TO_LOGGER));
        settlement.withdrawCredit(TO_LOGGER + 1);
        vm.expectRevert(TicketSettlement.ZeroAmount.selector);
        settlement.withdrawCredit(0);
        vm.expectEmit(address(settlement));
        emit TicketSettlement.CreditWithdrawn(LOGGER, main, DOLLAR);
        settlement.withdrawCredit(DOLLAR);
        assertEq(settlement.creditOf(LOGGER), TO_LOGGER - DOLLAR);
        settlement.withdrawCredit(TO_LOGGER - DOLLAR);
        vm.stopPrank();
        assertEq(dollar.balanceOf(main), TO_LOGGER);
        assertEq(settlement.creditOf(LOGGER), 0);
        assertEq(settlement.creditOf(LANDOWNER), TO_LANDOWNER);
    }

    function test_C5_tokenThatReportsFailureMovesNothing() public {
        bytes32 ticketKey = _record("1");
        _fund(MILL, CHARGE + DOLLAR);
        skip(72 hours);
        _settle(ticketKey);
        dollar.setReportsFailure(true);

        _as(LOGGER);
        vm.expectRevert(TicketSettlement.TransferFailed.selector);
        settlement.withdrawCredit(DOLLAR);
        _as(MILL);
        vm.expectRevert(TicketSettlement.TransferFailed.selector);
        settlement.withdrawDeposit(DOLLAR);
        address main = _main(MILL);
        vm.prank(main);
        dollar.approve(address(settlement), DOLLAR);
        vm.prank(main);
        vm.expectRevert(TicketSettlement.TransferFailed.selector);
        settlement.payDeposit(DOLLAR);
        assertEq(settlement.creditOf(LOGGER), TO_LOGGER);
        assertEq(settlement.depositOf(MILL), DOLLAR);
    }

    function test_C5_2_hundredTicketsFitInABlock() public {
        bytes32[] memory ticketKeys = new bytes32[](100);
        for (uint256 i = 0; i < ticketKeys.length; ++i) {
            ticketKeys[i] = _record(bytes32(i + 1));
        }
        _fund(MILL, 100 * CHARGE);
        skip(72 hours);
        uint256 gasBefore = gasleft();
        assertEq(settlement.settle(ticketKeys), 100);
        assertLt(gasBefore - gasleft(), 15_000_000); // half of blockGasLimit in network_uat.json
    }

    // ---- C6 Amounts

    function test_C6_exampleInTheSchedule() public {
        TicketSettlement.Ticket memory ticket = settlement.ticketOf(_record("1"));
        assertEq(ticket.toLandowner, TO_LANDOWNER);
        assertEq(ticket.toLogger, TO_LOGGER);
        assertEq(ticket.toForester, TO_FORESTER);
        assertEq(settlement.committedOf(MILL), CHARGE);
    }

    function test_C6_1_halfACentGoesUp() public {
        // 1,000 lb at $0.01 a ton is exactly half a cent. 999 lb is just under.
        TicketSettlement.ProductRate[] memory rates = new TicketSettlement.ProductRate[](1);
        rates[0] = _rate(PPW, CENT, CENT);
        _as(OPERATOR);
        settlement.openAgreement(_terms("NEW", MILL, 0, 0), rates);
        _acceptAll("NEW", MILL);

        ITicketSettlement.TicketInput memory ticket = _ticket("NEW", "half");
        ticket.product = PPW;
        ticket.grossLb = 1_000;
        ticket.tareLb = 0;
        ticket.deductLb = 0;
        TicketSettlement.Ticket memory half = settlement.ticketOf(_send(ticket));
        assertEq(half.toLandowner, CENT);
        assertEq(half.toLogger, CENT);

        ticket.ticketNo = "under";
        ticket.grossLb = 999;
        TicketSettlement.Ticket memory under = settlement.ticketOf(_send(ticket));
        assertEq(under.toLandowner, 0);
        assertEq(under.toLogger, 0);
    }

    function test_C6_2_noForesterNoFee() public {
        bytes32 ticketKey = _send(_ticket(NO_FORESTER, "1"));
        _fund(MILL, CHARGE);
        skip(72 hours);
        _settle(ticketKey);
        assertEq(settlement.creditOf(LANDOWNER), TO_LANDOWNER + TO_FORESTER);
        assertEq(settlement.creditOf(LOGGER), TO_LOGGER);
        assertEq(settlement.creditOf(FORESTER), 0);
        assertEq(settlement.creditOf(0), 0);
    }

    function testFuzz_C6_amounts(uint32 netLb, uint256 stumpageCents, uint256 haulCents, uint16 feeBps) public {
        netLb = uint32(bound(netLb, 1, 200_000));
        uint256 stumpageRate = bound(stumpageCents, 0, 100_000) * CENT;
        uint256 haulRate = bound(haulCents, 0, 100_000) * CENT;
        feeBps = uint16(bound(feeBps, 0, 1_500));
        TicketSettlement.ProductRate[] memory rates = new TicketSettlement.ProductRate[](1);
        rates[0] = _rate(PPW, stumpageRate, haulRate);
        _as(OPERATOR);
        settlement.openAgreement(_terms("NEW", MILL, FORESTER, feeBps), rates);
        _acceptAll("NEW", MILL);

        ITicketSettlement.TicketInput memory input = _ticket("NEW", "1");
        input.product = PPW;
        input.grossLb = netLb + 30_000;
        input.tareLb = 29_000;
        input.deductLb = 1_000;
        TicketSettlement.Ticket memory ticket = settlement.ticketOf(_send(input));

        uint256 stumpage = ticket.toLandowner + ticket.toForester;
        _assertHalfUp(stumpage, stumpageRate * netLb, 2_000);
        _assertHalfUp(ticket.toLogger, haulRate * netLb, 2_000);
        _assertHalfUp(ticket.toForester, stumpage * feeBps, 10_000);
        assertEq(settlement.committedOf(MILL), stumpage + ticket.toLogger);
    }

    // ---- C7 Permanence

    function test_C7_1_disputesStayOnRecord() public {
        bytes32 ticketKey = _record("1");
        _dispute(LOGGER, ticketKey);
        skip(1 hours);
        _withdrawDispute(LOGGER, ticketKey);
        skip(1 hours);
        _as(LOGGER);
        settlement.disputeTicket(ticketKey, 5);

        TicketSettlement.Dispute[] memory disputes = settlement.disputesOf(ticketKey);
        assertEq(disputes.length, 2);
        assertEq(disputes[0].memberNo, LOGGER);
        assertEq(disputes[0].reason, 1);
        assertEq(disputes[0].raisedAt, START);
        assertEq(disputes[0].withdrawnAt, START + 1 hours);
        assertEq(disputes[1].reason, 5);
        assertEq(disputes[1].raisedAt, START + 2 hours);
        assertEq(disputes[1].withdrawnAt, 0);
    }

    function test_C7_2_operatorCannotTouchTicketsOrMoney() public {
        bytes32 ticketKey = _record("1");
        _fund(MILL, 2 * CHARGE);
        address operator = _main(OPERATOR);
        ITicketSettlement.TicketInput memory ticket = _ticket(AGREEMENT, "2");
        bytes32[] memory ticketKeys = new bytes32[](1);
        ticketKeys[0] = ticketKey;

        vm.startPrank(operator);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotTheScaleKey.selector, MILL, operator));
        settlement.recordTicket(ticket);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.NotTheMill.selector, ticketKey, OPERATOR));
        settlement.voidTicket(ticketKey, 1);
        assertEq(settlement.settle(ticketKeys), 0);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.ExceedsAvailable.selector, 1, 0));
        settlement.withdrawDeposit(1);
        vm.expectRevert(abi.encodeWithSelector(TicketSettlement.ExceedsAvailable.selector, 1, 0));
        settlement.withdrawCredit(1);
        vm.stopPrank();
    }

    // ---- Helpers

    function _recordForOtherMill(bytes32 ticketNo) private returns (bytes32) {
        vm.prank(_scaleKey(OTHER_MILL));
        return settlement.recordTicket(_ticket(OTHER_AGREEMENT, ticketNo));
    }

    function _refuseTerms(TicketSettlement.AgreementTerms memory terms, bytes memory refusal) private {
        _as(OPERATOR);
        vm.expectRevert(refusal);
        settlement.openAgreement(terms, _rates());
    }

    function _refuseKind(TicketSettlement.AgreementTerms memory terms, uint32 memberNo, IMemberRegistry.Kind kind)
        private
    {
        _refuseTerms(terms, abi.encodeWithSelector(TicketSettlement.WrongKind.selector, memberNo, kind));
    }

    function _refuseRates(TicketSettlement.ProductRate[] memory rates, bytes memory refusal) private {
        _as(OPERATOR);
        vm.expectRevert(refusal);
        settlement.openAgreement(_terms("NEW", MILL, FORESTER, 800), rates);
    }

    function _refuseTicket(ITicketSettlement.TicketInput memory ticket, bytes memory refusal) private {
        vm.prank(registry.scaleKeyOf(MILL));
        vm.expectRevert(refusal);
        settlement.recordTicket(ticket);
    }

    function _refuseReplacement(bytes32 agreementNo, bytes32 ticketNo, bytes32 replaces, bytes memory refusal) private {
        ITicketSettlement.TicketInput memory ticket = _ticket(agreementNo, ticketNo);
        ticket.replaces = replaces;
        _refuseTicket(ticket, refusal);
    }

    function _refuseAllActions(bytes32 ticketKey, ITicketSettlement.TicketStatus status) private {
        bytes memory refusal = abi.encodeWithSelector(TicketSettlement.TicketNotOpen.selector, ticketKey, status);
        _as(LOGGER);
        vm.expectRevert(refusal);
        settlement.disputeTicket(ticketKey, 1);
        _as(LOGGER);
        vm.expectRevert(refusal);
        settlement.withdrawDispute(ticketKey);
        _as(MILL);
        vm.expectRevert(refusal);
        settlement.voidTicket(ticketKey, 1);
    }

    /// What `_ticket` gave, as it stands on the ledger.
    function _assertParticulars(bytes32 ticketKey) private view {
        TicketSettlement.Ticket memory ticket = settlement.ticketOf(ticketKey);
        assertEq(ticket.agreementNo, AGREEMENT);
        assertEq(_key(ticket.millNo, ticket.ticketNo), ticketKey);
        assertEq(ticket.imageHash, IMAGE);
        assertEq(ticket.product, PCNS);
        assertEq(ticket.grossLb, 80_000);
        assertEq(ticket.tareLb, 27_360);
        assertEq(ticket.deductLb, 300);
        assertEq(ticket.scaledAt, START - 300);
        assertEq(ticket.recordedAt, START);
        assertEq(ticket.reviewEndsAt, START + 72 hours);
        assertEq(ticket.toLandowner + ticket.toLogger + ticket.toForester, CHARGE);
    }

    /// `amount` is in whole cents, at most half a cent over `numerator / denominator` and less than half a cent under.
    function _assertHalfUp(uint256 amount, uint256 numerator, uint256 denominator) private pure {
        assertEq(amount % CENT, 0);
        assertLe(amount * denominator, numerator + CENT / 2 * denominator);
        assertLt(numerator, (amount + CENT / 2) * denominator);
    }
}

// ---------------------------------------------------------------------------------------------------------- Invariants

/// Calls the contract at random as each of its users would.
contract SettlementHandler is SettlementFixture {
    bytes32[] public ticketKeys;
    uint256 public paidIn;
    uint256 public takenOut;
    uint256 public settledTickets;
    uint256 private _clock = START;

    constructor() {
        vm.warp(_clock);
        _deploy();
        _openAll();
    }

    /// The time is kept here because a warp does not carry over from one call of a run to the next.
    modifier atClock() {
        vm.warp(_clock);
        _;
    }

    function contractUnderTest() external view returns (TicketSettlement) {
        return settlement;
    }

    function token() external view returns (MockDollar) {
        return dollar;
    }

    function ticketCount() external view returns (uint256) {
        return ticketKeys.length;
    }

    function passTime(uint256 time) external {
        _clock += bound(time, 1 minutes, 40 hours);
        vm.warp(_clock);
    }

    function recordLoad(uint256 netLb, uint256 feeSeed) external atClock {
        bool withForester = feeSeed % 2 == 0;
        ITicketSettlement.TicketInput memory ticket =
            _ticket(withForester ? AGREEMENT : NO_FORESTER, bytes32(ticketKeys.length + 1));
        ticket.tareLb = 28_000;
        ticket.deductLb = 0;
        ticket.grossLb = uint32(28_000 + bound(netLb, 1, 60_000));
        ticketKeys.push(_send(ticket));
    }

    function pay(uint256 amount) external atClock {
        amount = bound(amount, 1, 3_000 * DOLLAR);
        _fund(MILL, amount);
        paidIn += amount;
    }

    function takeBack(uint256 amount) external atClock {
        uint256 available = settlement.withdrawableDepositOf(MILL);
        if (available == 0) return;
        amount = bound(amount, 1, available);
        _as(MILL);
        settlement.withdrawDeposit(amount);
        takenOut += amount;
    }

    function draw(uint256 memberSeed, uint256 amount) external atClock {
        uint32 memberNo = _party(memberSeed);
        uint256 available = settlement.creditOf(memberNo);
        if (available == 0) return;
        amount = bound(amount, 1, available);
        _as(memberNo);
        settlement.withdrawCredit(amount);
        takenOut += amount;
    }

    function raiseDispute(uint256 ticketSeed, uint256 memberSeed) external atClock {
        if (ticketKeys.length == 0) return;
        uint32 memberNo = _party(memberSeed);
        _as(memberNo);
        try settlement.disputeTicket(ticketKeys[ticketSeed % ticketKeys.length], 1) {} catch {}
    }

    function dropDispute(uint256 ticketSeed, uint256 memberSeed) external atClock {
        if (ticketKeys.length == 0) return;
        uint32 memberNo = _party(memberSeed);
        _as(memberNo);
        try settlement.withdrawDispute(ticketKeys[ticketSeed % ticketKeys.length]) {} catch {}
    }

    function voidLoad(uint256 ticketSeed) external atClock {
        if (ticketKeys.length == 0) return;
        _as(MILL);
        try settlement.voidTicket(ticketKeys[ticketSeed % ticketKeys.length], 1) {} catch {}
    }

    function settleAll() external atClock {
        settledTickets += settlement.settle(ticketKeys);
    }

    function _party(uint256 seed) private pure returns (uint32) {
        uint32[3] memory parties = [LANDOWNER, LOGGER, FORESTER];
        return parties[seed % 3];
    }
}

contract TicketSettlementInvariantTest is Test {
    SettlementHandler private handler;
    TicketSettlement private settlement;
    MockDollar private dollar;

    function setUp() public {
        handler = new SettlementHandler();
        settlement = handler.contractUnderTest();
        dollar = handler.token();
        bytes4[] memory selectors = new bytes4[](9);
        selectors[0] = SettlementHandler.passTime.selector;
        selectors[1] = SettlementHandler.recordLoad.selector;
        selectors[2] = SettlementHandler.pay.selector;
        selectors[3] = SettlementHandler.takeBack.selector;
        selectors[4] = SettlementHandler.draw.selector;
        selectors[5] = SettlementHandler.raiseDispute.selector;
        selectors[6] = SettlementHandler.dropDispute.selector;
        selectors[7] = SettlementHandler.voidLoad.selector;
        selectors[8] = SettlementHandler.settleAll.selector;
        targetSelector(FuzzSelector({addr: address(handler), selectors: selectors}));
        targetContract(address(handler));
    }

    /// The contract holds exactly what it owes: the deposits and the credits.
    function invariant_balanceCoversWhatIsOwed() public view {
        uint256 owed = settlement.depositOf(1104) + settlement.creditOf(2031) + settlement.creditOf(3007)
            + settlement.creditOf(4002);
        assertEq(dollar.balanceOf(address(settlement)), owed);
        assertEq(handler.paidIn() - handler.takenOut(), owed);
    }

    /// What is committed is the charges of the tickets still open, and what may be taken back never reaches into it.
    function invariant_committedIsTheOpenTickets() public view {
        uint256 open = 0;
        for (uint256 i = 0; i < handler.ticketCount(); ++i) {
            TicketSettlement.Ticket memory ticket = settlement.ticketOf(handler.ticketKeys(i));
            if (
                ticket.status == ITicketSettlement.TicketStatus.Recorded
                    || ticket.status == ITicketSettlement.TicketStatus.Disputed
            ) open += ticket.toLandowner + ticket.toLogger + ticket.toForester;
        }
        assertEq(settlement.committedOf(1104), open);
        uint256 free = settlement.withdrawableDepositOf(1104);
        if (free != 0) assertEq(free + open, settlement.depositOf(1104));
    }
}

// --------------------------------------------------------------------------------------------------- Replay of week 40

/// Runs the two week 40 files against the agreements, rates and addresses in the register, each entry at the second it
/// shows, then makes one settlement run over every ticket at 06:00 Central on Thursday, 8 October 2026.
/// @dev Files in test/fixtures:
///      - week40_tickets.csv and week40_actions.csv, as received.
///      - register_members.csv, register_agreements.csv and register_rates.csv, the sheets of agreement_register.xlsx.
///      - week40_expected_tickets.csv and week40_expected_balances.csv, worked out from the text of the Schedule
///        outside this contract. week40_replay.xlsx shows the same figures.
contract Week40ReplayTest is Test {
    uint32 private constant OPERATOR = 1000;
    uint256 private constant CENT = 10_000;

    struct Files {
        string[][] members;
        string[][] agreements;
        string[][] rates;
        string[][] tickets;
        string[][] actions;
    }

    // One thing to do: entry `row` of one of the lists, at time `at`.
    struct Step {
        uint256 at;
        uint256 what;
        uint256 row;
    }

    uint256 private constant OPEN = 0;
    uint256 private constant ACCEPT_MILL = 1;
    uint256 private constant ACCEPT_LANDOWNER = 2;
    uint256 private constant ACCEPT_LOGGER = 3;
    uint256 private constant CLOSE = 4;
    uint256 private constant TICKET = 5;
    uint256 private constant ACTION = 6;

    /// An entry in one of the files is not what this test can read.
    error BadFixture(string value);

    MockRegistry private registry;
    MockDollar private dollar;
    TicketSettlement private settlement;

    function setUp() public {
        registry = new MockRegistry();
        dollar = new MockDollar();
        registry.add(OPERATOR, IMemberRegistry.Kind.Operator, makeAddr("operator until loaded"), address(0));
        settlement = new TicketSettlement(registry, dollar, OPERATOR);
    }

    function test_week40_matchesTheSchedule() public {
        Files memory files = Files({
            members: _read("register_members.csv"),
            agreements: _read("register_agreements.csv"),
            rates: _read("register_rates.csv"),
            tickets: _read("week40_tickets.csv"),
            actions: _read("week40_actions.csv")
        });
        assertEq(files.tickets.length, 66);
        assertEq(files.actions.length, 15);

        _loadMembers(files.members);
        Step[] memory steps = _timeline(files);
        for (uint256 i = 0; i < steps.length; ++i) {
            vm.warp(steps[i].at);
            _do(files, steps[i]);
        }

        bytes32[] memory ticketKeys = new bytes32[](files.tickets.length);
        for (uint256 i = 0; i < ticketKeys.length; ++i) {
            ticketKeys[i] = _key(files.tickets[i][2], files.tickets[i][3]);
        }
        vm.warp(_time("2026-10-08T06:00:00-05:00"));
        vm.prank(makeAddr("portal nightly job"));
        assertEq(settlement.settle(ticketKeys), 56);

        _checkTickets(_read("week40_expected_tickets.csv"));
        _checkBalances(_read("week40_expected_balances.csv"));
    }

    // ---- The week

    function _loadMembers(string[][] memory members) private {
        for (uint256 i = 0; i < members.length; ++i) {
            uint32 memberNo = _number(members[i][0]);
            address main = vm.parseAddress(members[i][2]);
            if (memberNo == OPERATOR) {
                registry.setMain(memberNo, main);
            } else {
                registry.add(memberNo, _kind(members[i][1]), main, vm.parseAddress(members[i][3]));
            }
        }
    }

    /// Everything in the files that has a time, in order of time.
    function _timeline(Files memory files) private pure returns (Step[] memory steps) {
        Step[] memory found = new Step[](5 * files.agreements.length + files.tickets.length + files.actions.length);
        uint256 count = 0;
        for (uint256 i = 0; i < files.agreements.length; ++i) {
            for (uint256 what = OPEN; what <= CLOSE; ++what) {
                string memory at = files.agreements[i][6 + what];
                if (bytes(at).length != 0) count = _insert(found, count, Step({at: _time(at), what: what, row: i}));
            }
        }
        for (uint256 i = 0; i < files.tickets.length; ++i) {
            count = _insert(found, count, Step({at: _time(files.tickets[i][0]), what: TICKET, row: i}));
        }
        for (uint256 i = 0; i < files.actions.length; ++i) {
            count = _insert(found, count, Step({at: _time(files.actions[i][0]), what: ACTION, row: i}));
        }
        steps = new Step[](count);
        for (uint256 i = 0; i < count; ++i) {
            steps[i] = found[i];
        }
    }

    function _insert(Step[] memory steps, uint256 count, Step memory step) private pure returns (uint256) {
        uint256 place = count;
        while (place > 0 && steps[place - 1].at > step.at) {
            steps[place] = steps[place - 1];
            --place;
        }
        steps[place] = step;
        return count + 1;
    }

    function _do(Files memory files, Step memory step) private {
        if (step.what == TICKET) {
            _recordTicket(files.tickets[step.row]);
        } else if (step.what == ACTION) {
            _act(files.actions[step.row]);
        } else if (step.what == OPEN) {
            _openAgreement(files.agreements[step.row], files.rates);
        } else if (step.what == CLOSE) {
            vm.prank(registry.mainAddressOf(OPERATOR));
            settlement.closeAgreement(_text(files.agreements[step.row][0]));
        } else {
            // Columns 1, 2 and 3 are the mill, the landowner and the logger.
            vm.prank(registry.mainAddressOf(_number(files.agreements[step.row][step.what])));
            settlement.acceptAgreement(_text(files.agreements[step.row][0]));
        }
    }

    function _openAgreement(string[] memory row, string[][] memory rates) private {
        bytes32 agreementNo = _text(row[0]);
        uint256 count = 0;
        for (uint256 i = 0; i < rates.length; ++i) {
            if (_text(rates[i][0]) == agreementNo) ++count;
        }
        TicketSettlement.ProductRate[] memory own = new TicketSettlement.ProductRate[](count);
        for (uint256 i = rates.length; i > 0; --i) {
            string[] memory rate = rates[i - 1];
            if (_text(rate[0]) != agreementNo) continue;
            --count;
            own[count] = TicketSettlement.ProductRate({
                product: uint8(_number(rate[2])),
                stumpageRate: _money(rate[3]),
                cutAndHaulRate: _money(rate[4])
            });
        }
        TicketSettlement.AgreementTerms memory terms = TicketSettlement.AgreementTerms({
            agreementNo: agreementNo,
            millNo: _number(row[1]),
            landownerNo: _number(row[2]),
            loggerNo: _number(row[3]),
            foresterNo: _number(row[4]),
            foresterFeeBps: uint16(_number(row[5]) * 100)
        });
        vm.prank(registry.mainAddressOf(OPERATOR));
        settlement.openAgreement(terms, own);
    }

    function _recordTicket(string[] memory row) private {
        (uint32 millNo, bytes32 product) = (_number(row[2]), _text(row[5]));
        uint8 code = 5;
        if (product == "PPW") code = 1;
        else if (product == "PCNS") code = 2;
        else if (product == "PST") code = 3;
        else if (product == "HPW") code = 4;

        ITicketSettlement.TicketInput memory ticket = ITicketSettlement.TicketInput({
            agreementNo: _text(row[4]),
            ticketNo: _text(row[3]),
            product: code,
            grossLb: _number(row[7]),
            tareLb: _number(row[8]),
            deductLb: _number(row[9]),
            scaledAt: uint64(_time(row[1])),
            imageHash: vm.parseBytes32(row[10]),
            replaces: _text(row[11])
        });
        vm.prank(registry.scaleKeyOf(millNo));
        assertEq(settlement.recordTicket(ticket), _key(row[2], row[3]));
    }

    function _act(string[] memory row) private {
        address caller = registry.mainAddressOf(_number(row[1]));
        bytes32 action = _text(row[2]);
        if (action == "DEPOSIT") {
            uint256 amount = _money(row[6]);
            dollar.mint(caller, amount);
            vm.prank(caller);
            dollar.approve(address(settlement), amount);
            vm.prank(caller);
            settlement.payDeposit(amount);
            return;
        }
        bytes32 ticketKey = _key(row[3], row[4]);
        vm.prank(caller);
        if (action == "DISPUTE") settlement.disputeTicket(ticketKey, uint8(_number(row[5])));
        else if (action == "WITHDRAW_DISPUTE") settlement.withdrawDispute(ticketKey);
        else if (action == "VOID") settlement.voidTicket(ticketKey, uint8(_number(row[5])));
        else revert BadFixture(row[2]);
    }

    // ---- What it should have come to

    function _checkTickets(string[][] memory expected) private view {
        assertEq(expected.length, 66);
        for (uint256 i = 0; i < expected.length; ++i) {
            string[] memory row = expected[i];
            TicketSettlement.Ticket memory ticket = settlement.ticketOf(_key(row[0], row[1]));
            assertEq(uint256(ticket.status), uint256(_status(row[2])), row[1]);
            assertEq(ticket.toLandowner + ticket.toLogger + ticket.toForester, _money(row[3]), row[1]);
            assertEq(ticket.toLandowner, _money(row[4]), row[1]);
            assertEq(ticket.toLogger, _money(row[5]), row[1]);
            assertEq(ticket.toForester, _money(row[6]), row[1]);
        }
    }

    function _checkBalances(string[][] memory expected) private view {
        assertEq(expected.length, 10);
        uint256 owed = 0;
        for (uint256 i = 0; i < expected.length; ++i) {
            string[] memory row = expected[i];
            uint32 memberNo = _number(row[0]);
            assertEq(settlement.depositOf(memberNo), _money(row[1]), row[0]);
            assertEq(settlement.committedOf(memberNo), _money(row[2]), row[0]);
            assertEq(settlement.withdrawableDepositOf(memberNo), _money(row[3]), row[0]);
            assertEq(settlement.creditOf(memberNo), _money(row[4]), row[0]);
            owed += settlement.depositOf(memberNo) + settlement.creditOf(memberNo);
        }
        assertEq(dollar.balanceOf(address(settlement)), owed);
        assertEq(owed, 65_000 * 100 * CENT);
    }

    // ---- Reading the files

    /// Rows of a file, without the heading. A comma inside quotes is taken for a separator, which touches only the
    /// remarks at the end of a line.
    function _read(string memory name) private view returns (string[][] memory rows) {
        string[] memory lines = vm.split(vm.trim(vm.readFile(string.concat("test/fixtures/", name))), "\n");
        rows = new string[][](lines.length - 1);
        for (uint256 i = 0; i < rows.length; ++i) {
            rows[i] = vm.split(vm.trim(lines[i + 1]), ",");
        }
    }

    function _key(string memory millNo, string memory ticketNo) private pure returns (bytes32) {
        return keccak256(abi.encode(_number(millNo), _text(ticketNo)));
    }

    function _kind(string memory name) private pure returns (IMemberRegistry.Kind) {
        bytes32 kind = _text(name);
        if (kind == "Mill") return IMemberRegistry.Kind.Mill;
        if (kind == "Landowner") return IMemberRegistry.Kind.Landowner;
        if (kind == "Logger") return IMemberRegistry.Kind.Logger;
        if (kind == "Forester") return IMemberRegistry.Kind.Forester;
        revert BadFixture(name);
    }

    function _status(string memory name) private pure returns (ITicketSettlement.TicketStatus) {
        bytes32 status = _text(name);
        if (status == "Recorded") return ITicketSettlement.TicketStatus.Recorded;
        if (status == "Disputed") return ITicketSettlement.TicketStatus.Disputed;
        if (status == "Settled") return ITicketSettlement.TicketStatus.Settled;
        if (status == "Void") return ITicketSettlement.TicketStatus.Void;
        revert BadFixture(name);
    }

    function _text(string memory value) private pure returns (bytes32) {
        if (bytes(value).length > 32) revert BadFixture(value);
        return bytes32(bytes(value));
    }

    function _number(string memory value) private pure returns (uint32) {
        return uint32(_digits(bytes(value), 0, bytes(value).length));
    }

    /// Dollars with two decimals, in settlement dollar units.
    function _money(string memory value) private pure returns (uint256) {
        bytes memory text = bytes(value);
        uint256 point = text.length - 3;
        if (text[point] != ".") revert BadFixture(value);
        return (_digits(text, 0, point) * 100 + _digits(text, point + 1, text.length)) * CENT;
    }

    /// Unix time of a stamp like 2026-09-28T05:40:00-05:00. Only offsets west of Greenwich occur.
    function _time(string memory value) private pure returns (uint256) {
        bytes memory text = bytes(value);
        if (text.length != 25 || text[19] != "-") revert BadFixture(value);
        uint256 year = _digits(text, 0, 4);
        uint256 month = _digits(text, 5, 7);
        if (month < 3) {
            year -= 1;
            month += 12;
        }
        uint256 day = 365 * year + year / 4 - year / 100 + year / 400 + (153 * (month - 3) + 2) / 5
            + _digits(text, 8, 10) - 719_469;
        return day * 1 days + (_digits(text, 11, 13) + _digits(text, 20, 22)) * 1 hours
            + (_digits(text, 14, 16) + _digits(text, 23, 25)) * 1 minutes + _digits(text, 17, 19);
    }

    function _digits(bytes memory text, uint256 from, uint256 to) private pure returns (uint256 value) {
        for (uint256 i = from; i < to; ++i) {
            uint8 digit = uint8(text[i]) - 48;
            if (digit > 9) revert BadFixture(string(text));
            value = value * 10 + digit;
        }
    }
}
