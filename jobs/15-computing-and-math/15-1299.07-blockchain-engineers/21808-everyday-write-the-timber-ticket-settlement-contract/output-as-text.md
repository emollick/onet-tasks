# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## script/DeployTicketSettlement.s.sol

[Open the file](output/script/DeployTicketSettlement.s.sol) · SOL file, 8 KB

```
// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

import {Script, console2} from "forge-std/Script.sol";
import {VmSafe} from "forge-std/Vm.sol";
import {IMemberRegistry, ISettlementDollar} from "../src/interfaces/INetworkContracts.sol";
import {TicketSettlement} from "../src/TicketSettlement.sol";

// Deploys TicketSettlement to UAT. Run from the root of the repository, in this order:
//
//   RPC=$(jq -r .rpcUrl config/network_uat.json)
//
//   1. Rehearse. Sends nothing and writes nothing.
//      forge script script/DeployTicketSettlement.s.sol --rpc-url $RPC --legacy --with-gas-price 0
//
//   2. Deploy. Asks for the password of the keystore account.
//      forge script script/DeployTicketSettlement.s.sol --rpc-url $RPC --legacy --with-gas-price 0 \
//          --account uat-deployer --broadcast
//
//   3. Record. Sends nothing. Checks the contract on the chain and writes deployments/uat/TicketSettlement.json.
//      forge script script/DeployTicketSettlement.s.sol --rpc-url $RPC --sig "record()"
//
// Step 3 is separate because Foundry runs a script through before it sends anything. Whatever step 2 wrote about the
// block or the code would describe the rehearsal, not the chain. Step 2 leaves the address for step 3 in
// deployments/uat/TicketSettlement.pending.json, and step 3 removes that file.
//
// To check the code, a member builds src/TicketSettlement.sol with the settings in foundry.toml and takes the
// keccak256 of the runtime code. The compiler ends that code with a digest of its inputs, remappings included, which
// may differ in a build made with bare solc. `runtimeCodeHashWithoutMetadata` leaves that ending out.

/// @title UAT deployment of TicketSettlement
contract DeployTicketSettlement is Script {
    string private constant ENV = "uat";
    string private constant FOLDER = "deployments/uat";

    struct Config {
        uint256 chainId;
        address registry;
        address settlementDollar;
        uint32 operatorNo;
        address operatorMain;
        address deployer;
    }

    /// @notice The node is on another chain than the config.
    error WrongChain(uint256 expected, uint256 actual);
    /// @notice There is no contract at this address.
    error NoCode(string name, address at);
    /// @notice The registry and the config do not agree on the Operator.
    error OperatorMismatch(uint32 operatorNo, address inConfig, address inRegistry);
    /// @notice What the contract says about itself is not what is in the config.
    error WiringMismatch(string name);
    /// @notice The code on the chain was not built from this source with these settings.
    error CodeMismatch(address at);
    /// @notice A deployment is already on record. Move the file away if a second one is really wanted.
    error AlreadyRecorded(string path);

    /// @notice Steps 1 and 2: checks the network, deploys, and checks the wiring.
    function run() external {
        if (vm.exists(_recordPath())) revert AlreadyRecorded(_recordPath());
        Config memory config = _readConfig();
        _checkNetwork(config);

        vm.startBroadcast(config.deployer);
        TicketSettlement settlement = new TicketSettlement(
            IMemberRegistry(config.registry), ISettlementDollar(config.settlementDollar), config.operatorNo
        );
        vm.stopBroadcast();
        _checkWiring(settlement, config);

        if (vm.isContext(VmSafe.ForgeContext.ScriptBroadcast)) {
            vm.createDir(FOLDER, true);
            vm.writeJson(vm.serializeAddress("pending", "address", address(settlement)), _pendingPath());
            console2.log("Sending. Now run step 3 for", address(settlement));
        } else {
            console2.log("Rehearsal only. Would deploy to", address(settlement));
        }
    }

    /// @notice Step 3: checks the contract on the chain and writes its deployment record.
    function record() external {
        Config memory config = _readConfig();
        _checkNetwork(config);
        address at = vm.parseJsonAddress(vm.readFile(_pendingPath()), ".address");
        _requireCode("TicketSettlement", at);
        TicketSettlement settlement = TicketSettlement(at);
        _checkWiring(settlement, config);
        if (keccak256(at.code) != keccak256(type(TicketSettlement).runtimeCode)) revert CodeMismatch(at);

        vm.serializeAddress("arguments", "registry_", config.registry);
        vm.serializeAddress("arguments", "settlementDollar_", config.settlementDollar);
        string memory arguments = vm.serializeUint("arguments", "operatorNo_", config.operatorNo);

        vm.serializeAddress("record", "address", at);
        vm.serializeUint("record", "chainId", block.chainid);
        vm.serializeUint("record", "blockNumber", settlement.deployedAtBlock());
        vm.serializeString("record", "constructorArguments", arguments);
        vm.serializeBytes32("record", "runtimeCodeHash", keccak256(at.code));
        string memory json =
            vm.serializeBytes32("record", "runtimeCodeHashWithoutMetadata", keccak256(_withoutMetadata(at.code)));
        vm.writeJson(json, _recordPath());
        vm.removeFile(_pendingPath());
        console2.log("Recorded in", _recordPath());
    }

    function _readConfig() private view returns (Config memory config) {
        string memory json = vm.readFile(string.concat("config/network_", ENV, ".json"));
        config.chainId = vm.parseJsonUint(json, ".chainId");
        config.registry = vm.parseJsonAddress(json, ".contracts.MemberRegistry");
        config.settlementDollar = vm.parseJsonAddress(json, ".contracts.SettlementDollar");
        config.operatorNo = uint32(vm.parseJsonUint(json, ".operator.memberNo"));
        config.operatorMain = vm.parseJsonAddress(json, ".operator.mainAddress");
        config.deployer = vm.parseJsonAddress(json, ".deployer.address");
    }

    function _checkNetwork(Config memory config) private view {
        if (block.chainid != config.chainId) revert WrongChain(config.chainId, block.chainid);
        _requireCode("MemberRegistry", config.registry);
        _requireCode("SettlementDollar", config.settlementDollar);
        _requireCode("operator multisig", config.operatorMain);
        address inRegistry = IMemberRegistry(config.registry).mainAddressOf(config.operatorNo);
        if (inRegistry != config.operatorMain) {
            revert OperatorMismatch(config.operatorNo, config.operatorMain, inRegistry);
        }
    }

    function _checkWiring(TicketSettlement settlement, Config memory config) private view {
        if (address(settlement.registry()) != config.registry) revert WiringMismatch("registry");
        if (address(settlement.settlementDollar()) != config.settlementDollar) {
            revert WiringMismatch("settlementDollar");
        }
        if (settlement.operatorNo() != config.operatorNo) revert WiringMismatch("operatorNo");
    }

    function _requireCode(string memory name, address at) private view {
        if (at.code.length == 0) revert NoCode(name, at);
    }

    /// @dev The last two bytes of the code give the length of the metadata before them.
    function _withoutMetadata(bytes memory code) private pure returns (bytes memory trimmed) {
        uint256 end = code.length - 2;
        end -= uint256(uint8(code[end])) * 256 + uint8(code[end + 1]);
        trimmed = new bytes(end);
        for (uint256 i = 0; i < end; ++i) {
            trimmed[i] = code[i];
        }
    }

    function _recordPath() private pure returns (string memory) {
        return string.concat(FOLDER, "/TicketSettlement.json");
    }

    function _pendingPath() private pure returns (string memory) {
        return string.concat(FOLDER, "/TicketSettlement.pending.json");
    }
}
```

## src/TicketSettlement.sol

[Open the file](output/src/TicketSettlement.sol) · SOL file, 34 KB

