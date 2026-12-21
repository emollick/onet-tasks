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
        if (position == 0) revert NoStandingDispute(ticketKey, memberNo);

        _disputes[ticketKey][position - 1].withdrawnAt = uint64(block.timestamp);
        _standing[ticketKey][memberNo] = 0;
        ticket.standingDisputes -= 1;
        if (ticket.standingDisputes == 0) ticket.status = TicketStatus.Recorded;
        emit DisputeWithdrawn(ticketKey, memberNo);
    }

    /// @notice Voids a ticket and releases its charge. The mill may do this from its main address at any time before
    ///         the ticket is settled, disputed or not. The ticket keeps its particulars (C4.3).
    /// @param ticketKey The ticket.
    /// @param reason 1 weight, 2 product or grade, 3 wrong agreement, 4 duplicate, 5 other.
    function voidTicket(bytes32 ticketKey, uint8 reason) external {
        uint32 memberNo = _callerMemberNo();
        Ticket storage ticket = _openTicket(ticketKey);
        if (memberNo != ticket.millNo) revert NotTheMill(ticketKey, memberNo);
        _requireReason(reason);

        ticket.status = TicketStatus.Void;
        ticket.voidReason = reason;
        ticket.finishedAt = uint64(block.timestamp);
        _committed[memberNo] -= _chargeOf(ticket);
        emit TicketVoided(ticketKey, reason);
    }

    /// @notice Settles every ticket in the list that can be settled and passes over the rest (C5.2). Anyone may call
    ///         this. Tickets are taken in the order given, which matters only where a deposit cannot cover them all.
    /// @dev Calls no other contract. Money moves only when a member draws its credit.
    /// @param ticketKeys The tickets. Keys that are unknown, repeated or not ready do no harm.
    /// @return settledCount How many were settled by this call.
    function settle(bytes32[] calldata ticketKeys) external override returns (uint256 settledCount) {
        for (uint256 i = 0; i < ticketKeys.length; ++i) {
            if (_trySettle(ticketKeys[i])) ++settledCount;
        }
    }

    // ------------------------------------------------------------------------------------------------------- Money

    /// @notice Pays into the calling mill's deposit from its main address (C5.1). The mill must first approve this
    ///         contract to take the amount. A suspended mill may still pay in (C1.2).
    /// @param amount Settlement dollar units.
    function payDeposit(uint256 amount) external {
        uint32 millNo = _callerMemberNo();
        if (registry.kindOf(millNo) != IMemberRegistry.Kind.Mill) revert WrongKind(millNo, IMemberRegistry.Kind.Mill);
        if (amount == 0) revert ZeroAmount();
        _deposits[millNo] += amount;
        emit DepositPaid(millNo, msg.sender, amount);
        if (!settlementDollar.transferFrom(msg.sender, address(this), amount)) revert TransferFailed();
    }

    /// @notice Returns to the calling mill, at its main address, part of the deposit that is not committed (C5.1).
    /// @param amount Settlement dollar units, at most `withdrawableDepositOf` the mill.
    function withdrawDeposit(uint256 amount) external {
        uint32 millNo = _callerMemberNo();
        if (amount == 0) revert ZeroAmount();
        uint256 available = _uncommitted(millNo);
        if (amount > available) revert ExceedsAvailable(amount, available);
        _deposits[millNo] -= amount;
        emit DepositWithdrawn(millNo, msg.sender, amount);
        if (!settlementDollar.transfer(msg.sender, amount)) revert TransferFailed();
    }

    /// @notice Pays the calling member all or part of its credit, at its main address (C5.4).
    /// @param amount Settlement dollar units, at most `creditOf` the member.
    function withdrawCredit(uint256 amount) external {
        uint32 memberNo = _callerMemberNo();
        if (amount == 0) revert ZeroAmount();
        uint256 available = _credits[memberNo];
        if (amount > available) revert ExceedsAvailable(amount, available);
        _credits[memberNo] = available - amount;
        emit CreditWithdrawn(memberNo, msg.sender, amount);
        if (!settlementDollar.transfer(msg.sender, amount)) revert TransferFailed();
    }

    // ------------------------------------------------------------------------------------------------------- Reads

    /// @notice Key under which a mill's ticket is kept. The mill is part of it, so two mills may use the same ticket
    ///         number (C3.3).
    /// @param millNo The mill.
    /// @param ticketNo The ticket number, ASCII and left-aligned.
    /// @return keccak256(abi.encode(millNo, ticketNo))
    function ticketKeyOf(uint32 millNo, bytes32 ticketNo) external pure override returns (bytes32) {
        return _ticketKey(millNo, ticketNo);
    }

    /// @notice Status of a ticket. `None` if it was never recorded (C7.3).
    /// @param ticketKey The ticket.
    /// @return The status.
    function statusOf(bytes32 ticketKey) external view override returns (TicketStatus) {
        return _tickets[ticketKey].status;
    }

    /// @notice Everything held about a ticket, void tickets included (C4.3, C7.3). All zero if never recorded. The
    ///         three amounts are fixed at recording, add up to the mill's charge, and are credited only on settlement.
    /// @param ticketKey The ticket.
    /// @return The ticket.
    function ticketOf(bytes32 ticketKey) external view returns (Ticket memory) {
        return _tickets[ticketKey];
    }

    /// @notice Every dispute raised on a ticket, in order, those withdrawn included (C7.1, C7.3).
    /// @param ticketKey The ticket.
    /// @return The disputes.
    function disputesOf(bytes32 ticketKey) external view returns (Dispute[] memory) {
        return _disputes[ticketKey];
    }

    /// @notice The parties, fee and dates of an agreement (C7.3). All zero if never opened.
    /// @param agreementNo The agreement.
    /// @return The agreement.
    function agreementOf(bytes32 agreementNo) external view returns (Agreement memory) {
        return _agreements[agreementNo];
    }

    /// @notice The rates of a product under an agreement (C7.3). `covered` is false if it is not in the agreement.
    /// @param agreementNo The agreement.
    /// @param product The product code.
    /// @return The rates.
    function rateOf(bytes32 agreementNo, uint8 product) external view returns (Rate memory) {
        return _rates[agreementNo][product];
    }

    /// @notice What remains of a mill's deposit, committed charges included (C5.1).
    /// @param millNo The mill.
    /// @return Settlement dollar units.
    function depositOf(uint32 millNo) external view returns (uint256) {
        return _deposits[millNo];
    }

    /// @notice Charges of a mill's tickets that are neither settled nor void (C3.4). May exceed its deposit.
    /// @param millNo The mill.
    /// @return Settlement dollar units.
    function committedOf(uint32 millNo) external view returns (uint256) {
        return _committed[millNo];
    }

    /// @notice What a mill may take back now: its deposit less its committed charges, or nothing (C5.1).
    /// @param millNo The mill.
    /// @return Settlement dollar units.
    function withdrawableDepositOf(uint32 millNo) external view returns (uint256) {
        return _uncommitted(millNo);
    }

    /// @notice What a member has been credited and has not yet drawn (C5.4).
    /// @param memberNo The member.
    /// @return Settlement dollar units.
    function creditOf(uint32 memberNo) external view returns (uint256) {
        return _credits[memberNo];
    }

    // -------------------------------------------------------------------------------------------- Who may do what

    /// @dev Member number of the caller (C1.1). Never 0: scale keys, retired main addresses and strangers are refused.
    function _callerMemberNo() private view returns (uint32 memberNo) {
        memberNo = registry.memberOf(msg.sender);
        if (memberNo == 0) revert NotAMember(msg.sender);
    }

    function _requireOperator() private view {
        uint32 memberNo = _callerMemberNo();
        if (memberNo != operatorNo) revert NotTheOperator(memberNo);
    }

    /// @dev A member may be named in an agreement if it is of the right kind (C2.1) and not suspended (C1.2).
    function _requireEligible(uint32 memberNo, IMemberRegistry.Kind kind) private view {
        if (registry.kindOf(memberNo) != kind) revert WrongKind(memberNo, kind);
        if (!registry.isActive(memberNo)) revert MemberSuspended(memberNo);
    }

    function _requireReason(uint8 reason) private pure {
        if (reason == 0 || reason > LAST_REASON) revert InvalidReason(reason);
    }

    function _openedAgreement(bytes32 agreementNo) private view returns (Agreement storage agreement) {
        agreement = _agreements[agreementNo];
        if (agreement.openedAt == 0) revert UnknownAgreement(agreementNo);
    }

    /// @dev A ticket that is recorded or disputed, and so neither settled nor void.
    function _openTicket(bytes32 ticketKey) private view returns (Ticket storage ticket) {
        ticket = _tickets[ticketKey];
        TicketStatus status = ticket.status;
        if (status != TicketStatus.Recorded && status != TicketStatus.Disputed) {
            revert TicketNotOpen(ticketKey, status);
        }
    }

    // ------------------------------------------------------------------------------------------- Parts of the above

    function _setRate(bytes32 agreementNo, ProductRate calldata input) private {
        uint8 product = input.product;
        Rate storage rate = _rates[agreementNo][product];
        if (product == 0 || product > LAST_PRODUCT || rate.covered) revert InvalidProduct(product);
        if (input.stumpageRate % CENT != 0 || input.cutAndHaulRate % CENT != 0) revert RateNotInCents(product);
        rate.covered = true;
        rate.stumpageRate = input.stumpageRate;
        rate.cutAndHaulRate = input.cutAndHaulRate;
        emit ProductRateSet(agreementNo, product, input.stumpageRate, input.cutAndHaulRate);
    }

    /// @dev Links a void ticket to its one replacement (C4.4). `voidKey` is under the same mill as `replacement`.
    function _markReplaced(bytes32 voidKey, TicketInput calldata replacement) private {
        Ticket storage original = _tickets[voidKey];
        if (
            original.status != TicketStatus.Void || original.agreementNo != replacement.agreementNo
                || original.replacedBy != bytes32(0)
        ) revert CannotReplace(voidKey);
        original.replacedBy = replacement.ticketNo;
    }

    function _storeTicket(bytes32 ticketKey, uint32 millNo, TicketInput calldata input) private {
        Ticket storage ticket = _tickets[ticketKey];
        ticket.agreementNo = input.agreementNo;
        ticket.ticketNo = input.ticketNo;
        ticket.imageHash = input.imageHash;
        ticket.replaces = input.replaces;
        ticket.millNo = millNo;
        ticket.status = TicketStatus.Recorded;
        ticket.product = input.product;
        ticket.grossLb = input.grossLb;
        ticket.tareLb = input.tareLb;
        ticket.deductLb = input.deductLb;
        ticket.scaledAt = input.scaledAt;
        ticket.recordedAt = uint64(block.timestamp);
        ticket.reviewEndsAt = uint64(block.timestamp) + REVIEW_PERIOD;
    }

    /// @dev Works out and stores the three credits (C6). Their sum is the mill's charge.
    function _storeAmounts(bytes32 ticketKey, Agreement storage agreement, TicketInput calldata input)
        private
        returns (uint256 charge)
    {
        Rate storage rate = _rates[input.agreementNo][input.product];
        if (!rate.covered) revert ProductNotCovered(input.agreementNo, input.product);

        uint256 grossLb = input.grossLb;
        uint256 offLb = uint256(input.tareLb) + input.deductLb;
        if (grossLb <= offLb) revert NoNetWeight(input.grossLb, input.tareLb, input.deductLb);
        uint256 netLb = grossLb - offLb;

        uint256 stumpage = _toNearestCent(netLb * rate.stumpageRate, LB_PER_TON);
        uint256 cutAndHaul = _toNearestCent(netLb * rate.cutAndHaulRate, LB_PER_TON);
        uint256 fee = _toNearestCent(stumpage * agreement.foresterFeeBps, BPS);

        Ticket storage ticket = _tickets[ticketKey];
        ticket.toLandowner = stumpage - fee;
        ticket.toLogger = cutAndHaul;
        ticket.toForester = fee;
        charge = stumpage + cutAndHaul;
    }

    function _emitRecorded(bytes32 ticketKey, uint256 charge, TicketInput calldata input) private {
        Ticket storage ticket = _tickets[ticketKey];
        emit TicketRecorded(
            ticketKey,
            input.agreementNo,
            ticket.millNo,
            input.ticketNo,
            charge,
            ticket.reviewEndsAt,
            input.imageHash,
            input.replaces
        );
        emit TicketParticulars(ticketKey, input.product, input.grossLb, input.tareLb, input.deductLb, input.scaledAt);
    }

    /// @dev Settles one ticket in full, or returns false and changes nothing (C5.2, C5.3).
    function _trySettle(bytes32 ticketKey) private returns (bool) {
        Ticket storage ticket = _tickets[ticketKey];
        if (ticket.status != TicketStatus.Recorded || block.timestamp < ticket.reviewEndsAt) return false;
        uint32 millNo = ticket.millNo;
        uint256 charge = _chargeOf(ticket);
        if (_deposits[millNo] < charge) return false;

        ticket.status = TicketStatus.Settled;
        ticket.finishedAt = uint64(block.timestamp);
        _deposits[millNo] -= charge;
        _committed[millNo] -= charge;

        Agreement storage agreement = _agreements[ticket.agreementNo];
        _credits[agreement.landownerNo] += ticket.toLandowner;
        _credits[agreement.loggerNo] += ticket.toLogger;
        // Nil where there is no forester, so nothing is ever credited to member 0.
        if (ticket.toForester != 0) _credits[agreement.foresterNo] += ticket.toForester;
        emit TicketSettled(ticketKey, ticket.agreementNo, ticket.toLandowner, ticket.toLogger, ticket.toForester);
        return true;
    }

    function _chargeOf(Ticket storage ticket) private view returns (uint256) {
        return ticket.toLandowner + ticket.toLogger + ticket.toForester;
    }

    function _uncommitted(uint32 millNo) private view returns (uint256) {
        uint256 held = _deposits[millNo];
        uint256 committed = _committed[millNo];
        return held > committed ? held - committed : 0;
    }

    function _ticketKey(uint32 millNo, bytes32 ticketNo) private pure returns (bytes32) {
        return keccak256(abi.encode(millNo, ticketNo));
    }

    /// @dev `numerator / denominator` in settlement dollar units, to the nearest cent, half a cent going up (C6.1).
    ///      Every denominator used here is even, so half a cent is exact.
    function _toNearestCent(uint256 numerator, uint256 denominator) private pure returns (uint256) {
        uint256 oneCent = denominator * CENT;
        return (numerator + oneCent / 2) / oneCent * CENT;
    }
}
