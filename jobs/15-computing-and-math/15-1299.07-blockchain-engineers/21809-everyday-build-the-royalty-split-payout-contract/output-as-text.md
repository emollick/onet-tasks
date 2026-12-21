# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SplitPayout.sol

[Open the file](output/SplitPayout.sol) · SOL file, 52 KB

```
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


… (the rest is in the original file)
```

## SplitPayout.t.sol

[Open the file](output/SplitPayout.t.sol) · SOL file, 82 KB

```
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


… (the rest is in the original file)
```

## SplitPayout\_August.json

[Open the file](output/SplitPayout_August.json) · JSON data, 10 KB

```
{
  "source": "Aug2026_parallel_run_set.xlsx. Amounts in USDC base units (1 USDC = 1,000,000). Arrays in a table are its columns; equal positions form a row.",
  "control": {
    "statementId": 202608,
    "lineCount": 32,
    "gross": 13701325623
  },
  "payees": {
    "id": [20014, 20031, 20037, 20052, 20058, 20066, 20071, 20083, 20090, 20104, 20118, 20125, 20133, 20141, 20156, 20162, 20177, 20189],
    "name": ["Trinity Forks Music (BMI)", "Low Water Crossing LLC", "Duane Duncan", "Ronald Diaz", "Wayne Jenkins", "Caliche Road Records", "Night Heron Audio, LLC", "Estudio Nopalera, S. de R.L. de C.V.", "Bois d'Arc Songs (ASCAP)", "The Sunday Switchmen", "Selo Ipê Amarelo Ltda.", "Paper Lantern Motel", "Wattlebird Music Pty Ltd", "Deep Ellum Tape Club", "Gulf Freeway Publishing (SESAC)", "Marfa Lights Quartet", "Copper Kettle Productions", "Northside Choir Project"],
    "wallet": ["0x4Bb74175Fd5De8Ab25A2bf682e4BA93B9cD97D48", "0x1c0aB275894Da015cCBFEC622d9558e9748EbA5C", "0xB2F20F2EB2b78B09F82559c0072FaC0eC85344A0", "0xE897dD0034edf37Eb50d41cF3Fb642AE95d54F7c", "0x3cc5A5F53100598A39eEDBF2D1063Dc58c3cB3B0", "0x250af5c43375de709840a599F62afaE96B8a7E0B", "0xd76d07587F1ab95Eb915989a9EDc5A8D0c694617", "0x43eD7138249F4440982a146f9a353B26F8EF53B5", "0x922890dA85D32BF05033E19472d6bCdcB6d56D1b", "0x42184559C38D6C694d9912704EE99C4f6699af0F", "0x53ec0FB02c1A8BEcF95A22BA83406B97474748eE", "0x895fDac04AE0e0c6aEf453961c6131cc95f6Ed41", "0x24a3fb90acCF8BDbACfF6ee742C81615c875fa88", "0x2dDE67Eb6309082528Ad5d0d19DD215cd4E11dA6", "0x1D378dc68bCA9Fb8A996c69Af0781Fd283b805Bd", "0x9274FB6b8681aE792E4b2279Eb3D0d3c7401d289", "0xA943e90B4A91103D3ebD92a2422F2466265dEDF7", "0x0000000000000000000000000000000000000000"],
    "withholdingBps": [0, 0, 0, 0, 0, 0, 0, 1000, 0, 0, 3000, 0, 500, 0, 0, 2400, 0, 0],
    "active": [true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false]
  },
  "sheets": {
    "isrc": ["QZX4T2300117", "QZX4T2300117", "QZX4T2300117", "QZX4T2300118", "QZX4T2300118", "QZX4T2300118", "QZX4T2300118", "QZX4T2300118", "QZX4T2300121", "QZX4T2300121", "QZX4T2400009", "QZX4T2400010", "QZX4T2400010", "QZX4T2400033", "QZX4T2400033", "QZX4T2400033", "QZX4T2400034", "QZX4T2400034", "QZX4T2400034", "QZK7M2200451", "QZK7M2200451", "QZK7M2200451", "QZK7M2200452", "QZK7M2200452", "QZK7M2200452", "QZK7M2200452", "QZK7M2200452", "QZK7M2200452", "QZK7M2300077", "QZK7M2300077", "QZK7M2300078", "QZK7M2300078", "QZK7M2300081", "QZK7M2300081", "QZK7M2300081", "MXA212400311", "MXA212400311", "MXA212400312", "MXA212400312", "MXA212400315", "MXA212400315", "BRQ9T2500018", "BRQ9T2500018", "BRQ9T2500019", "BRQ9T2500019", "AUWB12400206", "AUWB12400206", "AUWB12400207", "QZR8H2500002", "QZR8H2500002", "QZR8H2500002", "QZR8H2500002", "QZR8H2500002", "QZR8H2500002", "QZR8H2500002", "QZR8H2500002", "QZR8H2500003", "QZR8H2500003", "QZR8H2500003", "QZR8H2500014", "QZR8H2500014", "QZR8H2500015", "QZR8H2500015", "QZR8H2500040", "QZR8H2500040", "QZR8H2500041", "QZR8H2500041", "QZR8H2500041", "QZR8H2600005", "QZR8H2600005"],
    "effectiveFrom": [202401, 202401, 202401, 202401, 202401, 202607, 202607, 202607, 202403, 202403, 202402, 202402, 202402, 202405, 202405, 202405, 202405, 202405, 202405, 202401, 202401, 202401, 202401, 202401, 202401, 202608, 202608, 202608, 202401, 202401, 202401, 202401, 202406, 202406, 202406, 202409, 202409, 202409, 202409, 202409, 202409, 202503, 202503, 202503, 202503, 202411, 202411, 202411, 202501, 202501, 202501, 202501, 202610, 202610, 202610, 202610, 202501, 202501, 202501, 202502, 202502, 202502, 202502, 202510, 202510, 202510, 202510, 202510, 202602, 202602],
    "payeeId": [20031, 20014, 20071, 20031, 20014, 20031, 20014, 20071, 20031, 20037, 20071, 20071, 20058, 20058, 20156, 20177, 20058, 20156, 20177, 20066, 20141, 20090, 20066, 20141, 20090, 20066, 20141, 20090, 20066, 20125, 20066, 20125, 20066, 20125, 20052, 20083, 20090, 20083, 20090, 20083, 20052, 20118, 20014, 20118, 20014, 20133, 20177, 20133, 20104, 20037, 20052, 20156, 20104, 20037, 20052, 20156, 20104, 20037, 20156, 20162, 20177, 20162, 20177, 20189, 20090, 20189, 20090, 20071, 20052, 20037],
    "shareBps": [6000, 2500, 1500, 5000, 5000, 4500, 4000, 1500, 6667, 3333, 10000, 8750, 1250, 5000, 2500, 2500, 3334, 3333, 3333, 5000, 3000, 2000, 5000, 3000, 2000, 4000, 4000, 2000, 4500, 5500, 4500, 5500, 4500, 3000, 2500, 7000, 3000, 7000, 3000, 6667, 3333, 8000, 2000, 8000, 2000, 9000, 1000, 10000, 4000, 2000, 2000, 2000, 5000, 1500, 1500, 2000, 4000, 3000, 3000, 7500, 2500, 7500, 2500, 6500, 3500, 6500, 2500, 1000, 5500, 4500]
  },
  "advances": {
    "payeeId": [20031, 20058, 20066, 20083, 20118, 20125, 20141],
    "openBalance": [1012750000, 0, 7204186520, 2118400000, 588904215, 3960225000, 214337900],
    "recoupmentBps": [10000, 10000, 5000, 5000, 10000, 10000, 5000]
  },
  "holds": {
    "isrc": ["QZX4T2400033", "QZR8H2500041"]
  },
  "lines": {
    "isrc": ["QZX4T2300117", "QZX4T2300118", "QZX4T2300118", "QZX4T2300121", "QZX4T2400009", "QZX4T2400010", "QZX4T2400033", "QZX4T2400033", "QZX4T2400034", "QZK7M2200451", "QZK7M2200452", "QZK7M2200452", "QZK7M2300077", "QZK7M2300078", "QZK7M2300081", "MXA212400311", "MXA212400312", "MXA212400312", "MXA212400315", "BRQ9T2500018", "BRQ9T2500019", "AUWB12400206", "AUWB12400207", "QZR8H2500002", "QZR8H2500003", "QZR8H2500014", "QZR8H2500014", "QZR8H2500015", "QZR8H2500040", "QZR8H2500041", "QZR8H2600005", "QZR8H2600005"],
    "usagePeriod": [202608, 202606, 202608, 202608, 202608, 202608, 202607, 202608, 202608, 202608, 202607, 202608, 202608, 202608, 202608, 202608, 202607, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202606, 202608, 202608, 202608, 202608, 202607, 202608],
    "gross": [885468870, 124869030, 789263475, 477378720, 222247914, 240323058, 28478268, 404374698, 725458305, 1083475965, 73551114, 457601508, 968002035, 435737484, 115305282, 835417440, 66597960, 745795050, 259185654, 669040515, 285932556, 370867770, 640782285, 937407900, 353306772, 48170265, 592316010, 100362438, 315074214, 10775112, 42710850, 396047106]
  },
  "expectedAllocations": {
    "line": [1, 1, 1, 2, 2, 3, 3, 3, 4, 4, 5, 6, 6, 9, 9, 9, 10, 10, 10, 11, 11, 11, 12, 12, 12, 13, 13, 14, 14, 15, 15, 15, 16, 16, 17, 17, 18, 18, 19, 19, 20, 20, 21, 21, 22, 22, 23, 24, 24, 24, 24, 25, 25, 25, 26, 26, 27, 27, 28, 28, 29, 29, 31, 31, 32, 32],
    "usagePeriod": [202608, 202608, 202608, 202606, 202606, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202607, 202607, 202607, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202607, 202607, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202608, 202606, 202606, 202608, 202608, 202608, 202608, 202608, 202608, 202607, 202607, 202608, 202608],
    "payeeId": [20031, 20014, 20071, 20031, 20014, 20031, 20014, 20071, 20031, 20037, 20071, 20071, 20058, 20058, 20156, 20177, 20066, 20141, 20090, 20066, 20141, 20090, 20066, 20141, 20090, 20066, 20125, 20066, 20125, 20066, 20125, 20052, 20083, 20090, 20083, 20090, 20083, 20090, 20083, 20052, 20118, 20014, 20118, 20014, 20133, 20177, 20133, 20104, 20037, 20052, 20156, 20104, 20037, 20156, 20162, 20177, 20162, 20177, 20162, 20177, 20189, 20090, 20052, 20037, 20052, 20037],
    "grossShare": [531281323, 221367217, 132820330, 62434515, 62434515, 355168564, 315705390, 118389521, 318268393, 159110327, 222247914, 210282676, 30040382, 241867799, 241795253, 241795253, 541737983, 325042789, 216695193, 36775558, 22065334, 14710222, 183040604, 183040603, 91520301, 435600916, 532401119, 196081868, 239655616, 51887378, 34591584, 28826320, 584792208, 250625232, 46618572, 19979388, 522056535, 223738515, 172799076, 86386578, 535232412, 133808103, 228746045, 57186511, 333780993, 37086777, 640782285, 374963160, 187481580, 187481580, 187481580, 141322710, 105992031, 105992031, 36127699, 12042566, 444237008, 148079002, 75271829, 25090609, 204798240, 110275974, 23490968, 19219882, 217825909, 178221197],
    "recouped": [531281323, 0, 0, 62434515, 0, 355168564, 0, 0, 63865598, 0, 0, 0, 0, 0, 0, 0, 270868991, 162521394, 0, 18387779, 11032667, 0, 91520302, 40783839, 0, 217800458, 532401119, 98040934, 239655616, 25943689, 34591584, 0, 292396104, 0, 23309286, 0, 261028267, 0, 86399538, 0, 535232412, 0, 53671803, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    "withheld": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 29239610, 0, 2330928, 0, 26102826, 0, 8639953, 0, 0, 0, 52522272, 0, 16689049, 0, 32039114, 0, 0, 0, 0, 0, 0, 0, 8670647, 0, 106616881, 0, 18065238, 0, 0, 0, 0, 0, 0, 0],
    "payable": [0, 221367217, 132820330, 0, 62434515, 0, 315705390, 118389521, 254402795, 159110327, 222247914, 210282676, 30040382, 241867799, 241795253, 241795253, 270868992, 162521395, 216695193, 18387779, 11032667, 14710222, 91520302, 142256764, 91520301, 217800458, 0, 98040934, 0, 25943689, 0, 28826320, 263156494, 250625232, 20978358, 19979388, 234925442, 223738515, 77759585, 86386578, 0, 133808103, 122551970, 57186511, 317091944, 37086777, 608743171, 374963160, 187481580, 187481580, 187481580, 141322710, 105992031, 105992031, 27457052, 12042566, 337620127, 148079002, 57206591, 25090609, 204798240, 110275974, 23490968, 19219882, 217825909, 178221197]
  },
  "expectedParked": {
    "line": [7, 8, 30],
    "gross": [28478268, 404374698, 10775112]
  },
  "expectedPayees": {
    "id": [20014, 20031, 20037, 20052, 20058, 20066, 20071, 20083, 20090, 20104, 20118, 20125, 20133, 20141, 20156, 20162, 20177, 20189],
    "payable": [790501736, 254402795, 650025017, 544011355, 271908181, 722562154, 683740441, 596819879, 927544825, 516285870, 122551970, 0, 925835115, 315810826, 535268864, 422283770, 464094207, 204798240],
    "advanceAfter": [0, 0, 0, 0, 0, 6481624367, 0, 1455266805, 0, 0, 0, 3153576681, 0, 0, 0, 0, 0, 0]
  },
  "expectedTotals": {
    "allocated": 13257697545,
    "recouped": 4008335782,
    "withheld": 300916518,
    "payable": 8948445245,
    "parked": 443628078
  }
}
```