```
// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

import {IMemberRegistry, ISettlementDollar} from "./interfaces/INetworkContracts.sol";
import {ITicketSettlement} from "./interfaces/ITicketSettlement.sol";

/// @title Settlement of scale tickets
/// @notice Carries out Schedule C of the Network Rules, version 1.0. References such as (C4.2) are to its paragraphs.
/// @dev How the money is kept:
///      - Everything is held by member number, never by address, so a member that changes its main address keeps its
///        agreements and its money (C1.1). The Member Registry says who is calling.
///      - A mill has a deposit and a committed amount. Recording commits the charge, voiding releases it, and settling
///        takes it from the deposit and credits it to the other parties. The committed amount may exceed the deposit.
///      - The token balance of this contract is always at least the sum of all deposits and all credits. Tokens sent
///        here by a plain transfer, not through `payDeposit`, belong to no one and cannot be recovered.
///
///      There is no owner, pause, upgrade or sweep. The Operator can call `openAgreement` and `closeAgreement` and
///      nothing else (C7.2).
///
///      The three wiring variables are set in the constructor and no function writes to them. They are not `immutable`
///      because immutable values are spliced into the runtime code, and the code hash we publish would then differ from
///      the one a member gets from its own build.
contract TicketSettlement is ITicketSettlement {
    // ------------------------------------------------------------------------------------------------------- Types

    /// Terms given by the Operator when it opens an agreement.
    struct AgreementTerms {
        bytes32 agreementNo; // ASCII, left-aligned, as in TicketInput
        uint32 millNo;
        uint32 landownerNo;
        uint32 loggerNo;
        uint32 foresterNo; // 0 if there is no consulting forester
        uint16 foresterFeeBps; // share of stumpage in hundredths of a percent: 8% is 800
    }

    /// Rates for one product, in settlement dollar units per short ton: $16.40 is 16_400_000.
    struct ProductRate {
        uint8 product;
        uint256 stumpageRate;
        uint256 cutAndHaulRate;
    }

    struct Agreement {
        uint32 millNo;
        uint32 landownerNo;
        uint32 loggerNo;
        uint32 foresterNo;
        uint16 foresterFeeBps;
        uint64 openedAt; // never 0 once the agreement exists
        uint64 millAcceptedAt;
        uint64 landownerAcceptedAt;
        uint64 loggerAcceptedAt;
        uint64 closedAt; // 0 while open
    }

    struct Rate {
        bool covered;
        uint256 stumpageRate;
        uint256 cutAndHaulRate;
    }

    struct Ticket {
        bytes32 agreementNo;
        bytes32 ticketNo;
        bytes32 imageHash;
        bytes32 replaces; // ticketNo of the void ticket this one replaces, else 0
        bytes32 replacedBy; // ticketNo of the ticket that replaced this one, else 0
        uint32 millNo;
        TicketStatus status;
        uint8 product;
        uint8 voidReason; // 0 unless void
        uint32 standingDisputes;
        uint32 grossLb;
        uint32 tareLb;
        uint32 deductLb;
        uint64 scaledAt;
        uint64 recordedAt;
        uint64 reviewEndsAt;
        uint64 finishedAt; // when settled or voided, else 0
        uint256 toLandowner;
        uint256 toLogger;
        uint256 toForester;
    }

    struct Dispute {
        uint32 memberNo;
        uint8 reason;
        uint64 raisedAt;
        uint64 withdrawnAt; // 0 while the dispute stands
    }

    // --------------------------------------------------------------------------------------------------- Constants

    /// @notice Time a ticket is open to review after it is recorded (C4.1).
    uint64 public constant REVIEW_PERIOD = 72 hours;

    /// @notice Highest forester's fee, in hundredths of a percent of stumpage: 15% (C2.1).
    uint16 public constant MAX_FORESTER_FEE_BPS = 1_500;

    uint256 private constant BPS = 10_000;
    uint256 private constant CENT = 10_000; // one cent in settlement dollar units
    uint256 private constant LB_PER_TON = 2_000;
    uint8 private constant LAST_PRODUCT = 5;
    uint8 private constant LAST_REASON = 5;

    // ----------------------------------------------------------------------------------------------------- Storage

    /// @notice The Member Registry (Schedule A). Set at deployment and never changed.
    IMemberRegistry public registry;

    /// @notice Member number of the Operator. Set at deployment and never changed.
    uint32 public operatorNo;

    /// @notice The settlement dollar. Set at deployment and never changed.
    ISettlementDollar public settlementDollar;

    /// @notice Block this contract was deployed in. A reader of the event log can start here (C7.3).
    uint256 public deployedAtBlock;

    mapping(bytes32 agreementNo => Agreement) private _agreements;
    mapping(bytes32 agreementNo => mapping(uint8 product => Rate)) private _rates;
    mapping(bytes32 ticketKey => Ticket) private _tickets;

    // Every dispute ever raised on a ticket, in order. Entries are never removed.
    mapping(bytes32 ticketKey => Dispute[]) private _disputes;
    // Position, counting from 1, of a member's standing dispute in the list above. 0 if it has none.
    mapping(bytes32 ticketKey => mapping(uint32 memberNo => uint256)) private _standing;

    mapping(uint32 millNo => uint256) private _deposits;
    mapping(uint32 millNo => uint256) private _committed;
    mapping(uint32 memberNo => uint256) private _credits;

    // ------------------------------------------------------------------------------------------------------ Events

    /// @notice The contract was deployed with this wiring, which is fixed for good (C7.2).
    event SettlementDeployed(address indexed registry, address indexed settlementDollar, uint32 indexed operatorNo);

    /// @notice The Operator opened an agreement (C2.1). Its rates follow in one `ProductRateSet` for each product.
    event AgreementOpened(
        bytes32 indexed agreementNo,
        uint32 indexed millNo,
        uint32 indexed landownerNo,
        uint32 loggerNo,
        uint32 foresterNo,
        uint16 foresterFeeBps
    );

    /// @notice Rates of one product under a new agreement, in settlement dollar units per short ton (C2.1).
    event ProductRateSet(
        bytes32 indexed agreementNo, uint8 indexed product, uint256 stumpageRate, uint256 cutAndHaulRate
    );

    /// @notice The mill, landowner or logger accepted an agreement (C2.2).
    event AgreementAccepted(bytes32 indexed agreementNo, uint32 indexed memberNo);

    /// @notice The Operator closed an agreement (C2.4).
    event AgreementClosed(bytes32 indexed agreementNo);

    /// @notice Particulars that `TicketRecorded` does not carry. Emitted with it for every ticket (C3.1, C7.3).
    event TicketParticulars(
        bytes32 indexed ticketKey, uint8 product, uint32 grossLb, uint32 tareLb, uint32 deductLb, uint64 scaledAt
    );

    /// @notice A mill paid into its deposit (C5.1).
    event DepositPaid(uint32 indexed millNo, address indexed from, uint256 amount);

    /// @notice A mill took back part of its deposit (C5.1).
    event DepositWithdrawn(uint32 indexed millNo, address indexed to, uint256 amount);

    /// @notice A member drew from its credit (C5.4).
    event CreditWithdrawn(uint32 indexed memberNo, address indexed to, uint256 amount);

    // ------------------------------------------------------------------------------------------------------ Errors

    /// @notice The token does not have 6 decimals, or the member given as Operator is not one in the registry (C7.2).
    error InvalidWiring();
    /// @notice The caller is not the current main address of any member (C1.1).
    error NotAMember(address caller);
    /// @notice Only the Operator opens and closes agreements (C2.1, C2.4).
    error NotTheOperator(uint32 memberNo);
    /// @notice The member is suspended in the registry (C1.2).
    error MemberSuspended(uint32 memberNo);
    /// @notice The member is not of the kind needed for this part in an agreement (C2.1) or for a deposit (C5.1).
    error WrongKind(uint32 memberNo, IMemberRegistry.Kind expected);
    /// @notice An agreement needs a number (C2.1).
    error AgreementNumberMissing();
    /// @notice Agreement numbers are never reused (C2.3).
    error AgreementNumberUsed(bytes32 agreementNo);
    /// @notice No agreement was opened under this number (C2.1).
    error UnknownAgreement(bytes32 agreementNo);
    /// @notice The agreement is closed (C2.4).
    error AgreementIsClosed(bytes32 agreementNo);
    /// @notice The fee is more than 15%, or is not nil where there is no forester (C2.1).
    error InvalidForesterFee(uint16 foresterFeeBps);
    /// @notice An agreement covers at least one product (C2.1).
    error NoProducts();
    /// @notice The product code is not 1 to 5, or appears twice in the agreement (C2.1).
    error InvalidProduct(uint8 product);
    /// @notice Rates are in dollars and whole cents (C2.1).
    error RateNotInCents(uint8 product);
    /// @notice The member is not a party that may do this on this agreement (C2.2, C4.1).
    error NotAParty(bytes32 agreementNo, uint32 memberNo);
    /// @notice The member has already accepted the agreement (C2.2).
    error AlreadyAccepted(bytes32 agreementNo, uint32 memberNo);
    /// @notice The mill, the landowner and the logger have not all accepted the agreement (C2.2).
    error NotFullyAccepted(bytes32 agreementNo);
    /// @notice The caller is not the current scale key of the agreement's mill (C3.1).
    error NotTheScaleKey(uint32 millNo, address caller);
    /// @notice The ticket number, the time scaled or the digest of the scanned ticket is missing (C3.1).
    error MissingParticulars();
    /// @notice The agreement does not cover the product (C3.2).
    error ProductNotCovered(bytes32 agreementNo, uint8 product);
    /// @notice Net weight must be more than zero (C3.2).
    error NoNetWeight(uint32 grossLb, uint32 tareLb, uint32 deductLb);
    /// @notice The mill has already used this ticket number (C3.3).
    error TicketNumberUsed(bytes32 ticketKey);
    /// @notice The ticket to be replaced is not void, or is on another agreement, or has been replaced (C4.4).
    error CannotReplace(bytes32 ticketKey);
    /// @notice Reason codes are 1 to 5 (C4.1, C4.3).
    error InvalidReason(uint8 reason);
    /// @notice The ticket was never recorded, or is already settled or void (C4.3, C4.5).
    error TicketNotOpen(bytes32 ticketKey, TicketStatus status);
    /// @notice The 72 hours have passed (C4.1).
    error ReviewEnded(bytes32 ticketKey, uint64 reviewEndsAt);
    /// @notice The member already has a dispute standing on this ticket (C4.2).
    error AlreadyDisputed(bytes32 ticketKey, uint32 memberNo);
    /// @notice The member has no dispute standing on this ticket (C4.2).
    error NoStandingDispute(bytes32 ticketKey, uint32 memberNo);
    /// @notice Only the mill that recorded the ticket may void it (C4.3).
    error NotTheMill(bytes32 ticketKey, uint32 memberNo);
    /// @notice The amount must be more than zero (C5.1, C5.4).
    error ZeroAmount();
    /// @notice The amount is more than the member may take (C5.1, C5.4).
    error ExceedsAvailable(uint256 requested, uint256 available);
    /// @notice The settlement dollar did not confirm the transfer (C5.1, C5.4).
    error TransferFailed();

    // ------------------------------------------------------------------------------------------------- Constructor

    /// @param registry_ The Member Registry.
    /// @param settlementDollar_ The settlement dollar.
    /// @param operatorNo_ Member number of the Operator.
    constructor(IMemberRegistry registry_, ISettlementDollar settlementDollar_, uint32 operatorNo_) {
        if (settlementDollar_.decimals() != 6) revert InvalidWiring();
        if (registry_.kindOf(operatorNo_) != IMemberRegistry.Kind.Operator) revert InvalidWiring();
        registry = registry_;
        settlementDollar = settlementDollar_;
        operatorNo = operatorNo_;
        deployedAtBlock = block.number;
        emit SettlementDeployed(address(registry_), address(settlementDollar_), operatorNo_);
    }

    // -------------------------------------------------------------------------------------------------- Agreements

    /// @notice Opens an agreement. Only the Operator may call this (C2.1). The terms can never be changed (C2.3).
    /// @param terms The number, the parties and the forester's fee.
    /// @param rates One entry for each product covered.
    function openAgreement(AgreementTerms calldata terms, ProductRate[] calldata rates) external {
        _requireOperator();
        bytes32 agreementNo = terms.agreementNo;
        if (agreementNo == bytes32(0)) revert AgreementNumberMissing();
        Agreement storage agreement = _agreements[agreementNo];
        if (agreement.openedAt != 0) revert AgreementNumberUsed(agreementNo);

        _requireEligible(terms.millNo, IMemberRegistry.Kind.Mill);
        _requireEligible(terms.landownerNo, IMemberRegistry.Kind.Landowner);
        _requireEligible(terms.loggerNo, IMemberRegistry.Kind.Logger);
        if (terms.foresterNo != 0) {
            _requireEligible(terms.foresterNo, IMemberRegistry.Kind.Forester);
            if (terms.foresterFeeBps > MAX_FORESTER_FEE_BPS) revert InvalidForesterFee(terms.foresterFeeBps);
        } else if (terms.foresterFeeBps != 0) {
            revert InvalidForesterFee(terms.foresterFeeBps);
        }

        agreement.millNo = terms.millNo;
        agreement.landownerNo = terms.landownerNo;
        agreement.loggerNo = terms.loggerNo;
        agreement.foresterNo = terms.foresterNo;
        agreement.foresterFeeBps = terms.foresterFeeBps;
        agreement.openedAt = uint64(block.timestamp);
        emit AgreementOpened(
            agreementNo, terms.millNo, terms.landownerNo, terms.loggerNo, terms.foresterNo, terms.foresterFeeBps
        );

        if (rates.length == 0) revert NoProducts();
        for (uint256 i = 0; i < rates.length; ++i) {
            _setRate(agreementNo, rates[i]);
        }
    }

    /// @notice Accepts an agreement for the calling mill, landowner or logger (C2.2). The forester is not asked.
    /// @param agreementNo The agreement.
    function acceptAgreement(bytes32 agreementNo) external {
        Agreement storage agreement = _openedAgreement(agreementNo);
        uint32 memberNo = _callerMemberNo();
        if (!registry.isActive(memberNo)) revert MemberSuspended(memberNo);
        if (agreement.closedAt != 0) revert AgreementIsClosed(agreementNo);

        if (memberNo == agreement.millNo) {
            if (agreement.millAcceptedAt != 0) revert AlreadyAccepted(agreementNo, memberNo);
            agreement.millAcceptedAt = uint64(block.timestamp);
        } else if (memberNo == agreement.landownerNo) {
            if (agreement.landownerAcceptedAt != 0) revert AlreadyAccepted(agreementNo, memberNo);
            agreement.landownerAcceptedAt = uint64(block.timestamp);
        } else if (memberNo == agreement.loggerNo) {
            if (agreement.loggerAcceptedAt != 0) revert AlreadyAccepted(agreementNo, memberNo);
            agreement.loggerAcceptedAt = uint64(block.timestamp);
        } else {
            revert NotAParty(agreementNo, memberNo);
        }
        emit AgreementAccepted(agreementNo, memberNo);
    }

    /// @notice Closes an agreement. Only the Operator may call this. Tickets already recorded run their course (C2.4).
    /// @param agreementNo The agreement.
    function closeAgreement(bytes32 agreementNo) external {
        _requireOperator();
        Agreement storage agreement = _openedAgreement(agreementNo);
        if (agreement.closedAt != 0) revert AgreementIsClosed(agreementNo);
        agreement.closedAt = uint64(block.timestamp);
        emit AgreementClosed(agreementNo);
    }

    // ----------------------------------------------------------------------------------------------------- Tickets

    /// @notice Records a load and commits its charge against the mill's deposit (C3). Only the scale key of the
    ///         agreement's mill may call this. The deposit need not cover the charge (C3.4).
    /// @param ticket The ticket as printed. If `replaces` is set it must name a void ticket on the same agreement that
    ///        has not been replaced (C4.4). Only such a replacement is taken on a closed agreement (C2.4).
    /// @return ticketKey The key of the new ticket.
    function recordTicket(TicketInput calldata ticket) external override returns (bytes32 ticketKey) {
        Agreement storage agreement = _openedAgreement(ticket.agreementNo);
        uint32 millNo = agreement.millNo;
        if (!registry.isScaleKey(millNo, msg.sender)) revert NotTheScaleKey(millNo, msg.sender);
        if (!registry.isActive(millNo)) revert MemberSuspended(millNo);
        if (agreement.millAcceptedAt == 0 || agreement.landownerAcceptedAt == 0 || agreement.loggerAcceptedAt == 0) {
            revert NotFullyAccepted(ticket.agreementNo);
        }
        if (ticket.ticketNo == bytes32(0) || ticket.scaledAt == 0 || ticket.imageHash == bytes32(0)) {
            revert MissingParticulars();
        }

        ticketKey = _ticketKey(millNo, ticket.ticketNo);
        if (_tickets[ticketKey].status != TicketStatus.None) revert TicketNumberUsed(ticketKey);
        if (ticket.replaces != bytes32(0)) {
            _markReplaced(_ticketKey(millNo, ticket.replaces), ticket);
        } else if (agreement.closedAt != 0) {
            revert AgreementIsClosed(ticket.agreementNo);
        }

        _storeTicket(ticketKey, millNo, ticket);
        uint256 charge = _storeAmounts(ticketKey, agreement, ticket);
        _committed[millNo] += charge;
        _emitRecorded(ticketKey, charge, ticket);
    }

    /// @notice Disputes a ticket within its 72 hours (C4.1). The agreement's landowner, logger and forester may call
    ///         this, each for itself. A party that has withdrawn may dispute again while the 72 hours last.
    /// @param ticketKey The ticket.
    /// @param reason 1 weight, 2 product or grade, 3 wrong agreement, 4 duplicate, 5 other.
    function disputeTicket(bytes32 ticketKey, uint8 reason) external {
        uint32 memberNo = _callerMemberNo();
        Ticket storage ticket = _openTicket(ticketKey);
        Agreement storage agreement = _agreements[ticket.agreementNo];
        // `memberNo` is never 0, so it cannot match an absent forester.
        if (memberNo != agreement.landownerNo && memberNo != agreement.loggerNo && memberNo != agreement.foresterNo) {
            revert NotAParty(ticket.agreementNo, memberNo);
        }
        _requireReason(reason);
        if (block.timestamp >= ticket.reviewEndsAt) revert ReviewEnded(ticketKey, ticket.reviewEndsAt);
        if (_standing[ticketKey][memberNo] != 0) revert AlreadyDisputed(ticketKey, memberNo);

        _disputes[ticketKey].push(
            Dispute({memberNo: memberNo, reason: reason, raisedAt: uint64(block.timestamp), withdrawnAt: 0})
        );
        _standing[ticketKey][memberNo] = _disputes[ticketKey].length;
        ticket.standingDisputes += 1;
        ticket.status = TicketStatus.Disputed;
        emit TicketDisputed(ticketKey, memberNo, reason);
    }

    /// @notice Withdraws the caller's own dispute, at any time while the ticket is held. The ticket is released when
    ///         every party has withdrawn. The 72 hours are not restarted (C4.2).
    /// @param ticketKey The ticket.
    function withdrawDispute(bytes32 ticketKey) external {
        uint32 memberNo = _callerMemberNo();
        Ticket storage ticket = _openTicket(ticketKey);
        uint256 position = _standing[ticketKey][memberNo];

… (the rest is in the original file)
```

