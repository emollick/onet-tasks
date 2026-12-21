// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.28;

import {Ownable} from "@openzeppelin/contracts/access/Ownable.sol";
import {Ownable2Step} from "@openzeppelin/contracts/access/Ownable2Step.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {EIP712} from "@openzeppelin/contracts/utils/cryptography/EIP712.sol";
import {MerkleProof} from "@openzeppelin/contracts/utils/cryptography/MerkleProof.sol";
import {SignatureChecker} from "@openzeppelin/contracts/utils/cryptography/SignatureChecker.sol";

/// @title  DogRiverRoyalties
/// @notice Pays Dog River Music Administration clients their royalties in USDC on Base.
///         One contract, kept. A statement is added each quarter and earlier ones stay open.
///
/// LIFE OF A STATEMENT
///   1. Posted.  The owner posts a fingerprint (Merkle root) of every client's line, the total and
///               the opening time, at least 7 days ahead. 7 days always contains 5 weekdays; allow
///               longer when a bank holiday falls in the window (client terms, section 8).
///   2. Review.  Until it opens, the owner can take one client's line out, or cancel the whole
///               statement and post a corrected one under a new number.
///   3. Open.    Once the opening time has passed and the USDC is here, anybody can open it, and the
///               first collection opens it if nobody has. From then on it is final.
///   4. Collect. Each line can be collected once, by the client's registered wallet only, with no
///               deadline. The client may sign a message instead of sending a transaction, so that
///               someone else (our hot wallet) pays the network fee.
///
/// WHAT THE OWNER CANNOT DO, at any time after a statement has opened
///   - change or cancel it, or stop it being collected (there is no pause);
///   - take client money back. Only USDC above everything owed can be returned;
///   - move a client to another wallet without 7 days' public notice, during which the current
///     wallet can still collect and can refuse the change.
///   The single exception is turnOver(): a line nobody has collected for the whole holding period
///   can be handed over as unclaimed property in the client's name (client terms, section 11).
///
/// PRIVACY
///   No names are stored. Clients are known here by a random reference. Amounts are not visible
///   when a statement is posted, but USDC transfers are public, so each amount can be seen next to
///   the wallet that received it once it has been collected.
///
/// The owner must be a contract (the company Safe), never one person's key.
/// Amounts are raw USDC units: 1 USDC = 1,000,000.
contract DogRiverRoyalties is Ownable2Step, EIP712 {
    using SafeERC20 for IERC20;

    // ------------------------------------------------------------------ types

    // One client's line on one statement. A client has at most one line per statement.
    // Merkle leaf: OpenZeppelin StandardMerkleTree, ["bytes32","bytes32","uint256","bytes32"],
    // in this order. The random salt stops anyone guessing amounts from the published root.
    struct Line {
        bytes32 statementId;
        bytes32 payee;
        uint256 amount;
        bytes32 salt;
    }

    struct Statement {
        bytes32 root;         // zero if never posted, or cancelled
        bytes32 recordHash;   // SHA-256 of the workbook the statement was made from
        uint256 total;        // everything owed on the statement
        uint256 lineCount;    // number of clients on the statement
        uint256 collected;    // paid to clients so far
        uint256 turnedOver;   // handed over as unclaimed property so far
        uint256 linesSettled; // lines collected or handed over so far
        uint256 opensAt;      // earliest opening time; never zero once the number has been used
        uint256 openedAt;     // zero until open
    }

    enum LineStatus {
        Unsettled,
        Collected,
        Withdrawn,
        TurnedOver
    }

    struct WalletChange {
        address newWallet;
        uint256 effectiveAt;
    }

    // -------------------------------------------------------------- constants

    uint256 public constant REVIEW_PERIOD = 7 days;
    uint256 public constant MAX_OPENING_DELAY = 60 days;
    uint256 public constant WALLET_CHANGE_DELAY = 7 days;
    uint256 public constant MIN_HOLDING_PERIOD = 365 days;

    bytes32 public constant COLLECT_TYPEHASH =
        keccak256("Collect(bytes32 statementId,bytes32 payee,uint256 amount,uint256 deadline)");

    // ---------------------------------------------------------------- storage

    IERC20 public immutable usdc;

    /// How long a line must go uncollected before it may be turned over. Fixed at deployment.
    uint256 public immutable holdingPeriod;

    /// USDC owed on open statements. Can only leave by collection or turnOver.
    uint256 public reserved;

    /// USDC owed on statements that are posted but not open yet.
    uint256 public committed;

    /// Running totals over every statement ever opened. opened == collected + turned over + reserved.
    uint256 public totalOpened;
    uint256 public totalCollected;
    uint256 public totalTurnedOver;

    /// Client reference => wallet that can collect.
    mapping(bytes32 payee => address) public walletOf;
    mapping(bytes32 payee => WalletChange) public pendingWalletChange;

    mapping(bytes32 statementId => Statement) private _statements;
    mapping(bytes32 statementId => mapping(bytes32 payee => LineStatus)) public lineStatus;

    // ----------------------------------------------------------------- events

    event WalletRegistered(bytes32 indexed payee, address indexed wallet);
    event WalletChangeProposed(
        bytes32 indexed payee, address indexed currentWallet, address indexed newWallet, uint256 effectiveAt
    );
    event WalletChangeCancelled(bytes32 indexed payee, address indexed cancelledBy);
    event WalletChanged(bytes32 indexed payee, address indexed oldWallet, address indexed newWallet);

    event StatementPosted(
        bytes32 indexed statementId,
        bytes32 root,
        uint256 total,
        uint256 lineCount,
        uint256 opensAt,
        bytes32 recordHash
    );
    event LineWithdrawn(bytes32 indexed statementId, bytes32 indexed payee, uint256 amount);
    event StatementCancelled(bytes32 indexed statementId);
    event StatementOpened(bytes32 indexed statementId, uint256 total, uint256 lineCount);

    event Collected(bytes32 indexed statementId, bytes32 indexed payee, address indexed wallet, uint256 amount);
    event TurnedOver(bytes32 indexed statementId, bytes32 indexed payee, address indexed to, uint256 amount);
    event SurplusReturned(address indexed to, uint256 amount);

    // ----------------------------------------------------------------- errors

    error NotAContract(address account);
    error HoldingPeriodTooShort();
    error OwnerCannotBeRemoved();
    error LengthMismatch();
    error BadAddress();
    error BadStatement();
    error WalletAlreadyRegistered(bytes32 payee);
    error WalletNotRegistered(bytes32 payee);
    error ChangeAlreadyPending(bytes32 payee);
    error NoChangePending(bytes32 payee);
    error ChangeNotDueYet(uint256 effectiveAt);
    error NotAllowed();
    error StatementNumberUsed(bytes32 statementId);
    error BadOpeningTime();
    error StatementNotPosted(bytes32 statementId);
    error StatementIsFinal(bytes32 statementId);
    error StatementNotOpen(bytes32 statementId);
    error NotFundedYet(uint256 shortBy);
    error LineNotOnStatement();
    error LineAlreadySettled(LineStatus status);
    error SignatureExpired();
    error BadSignature();
    error HoldingPeriodNotOver(uint256 endsAt);
    error NoSurplus();

    // ------------------------------------------------------------------ setup

    /// @param usdc_          USDC on this network. Base: 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913
    /// @param companySafe    The company Safe on this network. It must already exist.
    /// @param holdingPeriod_ Seconds before an uncollected line may be turned over, e.g. 1095 days.
    constructor(IERC20 usdc_, address companySafe, uint256 holdingPeriod_)
        Ownable(companySafe)
        EIP712("DogRiverRoyalties", "1")
    {
        if (address(usdc_).code.length == 0) revert NotAContract(address(usdc_));
        if (companySafe.code.length == 0) revert NotAContract(companySafe);
        if (holdingPeriod_ < MIN_HOLDING_PERIOD) revert HoldingPeriodTooShort();
        usdc = usdc_;
        holdingPeriod = holdingPeriod_;
    }

    /// The owner can move to a new Safe, which then has to accept. It cannot be one person's key.
    function transferOwnership(address newOwner) public override onlyOwner {
        if (newOwner.code.length == 0) revert NotAContract(newOwner);
        super.transferOwnership(newOwner);
    }

    /// Without an owner no further statement could be added, so this is switched off.
    function renounceOwnership() public view override onlyOwner {
        revert OwnerCannotBeRemoved();
    }

    // ---------------------------------------------------------------- wallets

    /// @notice First-time registration. Takes effect at once; it cannot replace an existing wallet.
    ///         Two clients may share a wallet. Their lines stay separate.
    function registerWallets(bytes32[] calldata payees, address[] calldata wallets) external onlyOwner {
        if (payees.length != wallets.length) revert LengthMismatch();
        for (uint256 i = 0; i < payees.length; i++) {
            _checkWallet(wallets[i]);
            if (walletOf[payees[i]] != address(0)) revert WalletAlreadyRegistered(payees[i]);
            walletOf[payees[i]] = wallets[i];
            emit WalletRegistered(payees[i], wallets[i]);
        }
    }

    /// @notice Start moving a client to a new wallet, on their written request. Nothing changes for
    ///         7 days, and the current wallet can still collect during that time.
    function proposeWalletChange(bytes32 payee, address newWallet) external onlyOwner {
        address current = walletOf[payee];
        if (current == address(0)) revert WalletNotRegistered(payee);
        if (pendingWalletChange[payee].effectiveAt != 0) revert ChangeAlreadyPending(payee);
        _checkWallet(newWallet);
        if (newWallet == current) revert BadAddress();

        uint256 effectiveAt = block.timestamp + WALLET_CHANGE_DELAY;
        pendingWalletChange[payee] = WalletChange({newWallet: newWallet, effectiveAt: effectiveAt});
        emit WalletChangeProposed(payee, current, newWallet, effectiveAt);
    }

    /// @notice Stop a change. The client's current wallet can do this as well as the owner, so nobody
    ///         who still controls their wallet can be moved off it against their will.
    function cancelWalletChange(bytes32 payee) external {
        if (pendingWalletChange[payee].effectiveAt == 0) revert NoChangePending(payee);
        if (msg.sender != owner() && msg.sender != walletOf[payee]) revert NotAllowed();
        delete pendingWalletChange[payee];
        emit WalletChangeCancelled(payee, msg.sender);
    }

    /// @notice Complete a change once the 7 days are up. Anybody can call this.
    function completeWalletChange(bytes32 payee) external {
        WalletChange memory change = pendingWalletChange[payee];
        if (change.effectiveAt == 0) revert NoChangePending(payee);
        if (block.timestamp < change.effectiveAt) revert ChangeNotDueYet(change.effectiveAt);

        address oldWallet = walletOf[payee];
        delete pendingWalletChange[payee];
        walletOf[payee] = change.newWallet;
        emit WalletChanged(payee, oldWallet, change.newWallet);
    }

    // ------------------------------------------------------------- statements

    /// @notice Post a statement for review.
    /// @param statementId Batch number as text, e.g. "ST-2026Q1-01" (ethers.encodeBytes32String).
    ///                    A number can be used once only; a corrected statement takes the next one.
    /// @param root        Root of the Merkle tree of lines.
    /// @param total       Sum of all the lines, in raw USDC units.
    /// @param lineCount   Number of lines.
    /// @param opensAt     Unix time from which the statement can open.
    /// @param recordHash  SHA-256 of the workbook behind the statement, so it can be proved unaltered.
    function postStatement(
        bytes32 statementId,
        bytes32 root,
        uint256 total,
        uint256 lineCount,
        uint256 opensAt,
        bytes32 recordHash
    ) external onlyOwner {
        Statement storage s = _statements[statementId];
        if (s.opensAt != 0) revert StatementNumberUsed(statementId);
        if (root == bytes32(0) || total == 0 || lineCount == 0) revert BadStatement();
        if (opensAt < block.timestamp + REVIEW_PERIOD) revert BadOpeningTime();
        if (opensAt > block.timestamp + MAX_OPENING_DELAY) revert BadOpeningTime();

        s.root = root;
        s.recordHash = recordHash;
        s.total = total;
        s.lineCount = lineCount;
        s.opensAt = opensAt;
        committed += total;
        emit StatementPosted(statementId, root, total, lineCount, opensAt, recordHash);
    }

    /// @notice Take one client's line out before the statement opens, so that a question about one
    ///         line never delays anybody else. The client is then paid on a later statement or by check.
    function withdrawLine(Line calldata line, bytes32[] calldata proof) external onlyOwner {
        Statement storage s = _postedStatement(line.statementId);
        if (s.openedAt != 0) revert StatementIsFinal(line.statementId);
        _checkLine(s, line, proof);

        lineStatus[line.statementId][line.payee] = LineStatus.Withdrawn;
        s.total -= line.amount;
        s.lineCount -= 1;
        committed -= line.amount;
        emit LineWithdrawn(line.statementId, line.payee, line.amount);
    }

    /// @notice Cancel a whole statement before it opens.
    function cancelStatement(bytes32 statementId) external onlyOwner {
        Statement storage s = _postedStatement(statementId);
        if (s.openedAt != 0) revert StatementIsFinal(statementId);

        committed -= s.total;
        s.root = bytes32(0);
        s.total = 0;
        s.lineCount = 0;
        emit StatementCancelled(statementId);
    }

    /// @notice Open a statement whose time has come and whose money is here. Anybody can call this.
    function openStatement(bytes32 statementId) external {
        Statement storage s = _postedStatement(statementId);
        if (s.openedAt != 0) revert StatementIsFinal(statementId);
        _open(s, statementId);
    }

    // ------------------------------------------------------------- collecting

    /// @notice Collect a line from the registered wallet itself.
    function collect(Line calldata line, bytes32[] calldata proof) external {
        if (msg.sender != walletOf[line.payee]) revert NotAllowed();
        _collect(line, proof);
    }

    /// @notice Collect a line using a message signed by the registered wallet. Anybody can send the
    ///         transaction and pay the fee. The money can only go to the registered wallet. Works for
    ///         ordinary wallets and for contract wallets already live on this network (ERC-1271).
    function collectWithSignature(
        Line calldata line,
        bytes32[] calldata proof,
        uint256 deadline,
        bytes calldata signature
    ) external {
        if (block.timestamp > deadline) revert SignatureExpired();
        address wallet = walletOf[line.payee];
        if (wallet == address(0)) revert WalletNotRegistered(line.payee);

        bytes32 digest = _hashTypedDataV4(
            keccak256(abi.encode(COLLECT_TYPEHASH, line.statementId, line.payee, line.amount, deadline))
        );
        if (!SignatureChecker.isValidSignatureNow(wallet, digest, signature)) revert BadSignature();
        _collect(line, proof);
    }

    // ------------------------------------------- unclaimed property, surplus

    /// @notice Hand over one line that has gone uncollected for the whole holding period, for delivery
    ///         to the State in the client's name. Not for taking money back (client terms, section 11).
    function turnOver(Line calldata line, bytes32[] calldata proof, address to) external onlyOwner {
        Statement storage s = _postedStatement(line.statementId);
        if (s.openedAt == 0) revert StatementNotOpen(line.statementId);
        if (block.timestamp < s.openedAt + holdingPeriod) {
            revert HoldingPeriodNotOver(s.openedAt + holdingPeriod);
        }
        _checkWallet(to);
        _checkLine(s, line, proof);

        lineStatus[line.statementId][line.payee] = LineStatus.TurnedOver;
        s.turnedOver += line.amount;
        s.linesSettled += 1;
        reserved -= line.amount;
        totalTurnedOver += line.amount;
        emit TurnedOver(line.statementId, line.payee, to, line.amount);
        usdc.safeTransfer(to, line.amount);
    }

    /// @notice Send back USDC that is not owed to anyone: an overpayment into the contract, or the money
    ///         for a line or statement withdrawn before opening.
    function returnSurplus(address to) external onlyOwner {
        _checkWallet(to);
        uint256 balance = usdc.balanceOf(address(this));
        uint256 owed = reserved + committed;
        if (balance <= owed) revert NoSurplus();
        emit SurplusReturned(to, balance - owed);
        usdc.safeTransfer(to, balance - owed);
    }

    // ---------------------------------------------------- for anyone to check

    function statement(bytes32 statementId) external view returns (Statement memory) {
        return _statements[statementId];
    }

    /// @notice What is still waiting to be collected on an open statement.
    function outstanding(bytes32 statementId) external view returns (uint256) {
        Statement storage s = _statements[statementId];
        if (s.openedAt == 0) return 0;
        return s.total - s.collected - s.turnedOver;
    }

    /// @notice True once every client on the statement has been paid in full.
    function isFullyPaid(bytes32 statementId) external view returns (bool) {
        Statement storage s = _statements[statementId];
        return s.openedAt != 0 && s.linesSettled == s.lineCount && s.collected == s.total;
    }

    /// @notice True if the contract holds at least everything owed on open statements. Always true.
    function isSolvent() external view returns (bool) {
        return usdc.balanceOf(address(this)) >= reserved;
    }

    /// @notice Merkle leaf for a line, for checking a data file against the contract.
    function leafOf(Line calldata line) external pure returns (bytes32) {
        return _leaf(line);
    }

    // --------------------------------------------------------------- internal

    function _open(Statement storage s, bytes32 statementId) private {
        if (block.timestamp < s.opensAt) revert StatementNotOpen(statementId);
        uint256 needed = reserved + s.total;
        uint256 balance = usdc.balanceOf(address(this));
        if (balance < needed) revert NotFundedYet(needed - balance);

        s.openedAt = block.timestamp;
        committed -= s.total;
        reserved += s.total;
        totalOpened += s.total;
        emit StatementOpened(statementId, s.total, s.lineCount);
    }

    function _collect(Line calldata line, bytes32[] calldata proof) private {
        Statement storage s = _postedStatement(line.statementId);
        if (s.openedAt == 0) _open(s, line.statementId);
        _checkLine(s, line, proof);

        address wallet = walletOf[line.payee];
        lineStatus[line.statementId][line.payee] = LineStatus.Collected;
        s.collected += line.amount;
        s.linesSettled += 1;
        reserved -= line.amount;
        totalCollected += line.amount;
        emit Collected(line.statementId, line.payee, wallet, line.amount);
        usdc.safeTransfer(wallet, line.amount);
    }

    function _postedStatement(bytes32 statementId) private view returns (Statement storage s) {
        s = _statements[statementId];
        if (s.root == bytes32(0)) revert StatementNotPosted(statementId);
    }

    /// The line must be unsettled, on the statement, and covered by what is left of that statement's
    /// own total, so that a mistake in one statement can never spend money owed on another.
    function _checkLine(Statement storage s, Line calldata line, bytes32[] calldata proof) private view {
        LineStatus status = lineStatus[line.statementId][line.payee];
        if (status != LineStatus.Unsettled) revert LineAlreadySettled(status);
        if (!MerkleProof.verifyCalldata(proof, s.root, _leaf(line))) revert LineNotOnStatement();
        if (line.amount > s.total - s.collected - s.turnedOver) revert BadStatement();
    }

    function _leaf(Line calldata line) private pure returns (bytes32) {
        return keccak256(
            bytes.concat(keccak256(abi.encode(line.statementId, line.payee, line.amount, line.salt)))
        );
    }

    function _checkWallet(address wallet) private view {
        if (wallet == address(0) || wallet == address(this) || wallet == address(usdc)) revert BadAddress();
    }
}
