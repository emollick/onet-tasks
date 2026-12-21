// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.28;

import {AccessControl} from "@openzeppelin/contracts/access/AccessControl.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {Math} from "@openzeppelin/contracts/utils/math/Math.sol";
import {Pausable} from "@openzeppelin/contracts/utils/Pausable.sol";
import {ReentrancyGuard} from "@openzeppelin/contracts/utils/ReentrancyGuard.sol";
import {PayeeRegistry} from "./PayeeRegistry.sol";

/// @title SplitPayout
/// @author Crosstimber Media Services, Royalty Systems
/// @notice Splits the monthly Crosstimber Direct statement among the payees on each recording's
///         split sheet, recoups advances, withholds tax, and holds each payee's USDC until it is
///         withdrawn to the wallet in PayeeRegistry.
/// @dev Built to CTD-REQ-031 v1.2. Amounts are USDC base units (1 USDC = 1,000,000).
///
///      Batch size (section 4, 10 million gas per transaction):
///      - lines of three payees: 60 per batch
///      - lines of ten payees: 20 per batch
///      - release of a hold: 20 usage periods per call, at ten payees each
///      postBatch and releaseHold enforce these through MAX_BATCH_LINES, MAX_BATCH_ALLOCATIONS and
///      MAX_RELEASE_PERIODS, so a transaction that could pass the gas limit is refused. The sizes are
///      calculated for the dearest case (every storage slot cold, every payee credited for the first
///      time, every payee with an advance) and leave a margin for recordings amended many times.
///      SplitPayoutGasTest measures that case. A live statement of 6,400 lines at three payees takes
///      107 batches.
///
///      Rounding: every division rounds down. A split's leftover units go to the first payee on
///      the sheet (R-10). Recoupment rounds in the payee's favor; withholding does too.
///
///      Solvency (R-15): `totalOwed` rises only by what a batch pulls from Treasury and falls only
///      by what a withdrawal pays out. USDC charges no transfer fee, so the two always match.
///
///      Not upgradeable (R-25). No function lowers a payee's balance except `withdraw`, which pays
///      it in full to that payee's registry wallet.
///
///      PayeeRegistry is trusted and is only read. Its getters are `view`, so the compiler calls
///      them with STATICCALL and they cannot re-enter. A payee on a sheet was checked to exist when
///      the sheet was filed and registry records are never deleted, so a lookup cannot stop posting.
///
///      Known limit: R-05 and R-08 give no way to correct or cancel an open statement. One opened
///      with wrong control totals can be neither closed nor replaced, so the posting service has to
///      check the totals before it calls `openStatement`.
contract SplitPayout is AccessControl, Pausable, ReentrancyGuard {
    using SafeERC20 for IERC20;

    // ---------------------------------------------------------------------------------------------
    // Types
    // ---------------------------------------------------------------------------------------------

    // One payee's entry on a split sheet, in sheet order.
    struct Share {
        uint32 payeeId;
        uint16 shareBps;
    }

    // One statement line as the posting service sends it (R-07).
    struct Line {
        bytes12 isrc;
        uint32 usagePeriod;
        uint128 gross;
    }

    // Progress of a statement against its control totals (R-05, R-08).
    struct Statement {
        uint32 controlLines;
        uint32 postedLines;
        uint32 postedBatches;
        bool closed;
        uint128 controlGross;
        uint128 postedGross;
    }

    // Open advance of a payee, across all recordings (R-11).
    struct Advance {
        uint128 balance;
        uint16 recoupmentBps;
    }

    // Stored sheet. Fixed arrays keep a sheet to four slots and the payee list bounded.
    struct SplitSheet {
        uint32 effectiveFrom;
        uint8 payeeCount;
        uint32[10] payeeIds;
        uint16[10] sharesBps;
    }

    // parkedMonths is a bitmap: bit n is set while money is parked for the nth month after
    // January 2000. It gives release the oldest period first without a sorted list.
    struct Recording {
        bool onHold;
        SplitSheet[] sheets;
        mapping(uint32 usagePeriod => uint256) parked;
        uint256[5] parkedMonths;
    }

    // Where an allocated amount came from. Statement and line are zero for released money.
    struct Source {
        bytes12 isrc;
        uint32 usagePeriod;
        uint32 statementId;
        uint32 lineNumber;
    }

    // Running totals of one transaction, written to storage once at the end.
    struct Totals {
        uint256 gross;
        uint256 parked;
        uint256 recouped;
        uint256 withheld;
        uint256 allocations;
    }

    // ---------------------------------------------------------------------------------------------
    // Constants and immutables
    // ---------------------------------------------------------------------------------------------

    /// @notice Royalty Operations: split sheets, advances and holds.
    bytes32 public constant ROYALTY_OPS_ROLE = keccak256("ROYALTY_OPS_ROLE");

    /// @notice Service account that opens, posts and closes statements.
    bytes32 public constant POSTER_ROLE = keccak256("POSTER_ROLE");

    /// @notice On-call engineer: can pause, cannot lift a pause.
    bytes32 public constant PAUSER_ROLE = keccak256("PAUSER_ROLE");

    /// @notice Basis points in 100%.
    uint256 public constant MAX_BPS = 10_000;

    /// @notice Most payees a split sheet can list.
    /// @dev R-02.
    uint256 public constant MAX_PAYEES = 10;

    /// @notice Most lines in one batch.
    /// @dev Section 4. Chosen so that a full batch of three-payee lines stays under 10 million gas.
    uint256 public constant MAX_BATCH_LINES = 60;

    /// @notice Most payee allocations in one batch, counted as payees times lines.
    /// @dev Section 4. Lines differ in payee count, so a line limit alone would not bound the gas.
    uint256 public constant MAX_BATCH_ALLOCATIONS = 200;

    /// @notice Most usage periods one call to `releaseHold` can allocate.
    /// @dev Section 4 and R-19.
    uint256 public constant MAX_RELEASE_PERIODS = 20;

    uint256 private constant _FIRST_YEAR = 2000;
    uint256 private constant _LAST_YEAR = 2099;
    uint256 private constant _BITMAP_WORDS = 5;

    /// @notice Circle USDC on Base.
    IERC20 public immutable USDC;

    /// @notice Wallet, withholding rate and status of every payee.
    PayeeRegistry public immutable REGISTRY;

    // ---------------------------------------------------------------------------------------------
    // State
    // ---------------------------------------------------------------------------------------------

    /// @notice Wallet that funds statements by allowance and receives recouped money.
    address public treasuryWallet;

    /// @notice Wallet that receives tax withheld.
    address public taxWallet;

    /// @notice ID of the open statement, or zero if none is open.
    uint32 public openStatementId;

    /// @notice USDC the contract owes: payee balances, Treasury, Tax and parked money together.
    /// @dev R-15. Kept as one running figure so that `sweep` can tell surplus from money owed.
    uint256 public totalOwed;

    /// @notice Recouped money owed to Treasury.
    /// @dev R-12.
    uint256 public treasuryBalance;

    /// @notice Tax withheld and owed to the Tax wallet.
    /// @dev R-13.
    uint256 public taxBalance;

    /// @notice Gross parked on all recordings on hold.
    /// @dev R-16.
    uint256 public parkedBalance;

    /// @notice USDC owed to each payee.
    /// @dev R-14.
    mapping(uint32 payeeId => uint256) public payeeBalance;

    /// @notice Open advance balance and recoupment rate of each payee.
    /// @dev R-11.
    mapping(uint32 payeeId => Advance) public advances;

    mapping(uint32 statementId => Statement) private _statements;
    mapping(bytes12 isrc => Recording) private _recordings;

    // ---------------------------------------------------------------------------------------------
    // Events (R-26)
    // ---------------------------------------------------------------------------------------------

    /// @notice A split sheet was added to a recording.
    /// @param isrc Recording.
    /// @param effectiveFrom First usage period the sheet applies to, YYYYMM.
    /// @param sheetIndex Position of the sheet on the recording, from zero.
    /// @param shares Payees and shares in sheet order.
    event SplitSheetAdded(
        bytes12 indexed isrc, uint32 indexed effectiveFrom, uint256 sheetIndex, Share[] shares
    );

    /// @notice A split sheet was replaced with the settled one while its recording was on hold.
    /// @dev The sheet it replaced stays on the chain in the earlier event for the same index.
    /// @param isrc Recording.
    /// @param effectiveFrom Effective-from period, unchanged by the replacement.
    /// @param sheetIndex Position of the sheet on the recording, from zero.
    /// @param shares Settled payees and shares in sheet order.
    event SplitSheetReplaced(
        bytes12 indexed isrc, uint32 indexed effectiveFrom, uint256 sheetIndex, Share[] shares
    );

    /// @notice A statement was opened.
    /// @param statementId Statement, YYYYMM.
    /// @param controlLines Lines the statement must reach.
    /// @param controlGross Gross the statement must reach.
    event StatementOpened(uint32 indexed statementId, uint32 controlLines, uint128 controlGross);

    /// @notice A batch was posted and its gross pulled from Treasury.
    /// @param statementId Statement.
    /// @param batchNumber Batch number within the statement, from one.
    /// @param lineCount Lines in the batch.
    /// @param gross Gross of the batch, parked lines included.
    /// @param parked Part of the gross parked for recordings on hold.
    /// @param recouped Credited to Treasury.
    /// @param withheld Credited to Tax.
    event BatchPosted(
        uint32 indexed statementId,
        uint32 indexed batchNumber,
        uint256 lineCount,
        uint256 gross,
        uint256 parked,
        uint256 recouped,
        uint256 withheld
    );

    /// @notice A statement met both control totals and was closed.
    /// @param statementId Statement.
    /// @param lineCount Lines posted.
    /// @param gross Gross posted.
    event StatementClosed(uint32 indexed statementId, uint32 lineCount, uint128 gross);

    /// @notice One payee's part of one allocated amount.
    /// @dev R-26. Emitted for every payee on the sheet, also when an amount is zero. Statement and
    ///      line are included so that a payee's monthly statement can be rebuilt without the
    ///      posting service. Both are zero for money released from a hold.
    /// @param isrc Recording.
    /// @param payeeId Payee.
    /// @param statementId Statement, or zero on release of a hold.
    /// @param lineNumber Line within the statement from one, or zero on release of a hold.
    /// @param usagePeriod Usage period, YYYYMM.
    /// @param grossShare Payee's share of the gross, with any leftover units.
    /// @param recouped Taken against the payee's advance and credited to Treasury.
    /// @param withheld Tax withheld and credited to Tax.
    /// @param payableAmount Credited to the payee's balance.
    event Allocated(
        bytes12 indexed isrc,
        uint32 indexed payeeId,
        uint32 indexed statementId,
        uint32 lineNumber,
        uint32 usagePeriod,
        uint256 grossShare,
        uint256 recouped,
        uint256 withheld,
        uint256 payableAmount
    );

    /// @notice A line was parked because its recording is on hold.
    /// @param isrc Recording.
    /// @param statementId Statement.
    /// @param lineNumber Line within the statement, from one.
    /// @param usagePeriod Usage period, YYYYMM.
    /// @param gross Full gross of the line.
    event LineParked(
        bytes12 indexed isrc,
        uint32 indexed statementId,
        uint32 lineNumber,
        uint32 usagePeriod,
        uint256 gross
    );

    /// @notice A recording was put on hold.
    /// @param isrc Recording.
    event HoldPlaced(bytes12 indexed isrc);

    /// @notice Parked money was allocated. Emitted once per call to `releaseHold`.
    /// @param isrc Recording.
    /// @param periodCount Usage periods allocated by the call.
    /// @param gross Parked gross allocated by the call.
    /// @param recouped Credited to Treasury.
    /// @param withheld Credited to Tax.
    event ParkedReleased(
        bytes12 indexed isrc, uint256 periodCount, uint256 gross, uint256 recouped, uint256 withheld
    );

    /// @notice Nothing is parked any longer and the hold has ended.
    /// @param isrc Recording.
    event HoldReleased(bytes12 indexed isrc);

    /// @notice An advance, or an opening balance, was recorded.
    /// @param payeeId Payee.
    /// @param amount Added to the open balance.
    /// @param recoupmentBps Recoupment rate from now on, for the whole balance.
    /// @param newBalance Open balance afterwards.
    event AdvanceRecorded(uint32 indexed payeeId, uint128 amount, uint16 recoupmentBps, uint128 newBalance);

    /// @notice An advance balance was written down.
    /// @param payeeId Payee.
    /// @param amount Taken off the open balance.
    /// @param newBalance Open balance afterwards.
    event AdvanceWrittenDown(uint32 indexed payeeId, uint128 amount, uint128 newBalance);

    /// @notice A payee's whole balance was paid out.
    /// @param payeeId Payee.
    /// @param wallet Registry wallet that was paid.
    /// @param amount Amount paid.
    event PayeeWithdrawn(uint32 indexed payeeId, address indexed wallet, uint256 amount);

    /// @notice Recouped money was paid to Treasury.
    /// @param wallet Treasury wallet.
    /// @param amount Amount paid.
    event TreasuryWithdrawn(address indexed wallet, uint256 amount);

    /// @notice Withheld tax was paid to the Tax wallet.
    /// @param wallet Tax wallet.
    /// @param amount Amount paid.
    event TaxWithdrawn(address indexed wallet, uint256 amount);

    /// @notice The Treasury wallet was set.
    /// @param previousWallet Wallet before, zero at deployment.
    /// @param newWallet Wallet from now on.
    event TreasuryWalletChanged(address indexed previousWallet, address indexed newWallet);

    /// @notice The Tax wallet was set.
    /// @param previousWallet Wallet before, zero at deployment.
    /// @param newWallet Wallet from now on.
    event TaxWalletChanged(address indexed previousWallet, address indexed newWallet);

    /// @notice A stray token, or surplus USDC, was sent to Treasury.
    /// @param token Token swept.
    /// @param wallet Treasury wallet.
    /// @param amount Amount swept.
    event Swept(address indexed token, address indexed wallet, uint256 amount);

    // ---------------------------------------------------------------------------------------------
    // Errors
    // ---------------------------------------------------------------------------------------------

    /// @notice The address is zero or is this contract, where neither is allowed.
    /// @param account Address given.
    error InvalidAddress(address account);

    /// @notice The ISRC is not 12 characters from A-Z and 0-9.
    /// @param isrc ISRC given.
    error InvalidIsrc(bytes12 isrc);

    /// @notice The period is not a YYYYMM from 200001 to 209912.
    /// @param period Period given.
    error InvalidPeriod(uint32 period);

    /// @notice A split sheet must list 1 to 10 payees.
    /// @param payeeCount Payees given.
    error InvalidPayeeCount(uint256 payeeCount);

    /// @notice A share must be above zero.
    /// @param payeeId Payee with the zero share.
    error ZeroShare(uint32 payeeId);

    /// @notice A payee appears twice on the sheet.
    /// @param payeeId Payee listed twice.
    error DuplicatePayee(uint32 payeeId);

    /// @notice The payee has no record in PayeeRegistry.
    /// @param payeeId Payee given.
    error PayeeNotRegistered(uint32 payeeId);

    /// @notice The shares do not total 10,000 basis points.
    /// @param totalBps Total of the shares given.
    error InvalidShareTotal(uint256 totalBps);

    /// @notice A new sheet must take effect later than the latest one on the recording.
    /// @param isrc Recording.
    /// @param effectiveFrom Effective-from given.
    /// @param latestEffectiveFrom Effective-from of the latest sheet.
    error EffectiveFromNotLater(bytes12 isrc, uint32 effectiveFrom, uint32 latestEffectiveFrom);

    /// @notice The recording has no sheet with exactly this effective-from period.
    /// @param isrc Recording.
    /// @param effectiveFrom Effective-from given.
    error SheetNotFound(bytes12 isrc, uint32 effectiveFrom);

    /// @notice The recording has no sheet in force for the usage period.
    /// @param isrc Recording.
    /// @param usagePeriod Usage period given.
    error NoSheetInForce(bytes12 isrc, uint32 usagePeriod);

    /// @notice Another statement is still open.
    /// @param openId Statement that is open.
    error StatementAlreadyOpen(uint32 openId);

    /// @notice The statement ID has been used before.
    /// @param statementId ID given.
    error StatementIdUsed(uint32 statementId);

    /// @notice Both control totals must be above zero.
    /// @param controlLines Control line count given.
    /// @param controlGross Control gross given.
    error InvalidControlTotals(uint32 controlLines, uint128 controlGross);

    /// @notice The statement is not the one that is open.
    /// @param statementId ID given.
    error StatementNotOpen(uint32 statementId);

    /// @notice The statement has not met both control totals.
    /// @param postedLines Lines posted so far.
    /// @param postedGross Gross posted so far.
    error ControlTotalsNotMet(uint32 postedLines, uint128 postedGross);

    /// @notice The batch is not the next one in sequence.
    /// @param batchNumber Batch number given.
    /// @param expectedNumber Batch number that posts next.
    error BatchOutOfSequence(uint32 batchNumber, uint32 expectedNumber);

    /// @notice A batch must have 1 to MAX_BATCH_LINES lines.
    /// @param lineCount Lines given.
    error InvalidBatchSize(uint256 lineCount);

    /// @notice The batch has more payee allocations than MAX_BATCH_ALLOCATIONS.
    /// @param allocations Allocations reached when the batch was refused.
    error TooManyAllocations(uint256 allocations);

    /// @notice The batch would take the statement over its control line count.
    /// @param lineCount Lines the statement would have.
    /// @param controlLines Control line count.
    error ControlLinesExceeded(uint256 lineCount, uint32 controlLines);

    /// @notice The batch would take the statement over its control gross.
    /// @param gross Gross the statement would have.
    /// @param controlGross Control gross.
    error ControlGrossExceeded(uint256 gross, uint128 controlGross);

    /// @notice The line has a zero amount.
    /// @param lineNumber Line within the statement.
    error ZeroLineAmount(uint32 lineNumber);

    /// @notice The line's usage period is after the statement.
    /// @param lineNumber Line within the statement.
    /// @param usagePeriod Usage period given.
    error UsagePeriodAfterStatement(uint32 lineNumber, uint32 usagePeriod);

    /// @notice The recording has no split sheet yet.
    /// @param isrc ISRC given.
    error UnknownRecording(bytes12 isrc);

    /// @notice The recording is already on hold.
    /// @param isrc Recording.
    error AlreadyOnHold(bytes12 isrc);

    /// @notice The recording is not on hold.
    /// @param isrc Recording.
    error NotOnHold(bytes12 isrc);

    /// @notice The limit must be 1 to MAX_RELEASE_PERIODS.
    /// @param maxPeriods Limit given.
    error InvalidPeriodLimit(uint256 maxPeriods);

    /// @notice The advance or write-down must be above zero.
    /// @param payeeId Payee given.
    error ZeroAdvanceAmount(uint32 payeeId);

    /// @notice The recoupment rate must be 1 to 10,000 basis points.
    /// @param recoupmentBps Rate given.
    error InvalidRecoupmentRate(uint16 recoupmentBps);

    /// @notice The write-down is larger than the open balance.
    /// @param payeeId Payee.
    /// @param amount Write-down given.
    /// @param balance Open balance.
    error WriteDownExceedsBalance(uint32 payeeId, uint128 amount, uint128 balance);

    /// @notice The payee is inactive in PayeeRegistry and cannot be paid.
    /// @param payeeId Payee.
    error PayeeInactive(uint32 payeeId);

    /// @notice The payee is owed nothing.
    /// @param payeeId Payee.
    error NothingToWithdraw(uint32 payeeId);

    /// @notice The Treasury or Tax wallet is owed nothing.
    /// @param wallet Wallet that would have been paid.
    error NothingOwedToWallet(address wallet);

    /// @notice The contract holds none of the token above what it owes.
    /// @param token Token given.
    error NothingToSweep(address token);

    // ---------------------------------------------------------------------------------------------
    // Constructor
    // ---------------------------------------------------------------------------------------------

    /// @notice Deploys the contract with Admin as the only role holder.
    /// @dev Admin grants the other three roles after deployment, so that every operating role
    ///      starts with a decision by the Safe.
    /// @param usdc USDC token.
    /// @param registry PayeeRegistry.
    /// @param admin 3-of-5 Safe.
    /// @param treasury Treasury wallet.
    /// @param tax Tax wallet.
    constructor(IERC20 usdc, PayeeRegistry registry, address admin, address treasury, address tax) {
        _checkAddress(address(usdc));
        _checkAddress(address(registry));
        _checkAddress(admin);
        _checkAddress(treasury);
        _checkAddress(tax);

        USDC = usdc;
        REGISTRY = registry;
        treasuryWallet = treasury;
        taxWallet = tax;
        _grantRole(DEFAULT_ADMIN_ROLE, admin);

        emit TreasuryWalletChanged(address(0), treasury);
        emit TaxWalletChanged(address(0), tax);
    }

    // ---------------------------------------------------------------------------------------------
    // Split sheets
    // ---------------------------------------------------------------------------------------------

    /// @notice Adds a split sheet to a recording: its first, or an amended one.
    /// @dev R-01, R-02, R-03. The ISRC must be 12 characters from A-Z and 0-9, because a hyphenated
    ///      or lower-case code would silently become a second recording. Allowed during a hold: R-03
    ///      makes no exception and the settlement may add a later sheet.
    /// @param isrc Recording, 12 characters without hyphens.
    /// @param effectiveFrom First usage period the sheet applies to, YYYYMM.
    /// @param shares Payees and shares in sheet order. The first payee receives leftover units.
    function addSplitSheet(bytes12 isrc, uint32 effectiveFrom, Share[] calldata shares)
        external
        onlyRole(ROYALTY_OPS_ROLE)
    {
        _checkIsrc(isrc);
        _monthIndex(effectiveFrom);

        SplitSheet[] storage sheets = _recordings[isrc].sheets;
        uint256 sheetIndex = sheets.length;
        if (sheetIndex != 0) {
            uint32 latest = sheets[sheetIndex - 1].effectiveFrom;
            if (effectiveFrom <= latest) revert EffectiveFromNotLater(isrc, effectiveFrom, latest);
        }

        SplitSheet storage sheet = sheets.push();
        sheet.effectiveFrom = effectiveFrom;
        _writeShares(sheet, shares);
        emit SplitSheetAdded(isrc, effectiveFrom, sheetIndex, shares);
    }

    /// @notice Replaces an existing sheet with the settled one while the recording is on hold.
    /// @dev R-17. The settled sheet has to pass R-02 like any other.
    /// @param isrc Recording on hold.
    /// @param effectiveFrom Effective-from period of the sheet to replace. It does not change.
    /// @param shares Settled payees and shares in sheet order.
    function replaceSplitSheet(bytes12 isrc, uint32 effectiveFrom, Share[] calldata shares)
        external
        onlyRole(ROYALTY_OPS_ROLE)
    {
        Recording storage recording = _recordings[isrc];
        if (!recording.onHold) revert NotOnHold(isrc);

        uint256 position = _sheetsInForce(recording.sheets, effectiveFrom);
        if (position == 0 || recording.sheets[position - 1].effectiveFrom != effectiveFrom) {
            revert SheetNotFound(isrc, effectiveFrom);
        }

        _writeShares(recording.sheets[position - 1], shares);
        emit SplitSheetReplaced(isrc, effectiveFrom, position - 1, shares);
    }

    // ---------------------------------------------------------------------------------------------
    // Statements
    // ---------------------------------------------------------------------------------------------

    /// @notice Opens a statement with its control totals.
    /// @dev R-05. Both totals must be above zero, because an empty statement would only burn its ID.
    ///      IDs need not rise from one statement to the next; R-05 asks only that none repeats.
    ///      Opening and closing stay available during a pause: R-24 does not list them and neither
    ///      moves money.
    /// @param statementId Statement, YYYYMM.
    /// @param controlLines Control line count.
    /// @param controlGross Control gross.
    function openStatement(uint32 statementId, uint32 controlLines, uint128 controlGross)
        external
        onlyRole(POSTER_ROLE)
    {
        _monthIndex(statementId);
        if (openStatementId != 0) revert StatementAlreadyOpen(openStatementId);
        if (_statements[statementId].controlLines != 0) revert StatementIdUsed(statementId);
        if (controlLines == 0 || controlGross == 0) revert InvalidControlTotals(controlLines, controlGross);

        openStatementId = statementId;
        _statements[statementId].controlLines = controlLines;
        _statements[statementId].controlGross = controlGross;
        emit StatementOpened(statementId, controlLines, controlGross);
    }

    /// @notice Posts the next batch of the open statement and pulls its gross from Treasury.
    /// @dev R-06, R-07, R-08, R-09. Batches are numbered from one within each statement. The caller
    ///      names the statement as well, so a batch meant for one month cannot land in another.
    ///      Lines take their number from posting order. One bad line reverts the whole batch.
    ///      Payees are credited, never paid, here, so no payee's wallet can stop posting (R-22).
    ///      Refused during a pause (R-24).
    /// @param statementId Open statement.
    /// @param batchNumber Next batch number.
    /// @param lines Lines in statement order.
    function postBatch(uint32 statementId, uint32 batchNumber, Line[] calldata lines)
        external
        onlyRole(POSTER_ROLE)
        whenNotPaused
        nonReentrant
    {
        if (statementId == 0 || statementId != openStatementId) revert StatementNotOpen(statementId);
        Statement storage statement = _statements[statementId];
        uint32 postedLines = statement.postedLines;

        // R-06: in sequence, and so never twice.
        if (batchNumber != statement.postedBatches + 1) {
            revert BatchOutOfSequence(batchNumber, statement.postedBatches + 1);
        }
        if (lines.length == 0 || lines.length > MAX_BATCH_LINES) revert InvalidBatchSize(lines.length);
        if (postedLines + lines.length > statement.controlLines) {
            revert ControlLinesExceeded(postedLines + lines.length, statement.controlLines);
        }

        Totals memory totals = _postLines(statementId, postedLines, lines);

        // R-08: parked lines are in both totals.
        uint256 newGross = statement.postedGross + totals.gross;
        if (newGross > statement.controlGross) revert ControlGrossExceeded(newGross, statement.controlGross);

        // Neither cast can truncate: both values were just checked against a control total of the
        // same type.
        statement.postedLines = uint32(postedLines + lines.length);
        statement.postedBatches = batchNumber;
        statement.postedGross = uint128(newGross);

        treasuryBalance += totals.recouped;
        taxBalance += totals.withheld;
        parkedBalance += totals.parked;
        totalOwed += totals.gross;
        emit BatchPosted(
            statementId,
            batchNumber,
            lines.length,
            totals.gross,
            totals.parked,
            totals.recouped,
            totals.withheld
        );

        // R-06: exactly the batch's own gross, in this transaction.
        USDC.safeTransferFrom(treasuryWallet, address(this), totals.gross);
    }

    /// @notice Closes the open statement once both control totals are met exactly.
    /// @dev R-08.
    /// @param statementId Open statement.
    function closeStatement(uint32 statementId) external onlyRole(POSTER_ROLE) {
        if (statementId == 0 || statementId != openStatementId) revert StatementNotOpen(statementId);
        Statement storage statement = _statements[statementId];
        uint32 postedLines = statement.postedLines;
        uint128 postedGross = statement.postedGross;
        if (postedLines != statement.controlLines || postedGross != statement.controlGross) {
            revert ControlTotalsNotMet(postedLines, postedGross);
        }

        statement.closed = true;
        openStatementId = 0;
        emit StatementClosed(statementId, postedLines, postedGross);
    }

    // ---------------------------------------------------------------------------------------------
    // Holds
    // ---------------------------------------------------------------------------------------------

    /// @notice Puts a recording on hold. Its lines are parked from now on.
    /// @dev R-16. The recording must have a split sheet, so that a mistyped ISRC fails here instead
    ///      of leaving the real recording paying out.
    /// @param isrc Recording.
    function placeHold(bytes12 isrc) external onlyRole(ROYALTY_OPS_ROLE) {
        Recording storage recording = _recordings[isrc];
        if (recording.sheets.length == 0) revert UnknownRecording(isrc);
        if (recording.onHold) revert AlreadyOnHold(isrc);

        recording.onHold = true;
        emit HoldPlaced(isrc);
    }

    /// @notice Allocates parked money, oldest usage period first, and ends the hold once none is left.
    /// @dev R-18, R-19. Royalty Operations releases, since it places holds and files the settled sheet.
    ///      A hold with more than `maxPeriods` parked periods takes several calls. The recording
    ///      stays on hold until the call that empties it, for two reasons: lines posted in between
    ///      are parked behind the older money, so periods stay in order, and an error found after
    ///      the first call can still be corrected under R-17. Each call uses the sheets, advance
    ///      balances and withholding rates of that moment. Refused during a pause (R-24).
    /// @param isrc Recording on hold.
    /// @param maxPeriods Most usage periods to allocate in this call, 1 to MAX_RELEASE_PERIODS.
    function releaseHold(bytes12 isrc, uint256 maxPeriods) external onlyRole(ROYALTY_OPS_ROLE) whenNotPaused {
        if (maxPeriods == 0 || maxPeriods > MAX_RELEASE_PERIODS) revert InvalidPeriodLimit(maxPeriods);
        Recording storage recording = _recordings[isrc];
        if (!recording.onHold) revert NotOnHold(isrc);

        Totals memory totals;
        uint256 periodCount;
        uint32 period = _oldestParkedPeriod(recording);
        while (period != 0 && periodCount < maxPeriods) {
            uint256 amount = _unpark(recording, period);
            totals.gross += amount;
            _allocate(
                _sheetInForce(recording, isrc, period),
                Source({isrc: isrc, usagePeriod: period, statementId: 0, lineNumber: 0}),
                amount,
                totals
            );
            ++periodCount;
            period = _oldestParkedPeriod(recording);
        }

        // Parked money becomes payee, Treasury and Tax money, so totalOwed does not change.
        parkedBalance -= totals.gross;
        treasuryBalance += totals.recouped;
        taxBalance += totals.withheld;
        emit ParkedReleased(isrc, periodCount, totals.gross, totals.recouped, totals.withheld);

        if (period == 0) {
            recording.onHold = false;
            emit HoldReleased(isrc);
        }
    }

    // ---------------------------------------------------------------------------------------------
    // Advances
    // ---------------------------------------------------------------------------------------------

    /// @notice Records an advance, or loads an opening balance.
    /// @dev R-20. No USDC moves: the advance is paid outside this contract. The payee must be in the
    ///      registry, so that a mistyped ID cannot hold an advance that never recoups.
    /// @param payeeId Payee.
    /// @param amount Added to the open balance.
    /// @param recoupmentBps New recoupment rate for the whole balance, 1 to 10,000.
    function recordAdvance(uint32 payeeId, uint128 amount, uint16 recoupmentBps)
        external
        onlyRole(ROYALTY_OPS_ROLE)
    {
        if (!REGISTRY.exists(payeeId)) revert PayeeNotRegistered(payeeId);
        if (amount == 0) revert ZeroAdvanceAmount(payeeId);
        if (recoupmentBps == 0 || recoupmentBps > MAX_BPS) revert InvalidRecoupmentRate(recoupmentBps);

        uint128 newBalance = advances[payeeId].balance + amount;
        advances[payeeId] = Advance({balance: newBalance, recoupmentBps: recoupmentBps});
        emit AdvanceRecorded(payeeId, amount, recoupmentBps, newBalance);
    }

    /// @notice Writes an advance balance down.
    /// @dev R-20. Takes the amount to write off, not the new balance, so that a line posted just
    ///      before this call cannot change how much is written off.
    /// @param payeeId Payee.
    /// @param amount Taken off the open balance.
    function writeDownAdvance(uint32 payeeId, uint128 amount) external onlyRole(ROYALTY_OPS_ROLE) {
        if (amount == 0) revert ZeroAdvanceAmount(payeeId);
        uint128 balance = advances[payeeId].balance;
        if (amount > balance) revert WriteDownExceedsBalance(payeeId, amount, balance);

        advances[payeeId].balance = balance - amount;
        emit AdvanceWrittenDown(payeeId, amount, balance - amount);
    }

    // ---------------------------------------------------------------------------------------------
    // Withdrawals
    // ---------------------------------------------------------------------------------------------

    /// @notice Pays a payee's whole balance to its wallet in PayeeRegistry. Anyone can call it.
    /// @dev R-21, R-22. One payee per call, so a blocked wallet reverts only its own withdrawal and
    ///      the balance stays owed. A registry wallet that is this contract is refused: the transfer
    ///      would succeed, clear the balance and leave the payee's money as sweepable surplus.
    ///      Refused during a pause (R-24).
    /// @param payeeId Payee.
    function withdraw(uint32 payeeId) external whenNotPaused nonReentrant {
        uint256 amount = payeeBalance[payeeId];
        if (amount == 0) revert NothingToWithdraw(payeeId);
        (address wallet,, bool active) = REGISTRY.getPayee(payeeId);
        if (!active) revert PayeeInactive(payeeId);
        _checkAddress(wallet);

        payeeBalance[payeeId] = 0;
        totalOwed -= amount;
        emit PayeeWithdrawn(payeeId, wallet, amount);
        USDC.safeTransfer(wallet, amount);
    }

    /// @notice Pays the whole Treasury balance to the Treasury wallet. Anyone can call it.
    /// @dev R-12, R-23. Refused during a pause (R-24).
    function withdrawTreasury() external whenNotPaused nonReentrant {
        uint256 amount = treasuryBalance;
        address wallet = treasuryWallet;
        if (amount == 0) revert NothingOwedToWallet(wallet);

        treasuryBalance = 0;
        totalOwed -= amount;
        emit TreasuryWithdrawn(wallet, amount);
        USDC.safeTransfer(wallet, amount);
    }

    /// @notice Pays the whole Tax balance to the Tax wallet. Anyone can call it.
    /// @dev R-13, R-23. Refused during a pause (R-24).
    function withdrawTax() external whenNotPaused nonReentrant {
        uint256 amount = taxBalance;
        address wallet = taxWallet;
        if (amount == 0) revert NothingOwedToWallet(wallet);

        taxBalance = 0;
        totalOwed -= amount;
        emit TaxWithdrawn(wallet, amount);
        USDC.safeTransfer(wallet, amount);
    }

    // ---------------------------------------------------------------------------------------------
    // Control
    // ---------------------------------------------------------------------------------------------

    /// @notice Stops posting, release of holds and withdrawals.
    /// @dev R-24. Sheets, advances and holds stay open, so a problem can be put right under pause.
    function pause() external onlyRole(PAUSER_ROLE) {
        _pause();
    }

    /// @notice Lifts a pause.
    /// @dev R-24. Admin only.
    function unpause() external onlyRole(DEFAULT_ADMIN_ROLE) {
        _unpause();
    }

    /// @notice Changes the Treasury wallet.
    /// @dev Section 2. Posting pulls from the new wallet at once, so it needs a USDC allowance to
    ///      this contract first. This contract is refused as a wallet, since paying itself would
    ///      clear the balance owed.
    /// @param newWallet New Treasury wallet.
    function setTreasuryWallet(address newWallet) external onlyRole(DEFAULT_ADMIN_ROLE) {
        _checkAddress(newWallet);
        emit TreasuryWalletChanged(treasuryWallet, newWallet);
        treasuryWallet = newWallet;
    }

    /// @notice Changes the Tax wallet.
    /// @dev Section 2. This contract is refused for the same reason as in `setTreasuryWallet`.
    /// @param newWallet New Tax wallet.
    function setTaxWallet(address newWallet) external onlyRole(DEFAULT_ADMIN_ROLE) {
        _checkAddress(newWallet);
        emit TaxWalletChanged(taxWallet, newWallet);
        taxWallet = newWallet;
    }

    /// @notice Sends a stray token, or USDC above what is owed, to the Treasury wallet.
    /// @dev R-15, R-25. USDC is limited to the balance above `totalOwed`. Works during a pause, since
    ///      R-24 does not list it and it can never reach money owed.
    /// @param token Token to sweep.
    function sweep(IERC20 token) external onlyRole(DEFAULT_ADMIN_ROLE) nonReentrant {
        uint256 amount = token.balanceOf(address(this));
        if (address(token) == address(USDC)) amount -= totalOwed;
        if (amount == 0) revert NothingToSweep(address(token));

        address wallet = treasuryWallet;
        emit Swept(address(token), wallet, amount);
        token.safeTransfer(wallet, amount);
    }

    // ---------------------------------------------------------------------------------------------
    // Views
    // ---------------------------------------------------------------------------------------------

    /// @notice Control totals and progress of a statement. All zero if the ID was never opened.
    /// @param statementId Statement.
    /// @return statement Control totals, posted totals, batches posted and whether it is closed.
    function getStatement(uint32 statementId) external view returns (Statement memory statement) {
        return _statements[statementId];
    }

    /// @notice Number of split sheets on a recording.
    /// @dev R-03.
    /// @param isrc Recording.
    /// @return count Sheets, including ones not yet in effect.
    function splitSheetCount(bytes12 isrc) external view returns (uint256 count) {
        return _recordings[isrc].sheets.length;
    }

    /// @notice A split sheet by position. Earlier sheets stay readable.
    /// @dev R-03. Reverts with an array-bounds panic if the position does not exist.
    /// @param isrc Recording.
    /// @param sheetIndex Position, from zero.
    /// @return effectiveFrom First usage period the sheet applies to.
    /// @return shares Payees and shares in sheet order.
    function getSplitSheet(bytes12 isrc, uint256 sheetIndex)
        external
        view
        returns (uint32 effectiveFrom, Share[] memory shares)
    {
        return _readSheet(_recordings[isrc].sheets[sheetIndex]);
    }

    /// @notice The split sheet in force for a usage period.
    /// @dev R-04.
    /// @param isrc Recording.
    /// @param usagePeriod Usage period, YYYYMM.
    /// @return effectiveFrom Effective-from period of the sheet.
    /// @return shares Payees and shares in sheet order.
    function getSplitSheetInForce(bytes12 isrc, uint32 usagePeriod)
        external
        view
        returns (uint32 effectiveFrom, Share[] memory shares)
    {
        return _readSheet(_sheetInForce(_recordings[isrc], isrc, usagePeriod));
    }

    /// @notice Whether a recording is on hold.
    /// @dev R-16.
    /// @param isrc Recording.
    /// @return onHold True while lines are parked.
    function isOnHold(bytes12 isrc) external view returns (bool onHold) {
        return _recordings[isrc].onHold;
    }

    /// @notice Gross parked for one usage period of a recording.
    /// @dev R-16.
    /// @param isrc Recording.
    /// @param usagePeriod Usage period, YYYYMM.
    /// @return amount Parked gross.
    function parkedAmount(bytes12 isrc, uint32 usagePeriod) external view returns (uint256 amount) {
        return _recordings[isrc].parked[usagePeriod];
    }

    /// @notice The usage period that `releaseHold` would allocate next.
    /// @dev R-18.
    /// @param isrc Recording.
    /// @return period Oldest parked period, YYYYMM, or zero if nothing is parked.
    function oldestParkedPeriod(bytes12 isrc) external view returns (uint32 period) {
        return _oldestParkedPeriod(_recordings[isrc]);
    }

    // ---------------------------------------------------------------------------------------------
    // Internals: posting and allocation
    // ---------------------------------------------------------------------------------------------

    /// @dev R-04, R-07, R-16. Checks each line, then parks or allocates it. The sheet lookup comes
    ///      before the hold check, so a held line without a sheet in force is refused as well. Parking
    ///      it would leave money that no release could allocate. Bounded by MAX_BATCH_LINES.
    function _postLines(uint32 statementId, uint32 postedLines, Line[] calldata lines)
        private
        returns (Totals memory totals)
    {
        for (uint256 i = 0; i < lines.length; ++i) {
            Line calldata line = lines[i];
            // Cannot truncate: postBatch has checked the count against a uint32 control total.
            Source memory source = Source({
                isrc: line.isrc,
                usagePeriod: line.usagePeriod,
                statementId: statementId,
                lineNumber: uint32(postedLines + i + 1)
            });
            if (line.gross == 0) revert ZeroLineAmount(source.lineNumber);
            if (source.usagePeriod > statementId) {
                revert UsagePeriodAfterStatement(source.lineNumber, source.usagePeriod);
            }
            _monthIndex(source.usagePeriod);
            Recording storage recording = _recordings[source.isrc];
            SplitSheet storage sheet = _sheetInForce(recording, source.isrc, source.usagePeriod);

            totals.gross += line.gross;
            if (recording.onHold) {
                _park(recording, source, line.gross);
                totals.parked += line.gross;
            } else {
                _allocate(sheet, source, line.gross, totals);
                if (totals.allocations > MAX_BATCH_ALLOCATIONS) revert TooManyAllocations(totals.allocations);
            }
        }
    }

    /// @dev R-16. Adds a line to the money parked for its usage period.
    function _park(Recording storage recording, Source memory source, uint256 gross) private {
        uint256 month = _monthIndex(source.usagePeriod);
        recording.parked[source.usagePeriod] += gross;
        recording.parkedMonths[month / 256] |= uint256(1) << (month % 256);
        emit LineParked(source.isrc, source.statementId, source.lineNumber, source.usagePeriod, gross);
    }

    /// @dev R-18. Takes the whole amount parked for a usage period, as one amount.
    function _unpark(Recording storage recording, uint32 period) private returns (uint256 amount) {
        uint256 month = _monthIndex(period);
        amount = recording.parked[period];
        recording.parked[period] = 0;
        recording.parkedMonths[month / 256] &= ~(uint256(1) << (month % 256));
    }

    /// @dev R-10. Splits one amount by a sheet. The leftover is found first, so the first payee's share
    ///      is complete before recoupment and withholding are worked out on it. Both loops are bounded
    ///      by MAX_PAYEES.
    function _allocate(SplitSheet storage sheet, Source memory source, uint256 amount, Totals memory totals)
        private
    {
        uint256 payeeCount = sheet.payeeCount;
        totals.allocations += payeeCount;

        uint256 leftover = amount;
        for (uint256 i = 0; i < payeeCount; ++i) {
            leftover -= (amount * sheet.sharesBps[i]) / MAX_BPS;
        }

        for (uint256 i = 0; i < payeeCount; ++i) {
            uint256 grossShare = (amount * sheet.sharesBps[i]) / MAX_BPS;
            if (i == 0) grossShare += leftover;
            _credit(source, sheet.payeeIds[i], grossShare, totals);
        }
    }

    /// @dev R-11, R-13, R-14, R-26. Breaks one gross share down and credits the payee. Treasury and
    ///      Tax are added up in `totals` and credited once per transaction, which saves two storage
    ///      writes per payee. An inactive payee is credited like any other (R-21).
    function _credit(Source memory source, uint32 payeeId, uint256 grossShare, Totals memory totals) private {
        uint256 recouped = _recoup(payeeId, grossShare);
        (, uint16 withholdingBps,) = REGISTRY.getPayee(payeeId);
        uint256 withheld = ((grossShare - recouped) * withholdingBps) / MAX_BPS;
        uint256 payableAmount = grossShare - recouped - withheld;

        totals.recouped += recouped;
        totals.withheld += withheld;
        payeeBalance[payeeId] += payableAmount;
        emit Allocated(
            source.isrc,
            payeeId,
            source.statementId,
            source.lineNumber,
            source.usagePeriod,
            grossShare,
            recouped,
            withheld,
            payableAmount
        );
    }

    /// @dev R-11. The balance falls at once, so the next line sees it.
    function _recoup(uint32 payeeId, uint256 grossShare) private returns (uint256 recouped) {
        Advance storage advance = advances[payeeId];
        uint128 balance = advance.balance;
        if (balance == 0) return 0;

        recouped = Math.min((grossShare * advance.recoupmentBps) / MAX_BPS, balance);
        // Cannot truncate: recouped is at most balance, which is a uint128.
        advance.balance = balance - uint128(recouped);
    }

    // ---------------------------------------------------------------------------------------------
    // Internals: split sheets
    // ---------------------------------------------------------------------------------------------

    /// @dev R-02. Checks a list of shares and writes it to a sheet. The sheet is cleared first, since
    ///      a settled sheet may be shorter than the one it replaces. The inner loop runs at most 45
    ///      times in all, which is cheaper than keeping a lookup of payees per sheet.
    function _writeShares(SplitSheet storage sheet, Share[] calldata shares) private {
        uint256 payeeCount = shares.length;
        if (payeeCount == 0 || payeeCount > MAX_PAYEES) revert InvalidPayeeCount(payeeCount);

        delete sheet.payeeIds;
        delete sheet.sharesBps;
        uint256 totalBps = 0;
        for (uint256 i = 0; i < payeeCount; ++i) {
            uint32 payeeId = shares[i].payeeId;
            uint16 shareBps = shares[i].shareBps;
            if (shareBps == 0) revert ZeroShare(payeeId);
            for (uint256 j = 0; j < i; ++j) {
                if (shares[j].payeeId == payeeId) revert DuplicatePayee(payeeId);
            }
            if (!REGISTRY.exists(payeeId)) revert PayeeNotRegistered(payeeId);

            sheet.payeeIds[i] = payeeId;
            sheet.sharesBps[i] = shareBps;
            totalBps += shareBps;
        }
        if (totalBps != MAX_BPS) revert InvalidShareTotal(totalBps);
        // Cannot truncate: payeeCount is at most 10.
        sheet.payeeCount = uint8(payeeCount);
    }

    /// @dev R-04. The sheet with the latest effective-from not after the period.
    function _sheetInForce(Recording storage recording, bytes12 isrc, uint32 usagePeriod)
        private
        view
        returns (SplitSheet storage sheet)
    {
        uint256 position = _sheetsInForce(recording.sheets, usagePeriod);
        if (position == 0) revert NoSheetInForce(isrc, usagePeriod);
        return recording.sheets[position - 1];
    }

    /// @dev Number of sheets with an effective-from not after the period, by binary search. Sheets
    ///      are in rising order (R-03) and there are at most 1,200 valid periods, so the loop runs at
    ///      most 11 times however often a recording is amended.
    function _sheetsInForce(SplitSheet[] storage sheets, uint32 period) private view returns (uint256 low) {
        uint256 high = sheets.length;
        while (low < high) {
            uint256 middle = (low + high) / 2;
            if (sheets[middle].effectiveFrom <= period) {
                low = middle + 1;
            } else {
                high = middle;
            }
        }
    }

    /// @dev Copies a stored sheet to memory for the getters. Bounded by MAX_PAYEES.
    function _readSheet(SplitSheet storage sheet)
        private
        view
        returns (uint32 effectiveFrom, Share[] memory shares)
    {
        effectiveFrom = sheet.effectiveFrom;
        shares = new Share[](sheet.payeeCount);
        for (uint256 i = 0; i < shares.length; ++i) {
            shares[i] = Share({payeeId: sheet.payeeIds[i], shareBps: sheet.sharesBps[i]});
        }
    }

    // ---------------------------------------------------------------------------------------------
    // Internals: periods and checks
    // ---------------------------------------------------------------------------------------------

    /// @dev Months since January 2000, after checking that the period is a real YYYYMM. The range
    ///      2000 to 2099 catches transposed input such as 082026 and fits the bitmap in five words.
    function _monthIndex(uint32 period) private pure returns (uint256 index) {
        uint256 year = period / 100;
        uint256 month = period % 100;
        if (year < _FIRST_YEAR || year > _LAST_YEAR || month == 0 || month > 12) revert InvalidPeriod(period);
        return (year - _FIRST_YEAR) * 12 + month - 1;
    }

    /// @dev R-18. Finds the lowest bit set in the bitmap. Bounded by _BITMAP_WORDS. Returns zero if
    ///      nothing is parked.
    function _oldestParkedPeriod(Recording storage recording) private view returns (uint32 period) {
        for (uint256 word = 0; word < _BITMAP_WORDS; ++word) {
            uint256 bits = recording.parkedMonths[word];
            if (bits != 0) {
                // bits & ~(bits - 1) keeps only the lowest bit; bits is not zero here.
                uint256 index = word * 256 + Math.log2(bits & ~(bits - 1));
                // Cannot truncate: index is below 1,280, so the result has six digits.
                return uint32((_FIRST_YEAR + index / 12) * 100 + (index % 12) + 1);
            }
        }
    }

    /// @dev R-01. Twelve characters, each A-Z or 0-9.
    function _checkIsrc(bytes12 isrc) private pure {
        for (uint256 i = 0; i < 12; ++i) {
            bytes1 character = isrc[i];
            bool isDigit = character >= "0" && character <= "9";
            bool isLetter = character >= "A" && character <= "Z";
            if (!isDigit && !isLetter) revert InvalidIsrc(isrc);
        }
    }

    /// @dev Refuses the zero address and this contract.
    function _checkAddress(address account) private view {
        if (account == address(0) || account == address(this)) revert InvalidAddress(account);
    }
}