## test/fixtures/register\_agreements.csv

[Open the file](output/test/fixtures/register_agreements.csv) · CSV table, 1 KB

| agreement\_no | mill\_no | landowner\_no | logger\_no | forester\_no | forester\_fee\_percent | opened | accepted\_by\_mill | accepted\_by\_landowner | accepted\_by\_logger | closed |
|---|---|---|---|---|---|---|---|---|---|---|
| 26-0351 | 1104 | 2052 | 3007 | 0 | 0 | 2026-06-22T09:14:00-05:00 | 2026-06-22T10:02:00-05:00 | 2026-06-23T16:40:00-05:00 | 2026-06-22T18:25:00-05:00 | 2026-08-28T17:00:00-05:00 |
| 26-0388 | 1104 | 2031 | 3007 | 4002 | 8 | 2026-08-31T08:50:00-05:00 | 2026-08-31T09:31:00-05:00 | 2026-09-01T11:17:00-05:00 | 2026-08-31T17:48:00-05:00 |   |
| 26-0389 | 1109 | 2031 | 3007 | 4002 | 8 | 2026-08-31T08:54:00-05:00 | 2026-08-31T14:20:00-05:00 | 2026-09-01T11:19:00-05:00 | 2026-08-31T17:50:00-05:00 |   |
| 26-0417 | 1109 | 2044 | 3015 | 4006 | 10 | 2026-09-14T13:05:00-05:00 | 2026-09-14T15:22:00-05:00 | 2026-09-15T08:36:00-05:00 | 2026-09-14T19:11:00-05:00 | 2026-09-30T18:30:00-05:00 |
| 26-0417B | 1109 | 2044 | 3015 | 4006 | 10 | 2026-09-30T13:40:00-05:00 | 2026-09-30T14:55:00-05:00 | 2026-09-30T16:08:00-05:00 | 2026-09-30T18:02:00-05:00 |   |
| 26-0421 | 1104 | 2052 | 3015 | 0 | 0 | 2026-09-21T10:30:00-05:00 | 2026-09-21T11:12:00-05:00 | 2026-09-21T20:45:00-05:00 | 2026-09-22T06:15:00-05:00 |   |