## SplitPayout\_August\_results.xlsx

[Open the file](output/SplitPayout_August_results.xlsx) · Excel workbook, 19 KB

**Sheet: By payee**

| Crosstimber Direct: August 2026 statement through SplitPayout |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Statement 202608, parallel run. 32 lines, 18 payees. USDC, six decimals. Figures are summed from the By line sheet. |   |   |   |   |   |   |   |   |
| Payee ID | Payee | Gross share | Recouped | Withheld | Payable | Advance balance before | Advance balance after | Note |
| 20014 | Trinity Forks Music (BMI) | 790.502 | 0 | 0 | 790.502 | 0 | 0 |   |
| 20031 | Low Water Crossing LLC | 1267.15 | 1012.75 | 0 | 254.403 | 1012.75 | 0 | Advance recouped in full at line 4. |
| 20037 | Duane Duncan | 650.025 | 0 | 0 | 650.025 | 0 | 0 |   |
| 20052 | Ronald Diaz | 544.011 | 0 | 0 | 544.011 | 0 | 0 |   |
| 20058 | Wayne Jenkins | 271.908 | 0 | 0 | 271.908 | 0 | 0 | Advance was recouped in full before this statement. Lines 7 and 8 are parked. |
| 20066 | Caliche Road Records | 1445.12 | 722.562 | 0 | 722.562 | 7204.19 | 6481.62 |   |
| 20071 | Night Heron Audio, LLC | 683.74 | 0 | 0 | 683.74 | 0 | 0 | Line 30 is parked. |
| 20083 | Estudio Nopalera, S. de R.L. de C.V. | 1326.27 | 663.133 | 66.3133 | 596.82 | 2118.4 | 1455.27 | 10% withheld after recoupment. |
| 20090 | Bois d'Arc Songs (ASCAP) | 927.545 | 0 | 0 | 927.545 | 0 | 0 | Line 30 is parked. |
| 20104 | The Sunday Switchmen | 516.286 | 0 | 0 | 516.286 | 0 | 0 |   |
| 20118 | Selo Ipê Amarelo Ltda. | 763.979 | 588.904 | 52.5223 | 122.552 | 588.904 | 0 | Advance recouped in full at line 21. 30% withheld on the rest. |
| 20125 | Paper Lantern Motel | 806.648 | 806.648 | 0 | 0 | 3960.22 | 3153.58 | Whole share recouped. Nothing payable. |
| 20133 | Wattlebird Music Pty Ltd | 974.563 | 0 | 48.7282 | 925.835 | 0 | 0 | 5% withheld. |
| 20141 | Deep Ellum Tape Club | 530.149 | 214.338 | 0 | 315.811 | 214.338 | 0 | Advance recouped in full at line 12. |
| 20156 | Gulf Freeway Publishing (SESAC) | 535.269 | 0 | 0 | 535.269 | 0 | 0 | Lines 7 and 8 are parked. |
| 20162 | Marfa Lights Quartet | 555.636 | 0 | 133.353 | 422.284 | 0 | 0 | 24% backup withholding, also on June usage (line 26). |
| 20177 | Copper Kettle Productions | 464.094 | 0 | 0 | 464.094 | 0 | 0 | Lines 7 and 8 are parked. |
| 20189 | Northside Choir Project | 204.798 | 0 | 0 | 204.798 | 0 | 0 | Inactive in the registry. The balance accrues but cannot be withdrawn yet. Line 30 is parked. |
|   | All 18 payees | 13257.7 | 4008.34 | 300.916 | 8948.45 | 15098.8 | 11090.5 |   |
|   | Parked, recordings on hold | 443.628 |   |   |   |   |   | Closing Time at the Nursery (lines 7, 8) and Bright Corner (line 30). |
|   | Total | 13701.3 | 4008.34 | 300.916 | 8948.45 |   |   |   |
|   | Control gross | 13701.3 |   |   |   |   |   |   |
|   | Total less control gross | 0 |   |   |   |   |   |   |
|   | Recouped + withheld + payable + parked, less control gross | 0 |   |   |   |   |   |   |