## test/fixtures/register\_members.csv

[Open the file](output/test/fixtures/register_members.csv) · CSV table, 1 KB

| member\_no | kind | main\_address | scale\_key |
|---|---|---|---|
| 1000 | Operator | 0x6798B1DbC8EfDa847DE46b30B25c14A7989807cd | 0x0000000000000000000000000000000000000000 |
| 1104 | Mill | 0x390fb890679C9c18A5c3cDa1712687afE3dBC991 | 0xD0cB1A4d13C92F870E9efB485Fd7F1810C87E149 |
| 1109 | Mill | 0xae2BB0BE5A418175f13ec6D87310fA35EB929b70 | 0xbBf589a34FFf536bfDfEB1F3Ae8d52f41581F0Fa |
| 2031 | Landowner | 0xfF1C9B865D6B08c6f37F359d96EdE831b4fAf778 | 0x0000000000000000000000000000000000000000 |
| 2044 | Landowner | 0x2faEC77AE6a9413Acd100689840b7f98326f5Dfc | 0x0000000000000000000000000000000000000000 |
| 2052 | Landowner | 0x17CD0E6693bcfFF2D04B4cdC81243C77900d4896 | 0x0000000000000000000000000000000000000000 |
| 3007 | Logger | 0x35BEfa9CA4523Df8AbDE1F96dFAE13e433105464 | 0x0000000000000000000000000000000000000000 |
| 3015 | Logger | 0x9f09DE7997B075f5E4CA77f1A6F1ababfe7C9744 | 0x0000000000000000000000000000000000000000 |
| 4002 | Forester | 0x0a6Fa33a27E249dE51e4Eda5283F21098480C65D | 0x0000000000000000000000000000000000000000 |
| 4006 | Forester | 0xd807bBfa62df1E7Dcc68CDDAf41a225DE0392F60 | 0x0000000000000000000000000000000000000000 |

## test/fixtures/register\_rates.csv

[Open the file](output/test/fixtures/register_rates.csv) · CSV table, 1 KB

| agreement\_no | product | code | stumpage\_usd\_per\_ton | cut\_and\_haul\_usd\_per\_ton |
|---|---|---|---|---|
| 26-0351 | PPW | 1 | 5.60 | 22.40 |
| 26-0388 | PPW | 1 | 6.25 | 21.50 |
| 26-0388 | HPW | 4 | 8.10 | 22.25 |
| 26-0389 | PCNS | 2 | 16.40 | 22.75 |
| 26-0389 | PST | 3 | 25.85 | 22.75 |
| 26-0417 | PCNS | 2 | 15.75 | 24.10 |
| 26-0417 | PST | 3 | 24.60 | 24.10 |
| 26-0417B | PCNS | 2 | 16.25 | 24.10 |
| 26-0417B | PST | 3 | 24.95 | 24.10 |
| 26-0421 | PPW | 1 | 5.80 | 23.15 |
| 26-0421 | HPW | 4 | 7.45 | 23.15 |

## test/fixtures/week40\_actions.csv

[Open the file](output/test/fixtures/week40_actions.csv) · CSV table, 1 KB

| at | member\_no | action | mill\_no | ticket\_no | reason\_code | amount\_usd | remarks |
|---|---|---|---|---|---|---|---|
| 2026-09-28T05:40:00-05:00 | 1104 | DEPOSIT |   |   |   | 20000.00 | Opening deposit |
| 2026-09-28T05:52:00-05:00 | 1109 | DEPOSIT |   |   |   | 30000.00 | Opening deposit |
| 2026-09-30T06:52:40-05:00 | 3015 | DISPUTE | 1104 | BCF-118230 | 1 |   | Tare keyed 2,000 lb heavy |
| 2026-10-01T09:15:08-05:00 | 1104 | VOID | 1104 | BCF-118230 | 1 |   | Agreed with logger |
| 2026-10-01T13:10:00-05:00 | 1104 | DEPOSIT |   |   |   | 7500.00 | Top-up |
| 2026-10-01T14:20:05-05:00 | 4002 | DISPUTE | 1109 | 0094181 | 1 |   | Deduction queried |
| 2026-10-01T17:05:26-05:00 | 1109 | VOID | 1109 | 0094198 | 4 |   | Same load as 0094189 |
| 2026-10-02T08:25:00-05:00 | 1109 | DEPOSIT |   |   |   | 7500.00 | Top-up |
| 2026-10-02T10:04:51-05:00 | 2044 | DISPUTE | 1109 | 0094173 | 2 |   | Load was sawtimber |
| 2026-10-03T08:11:30-05:00 | 2031 | DISPUTE | 1109 | 0094214 | 2 |   | Grade |
| 2026-10-03T09:47:02-05:00 | 4002 | DISPUTE | 1109 | 0094214 | 2 |   | Grade |
| 2026-10-04T17:36:00-05:00 | 3007 | DISPUTE | 1104 | BCF-118287 | 3 |   | Says load came off 26-0421 |
| 2026-10-05T09:02:47-05:00 | 4002 | WITHDRAW\_DISPUTE | 1109 | 0094181 |   |   | Mill supplied cull photo |
| 2026-10-05T11:32:20-05:00 | 1109 | VOID | 1109 | 0094173 | 2 |   | Regraded at yard |
| 2026-10-06T15:30:18-05:00 | 2031 | WITHDRAW\_DISPUTE | 1109 | 0094214 |   |   |   |

## test/fixtures/week40\_expected\_balances.csv

[Open the file](output/test/fixtures/week40_expected_balances.csv) · CSV table, 1 KB

| member\_no | deposit\_usd | committed\_usd | withdrawable\_usd | credit\_usd |
|---|---|---|---|---|
| 1000 | 0.00 | 0.00 | 0.00 | 0.00 |
| 1104 | 5089.35 | 3720.89 | 1368.46 | 0.00 |
| 1109 | 4488.20 | 2366.73 | 2121.47 | 0.00 |
| 2031 | 0.00 | 0.00 | 0.00 | 8689.04 |
| 2044 | 0.00 | 0.00 | 0.00 | 7635.18 |
| 2052 | 0.00 | 0.00 | 0.00 | 2374.21 |
| 3007 | 0.00 | 0.00 | 0.00 | 15436.53 |
| 3015 | 0.00 | 0.00 | 0.00 | 19683.54 |
| 4002 | 0.00 | 0.00 | 0.00 | 755.57 |
| 4006 | 0.00 | 0.00 | 0.00 | 848.38 |

## test/fixtures/week40\_expected\_tickets.csv

[Open the file](output/test/fixtures/week40_expected_tickets.csv) · CSV table, 3 KB

| mill\_no | ticket\_no | status | charge\_usd | landowner\_usd | logger\_usd | forester\_usd |
|---|---|---|---|---|---|---|
| 1104 | BCF-118204 | Settled | 782.51 | 156.77 | 625.74 | 0.00 |
| 1109 | 0094130 | Settled | 1086.32 | 386.41 | 656.97 | 42.94 |
| 1104 | BCF-118208 | Settled | 817.25 | 163.73 | 653.52 | 0.00 |
| 1109 | 0094134 | Settled | 1059.79 | 408.43 | 615.84 | 35.52 |
| 1109 | 0094137 | Settled | 1032.12 | 367.14 | 624.19 | 40.79 |
| 1104 | BCF-118211 | Settled | 826.73 | 202.99 | 606.09 | 17.65 |
| 1109 | 0094143 | Settled | 983.05 | 378.86 | 571.25 | 32.94 |
| 1109 | 0094144 | Settled | 1275.75 | 624.28 | 597.19 | 54.28 |
| 1104 | BCF-118216 | Settled | 778.79 | 191.22 | 570.94 | 16.63 |
| 1109 | 0094146 | Settled | 1113.41 | 396.05 | 673.35 | 44.01 |
| 1104 | BCF-118219 | Settled | 805.97 | 161.47 | 644.50 | 0.00 |
| 1104 | BCF-118222 | Settled | 882.58 | 216.71 | 647.03 | 18.84 |
| 1109 | 0094150 | Settled | 1391.42 | 680.88 | 651.33 | 59.21 |
| 1104 | BCF-118227 | Settled | 796.08 | 195.46 | 583.62 | 17.00 |
| 1104 | BCF-118230 | Void | 827.11 | 165.71 | 661.40 | 0.00 |
| 1104 | BCF-118236 | Settled | 819.45 | 201.20 | 600.75 | 17.50 |
| 1109 | 0094156 | Settled | 1381.62 | 628.11 | 683.72 | 69.79 |
| 1109 | 0094157 | Settled | 1036.69 | 399.53 | 602.42 | 34.74 |
| 1109 | 0094160 | Settled | 1078.35 | 383.58 | 652.15 | 42.62 |
| 1104 | BCF-118241 | Settled | 803.65 | 161.01 | 642.64 | 0.00 |
| 1109 | 0094164 | Settled | 1257.77 | 615.48 | 588.77 | 53.52 |
| 1109 | 0094168 | Settled | 1124.17 | 399.88 | 679.86 | 44.43 |
| 1104 | BCF-118242 | Settled | 813.79 | 163.04 | 650.75 | 0.00 |
| 1104 | BCF-118243 | Settled | 768.68 | 159.28 | 595.55 | 13.85 |
| 1109 | 0094173 | Void | 1047.66 | 372.66 | 633.59 | 41.41 |
| 1109 | 0094175 | Settled | 1060.81 | 377.34 | 641.54 | 41.93 |
| 1104 | BCF-118247 | Settled | 779.91 | 156.25 | 623.66 | 0.00 |
| 1104 | BCF-118251 | Settled | 824.31 | 202.40 | 604.31 | 17.60 |
| 1109 | 0094178 | Settled | 1336.82 | 607.74 | 661.55 | 67.53 |
| 1109 | 0094181 | Settled | 1015.94 | 391.53 | 590.36 | 34.05 |
| 1109 | 0094183 | Settled | 1385.11 | 677.79 | 648.38 | 58.94 |
| 1104 | BCF-118256 | Settled | 763.91 | 187.57 | 560.03 | 16.31 |
| 1104 | BCF-118257 | Settled | 754.80 | 156.40 | 584.80 | 13.60 |
| 1104 | BCF-118263 | Settled | 808.86 | 162.05 | 646.81 | 0.00 |
| 1109 | 0094189 | Settled | 1348.39 | 617.29 | 662.51 | 68.59 |
| 1109 | 0094198 | Void | 1348.39 | 617.29 | 662.51 | 68.59 |
| 1104 | BCF-118264 | Settled | 735.93 | 152.49 | 570.18 | 13.26 |
| 1104 | BCF-118230-R1 | Settled | 856.06 | 171.51 | 684.55 | 0.00 |
| 1104 | BCF-118267 | Settled | 687.37 | 142.43 | 532.56 | 12.38 |
| 1109 | 0094192 | Settled | 992.07 | 382.33 | 576.49 | 33.25 |
| 1109 | 0094193 | Settled | 1371.93 | 628.06 | 674.08 | 69.79 |
| 1109 | 0094197 | Settled | 1242.92 | 569.01 | 610.69 | 63.22 |
| 1104 | BCF-118271 | Settled | 797.28 | 159.73 | 637.55 | 0.00 |
| 1104 | BCF-118273 | Settled | 881.89 | 214.71 | 667.18 | 0.00 |
| 1109 | 0094201 | Settled | 1129.09 | 435.14 | 656.11 | 37.84 |
| 1104 | BCF-118278 | Settled | 811.41 | 168.13 | 628.66 | 14.62 |
| 1109 | 0094202 | Settled | 1213.54 | 593.83 | 568.07 | 51.64 |
| 1104 | BCF-118280 | Settled | 788.89 | 158.05 | 630.84 | 0.00 |
| 1104 | BCF-118282 | Settled | 848.82 | 170.06 | 678.76 | 0.00 |
| 1104 | BCF-118287 | Disputed | 763.41 | 158.18 | 591.47 | 13.76 |
| 1109 | 0094208 | Settled | 1443.54 | 660.85 | 709.26 | 73.43 |
| 1104 | BCF-118290 | Settled | 739.54 | 153.24 | 572.98 | 13.32 |
| 1109 | 0094214 | Disputed | 1086.41 | 418.69 | 631.31 | 36.41 |
| 1109 | 0094216 | Settled | 1060.40 | 384.34 | 633.35 | 42.71 |
| 1104 | BCF-118294 | Settled | 892.61 | 217.32 | 675.29 | 0.00 |
| 1104 | BCF-118298 | Settled | 752.38 | 184.74 | 551.58 | 16.06 |
| 1104 | BCF-118302 | Settled | 791.20 | 158.51 | 632.69 | 0.00 |
| 1109 | 0094220 | Settled | 1198.96 | 586.70 | 561.24 | 51.02 |
| 1109 | 0094224 | Settled | 1106.80 | 401.17 | 661.06 | 44.57 |

… (7 more rows in the original file)

## test/fixtures/week40\_tickets.csv

[Open the file](output/test/fixtures/week40_tickets.csv) · CSV table, 11 KB