**Sheet: By line**

| Statement 202608: every payee on every line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| USDC, six decimals, in posting order. Each payee's advance balance carries from one line to the next. Parked lines are on hold and have no payee split yet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | ISRC | Title | Usage period | Line gross | Sheet in force from | Payee ID | Payee | Share, bps | Gross share | Leftover units in gross share | Advance before | Recoup rate, bps | Recouped | Advance after | Withholding, bps |
| 1 | QZX4T2300117 | Red Dirt Parade | 202608 | 885.469 | 202401 | 20031 | Low Water Crossing LLC | 6000 | 531.281 | 0 | 1012.75 | 10000 | 531.281 | 481.469 | 0 |
| 1 | QZX4T2300117 | Red Dirt Parade | 202608 | 885.469 | 202401 | 20014 | Trinity Forks Music (BMI) | 2500 | 221.367 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | QZX4T2300117 | Red Dirt Parade | 202608 | 885.469 | 202401 | 20071 | Night Heron Audio, LLC | 1500 | 132.82 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | QZX4T2300118 | Second Cup | 202606 | 124.869 | 202401 | 20031 | Low Water Crossing LLC | 5000 | 62.4345 | 0 | 481.469 | 10000 | 62.4345 | 419.034 | 0 |
| 2 | QZX4T2300118 | Second Cup | 202606 | 124.869 | 202401 | 20014 | Trinity Forks Music (BMI) | 5000 | 62.4345 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | QZX4T2300118 | Second Cup | 202608 | 789.264 | 202607 | 20031 | Low Water Crossing LLC | 4500 | 355.169 | 0 | 419.034 | 10000 | 355.169 | 63.8656 | 0 |
| 3 | QZX4T2300118 | Second Cup | 202608 | 789.264 | 202607 | 20014 | Trinity Forks Music (BMI) | 4000 | 315.705 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | QZX4T2300118 | Second Cup | 202608 | 789.264 | 202607 | 20071 | Night Heron Audio, LLC | 1500 | 118.389 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | QZX4T2300121 | Awning Weather | 202608 | 477.379 | 202403 | 20031 | Low Water Crossing LLC | 6667 | 318.268 | 0 | 63.8656 | 10000 | 63.8656 | 0 | 0 |
| 4 | QZX4T2300121 | Awning Weather | 202608 | 477.379 | 202403 | 20037 | Duane Duncan | 3333 | 159.11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | QZX4T2400009 | Window Seat (Inst.) | 202608 | 222.248 | 202402 | 20071 | Night Heron Audio, LLC | 10000 | 222.248 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | QZX4T2400010 | Parking Lot Swallows | 202608 | 240.323 | 202402 | 20071 | Night Heron Audio, LLC | 8750 | 210.283 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | QZX4T2400010 | Parking Lot Swallows | 202608 | 240.323 | 202402 | 20058 | Wayne Jenkins | 1250 | 30.0404 | 0 | 0 | 10000 | 0 | 0 | 0 |
| 7 | QZX4T2400033 | Closing Time at the Nursery | 202607 | 28.4783 | 202405 |   | On hold: full gross parked |   |   |   |   |   |   |   |   |
| 8 | QZX4T2400033 | Closing Time at the Nursery | 202608 | 404.375 | 202405 |   | On hold: full gross parked |   |   |   |   |   |   |   |   |
| 9 | QZX4T2400034 | Half Off Sunday | 202608 | 725.458 | 202405 | 20058 | Wayne Jenkins | 3334 | 241.868 | 0 | 0 | 10000 | 0 | 0 | 0 |
| 9 | QZX4T2400034 | Half Off Sunday | 202608 | 725.458 | 202405 | 20156 | Gulf Freeway Publishing (SESAC) | 3333 | 241.795 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | QZX4T2400034 | Half Off Sunday | 202608 | 725.458 | 202405 | 20177 | Copper Kettle Productions | 3333 | 241.795 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | QZK7M2200451 | Caliche | 202608 | 1083.48 | 202401 | 20066 | Caliche Road Records | 5000 | 541.738 | 0 | 7204.19 | 5000 | 270.869 | 6933.32 | 0 |
| 10 | QZK7M2200451 | Caliche | 202608 | 1083.48 | 202401 | 20141 | Deep Ellum Tape Club | 3000 | 325.043 | 0 | 214.338 | 5000 | 162.521 | 51.8165 | 0 |
| 10 | QZK7M2200451 | Caliche | 202608 | 1083.48 | 202401 | 20090 | Bois d'Arc Songs (ASCAP) | 2000 | 216.695 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | QZK7M2200452 | Frontage Road | 202607 | 73.5511 | 202401 | 20066 | Caliche Road Records | 5000 | 36.7756 | 0 | 6933.32 | 5000 | 18.3878 | 6914.93 | 0 |
| 11 | QZK7M2200452 | Frontage Road | 202607 | 73.5511 | 202401 | 20141 | Deep Ellum Tape Club | 3000 | 22.0653 | 0 | 51.8165 | 5000 | 11.0327 | 40.7838 | 0 |
| 11 | QZK7M2200452 | Frontage Road | 202607 | 73.5511 | 202401 | 20090 | Bois d'Arc Songs (ASCAP) | 2000 | 14.7102 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | QZK7M2200452 | Frontage Road | 202608 | 457.601 | 202608 | 20066 | Caliche Road Records | 4000 | 183.041 | 0 | 6914.93 | 5000 | 91.5203 | 6823.41 | 0 |
| 12 | QZK7M2200452 | Frontage Road | 202608 | 457.601 | 202608 | 20141 | Deep Ellum Tape Club | 4000 | 183.041 | 0 | 40.7838 | 5000 | 40.7838 | 0 | 0 |
| 12 | QZK7M2200452 | Frontage Road | 202608 | 457.601 | 202608 | 20090 | Bois d'Arc Songs (ASCAP) | 2000 | 91.5203 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | QZK7M2300077 | Tall Glass of Anything | 202608 | 968.002 | 202401 | 20066 | Caliche Road Records | 4500 | 435.601 | 0 | 6823.41 | 5000 | 217.8 | 6605.61 | 0 |
| 13 | QZK7M2300077 | Tall Glass of Anything | 202608 | 968.002 | 202401 | 20125 | Paper Lantern Motel | 5500 | 532.401 | 0 | 3960.22 | 10000 | 532.401 | 3427.82 | 0 |
| 14 | QZK7M2300078 | Neon Vacancy | 202608 | 435.738 | 202401 | 20066 | Caliche Road Records | 4500 | 196.082 | 0 | 6605.61 | 5000 | 98.0409 | 6507.57 | 0 |
| 14 | QZK7M2300078 | Neon Vacancy | 202608 | 435.738 | 202401 | 20125 | Paper Lantern Motel | 5500 | 239.656 | 0 | 3427.82 | 10000 | 239.656 | 3188.17 | 0 |
| 15 | QZK7M2300081 | Vacancy (Reprise) | 202608 | 115.305 | 202406 | 20066 | Caliche Road Records | 4500 | 51.8874 | 0 | 6507.57 | 5000 | 25.9437 | 6481.62 | 0 |
| 15 | QZK7M2300081 | Vacancy (Reprise) | 202608 | 115.305 | 202406 | 20125 | Paper Lantern Motel | 3000 | 34.5916 | 0 | 3188.17 | 10000 | 34.5916 | 3153.58 | 0 |
| 15 | QZK7M2300081 | Vacancy (Reprise) | 202608 | 115.305 | 202406 | 20052 | Ronald Diaz | 2500 | 28.8263 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | MXA212400311 | Mañana en el Mercado | 202608 | 835.417 | 202409 | 20083 | Estudio Nopalera, S. de R.L. de C.V. | 7000 | 584.792 | 0 | 2118.4 | 5000 | 292.396 | 1826 | 1000 |
| 16 | MXA212400311 | Mañana en el Mercado | 202608 | 835.417 | 202409 | 20090 | Bois d'Arc Songs (ASCAP) | 3000 | 250.625 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | MXA212400312 | Pan Dulce | 202607 | 66.598 | 202409 | 20083 | Estudio Nopalera, S. de R.L. de C.V. | 7000 | 46.6186 | 0 | 1826 | 5000 | 23.3093 | 1802.69 | 1000 |
| 17 | MXA212400312 | Pan Dulce | 202607 | 66.598 | 202409 | 20090 | Bois d'Arc Songs (ASCAP) | 3000 | 19.9794 | 0 | 0 | 0 | 0 | 0 | 0 |
| 18 | MXA212400312 | Pan Dulce | 202608 | 745.795 | 202409 | 20083 | Estudio Nopalera, S. de R.L. de C.V. | 7000 | 522.057 | 0 | 1802.69 | 5000 | 261.028 | 1541.67 | 1000 |
| 18 | MXA212400312 | Pan Dulce | 202608 | 745.795 | 202409 | 20090 | Bois d'Arc Songs (ASCAP) | 3000 | 223.738 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | MXA212400315 | Azotea | 202608 | 259.186 | 202409 | 20083 | Estudio Nopalera, S. de R.L. de C.V. | 6667 | 172.799 | 0 | 1541.67 | 5000 | 86.3995 | 1455.27 | 1000 |
| 19 | MXA212400315 | Azotea | 202608 | 259.186 | 202409 | 20052 | Ronald Diaz | 3333 | 86.3866 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 | BRQ9T2500018 | Feira de Sábado | 202608 | 669.04 | 202503 | 20118 | Selo Ipê Amarelo Ltda. | 8000 | 535.232 | 0 | 588.904 | 10000 | 535.232 | 53.6718 | 3000 |
| 20 | BRQ9T2500018 | Feira de Sábado | 202608 | 669.04 | 202503 | 20014 | Trinity Forks Music (BMI) | 2000 | 133.808 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | BRQ9T2500019 | Guarda-chuva | 202608 | 285.933 | 202503 | 20118 | Selo Ipê Amarelo Ltda. | 8000 | 228.746 | 0 | 53.6718 | 10000 | 53.6718 | 0 | 3000 |
| 21 | BRQ9T2500019 | Guarda-chuva | 202608 | 285.933 | 202503 | 20014 | Trinity Forks Music (BMI) | 2000 | 57.1865 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | AUWB12400206 | Corrugated Sky | 202608 | 370.868 | 202411 | 20133 | Wattlebird Music Pty Ltd | 9000 | 333.781 | 0 | 0 | 0 | 0 | 0 | 500 |
| 22 | AUWB12400206 | Corrugated Sky | 202608 | 370.868 | 202411 | 20177 | Copper Kettle Productions | 1000 | 37.0868 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | AUWB12400207 | Long Lunch | 202608 | 640.782 | 202411 | 20133 | Wattlebird Music Pty Ltd | 10000 | 640.782 | 0 | 0 | 0 | 0 | 0 | 500 |
| 24 | QZR8H2500002 | Switchyard Two-Step | 202608 | 937.408 | 202501 | 20104 | The Sunday Switchmen | 4000 | 374.963 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | QZR8H2500002 | Switchyard Two-Step | 202608 | 937.408 | 202501 | 20037 | Duane Duncan | 2000 | 187.482 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | QZR8H2500002 | Switchyard Two-Step | 202608 | 937.408 | 202501 | 20052 | Ronald Diaz | 2000 | 187.482 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | QZR8H2500002 | Switchyard Two-Step | 202608 | 937.408 | 202501 | 20156 | Gulf Freeway Publishing (SESAC) | 2000 | 187.482 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | QZR8H2500003 | Biscuit Line | 202608 | 353.307 | 202501 | 20104 | The Sunday Switchmen | 4000 | 141.323 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | QZR8H2500003 | Biscuit Line | 202608 | 353.307 | 202501 | 20037 | Duane Duncan | 3000 | 105.992 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | QZR8H2500003 | Biscuit Line | 202608 | 353.307 | 202501 | 20156 | Gulf Freeway Publishing (SESAC) | 3000 | 105.992 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26 | QZR8H2500014 | Prada in the Rearview | 202606 | 48.1703 | 202502 | 20162 | Marfa Lights Quartet | 7500 | 36.1277 | 0 | 0 | 0 | 0 | 0 | 2400 |

… (16 more rows and more columns in the original file)