| recorded\_at | scaled\_at | mill\_no | ticket\_no | agreement\_no | product | truck | gross\_lb | tare\_lb | deduct\_lb | image\_sha256 | replaces\_ticket\_no | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-28T07:44:51-05:00 | 2026-09-28T07:38:00-05:00 | 1104 | BCF-118204 | 26-0421 | PPW | TR-11 | 81620 | 27560 | 0 | 0x67177c03d4ffd828e00cb7c9bb646c0dad4202b60472baeecf8c1d5ab8d9a1ca |   |   |
| 2026-09-28T10:03:32-05:00 | 2026-09-28T09:58:00-05:00 | 1109 | 0094130 | 26-0417 | PCNS | TR-15 | 81840 | 27320 | 0 | 0x68ca7e638f12834f11c8dfe7f79a0f47a60fc131d454a6b78be762e40f6104d7 |   |   |
| 2026-09-28T10:17:08-05:00 | 2026-09-28T10:15:00-05:00 | 1104 | BCF-118208 | 26-0421 | PPW | TR-21 | 84460 | 27800 | 200 | 0x1b792e31e14d03ee633f738cdb6dcb8ffcbc8ef18bafcb5269793d85e742127e |   |   |
| 2026-09-28T11:02:48-05:00 | 2026-09-28T10:58:00-05:00 | 1109 | 0094134 | 26-0389 | PCNS | HF-01 | 81360 | 27220 | 0 | 0xa5e85b354f8e48e94a54d893274321bc9f30248869fcd468460d9894945181fb |   |   |
| 2026-09-28T11:08:48-05:00 | 2026-09-28T11:02:00-05:00 | 1109 | 0094137 | 26-0417 | PCNS | TR-12 | 82320 | 30220 | 300 | 0xd77d819f6afacaa7f6b0ae5e52dffbb583f172481e991e526b227a8edde35f76 |   |   |
| 2026-09-28T11:16:58-05:00 | 2026-09-28T11:14:00-05:00 | 1104 | BCF-118211 | 26-0388 | HPW | HF-08 | 85640 | 30960 | 200 | 0x1c0b875d88ee5751cc8055fc8301b7b89dbd1914becb14db00f13dc0de17ab3a |   |   |
| 2026-09-28T11:43:46-05:00 | 2026-09-28T11:41:00-05:00 | 1109 | 0094143 | 26-0389 | PCNS | HF-10 | 81140 | 30420 | 500 | 0x51ce3ca6abba5ccd1d2b8fc7a8049a233e8f6e548e198c4e20648a959e07bb2b |   |   |
| 2026-09-28T13:06:54-05:00 | 2026-09-28T13:04:00-05:00 | 1109 | 0094144 | 26-0389 | PST | HF-05 | 81600 | 28600 | 500 | 0xdf99ddbeb08348e2912cdaea3ddac1be0272e3cb0a82100af4fb8e938928e7cb |   |   |
| 2026-09-28T13:29:18-05:00 | 2026-09-28T13:23:00-05:00 | 1104 | BCF-118216 | 26-0388 | HPW | HF-04 | 82520 | 30440 | 760 | 0x762895612af2be3dac881e640ba774038acef23ba09be0e1911d2c3dd3ffff18 |   |   |
| 2026-09-28T15:23:32-05:00 | 2026-09-28T15:17:00-05:00 | 1109 | 0094146 | 26-0417 | PCNS | TR-12 | 86480 | 30600 | 0 | 0x01aa3ba03afa12785e58f82888f06f5a44340b31552792b8b89c88d04a0f72c5 |   |   |
| 2026-09-28T15:46:08-05:00 | 2026-09-28T15:40:00-05:00 | 1104 | BCF-118219 | 26-0421 | PPW | TR-14 | 83240 | 27560 | 0 | 0x4df6442cad3b55857dae39f7752654dbe8a8a11a82e1c756cf9a8fb8aa8316f2 |   |   |
| 2026-09-28T15:54:47-05:00 | 2026-09-28T15:52:00-05:00 | 1104 | BCF-118222 | 26-0388 | HPW | HF-05 | 86680 | 28520 | 0 | 0xdc38171c148d67fbf8c4c90f3a5ff4a24d75195562a8da0fc2ed1464f6a48f48 |   |   |
| 2026-09-29T06:28:07-05:00 | 2026-09-29T06:22:00-05:00 | 1109 | 0094150 | 26-0389 | PST | HF-07 | 85900 | 28340 | 300 | 0xe6a35e43e51575aa100d14da3919eb0ebfd49416a553041f43bb8287e5bd1530 |   |   |
| 2026-09-29T08:51:05-05:00 | 2026-09-29T08:48:00-05:00 | 1104 | BCF-118227 | 26-0388 | HPW | HF-02 | 83920 | 31460 | 0 | 0x68acee37a15cd1356b55498920f42d4c2535e6452e428a4375b486031f36816a |   |   |
| 2026-09-29T09:57:36-05:00 | 2026-09-29T09:54:00-05:00 | 1104 | BCF-118230 | 26-0421 | PPW | TR-11 | 86760 | 29620 | 0 | 0xa6f04fd05e40536d0ee54f386a822da83adc1fe863ccd4acfff2849bcfbf8563 |   |   |
| 2026-09-29T10:48:18-05:00 | 2026-09-29T10:43:00-05:00 | 1104 | BCF-118236 | 26-0388 | HPW | HF-07 | 83140 | 28380 | 760 | 0x611b1df7d0fe8749b7aa7e0ce4934b39bada9b3bfd7ecaab09b8048b5c3ccf44 |   |   |
| 2026-09-29T11:21:58-05:00 | 2026-09-29T11:19:00-05:00 | 1109 | 0094156 | 26-0417 | PST | TR-21 | 84400 | 27660 | 0 | 0x3cb426a6326b9f3420fc4c7ac66f373bedd188ca3ace1080813f23241cd61bda |   |   |
| 2026-09-29T11:47:00-05:00 | 2026-09-29T11:41:00-05:00 | 1109 | 0094157 | 26-0389 | PCNS | HF-05 | 81820 | 28860 | 0 | 0x8deccf7fc01fe14fa4240b2f3ab58cce6a61bcd73cdcc345ef6297dab8ed8d67 |   |   |
| 2026-09-29T11:52:38-05:00 | 2026-09-29T11:49:00-05:00 | 1109 | 0094160 | 26-0417 | PCNS | TR-14 | 82340 | 27920 | 300 | 0x0e026647e680663ac9e734700af19c64dc1b20d75b9c7d6223ee325afcce462d |   |   |
| 2026-09-29T12:42:28-05:00 | 2026-09-29T12:36:00-05:00 | 1104 | BCF-118241 | 26-0421 | PPW | TR-18 | 84500 | 28480 | 500 | 0x8b97fac53bf29f025919cb9af41a08412b05604348c03b281fe6cf55f44cc74a |   |   |
| 2026-09-29T13:07:31-05:00 | 2026-09-29T13:03:00-05:00 | 1109 | 0094164 | 26-0389 | PST | HF-08 | 82800 | 31040 | 0 | 0x876a4351ab317c230da28dd425cc74625f82a176e952ef0a72a50a534723c8f9 |   |   |
| 2026-09-29T13:45:43-05:00 | 2026-09-29T13:43:00-05:00 | 1109 | 0094168 | 26-0417 | PCNS | TR-21 | 84120 | 27700 | 0 | 0x8e6683b86ee9e706592f5c571c919bff5b50f081081504b45b379f2eba74c230 |   |   |
| 2026-09-29T14:25:19-05:00 | 2026-09-29T14:22:00-05:00 | 1104 | BCF-118242 | 26-0421 | PPW | TR-14 | 83760 | 27540 | 0 | 0xa4f314a227046488c909bfbe0f4eaa864a0cf544001e8ea8d915f0270fa3a18e |   |   |
| 2026-09-29T15:59:53-05:00 | 2026-09-29T15:55:00-05:00 | 1104 | BCF-118243 | 26-0388 | PPW | HF-07 | 83880 | 28480 | 0 | 0x2034c058134824bfc61d39812b88eeb5f12337a7725fcd0287a1b9c29d46fb65 |   |   |
| 2026-09-30T07:04:48-05:00 | 2026-09-30T06:58:00-05:00 | 1109 | 0094173 | 26-0417 | PCNS | TR-15 | 79940 | 27060 | 300 | 0xe9b25b3e26a60fe55d712ec5c425aa78d6ce85b8ff4ff44bab0d2fc5e93d10e9 |   |   |
| 2026-09-30T07:55:09-05:00 | 2026-09-30T07:51:00-05:00 | 1109 | 0094175 | 26-0417 | PCNS | TR-11 | 81560 | 27560 | 760 | 0x33dba004a587af6b3c0a582a10f604961846c81a2f2d63c9f66ffe19e6161320 |   |   |
| 2026-09-30T08:35:41-05:00 | 2026-09-30T08:30:00-05:00 | 1104 | BCF-118247 | 26-0421 | PPW | TR-14 | 81460 | 27580 | 0 | 0xcfa955ff1c0ea8680d6b8cff99362a514c8488eb3a1ff9add379eedb68ed89b8 |   |   |
| 2026-09-30T08:39:11-05:00 | 2026-09-30T08:35:00-05:00 | 1104 | BCF-118251 | 26-0388 | HPW | HF-05 | 83140 | 28620 | 200 | 0x9f8dd201e112632636ba4fffea3943330f3bc97fd4d04d0e016248db1d212195 |   |   |
| 2026-09-30T10:27:09-05:00 | 2026-09-30T10:25:00-05:00 | 1109 | 0094178 | 26-0417 | PST | TR-18 | 83280 | 28380 | 0 | 0xfbb94a64eeb89c5dee552e052820a729c78ed55a673797e232d59407a990636d |   |   |
| 2026-09-30T10:57:05-05:00 | 2026-09-30T10:52:00-05:00 | 1109 | 0094181 | 26-0389 | PCNS | HF-08 | 83080 | 30880 | 300 | 0xf3828b6252ac2d6296f79c26e11898de63e11183075b60aa825ca576c8db665d |   |   |
| 2026-09-30T11:46:18-05:00 | 2026-09-30T11:41:00-05:00 | 1109 | 0094183 | 26-0389 | PST | HF-07 | 86020 | 28620 | 400 | 0x0412448acbc7702cb19db358f757e2faf5c4a5080b97c94794ebc0e195b10215 |   |   |
| 2026-09-30T12:18:52-05:00 | 2026-09-30T12:16:00-05:00 | 1104 | BCF-118256 | 26-0388 | HPW | HF-10 | 81520 | 30780 | 400 | 0xf46b519863a0ce17f89ce86ad15de94e8dc7406990da92609f83eb044dc99f6c |   |   |
| 2026-09-30T13:50:15-05:00 | 2026-09-30T13:44:00-05:00 | 1104 | BCF-118257 | 26-0388 | PPW | HF-05 | 83400 | 28800 | 200 | 0x480f1d66a2b965e444eb52222490526ac17f20368d97cf87e8be9510cd149377 |   |   |
| 2026-09-30T14:09:39-05:00 | 2026-09-30T14:06:00-05:00 | 1104 | BCF-118263 | 26-0421 | PPW | TR-15 | 83340 | 27460 | 0 | 0x7646c772f79192b9b7c821524684c8e10c667d0a1e61a981b463144ef3e3cfa5 |   |   |
| 2026-10-01T07:35:11-05:00 | 2026-10-01T07:31:00-05:00 | 1109 | 0094189 | 26-0417B | PST | TR-15 | 82460 | 27480 | 0 | 0x225d92edf2e4dbba8554ca59d8a246589c1890dc7ccdb90a5e3131bb7e5e2b35 |   |   |
| 2026-10-01T07:38:30-05:00 | 2026-10-01T07:31:00-05:00 | 1109 | 0094198 | 26-0417B | PST | TR-15 | 82460 | 27480 | 0 | 0xf1d7aa3e50b6d159b2898290d000fd613f697b7a4c6ae2831c6e8bf8f28389ef |   |   |
| 2026-10-01T08:36:16-05:00 | 2026-10-01T08:34:00-05:00 | 1104 | BCF-118264 | 26-0388 | PPW | HF-10 | 83400 | 30360 | 0 | 0x4c5fe7b3264c96869001279f4f25ef9c18181a25426520b9711865a8e72dd241 |   |   |
| 2026-10-01T09:21:33-05:00 | 2026-09-29T09:54:00-05:00 | 1104 | BCF-118230-R1 | 26-0421 | PPW | TR-11 | 86760 | 27620 | 0 | 0x196286ff334f0f7fb8d9a09b6b42ece80606a1c88234036b1059b2b6d0b471d8 | BCF-118230 | Tare corrected |
| 2026-10-01T09:44:14-05:00 | 2026-10-01T09:38:00-05:00 | 1104 | BCF-118267 | 26-0388 | PPW | HF-04 | 79920 | 30380 | 0 | 0x02ac555182f4712382789b5e391537e54e06c6145bddd804846c61e93d73118e |   |   |
| 2026-10-01T10:06:06-05:00 | 2026-10-01T10:03:00-05:00 | 1109 | 0094192 | 26-0389 | PCNS | HF-05 | 80260 | 28820 | 760 | 0xc886c308897cb03e75e7b35c47f609decbfa96a442a8336c1ab7a0f09e0eeea4 |   |   |
| 2026-10-01T10:34:00-05:00 | 2026-10-01T10:28:00-05:00 | 1109 | 0094193 | 26-0417B | PST | TR-22 | 84960 | 29020 | 0 | 0x920cf8a07821aa7fa48450514f3cb83b97b30b4be83e78535226141998fbe734 |   |   |
| 2026-10-01T11:02:10-05:00 | 2026-10-01T10:58:00-05:00 | 1109 | 0094197 | 26-0417B | PST | TR-12 | 81020 | 30340 | 0 | 0x36072152ecf3f14388e6169f7a9c7a95caf93cc7b181bfd04f5cba5315e10ecb |   |   |
| 2026-10-01T11:18:31-05:00 | 2026-10-01T11:12:00-05:00 | 1104 | BCF-118271 | 26-0421 | PPW | TR-21 | 83480 | 28000 | 400 | 0xa6d3e678941bf36194e09277fd94c6c083f556a61e5fc2f1a86cf5ac718c73aa |   |   |
| 2026-10-01T11:51:06-05:00 | 2026-10-01T11:49:00-05:00 | 1104 | BCF-118273 | 26-0421 | HPW | TR-18 | 86100 | 28460 | 0 | 0x0ad3c2eeb2eeb57ac0579f0abf57f924a1f255ddd9ec4a37f3459f1ec7e3b2b2 |   |   |
| 2026-10-01T13:24:57-05:00 | 2026-10-01T13:18:00-05:00 | 1109 | 0094201 | 26-0389 | PCNS | HF-05 | 86260 | 28580 | 0 | 0x8dec72f590ce9e91e5c715403a83dc90539fb4105024fdc47718bae17cc8da8c |   |   |
| 2026-10-01T14:07:26-05:00 | 2026-10-01T14:04:00-05:00 | 1104 | BCF-118278 | 26-0388 | PPW | HF-01 | 85520 | 27040 | 0 | 0x3069a25b2272eb5797765cf83701c9d22c542aab1ede5c46266c4ef25ef3cef9 |   |   |
| 2026-10-01T14:30:59-05:00 | 2026-10-01T14:25:00-05:00 | 1109 | 0094202 | 26-0389 | PST | HF-10 | 80700 | 30760 | 0 | 0x004458d44fbbeaa75a6e150bc2150a4b5740835113a7577d2207247ef782b494 |   |   |
| 2026-10-01T14:53:52-05:00 | 2026-10-01T14:48:00-05:00 | 1104 | BCF-118280 | 26-0421 | PPW | TR-11 | 82040 | 27540 | 0 | 0x0f91076a0c3f4bde655d2f3fb9df6cb2e094e8994c921e76a93b56112af3fb60 |   |   |
| 2026-10-02T07:54:13-05:00 | 2026-10-02T07:49:00-05:00 | 1104 | BCF-118282 | 26-0421 | PPW | TR-21 | 86840 | 28000 | 200 | 0x3ff7dfaac6a4523d14529b3432a25b0b10ee512785f88c4b244d39f85c89f05f |   |   |
| 2026-10-02T08:40:37-05:00 | 2026-10-02T08:36:00-05:00 | 1104 | BCF-118287 | 26-0388 | PPW | HF-04 | 86100 | 30320 | 760 | 0xb217b8aa2a6b614af2e2eb26512df1a1534db9cd71d6a818e62aea9fa3d96c64 |   |   |
| 2026-10-02T08:57:33-05:00 | 2026-10-02T08:51:00-05:00 | 1109 | 0094208 | 26-0417B | PST | TR-14 | 86720 | 27860 | 0 | 0x4bb480a6df5b380215ccfb9cd18e9f7a32c2f16accb88f1c64c75f9e22a75b7e |   |   |
| 2026-10-02T10:15:30-05:00 | 2026-10-02T10:12:00-05:00 | 1104 | BCF-118290 | 26-0388 | PPW | HF-02 | 84680 | 31380 | 0 | 0x6e63216365ee87251ef57355f8861f94572d5fa7fd4d20a328571d27d27298d6 |   |   |
| 2026-10-02T10:37:02-05:00 | 2026-10-02T10:33:00-05:00 | 1109 | 0094214 | 26-0389 | PCNS | HF-07 | 83740 | 28240 | 0 | 0xdeb975dcda65122fefba1d8ad71281775d7fea42ca459d40830af6d0d7552948 |   |   |
| 2026-10-02T12:34:47-05:00 | 2026-10-02T12:29:00-05:00 | 1109 | 0094216 | 26-0417B | PCNS | TR-12 | 82740 | 30180 | 0 | 0x54e81ca9cdcd2d9307a1ff7e9e8f2ea8765e243f1c338f0bab88074725cba74f |   |   |
| 2026-10-02T13:54:45-05:00 | 2026-10-02T13:49:00-05:00 | 1104 | BCF-118294 | 26-0421 | HPW | TR-14 | 86240 | 27900 | 0 | 0x8767428240a55c27981c43c65b257ace96659fa7199e6ac4c0d33e42874f74fc |   |   |
| 2026-10-02T14:42:59-05:00 | 2026-10-02T14:38:00-05:00 | 1104 | BCF-118298 | 26-0388 | HPW | HF-02 | 80960 | 31380 | 0 | 0x4a5472ba0df9bccb01de7dbdc84194cc07866b10daf340ed95ee2dc4a5cacc72 |   |   |
| 2026-10-02T15:33:01-05:00 | 2026-10-02T15:31:00-05:00 | 1104 | BCF-118302 | 26-0421 | PPW | TR-12 | 85520 | 30460 | 400 | 0x3ed2bfe02da74b0b55b48ce05bb04a6c8a5aaf47593a0b968c12b39bd3d9ac7f |   |   |
| 2026-10-02T15:37:58-05:00 | 2026-10-02T15:33:00-05:00 | 1109 | 0094220 | 26-0389 | PST | HF-08 | 80180 | 30840 | 0 | 0x2573653e4ce401e2acb655efd3ff9c2e55726bde336e2e4cac7f145adedd1045 |   |   |
| 2026-10-02T15:42:36-05:00 | 2026-10-02T15:37:00-05:00 | 1109 | 0094224 | 26-0417B | PCNS | TR-18 | 83280 | 28420 | 0 | 0x665266f2e655aa5d91dfa9e20dc2de448cbcdf5fdf32db2d0c14d9077f8b21ba |   |   |

… (7 more rows in the original file)

## test/TicketSettlement.t.sol

[Open the file](output/test/TicketSettlement.t.sol) · SOL file, 71 KB

```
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

… (the rest is in the original file)
```

## week40\_replay.xlsx

[Open the file](output/week40_replay.xlsx) · Excel workbook, 18 KB

**Sheet: Tickets**

| Week 40 replay: tickets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As at Thursday, 8 October 2026, 06:00 Central, just after the settlement run. Amounts in dollars. Times are Central. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The charge and the three credits are worked out when a ticket is recorded (C6). Only the lines marked Paid have moved any money. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Figures are from running the contract source in a simulator, checked against a separate calculation from the Schedule. Nothing was deployed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mill | Ticket no. | Agreement | Product | Net lb | Recorded | Status | Mill's charge | Land-owner | To landowner | Logger | To logger | Forester | To forester | Charge is | Remarks |
| 1104 | BCF-118204 | 26-0421 | PPW | 54060 | 2026-09-28 07:44 | Settled | 782.51 | 2052 | 156.77 | 3015 | 625.74 |   | 0 | Paid |   |
| 1104 | BCF-118208 | 26-0421 | PPW | 56460 | 2026-09-28 10:17 | Settled | 817.25 | 2052 | 163.73 | 3015 | 653.52 |   | 0 | Paid |   |
| 1104 | BCF-118211 | 26-0388 | HPW | 54480 | 2026-09-28 11:16 | Settled | 826.73 | 2031 | 202.99 | 3007 | 606.09 | 4002 | 17.65 | Paid |   |
| 1104 | BCF-118216 | 26-0388 | HPW | 51320 | 2026-09-28 13:29 | Settled | 778.79 | 2031 | 191.22 | 3007 | 570.94 | 4002 | 16.63 | Paid |   |
| 1104 | BCF-118219 | 26-0421 | PPW | 55680 | 2026-09-28 15:46 | Settled | 805.97 | 2052 | 161.47 | 3015 | 644.5 |   | 0 | Paid |   |
| 1104 | BCF-118222 | 26-0388 | HPW | 58160 | 2026-09-28 15:54 | Settled | 882.58 | 2031 | 216.71 | 3007 | 647.03 | 4002 | 18.84 | Paid |   |
| 1104 | BCF-118227 | 26-0388 | HPW | 52460 | 2026-09-29 08:51 | Settled | 796.08 | 2031 | 195.46 | 3007 | 583.62 | 4002 | 17 | Paid |   |
| 1104 | BCF-118230 | 26-0421 | PPW | 57140 | 2026-09-29 09:57 | Void | 827.11 | 2052 | 165.71 | 3015 | 661.4 |   | 0 | Released | Voided 1 Oct 09:15, weight. Replaced by BCF-118230-R1. |
| 1104 | BCF-118236 | 26-0388 | HPW | 54000 | 2026-09-29 10:48 | Settled | 819.45 | 2031 | 201.2 | 3007 | 600.75 | 4002 | 17.5 | Paid |   |
| 1104 | BCF-118241 | 26-0421 | PPW | 55520 | 2026-09-29 12:42 | Settled | 803.65 | 2052 | 161.01 | 3015 | 642.64 |   | 0 | Paid |   |
| 1104 | BCF-118242 | 26-0421 | PPW | 56220 | 2026-09-29 14:25 | Settled | 813.79 | 2052 | 163.04 | 3015 | 650.75 |   | 0 | Paid |   |
| 1104 | BCF-118243 | 26-0388 | PPW | 55400 | 2026-09-29 15:59 | Settled | 768.68 | 2031 | 159.28 | 3007 | 595.55 | 4002 | 13.85 | Paid |   |
| 1104 | BCF-118247 | 26-0421 | PPW | 53880 | 2026-09-30 08:35 | Settled | 779.91 | 2052 | 156.25 | 3015 | 623.66 |   | 0 | Paid |   |
| 1104 | BCF-118251 | 26-0388 | HPW | 54320 | 2026-09-30 08:39 | Settled | 824.31 | 2031 | 202.4 | 3007 | 604.31 | 4002 | 17.6 | Paid |   |
| 1104 | BCF-118256 | 26-0388 | HPW | 50340 | 2026-09-30 12:18 | Settled | 763.91 | 2031 | 187.57 | 3007 | 560.03 | 4002 | 16.31 | Paid |   |
| 1104 | BCF-118257 | 26-0388 | PPW | 54400 | 2026-09-30 13:50 | Settled | 754.8 | 2031 | 156.4 | 3007 | 584.8 | 4002 | 13.6 | Paid |   |
| 1104 | BCF-118263 | 26-0421 | PPW | 55880 | 2026-09-30 14:09 | Settled | 808.86 | 2052 | 162.05 | 3015 | 646.81 |   | 0 | Paid |   |
| 1104 | BCF-118264 | 26-0388 | PPW | 53040 | 2026-10-01 08:36 | Settled | 735.93 | 2031 | 152.49 | 3007 | 570.18 | 4002 | 13.26 | Paid |   |
| 1104 | BCF-118230-R1 | 26-0421 | PPW | 59140 | 2026-10-01 09:21 | Settled | 856.06 | 2052 | 171.51 | 3015 | 684.55 |   | 0 | Paid | Replaces BCF-118230. |
| 1104 | BCF-118267 | 26-0388 | PPW | 49540 | 2026-10-01 09:44 | Settled | 687.37 | 2031 | 142.43 | 3007 | 532.56 | 4002 | 12.38 | Paid |   |
| 1104 | BCF-118271 | 26-0421 | PPW | 55080 | 2026-10-01 11:18 | Settled | 797.28 | 2052 | 159.73 | 3015 | 637.55 |   | 0 | Paid |   |
| 1104 | BCF-118273 | 26-0421 | HPW | 57640 | 2026-10-01 11:51 | Settled | 881.89 | 2052 | 214.71 | 3015 | 667.18 |   | 0 | Paid |   |
| 1104 | BCF-118278 | 26-0388 | PPW | 58480 | 2026-10-01 14:07 | Settled | 811.41 | 2031 | 168.13 | 3007 | 628.66 | 4002 | 14.62 | Paid |   |
| 1104 | BCF-118280 | 26-0421 | PPW | 54500 | 2026-10-01 14:53 | Settled | 788.89 | 2052 | 158.05 | 3015 | 630.84 |   | 0 | Paid |   |
| 1104 | BCF-118282 | 26-0421 | PPW | 58640 | 2026-10-02 07:54 | Settled | 848.82 | 2052 | 170.06 | 3015 | 678.76 |   | 0 | Paid |   |
| 1104 | BCF-118287 | 26-0388 | PPW | 55020 | 2026-10-02 08:40 | Disputed | 763.41 | 2031 | 158.18 | 3007 | 591.47 | 4002 | 13.76 | Committed | Held by 3007: wrong agreement. |
| 1104 | BCF-118290 | 26-0388 | PPW | 53300 | 2026-10-02 10:15 | Settled | 739.54 | 2031 | 153.24 | 3007 | 572.98 | 4002 | 13.32 | Paid |   |
| 1104 | BCF-118294 | 26-0421 | HPW | 58340 | 2026-10-02 13:54 | Settled | 892.61 | 2052 | 217.32 | 3015 | 675.29 |   | 0 | Paid |   |
| 1104 | BCF-118298 | 26-0388 | HPW | 49580 | 2026-10-02 14:42 | Settled | 752.38 | 2031 | 184.74 | 3007 | 551.58 | 4002 | 16.06 | Paid |   |
| 1104 | BCF-118302 | 26-0421 | PPW | 54660 | 2026-10-02 15:33 | Settled | 791.2 | 2052 | 158.51 | 3015 | 632.69 |   | 0 | Paid |   |
| 1104 | BCF-118307 | 26-0388 | PPW | 56520 | 2026-10-05 08:40 | Recorded | 784.22 | 2031 | 162.5 | 3007 | 607.59 | 4002 | 14.13 | Committed | In review until 8 Oct 08:40, after the run. |
| 1104 | BCF-118310 | 26-0388 | PPW | 51660 | 2026-10-05 08:40 | Recorded | 716.79 | 2031 | 148.52 | 3007 | 555.35 | 4002 | 12.92 | Committed | In review until 8 Oct 08:40, after the run. |
| 1104 | BCF-118316 | 26-0421 | PPW | 49100 | 2026-10-05 08:41 | Recorded | 710.72 | 2052 | 142.39 | 3015 | 568.33 |   | 0 | Committed | In review until 8 Oct 08:41, after the run. |
| 1104 | BCF-118322 | 26-0421 | PPW | 51520 | 2026-10-05 08:42 | Recorded | 745.75 | 2052 | 149.41 | 3015 | 596.34 |   | 0 | Committed | In review until 8 Oct 08:42, after the run. |
| 1109 | 0094130 | 26-0417 | PCNS | 54520 | 2026-09-28 10:03 | Settled | 1086.32 | 2044 | 386.41 | 3015 | 656.97 | 4006 | 42.94 | Paid |   |
| 1109 | 0094134 | 26-0389 | PCNS | 54140 | 2026-09-28 11:02 | Settled | 1059.79 | 2031 | 408.43 | 3007 | 615.84 | 4002 | 35.52 | Paid |   |
| 1109 | 0094137 | 26-0417 | PCNS | 51800 | 2026-09-28 11:08 | Settled | 1032.12 | 2044 | 367.14 | 3015 | 624.19 | 4006 | 40.79 | Paid |   |
| 1109 | 0094143 | 26-0389 | PCNS | 50220 | 2026-09-28 11:43 | Settled | 983.05 | 2031 | 378.86 | 3007 | 571.25 | 4002 | 32.94 | Paid |   |
| 1109 | 0094144 | 26-0389 | PST | 52500 | 2026-09-28 13:06 | Settled | 1275.75 | 2031 | 624.28 | 3007 | 597.19 | 4002 | 54.28 | Paid |   |
| 1109 | 0094146 | 26-0417 | PCNS | 55880 | 2026-09-28 15:23 | Settled | 1113.41 | 2044 | 396.05 | 3015 | 673.35 | 4006 | 44.01 | Paid |   |
| 1109 | 0094150 | 26-0389 | PST | 57260 | 2026-09-29 06:28 | Settled | 1391.42 | 2031 | 680.88 | 3007 | 651.33 | 4002 | 59.21 | Paid |   |
| 1109 | 0094156 | 26-0417 | PST | 56740 | 2026-09-29 11:21 | Settled | 1381.62 | 2044 | 628.11 | 3015 | 683.72 | 4006 | 69.79 | Paid |   |
| 1109 | 0094157 | 26-0389 | PCNS | 52960 | 2026-09-29 11:47 | Settled | 1036.69 | 2031 | 399.53 | 3007 | 602.42 | 4002 | 34.74 | Paid |   |
| 1109 | 0094160 | 26-0417 | PCNS | 54120 | 2026-09-29 11:52 | Settled | 1078.35 | 2044 | 383.58 | 3015 | 652.15 | 4006 | 42.62 | Paid |   |
| 1109 | 0094164 | 26-0389 | PST | 51760 | 2026-09-29 13:07 | Settled | 1257.77 | 2031 | 615.48 | 3007 | 588.77 | 4002 | 53.52 | Paid |   |
| 1109 | 0094168 | 26-0417 | PCNS | 56420 | 2026-09-29 13:45 | Settled | 1124.17 | 2044 | 399.88 | 3015 | 679.86 | 4006 | 44.43 | Paid |   |
| 1109 | 0094173 | 26-0417 | PCNS | 52580 | 2026-09-30 07:04 | Void | 1047.66 | 2044 | 372.66 | 3015 | 633.59 | 4006 | 41.41 | Released | Voided 5 Oct 11:32, product or grade. Replaced by 0094173-R1. |
| 1109 | 0094175 | 26-0417 | PCNS | 53240 | 2026-09-30 07:55 | Settled | 1060.81 | 2044 | 377.34 | 3015 | 641.54 | 4006 | 41.93 | Paid |   |
| 1109 | 0094178 | 26-0417 | PST | 54900 | 2026-09-30 10:27 | Settled | 1336.82 | 2044 | 607.74 | 3015 | 661.55 | 4006 | 67.53 | Paid |   |
| 1109 | 0094181 | 26-0389 | PCNS | 51900 | 2026-09-30 10:57 | Settled | 1015.94 | 2031 | 391.53 | 3007 | 590.36 | 4002 | 34.05 | Paid | Dispute withdrawn. |
| 1109 | 0094183 | 26-0389 | PST | 57000 | 2026-09-30 11:46 | Settled | 1385.11 | 2031 | 677.79 | 3007 | 648.38 | 4002 | 58.94 | Paid |   |
| 1109 | 0094189 | 26-0417B | PST | 54980 | 2026-10-01 07:35 | Settled | 1348.39 | 2044 | 617.29 | 3015 | 662.51 | 4006 | 68.59 | Paid |   |
| 1109 | 0094198 | 26-0417B | PST | 54980 | 2026-10-01 07:38 | Void | 1348.39 | 2044 | 617.29 | 3015 | 662.51 | 4006 | 68.59 | Released | Voided 1 Oct 17:05, duplicate. Not replaced. |
| 1109 | 0094192 | 26-0389 | PCNS | 50680 | 2026-10-01 10:06 | Settled | 992.07 | 2031 | 382.33 | 3007 | 576.49 | 4002 | 33.25 | Paid |   |
| 1109 | 0094193 | 26-0417B | PST | 55940 | 2026-10-01 10:34 | Settled | 1371.93 | 2044 | 628.06 | 3015 | 674.08 | 4006 | 69.79 | Paid |   |

… (16 more rows in the original file)

**Sheet: Balances**

| Week 40 replay: balances |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| As at Thursday, 8 October 2026, 06:00 Central, just after the settlement run. Amounts in dollars. No one has drawn any money. |   |   |   |   |   |   |   |   |
| A mill can take back its deposit less what is committed to tickets in review or in dispute (C5.1). |   |   |   |   |   |   |   |   |
| The check column works each balance out again from the Tickets sheet. It should be nil throughout. |   |   |   |   |   |   |   |   |
| Member no. | Member | Kind | Deposits paid in | Deposit remaining | Committed | Could take back | Credit balance | Check against Tickets |
| 1000 | Causeway Timber Settlement, LLC | Operator |   |   |   |   | 0 | 0 |
| 1104 | Bayou Canot Fiber, LLC | Mill | 27500 | 5089.35 | 3720.89 | 1368.46 |   | 0 |
| 1109 | Escatawpa Lumber Company | Mill | 37500 | 4488.2 | 2366.73 | 2121.47 |   | 0 |
| 2031 | Chastang Bluff Timberlands, LLC | Landowner |   |   |   |   | 8689.04 | 0 |
| 2044 | St. Elmo Tree Farm, LP | Landowner |   |   |   |   | 7635.18 | 0 |
| 2052 | Perdido Ridge Land Holdings, LLC | Landowner |   |   |   |   | 2374.21 | 0 |
| 3007 | Halls Fork Logging, Inc. | Logger |   |   |   |   | 15436.5 | 0 |
| 3015 | Three Rivers Timber Harvesting, LLC | Logger |   |   |   |   | 19683.5 | 0 |
| 4002 | Stockton Forestry Consultants | Forester |   |   |   |   | 755.57 | 0 |
| 4006 | Longleaf Resource Management, Inc. | Forester |   |   |   |   | 848.38 | 0 |
|   | Total |   | 65000 | 9577.55 | 6087.62 | 3489.93 | 55422.4 | 0 |
|   | Held by the contract: deposits remaining plus credits |   |   |   |   |   | 65000 |   |
|   | Less deposits paid in (should be nil) |   |   |   |   |   | 0 |   |
