# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Aaron\_build\_notes.md

[Open the file](output/Aaron_build_notes.md) · text, 7 KB

# Build notes for Aaron: DogRiverRoyalties

Written for your setup: Foundry, solc 0.8.28, cancun, OpenZeppelin 5.1.

## Read this first

- **The contract has not been through solc.** I had no compiler here. I checked the source with a parser,
  type checker and interpreter I wrote for this job. The 15 tests in `DogRiverRoyalties.t.sol` pass in it, and
  so does a full run of the real data file (20 lines collected, \$52,689.26 out, zero left). It is not a
  substitute for solc, so treat your first `forge build` as the first real compile.
- **`ST-2026Q1-01.json` is private.** It lists every wallet with its amount. It must never go in the public bucket.
- **The pilot's `claims.json` is public now**, with names and Q4 amounts in it. Please take the names and
  amounts out today. The pilot page can read the amount from `allocation(wallet)` on the contract instead.

## Files

| File | Goes to |
|---|---|
| `DogRiverRoyalties.sol` | `src/` |
| `DogRiverRoyalties.t.sol` | `test/` (needs forge-std; made-up names and amounts) |
| `ST-2026Q1-01.json` | private folder, not the web bucket |

## Deploying

Constructor: `(usdc, companySafe, holdingPeriod)`

| | Base mainnet | Base Sepolia (test) |
|---|---|---|
| usdc | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` | `0x036CbD53842c5426634e7929541eC2318f3dCF7e` (from memory: check it on Circle's site) |
| companySafe | new Safe on Base, any 2 of 4 signers | a test Safe |
| holdingPeriod | `94608000` (1,095 days), unless counsel says otherwise | same |

The constructor refuses an owner that is not a contract, so the Safe has to exist first. You can deploy from any
key; deploying gives it no powers. `holdingPeriod` cannot be changed afterwards.

**On the test network use made-up amounts.** Collecting there is as public as on mainnet.

## Order of work for the first statement

1. `registerWallets(payees, wallets)` from the file's `wallets` list (Safe, 2 signatures).
2. Thursday, May 7: `postStatement(statementId, root, total, lineCount, opensAt, recordHash)`, all from the file's
   `statement` block. The last moment for a May 15, 9:00 a.m. opening is May 8, 9:00 a.m. Central.
   `recordHash` is the SHA-256 of the workbook as delivered; recompute it if Diane saves the workbook again.
3. Read `statement(id)` back on a block explorer. Have a second person compare it with the file and the workbook.
4. By Wednesday, May 13: Paul sends USDC to the contract address by plain transfer, **on Base, native USDC**.
5. Friday, May 15, 9:00 a.m.: anyone calls `openStatement(id)`. If nobody does, the first collection opens it.

If a client drops out **before posting**, rebuild the file without that line (snippet below). **After posting**, use
`withdrawLine`; the others are not affected. For a mistake across the whole statement, use `cancelStatement` and
post again as `ST-2026Q1-02`; `statementId` is inside every leaf, so the tree has to be rebuilt. The 7 days start again.

`returnSurplus(to)`: ask Paul for a Circle **deposit** address on Base. Do not send back to the address the pilot money
came from; that may be Circle's own wallet.

## What the page has to do differently

1. Give each client a private link: `https://pay.dogrivermusicadmin.com/#<salt>`. The salt is random and is also the
   name of that client's own small file. Turn bucket listing off. Dixon gets two links, one per statement.
2. The page fetches `/data/<salt>.json`, then compares the connected wallet with `walletOf(payee)` on the contract.
   Do not look wallets up in a shared file any more.
3. "Collect" asks the wallet to sign a message, which is free. The page sends that to a small relay that calls
   `collectWithSignature`.
4. The relay is new: one serverless function holding the hot wallet key in a secret store (never in the page). It should
   accept only this contract and this function, simulate first, and refuse lines where `lineStatus` is not 0.
   The money can only go to the client's registered wallet, so the relay cannot misdirect it.
5. Keep a "send it myself" button that calls `collect(line, proof)`. Some Coinbase Wallet users have a *smart* wallet. If it
   has never been used on Base, the signature will not verify until it has made one transaction there.

```ts
import { StandardMerkleTree } from "@openzeppelin/merkle-tree";
const file = JSON.parse(fs.readFileSync("private/ST-2026Q1-01.json", "utf8"));
const tree = StandardMerkleTree.load(file);        // the extra "statement" and "wallets" keys are ignored
tree.validate();
if (tree.root !== file.statement.root) throw new Error("root");

// one file per client for the bucket
for (const [i, [statementId, payee, amount, salt]] of tree.entries())
  fs.writeFileSync(`out/data/${salt}.json`,
    JSON.stringify({ line: { statementId, payee, amount, salt }, proof: tree.getProof(i) }));

// a client drops out before posting, or a new quarter: rebuild from the values
const values = file.values.map(v => v.value).filter(v => v[1] !== droppedPayee);
const next = StandardMerkleTree.of(values, ["bytes32", "bytes32", "uint256", "bytes32"]);
// save { ...next.dump(), statement: {...}, wallets: [...] } and update root, total and lineCount

// in the page
const domain = { name: "DogRiverRoyalties", version: "1", chainId: 8453, verifyingContract: CONTRACT };
const types = { Collect: [
  { name: "statementId", type: "bytes32" }, { name: "payee", type: "bytes32" },
  { name: "amount", type: "uint256" }, { name: "deadline", type: "uint256" } ] };
const deadline = Math.floor(Date.now() / 1000) + 3600;
const signature = await signer.signTypedData(domain, types,
  { statementId: line.statementId, payee: line.payee, amount: line.amount, deadline });
```

Each quarter: take the new lines from the workbook's "USDC lines" sheet, keep each client's reference, and give **every
line a new 32-byte random salt**. One line per client per statement. Statement numbers are text:
`ethers.encodeBytes32String("ST-2026Q2-01")`.

## Wallets

- **Azalea City Horns (P-118):** the address in the register fails its EIP-55 checksum. Do not correct it by guessing. They
  should connect the wallet to the page, or paste the address into an email.
- **Mount Nebo (P-106):** a Safe opened on Ethereum in 2022 has no code on Base. Either open a new Safe on Base, or have
  the same one deployed there through Safe's own "add network" feature, if it offers it. Before registering it, check
  there is code at the address on Base and that the signers are still the treasurer's people.
- **Changing a wallet:** `proposeWalletChange` (Safe), wait 7 days, then anyone calls `completeWalletChange`.
  The old wallet can collect until then, and can stop the change with `cancelWalletChange`.

## Pilot contract

Only your laptop key can sweep it, and one sweep takes everything. Back that key up now. Do not sweep before July 1, or
before Carlos has confirmed that Old Shell Road has collected. Send what is left to the **client trust account**.

## For anyone checking from outside

`statement(id)` shows owed, collected and waiting. `isFullyPaid(id)` gives a yes or no.
`totalOpened = totalCollected + totalTurnedOver + reserved` always holds.

## DogRiverRoyalties.sol

[Open the file](output/DogRiverRoyalties.sol) · SOL file, 21 KB

```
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
```

## DogRiverRoyalties.t.sol

[Open the file](output/DogRiverRoyalties.t.sol) · SOL file, 14 KB

```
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
```

## Memo\_to\_Lorraine\_Q1\_2026\_payouts.docx

[Open the file](output/Memo_to_Lorraine_Q1_2026_payouts.docx) · Word document, 41 KB

**To:** Lorraine Ruiz, Paul Gilbert, Carlos Bell **Copy:** Ashley Miller, Diane Parker, Aaron Kelly **Date:** April 24, 2026

Names clients and amounts. Please talk from it, but do not pass it on.

The contract is written and the Q1 statement is ready to go into it. On **Friday, May 15**, the last day our terms allow, 20 clients can collect **\$52,689.26** through the contract and 14 clients get checks for **\$19,206.92**. Two clients have nothing due, because everything they earned goes to their advances.

**Paul: please send 52,689.26 USDC to the contract, on the Base network, by Wednesday, May 13.** One transfer. Diane will confirm the figure on May 7; it can only go down, if a client chooses a check.

I need five decisions by **Wednesday, April 29** (page 3). The urgent one for Carlos: what we told clients about privacy is not right, and has to be corrected before statements go out on May 1.

#### How it will work, each quarter

1.  Diane works out the statement as she does now and sends each client theirs, with a private link, at least five business days before we pay. For Q1 that is May 1.

2.  We post a sealed summary to the contract at least seven days ahead (May 7). It shows the total, the number of clients and the opening date, but nobody can read a client’s amount from it. Until it opens, we can take out one client’s line without delaying the others, or withdraw the statement and post a corrected one.

3.  It opens on the pay date, once the money is there. **From then on nobody can change it, stop it or take it back, including us.** A mistake found later is put right on the next statement.

4.  The client opens the link, presses Collect and approves it in their wallet. We pay the network fee. There is no deadline, and old statements stay open when new ones are added.

5.  If a client changes wallets, two of us approve it and it takes effect after seven days. The old wallet can still collect, or refuse the change, in that time.

Lorraine, anybody will be able to look up what each statement owed, what has been collected, what is still waiting, and whether it is fully paid. That proves we paid what the statements said. It does not prove the statements were right; that is what Diane’s workbook and each client’s own statement are for.

#### Who is not paid through the contract on the first day

| **Who**                                                  | **Q1 amount** | **What happens instead**                                                                                                                                                                                       |
|----------------------------------------------------------|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 12 clients who chose checks                              | \$16,098.51   | Checks dated May 15, as usual. Little Zion gets \$34.10: last quarter’s \$15.68 plus this quarter’s is now over the \$25 minimum.                                                                              |
| Mount Nebo                                               | \$2,574.81    | Check on May 15. Their wallet was opened on a different network, Ethereum, and does not exist on Base. That is why the page cannot find it. Aaron will help the treasurer set one up on Base for next quarter. |
| Azalea City Horns                                        | \$533.60      | Check on May 15. The address copied from their paper form has at least one wrong character. They should send it again by email, not by hand.                                                                   |
| Magazine Point, Tensaw Delta                             | Nothing due   | All of Q1 goes to their advances. They still owe \$787.25 and \$1,951.54.                                                                                                                                      |
| Old Shell Road                                           | \$5,127.14    | In the contract from May 15. He is offshore until mid-June, and it will wait for him.                                                                                                                          |
| Any wallet client who has not agreed in writing by May 6 | —             | A check on May 15 instead (see decision 3).                                                                                                                                                                    |

**Still in the pilot: \$5,043.93 from last quarter.** Old Shell Road (\$2,672.42) can collect it when he is home, and should do so by June 30. Mount Nebo (\$1,978.21) and Benjamin Pruitt (\$393.30, sent to the phone he lost) cannot collect. The pilot will not release that money before July 1. When Aaron closes it, what is left goes to the client trust account, not operating, and those clients have checks by July 10. I have not added it to Q1, because the pilot could still pay it and we would pay twice. Mr. Pruitt’s Q1 money, \$419.98, goes to his new wallet.

#### What I did differently from what we talked about

| **What we talked about**                                | **What I did**                                                                                                                                                                 | **Why**                                                                                                                                                           |
|---------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Uncollected money comes back to operating after 90 days | It stays in the contract for the client. At 90 days Paul gets a list and Carlos phones them. After three years it can be handed over as unclaimed property, and only for that. | Our terms say it stays theirs and never goes into our funds (section 11). It would also break the promise that we cannot take it back.                            |
| Splits and advances run inside the contract             | They stay in Diane’s workbook. The contract holds a seal that would show if the workbook were changed afterwards.                                                              | Everything inside a contract is public, so every client’s splits and advances would be too. The wrong split we found this quarter would also have been locked in. |
| Nobody else can see what you earn                       | Names are never in the contract and amounts are hidden until collected. After that they can be seen.                                                                           | USDC payments are public. Anyone who knows a client’s wallet can see what it received.                                                                            |
| Freeze all of “Come On In the House”                    | Hold only what Mr. Sanders claims, 25% of the song: \$1,550.41, all from the Whistler Street share. Whistler Street still gets \$1,672.99.                                     | Our terms hold the claimed share and pay everyone else as usual (section 10).                                                                                     |
| Aaron keeps the key on his laptop                       | Four people hold a key each, and any two can act. No one person can, and no one person is needed.                                                                              | One lost or stolen laptop should not be able to move client money. It also covers Diane’s months out.                                                             |

#### One correction that costs us money for now

In February Diane found the signed split sheet for “High Water Hallelujah.” Last quarter was paid on the wrong split: Satsuma Road got \$3,811.77 too much, Halls Mill was short \$2,983.72 and Crichton Brass \$828.05. Halls Mill is paid in full now. Crichton’s share goes to its advance. Our terms let us take back no more than half of any one Satsuma Road statement, so this quarter we recover \$557.95 and pay them \$557.96. The other **\$3,253.82 has to come from the operating account** until later statements repay it.

#### What Carlos can tell clients

- **Can it be changed or taken back?** “You get your statement two weeks ahead, so tell us if anything looks wrong. Once it opens on May 15, nobody can change it or take the money back, and that includes us.” (The one exception is money left uncollected for three years, which goes to the State in the client’s name.)

- **Can anyone see what I earn?** “We never put your name on it or give out your figures. But payments in USDC are public, so anyone who knows your wallet can see what came in. If you would rather they could not, we will send you a check, or you can use a new wallet that nobody knows is yours.”

- **Does it cost me anything?** “No, and you do not need to buy any other crypto.” This one stands as you said it.

**Please call before May 1:** Cottage Hill first, since they were told no one could see; then Satsuma Road, Halls Mill, Whistler Street, Mount Nebo, Azalea City Horns, Mr. Pruitt and Old Shell Road. Good news for Saraland: their advance is paid off and they collect \$276.67. The Dixons will see their two amounts separately. Semmes Avenue’s \$2,761.23 includes the February check that came back. Northgate is paid \$2,053.75 after 30% tax, until their W-8 arrives.

#### What I need the three of you to decide by April 29

1.  **Uncollected money.** Agree that it stays with the client and does not return to operating at 90 days. Please have our attorney confirm the three years under Alabama law before launch, because it cannot be changed afterwards.

2.  **Who holds the four keys.** I suggest Lorraine, Paul, Diane and Carlos, each on their own small hardware device.

3.  **Privacy.** Approve the wording above, and ask every wallet client to agree to it in writing by May 6. Our terms do not let us show what a client earns without written consent (section 13). Also, the pilot’s web file has the pilot clients’ names and amounts in it, and it is open to the public. My notes to Aaron ask him to take them out now. I recommend we tell those 11 clients.

4.  **The \$3,253.82.** Approve moving it from operating to the client trust account before Paul buys the USDC.

5.  **An outside check before real money goes in.** I tested the contract, but had no way to run the official compiler; Aaron does that on Monday. I recommend an independent reviewer as well. If anything is still open on May 13, do not send the USDC: pay everyone by check on May 15, and start with the next statement.

#### Dates

| **When**            | **What**                                                         | **Who**                |
|---------------------|------------------------------------------------------------------|------------------------|
| Monday, April 27    | Contract goes on the test network, with made-up amounts          | Aaron                  |
| Wednesday, April 29 | The five decisions                                               | Lorraine, Paul, Carlos |
| Friday, May 1       | Statements go to all 36 clients, with the privacy wording        | Diane, Carlos          |
| Wednesday, May 6    | Written answers back; anyone who has not agreed moves to a check | Carlos                 |
| Thursday, May 7     | Statement posted to the contract; final USDC figure confirmed    | Two key holders; Diane |
| Wednesday, May 13   | Go or no-go, then 52,689.26 USDC sent                            | Lorraine; Paul         |
| Friday, May 15      | Statement opens at 9:00 a.m.; checks go out                      | Diane, Aaron           |
| July 1 to 10        | Pilot closed; checks to anyone still owed from it                | Aaron, Diane           |
| Thursday, August 13 | 90 days: list of uncollected money to Paul; Carlos phones        | Diane, Carlos          |

## Q1\_2026\_royalty\_workbook.xlsx

[Open the file](output/Q1_2026_royalty_workbook.xlsx) · Excel workbook, 219 KB

**Sheet: In and out**

| Q1 2026: total in and total out |   |   |
|---|---|---|
| For Paul. Money received January 1 to March 31, 2026, phase one clients. US dollars. |   |   |
| TOTAL IN |   |   |
| Royalties received January 1 to March 31, 2026 | 103008 | Gross, after a \$412.66 streaming chargeback |
| Already in the trust account: Semmes Avenue check 4483 | 1483.28 | Returned and voided March 4; paid again now |
| Already in the trust account: Little Zion, carried from Q4 | 15.68 | Was under the \$25 minimum |
| From the operating account: Q4 correction on DR-1017 | 3253.82 | Covers what Satsuma Road still owes back, so that Halls Mill is not kept waiting (section 9). Comes back from later Satsuma Road statements |
| Total in | 107761 |   |
| TOTAL OUT |   |   |
| USDC to the contract, 20 clients | 52689.3 | One transfer from Circle |
| Checks, 14 clients | 19206.9 | Dated May 15 |
| Tax withheld, to the IRS | 1281.58 | Northgate \$880.18 and Loxley Lane \$401.40 |
| Held in the trust account: DR-1031 claim | 1550.41 | Until there is a signed agreement or an order |
| Our commission | 19443.3 | To operating |
| Advances recouped | 13589.2 | To operating |
| Fractions of a cent left by rounding down | 0.2121 |   |
| Total out | 107761 |   |
| In minus out (should be zero) | 0 |   |
| WHAT PAUL DOES |   |   |
| Send to the contract, in USDC on the Base network | 52689.3 | By Wednesday, May 13, 2026. One transfer. Diane confirms the figure on Thursday, May 7; it only goes down, if a client chooses a check |
| Move from operating to trust | 3253.82 | Before the USDC is bought. Can be netted against the two "to operating" lines above |
| Operating account keeps, after that | 29778.7 | Commission plus advances, less the amount above |
| NOT IN THIS QUARTER |   |   |
| Received April 1 to 13 | 10852.6 | Gross. Counts in Q2 |
| Invoiced to Juniper &amp; Pine, not yet paid | 15000 | Gross. Not credited until it arrives |
| Uncollected in the pilot contract | 5043.93 | Q4 money of three clients. See Pilot sheet |

**Sheet: Client totals**

| What each client is due, Q1 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every figure is built up from the Allocation sheet. Rounded down to the cent once, on the whole statement (client terms, section 8). Minus figures reduce what is paid now. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Payee | Name | Publishing account, Q1 | Recording account, Q1 | Q4 correction owed to client (DR-1017) | Carried in from Q4 | Q4 check returned and voided | Held: disputed share (DR-1031) | Applied to advance | Due before overpayment and tax | Q4 overpayment taken back | Due before tax | Tax rate | Tax withheld | Due, unrounded | PAY NOW |
| P-101 | Alan Dixon | 820.668 | 0 | 0 | 0 | 0 | 0 | 0 | 820.668 | 0 | 820.668 | 0 | 0 | 820.668 | 820.66 |
| P-102 | Dixon Praise Publishing | 2292.81 | 0 | 0 | 0 | 0 | 0 | 0 | 2292.81 | 0 | 2292.81 | 0 | 0 | 2292.81 | 2292.81 |
| P-103 | Benjamin Pruitt | 419.988 | 0 | 0 | 0 | 0 | 0 | 0 | 419.988 | 0 | 419.988 | 0 | 0 | 419.988 | 419.98 |
| P-104 | Hassan Sanders | 470.81 | 313.821 | 0 | 0 | 0 | 0 | 0 | 784.63 | 0 | 784.63 | 0 | 0 | 784.63 | 784.63 |
| P-105 | Toulminville Harmonaires | 639.127 | 989.23 | 0 | 0 | 0 | 0 | -989.23 | 639.127 | 0 | 639.127 | 0 | 0 | 639.127 | 639.12 |
| P-106 | Mount Nebo Tabernacle Music Ministry | 412.123 | 2162.69 | 0 | 0 | 0 | 0 | 0 | 2574.81 | 0 | 2574.81 | 0 | 0 | 2574.81 | 2574.81 |
| P-107 | Satsuma Road Publishing | 1115.92 | 0 | 0 | 0 | 0 | 0 | 0 | 1115.92 | -557.95 | 557.969 | 0 | 0 | 557.969 | 557.96 |
| P-108 | Crichton Brass Society | 1029.65 | 1473.1 | 828.048 | 0 | 0 | 0 | -1857.7 | 1473.11 | 0 | 1473.11 | 0 | 0 | 1473.11 | 1473.1 |
| P-109 | Halls Mill Songs | 2665.85 | 0 | 2983.72 | 0 | 0 | 0 | 0 | 5649.57 | 0 | 5649.57 | 0 | 0 | 5649.57 | 5649.57 |
| P-110 | Bayfront Gospel Singers | 2119.87 | 1779.38 | 0 | 0 | 0 | 0 | 0 | 3899.25 | 0 | 3899.25 | 0 | 0 | 3899.25 | 3899.24 |
| P-111 | Whistler Street Music | 3223.41 | 0 | 0 | 0 | 0 | -1550.41 | 0 | 1673 | 0 | 1673 | 0 | 0 | 1673 | 1672.99 |
| P-112 | Eight Mile Echoes | 760.147 | 207.877 | 0 | 0 | 0 | 0 | 0 | 968.024 | 0 | 968.024 | 0 | 0 | 968.024 | 968.02 |
| P-113 | Fowl River Recordings | 0 | 4270.14 | 0 | 0 | 0 | 0 | 0 | 4270.14 | 0 | 4270.14 | 0 | 0 | 4270.14 | 4270.14 |
| P-114 | Dauphin Way Choral Press | 1616.22 | 0 | 0 | 0 | 0 | 0 | 0 | 1616.22 | 0 | 1616.22 | 0 | 0 | 1616.22 | 1616.21 |
| P-115 | Plateau Hill Records | 0 | 4549.36 | 0 | 0 | 0 | 0 | 0 | 4549.36 | 0 | 4549.36 | 0 | 0 | 4549.36 | 4549.36 |
| P-116 | Old Shell Road Records | 0 | 5127.14 | 0 | 0 | 0 | 0 | 0 | 5127.14 | 0 | 5127.14 | 0 | 0 | 5127.14 | 5127.14 |
| P-117 | Magazine Point Quartet | 122.493 | 3093.31 | 0 | 0 | 0 | 0 | -3215.79 | 0.0093 | 0 | 0.0093 | 0 | 0 | 0.0093 | 0 |
| P-118 | Azalea City Horns | 0 | 533.606 | 0 | 0 | 0 | 0 | 0 | 533.606 | 0 | 533.606 | 0 | 0 | 533.606 | 533.6 |
| P-119 | Theodore Sound Works | 0 | 218.424 | 0 | 0 | 0 | 0 | 0 | 218.424 | 0 | 218.424 | 0 | 0 | 218.424 | 218.42 |
| P-120 | Grand Bay Audio | 0 | 205.44 | 0 | 0 | 0 | 0 | 0 | 205.44 | 0 | 205.44 | 0 | 0 | 205.44 | 205.43 |
| P-121 | Bellefontaine Songs | 834.619 | 0 | 0 | 0 | 0 | 0 | 0 | 834.619 | 0 | 834.619 | 0 | 0 | 834.619 | 834.61 |
| P-122 | Chickasabogue Music | 3898.89 | 0 | 0 | 0 | 0 | 0 | 0 | 3898.89 | 0 | 3898.89 | 0 | 0 | 3898.89 | 3898.89 |
| P-123 | Prichard Jubilee Choir | 724.457 | 604.115 | 0 | 0 | 0 | 0 | -724.45 | 604.122 | 0 | 604.122 | 0 | 0 | 604.122 | 604.12 |
| P-124 | Saraland Spirituals | 440.172 | 1285.58 | 0 | 0 | 0 | 0 | -1449.07 | 276.68 | 0 | 276.68 | 0 | 0 | 276.68 | 276.67 |
| P-125 | St. Elmo Songcraft | 1373.95 | 0 | 0 | 0 | 0 | 0 | 0 | 1373.95 | 0 | 1373.95 | 0 | 0 | 1373.95 | 1373.94 |
| P-126 | Northgate Hymns Ltd | 2933.94 | 0 | 0 | 0 | 0 | 0 | 0 | 2933.94 | 0 | 2933.94 | 0.3 | -880.18 | 2053.76 | 2053.75 |
| P-127 | Spring Hill Strings | 1149.65 | 1166.08 | 0 | 0 | 0 | 0 | 0 | 2315.73 | 0 | 2315.73 | 0 | 0 | 2315.73 | 2315.72 |
| P-128 | Tensaw Delta Records | 0 | 5352.96 | 0 | 0 | 0 | 0 | -5352.96 | 0.0049 | 0 | 0.0049 | 0 | 0 | 0.0049 | 0 |
| P-129 | Little Zion Sunday Band | 18.4289 | 0 | 0 | 15.68 | 0 | 0 | 0 | 34.1088 | 0 | 34.1088 | 0 | 0 | 34.1088 | 34.1 |
| P-130 | Loxley Lane Publishing | 1672.51 | 0 | 0 | 0 | 0 | 0 | 0 | 1672.51 | 0 | 1672.51 | 0.24 | -401.4 | 1271.11 | 1271.11 |
| P-131 | Bon Secour Music Trust | 2950.11 | 0 | 0 | 0 | 0 | 0 | 0 | 2950.11 | 0 | 2950.11 | 0 | 0 | 2950.11 | 2950.1 |
| P-132 | Semmes Avenue Singers | 701.331 | 576.627 | 0 | 0 | 1483.28 | 0 | 0 | 2761.24 | 0 | 2761.24 | 0 | 0 | 2761.24 | 2761.23 |
| P-133 | Blakeley Songs | 2470.25 | 0 | 0 | 0 | 0 | 0 | 0 | 2470.25 | 0 | 2470.25 | 0 | 0 | 2470.25 | 2470.24 |
| P-134 | Cottage Hill Productions | 0 | 9896.88 | 0 | 0 | 0 | 0 | 0 | 9896.88 | 0 | 9896.88 | 0 | 0 | 9896.88 | 9896.87 |
| P-135 | Coden Harmony Trust | 1823.65 | 0 | 0 | 0 | 0 | 0 | 0 | 1823.65 | 0 | 1823.65 | 0 | 0 | 1823.65 | 1823.65 |
| P-136 | Wragg Swamp Brass | 670.43 | 387.562 | 0 | 0 | 0 | 0 | 0 | 1057.99 | 0 | 1057.99 | 0 | 0 | 1057.99 | 1057.99 |
|   | Total | 39371.5 | 44193.3 | 3811.77 | 15.68 | 1483.28 | -1550.41 | -13589.2 | 73735.9 | -557.95 | 73178 |   | -1281.58 | 71896.4 | 71896.2 |

… (more columns in the original file)

**Sheet: Checks to write**

| Checks to write, dated Friday, May 15, 2026 |   |   |   |   |
|---|---|---|---|---|
| For Diane. Net of any tax and advance. The last two are wallet clients who are paid by check this quarter. |   |   |   |   |
| Payee | Name | Amount | Check no. | Why a check / note for the statement |
| P-104 | Hassan Sanders | 784.63 |   | Not affected by the DR-1031 claim. |
| P-105 | Toulminville Harmonaires | 639.12 |   | Publishing account only. The recording account (\$989.23) goes to advance AD-07. |
| P-112 | Eight Mile Echoes | 968.02 |   |   |
| P-114 | Dauphin Way Choral Press | 1616.21 |   |   |
| P-121 | Bellefontaine Songs | 834.61 |   |   |
| P-123 | Prichard Jubilee Choir | 604.12 |   | Recording account. The publishing account (\$724.45) goes to advance AD-15. |
| P-127 | Spring Hill Strings | 2315.72 |   |   |
| P-129 | Little Zion Sunday Band | 34.1 |   | \$15.68 carried from Q4 plus Q1. |
| P-131 | Bon Secour Music Trust | 2950.1 |   |   |
| P-133 | Blakeley Songs | 2470.24 |   |   |
| P-135 | Coden Harmony Trust | 1823.65 |   |   |
| P-136 | Wragg Swamp Brass | 1057.99 |   |   |
| P-106 | Mount Nebo Tabernacle Music Ministry | 2574.81 |   | Wallet client. Its wallet is an Ethereum one and does not exist on Base. Back to USDC when they give us an address that works on Base. |
| P-118 | Azalea City Horns | 533.6 |   | Wallet client. Address in the register is mistyped. Back to USDC when they send the address themselves, electronically. |
|   | Total, 14 checks | 19206.9 |   |   |
| No check: Magazine Point Quartet (P-117) and Tensaw Delta Records (P-128). Everything they earned goes to their advances. Send them a statement all the same. |   |   |   |   |
| If a wallet client asks for a check instead, or has not agreed in writing by May 6, move the line here from "USDC lines" and tell Paul the new USDC figure. |   |   |   |   |
| Checks and USDC together go to 34 clients. Tax withheld from P-126 and P-130 is on "In and out"; it goes to the IRS separately. |   |   |   |   |

**Sheet: USDC lines**

| Lines in the contract, statement ST-2026Q1-01 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| These match the data file line for line. 1 USDC = 1,000,000 raw units. The reference is the only thing that identifies a client on the network; keep this list private. |   |   |   |   |   |   |
| Payee | Name | Wallet (Base) | Amount, USDC | Raw units (data file) | First time on this wallet? | Client reference on the contract |
| P-101 | Alan Dixon | 0x961aB068e6600Bc0D2c1A41B7b4251B6702CD768 | 820.66 | 820660000 | Collected in pilot | 0xf94e65b31e2dd60674a9aac9aa21160c45de2b0ae5c01e9ab41ea505394e5b25 |
| P-102 | Dixon Praise Publishing | 0x961aB068e6600Bc0D2c1A41B7b4251B6702CD768 | 2292.81 | 2292810000 | Collected in pilot | 0xc686491773a7b814d239979b5d569fca4874af3e5bf12b491e9cb9c29b93f29c |
| P-103 | Benjamin Pruitt | 0xde4a21d2608A51Aef3C42d8040E2E484c1177572 | 419.98 | 419980000 | Yes | 0x057ecbd56db5d5c5559463ada2654941ff3a9e7a4d6b3a03b75e21dd3779a2f6 |
| P-107 | Satsuma Road Publishing | 0x8692495Acea1d1Fd92C4bD167564CCacbad01c37 | 557.96 | 557960000 | Collected in pilot | 0xdb8503450d7f1a3d6a07e82ab8a6ec0a42bc98ab60f2134a9d58cf53b9e0bf5a |
| P-108 | Crichton Brass Society | 0x904c23b546C2685E7A90C053548E3Ab80048CDe7 | 1473.1 | 1473100000 | Yes | 0x70199348f9acee949286797fe9e63cca8d62098910f3b62d7b15de4ed58b7be6 |
| P-109 | Halls Mill Songs | 0xf1C28b0b7552b00a0B6e3f624d8C112c99c6F501 | 5649.57 | 5649570000 | Yes | 0x5a653605edc39a2e910581891fa7f04face6efd782bdb71643be4449065fcc14 |
| P-110 | Bayfront Gospel Singers | 0xaA1271337Cad8534AB652b3a269453D8217d22dc | 3899.24 | 3899240000 | Collected in pilot | 0x3f75ac28793cf84a417a65c07259ae90837fe1c0a3f66677bbb9d3a4657dcce1 |
| P-111 | Whistler Street Music | 0x34Ea589de28572aeB61A104Da55a8f1fae7dd348 | 1672.99 | 1672990000 | Collected in pilot | 0xdbc97630c9e11645f49481f75ea4ccbf30d42a2b30087284ca58fb850be44b8f |
| P-113 | Fowl River Recordings | 0x5d1c1Bcd127f5Ba59e2283416351774fDFF42401 | 4270.14 | 4270140000 | Collected in pilot | 0x43b76df32c2ffe49b1fd5f2e598903bfb80d012d5b340eaf061fb5d359b0d3e5 |
| P-115 | Plateau Hill Records | 0x7f8c21966fC65c93752097fad69779e08Bb4D579 | 4549.36 | 4549360000 | Collected in pilot | 0xf658bb178258ec62044537a805b3c7d49b21f9e9939267c7b363df283799b557 |
| P-116 | Old Shell Road Records | 0xE8263cA2A2d50c1670Af9B7250Ae20FD6F2ff8f3 | 5127.14 | 5127140000 | In pilot, not collected | 0x6fdda2abfaa49eb1f0e72ebef41f380344fb2810a0e9011b8f1fd4228b6e30dd |
| P-119 | Theodore Sound Works | 0x40bF80715Dece25BF6Be5d19ebEb8B1Ad8C01eE0 | 218.42 | 218420000 | Collected in pilot | 0xb4cff753e12c389f64d6915092330f2b526e898fb6870770b813a22851347132 |
| P-120 | Grand Bay Audio | 0x2220a6c8724D2Af26dff63d09c8978F527CCb61a | 205.43 | 205430000 | Yes | 0xe1b1207d69994ad84a2a71ad7351daee0d895145f2c871ebaa761c6d25cea1b1 |
| P-122 | Chickasabogue Music | 0x06e41B87a061451E3fe53cf727dB01289D07224C | 3898.89 | 3898890000 | Yes | 0x90bb852e89031ad0a426dc3c8c601b9c8e74408d4c9e39ba4e9e4786d680250f |
| P-124 | Saraland Spirituals | 0xd815C9C5289625D9606Da23f597dDd2fC9Ca628d | 276.67 | 276670000 | Yes | 0x7f42ee2db346e27a376832a55f30d5e2be8a33782203b1eeebe05735ceac40f0 |
| P-125 | St. Elmo Songcraft | 0xBB8167E58C67c3a84d9e86440C7249f1FDe1d092 | 1373.94 | 1373940000 | Yes | 0xb94c9b792f4b0e4b53ec2077847183b1f198be3a1cac8c3b59d05b6892839094 |
| P-126 | Northgate Hymns Ltd | 0x504BFC8b14455967F45b1C14e1BC73727dD01598 | 2053.75 | 2053750000 | Yes | 0xc8c1f020f625d650d6b5dbff48dc37757982fa5a5f86941086cd263c8bb65392 |
| P-130 | Loxley Lane Publishing | 0xd016BEBcDE7B85663F0388FEA9d572ED576962C3 | 1271.11 | 1271110000 | Yes | 0x58e6a8ccfb04ce09cda9eb2d47768317ed26e1d9ee70ba9c98d0d7efd48979d0 |
| P-132 | Semmes Avenue Singers | 0x5A1E83703407CDB0897741f018aD21C83d5ADBB3 | 2761.23 | 2761230000 | Yes | 0x44d121b5a29633c4baece49cce1e7c92d485bfcc70d6f2b1ca7806df6d89dd9f |
| P-134 | Cottage Hill Productions | 0x5A30F9f61E9a492183f8326c5d54a85e3BC2872F | 9896.87 | 9896870000 | Yes | 0x96e7dd4578a3faeaa125ab3c704082e3a9ddd9009b797d250442f20aba88df0a |
|   | Total, 20 lines, 19 wallets |   | 52689.3 | 52689260000 |   |   |
| Fingerprint posted to the contract (Merkle root): 0x6bfcbc958a52c68c510829b33d25791e6fe455a09fb2b04a3791a09d91295210 |   |   |   |   |   |   |
| References reserved for wallet clients not on this statement: |   |   |   |   |   |   |
| P-106 | Mount Nebo Tabernacle Music Ministry | Register once a working address is confirmed |   |   |   | 0x3e8d15b8514c40a240cdca63685d3c783b4e01fd5696cb33bac9d183709bf4dd |
| P-118 | Azalea City Horns | Register once a working address is confirmed |   |   |   | 0xa0bad42c01f685a03969e531d6bd8e0ad071a45b0885f5ec17a259884872439f |
| P-128 | Tensaw Delta Records | 0xf51335359039590E549f27A74753c72C9D59a913 |   |   |   | 0x7f6c176b8492385ae0695fb62dc6883992f728a49f872cc8fe0837125e78cfa1 |

**Sheet: Receipts**

| Every receipt in the export, and whether it counts this quarter |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted by the date the money reached the client trust account (section 4). Commission by income code (section 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipt | Date received | Source | Work | Title | Code | Usage period | Gross | Status | Memo | Counts in | Commission rate | Commission | Net to share out |
| RC-30110 | 2025-10-15 | The MLC | DR-1001 | Carry Me Past the Causeway | MECH | 2025-07 | 154.38 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 23.157 | 131.223 |
| RC-30111 | 2025-10-15 | The MLC | DR-1002 | Morning at Mount Nebo | MECH | 2025-07 | 208.73 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 31.3095 | 177.421 |
| RC-30112 | 2025-10-15 | The MLC | DR-1003 | Lay It by the River | MECH | 2025-07 | 364.23 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 54.6345 | 309.596 |
| RC-30113 | 2025-10-15 | The MLC | DR-1004 | Second Line to Glory | MECH | 2025-07 | 215.21 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 32.2815 | 182.929 |
| RC-30114 | 2025-10-15 | The MLC | DR-1005 | Standing on the Bay Front | MECH | 2025-07 | 388.13 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 58.2195 | 329.911 |
| RC-30115 | 2025-10-15 | The MLC | DR-1006 | When the Azaleas Testify | MECH | 2025-07 | 207.3 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 31.095 | 176.205 |
| RC-30116 | 2025-10-15 | The MLC | DR-1007 | No Ferry But Jesus | MECH | 2025-07 | 176.28 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 26.442 | 149.838 |
| RC-30117 | 2025-10-15 | The MLC | DR-1008 | Lantern on the Landing | MECH | 2025-07 | 165.53 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 24.8295 | 140.701 |
| RC-30118 | 2025-10-15 | The MLC | DR-1009 | Mercy Came by Water | MECH | 2025-07 | 161.75 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 24.2625 | 137.488 |
| RC-30119 | 2025-10-15 | The MLC | DR-1010 | Joe Cain Shout | MECH | 2025-07 | 211.26 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 31.689 | 179.571 |
| RC-30120 | 2025-10-15 | The MLC | DR-1011 | Seven Hills, One Cross | MECH | 2025-07 | 95.35 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 14.3025 | 81.0475 |
| RC-30121 | 2025-10-15 | The MLC | DR-1012 | Tell It in Toulminville | MECH | 2025-07 | 189.44 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 28.416 | 161.024 |
| RC-30122 | 2025-10-15 | The MLC | DR-1013 | Bread on the Tensaw | MECH | 2025-07 | 83.1 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 12.465 | 70.635 |
| RC-30123 | 2025-10-15 | The MLC | DR-1014 | Old Ship, New Song | MECH | 2025-07 | 69.97 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 10.4955 | 59.4745 |
| RC-30124 | 2025-10-15 | The MLC | DR-1015 | Hush, Delta | MECH | 2025-07 | 536.59 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 80.4885 | 456.101 |
| RC-30125 | 2025-10-15 | The MLC | DR-1016 | The Lord Keeps Time | MECH | 2025-07 | 216.31 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 32.4465 | 183.863 |
| RC-30126 | 2025-10-15 | The MLC | DR-1017 | High Water Hallelujah | MECH | 2025-07 | 654.29 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 98.1435 | 556.146 |
| RC-30127 | 2025-10-15 | The MLC | DR-1018 | Sweep My House | MECH | 2025-07 | 102.36 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 15.354 | 87.006 |
| RC-30128 | 2025-10-15 | The MLC | DR-1019 | Sunday Shoes | MECH | 2025-07 | 35.97 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 5.3955 | 30.5745 |
| RC-30129 | 2025-10-15 | The MLC | DR-1020 | Brass for the Brokenhearted | MECH | 2025-07 | 77.54 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 11.631 | 65.909 |
| RC-30130 | 2025-10-15 | The MLC | DR-1021 | Every Oak a Witness | MECH | 2025-07 | 163.36 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 24.504 | 138.856 |
| RC-30131 | 2025-10-15 | The MLC | DR-1022 | Storm Passed Over Us | MECH | 2025-07 | 116.58 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 17.487 | 99.093 |
| RC-30132 | 2025-10-15 | The MLC | DR-1023 | Wade Out, Children | MECH | 2025-07 | 157.74 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 23.661 | 134.079 |
| RC-30133 | 2025-10-15 | The MLC | DR-1024 | Tambourine Testimony | MECH | 2025-07 | 65.97 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 9.8955 | 56.0745 |
| RC-30134 | 2025-10-15 | The MLC | DR-1025 | My Name Is on the Roll | MECH | 2025-07 | 86.11 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 12.9165 | 73.1935 |
| RC-30135 | 2025-10-15 | The MLC | DR-1026 | Eight Mile to Heaven | MECH | 2025-07 | 129.52 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 19.428 | 110.092 |
| RC-30136 | 2025-10-15 | The MLC | DR-1027 | Grace at the Boatyard | MECH | 2025-07 | 101.1 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 15.165 | 85.935 |
| RC-30137 | 2025-10-15 | The MLC | DR-1028 | Fat Tuesday, Holy Wednesday | MECH | 2025-07 | 32.64 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 4.896 | 27.744 |
| RC-30138 | 2025-10-15 | The MLC | DR-1029 | He Raised the Tide | MECH | 2025-07 | 247.92 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 37.188 | 210.732 |
| RC-30139 | 2025-10-15 | The MLC | DR-1030 | Moss and Mercy | MECH | 2025-07 | 124.75 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 18.7125 | 106.037 |
| RC-30140 | 2025-10-15 | The MLC | DR-1031 | Come On In the House | MECH | 2025-07 | 235.19 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 35.2785 | 199.911 |
| RC-30141 | 2025-10-15 | The MLC | DR-1032 | Trouble Can't Swim | MECH | 2025-07 | 234.37 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 35.1555 | 199.214 |
| RC-30142 | 2025-10-15 | The MLC | DR-1033 | Walk Me Down Davis Avenue | MECH | 2025-07 | 48.99 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 7.3485 | 41.6415 |
| RC-30143 | 2025-10-15 | The MLC | DR-1034 | Anchor Hymn | MECH | 2025-07 | 65.02 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 9.753 | 55.267 |
| RC-30144 | 2025-10-15 | The MLC | DR-1035 | The Deacon's Parade | MECH | 2025-07 | 73.41 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 11.0115 | 62.3985 |
| RC-30145 | 2025-10-15 | The MLC | DR-1036 | Joy in the Back Pew | MECH | 2025-07 | 51.97 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 7.7955 | 44.1745 |
| RC-30146 | 2025-10-15 | The MLC | DR-1037 | Four Part Morning | MECH | 2025-07 | 332.17 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 49.8255 | 282.344 |
| RC-30147 | 2025-10-15 | The MLC | DR-1038 | Salt and Light | MECH | 2025-07 | 151.18 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 22.677 | 128.503 |
| RC-30148 | 2025-10-15 | The MLC | DR-1039 | Pilot Town Prayer | MECH | 2025-07 | 348.72 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 52.308 | 296.412 |
| RC-30149 | 2025-10-15 | The MLC | DR-1040 | Let the Trombones Preach | MECH | 2025-07 | 54.2 | Received | MLC dist 2025-07 | Q4 2025 | 0.15 | 8.13 | 46.07 |
| RC-30150 | 2025-10-21 | Dauphin Way Choral Press | DR-1005 | Standing on the Bay Front | PRINT |   | 640 | Received | Choral octavo sales | Q4 2025 | 0.15 | 96 | 544 |
| RC-30151 | 2025-10-28 | Baldwin Digital Distribution | DM-2001 | Carry Me Past the Causeway | STREAM | 2025-08 | 440.63 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 88.126 | 352.504 |
| RC-30152 | 2025-10-28 | Baldwin Digital Distribution | DM-2002 | Morning at Mount Nebo | STREAM | 2025-08 | 461.08 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 92.216 | 368.864 |
| RC-30153 | 2025-10-28 | Baldwin Digital Distribution | DM-2003 | Lay It by the River | STREAM | 2025-08 | 589.99 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 117.998 | 471.992 |
| RC-30154 | 2025-10-28 | Baldwin Digital Distribution | DM-2004 | Standing on the Bay Front | STREAM | 2025-08 | 788.57 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 157.714 | 630.856 |
| RC-30155 | 2025-10-28 | Baldwin Digital Distribution | DM-2005 | No Ferry But Jesus | STREAM | 2025-08 | 316.83 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 63.366 | 253.464 |
| RC-30156 | 2025-10-28 | Baldwin Digital Distribution | DM-2006 | Lantern on the Landing | STREAM | 2025-08 | 516.55 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 103.31 | 413.24 |
| RC-30157 | 2025-10-28 | Baldwin Digital Distribution | DM-2007 | Mercy Came by Water | STREAM | 2025-08 | 278.68 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 55.736 | 222.944 |
| RC-30158 | 2025-10-28 | Baldwin Digital Distribution | DM-2008 | Joe Cain Shout | STREAM | 2025-08 | 278.83 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 55.766 | 223.064 |
| RC-30159 | 2025-10-28 | Baldwin Digital Distribution | DM-2009 | Seven Hills, One Cross | STREAM | 2025-08 | 131.02 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 26.204 | 104.816 |
| RC-30160 | 2025-10-28 | Baldwin Digital Distribution | DM-2010 | Tell It in Toulminville | STREAM | 2025-08 | 360.56 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 72.112 | 288.448 |
| RC-30161 | 2025-10-28 | Baldwin Digital Distribution | DM-2011 | Bread on the Tensaw | STREAM | 2025-08 | 241.45 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 48.29 | 193.16 |
| RC-30162 | 2025-10-28 | Baldwin Digital Distribution | DM-2012 | Hush, Delta | STREAM | 2025-08 | 1145.85 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 229.17 | 916.68 |
| RC-30163 | 2025-10-28 | Baldwin Digital Distribution | DM-2013 | The Lord Keeps Time | STREAM | 2025-08 | 376.29 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 75.258 | 301.032 |
| RC-30164 | 2025-10-28 | Baldwin Digital Distribution | DM-2014 | High Water Hallelujah | STREAM | 2025-08 | 905.44 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 181.088 | 724.352 |
| RC-30165 | 2025-10-28 | Baldwin Digital Distribution | DM-2015 | Sweep My House | STREAM | 2025-08 | 308.36 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 61.672 | 246.688 |
| RC-30166 | 2025-10-28 | Baldwin Digital Distribution | DM-2016 | Sunday Shoes | STREAM | 2025-08 | 73.33 | Received | BDD 2025-08 all stores | Q4 2025 | 0.2 | 14.666 | 58.664 |

… (559 more rows in the original file)

**Sheet: Allocation**

| Each receipt divided among its shareholders |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PERF comes from publisher statements and goes to publishers only. DPR comes from SoundExchange copyright-owner statements and goes to the recording owner only (section 5). Q4 rows use the shares as they were issued, for the recheck. |   |   |   |   |   |   |   |   |   |   |   |
| Receipt | Counts in | Work | Code | Account | Net to share out | Payee | Name | Role | Register share % | Total share % in this class | Amount |
| RC-30110 | Q4 2025 | DR-1001 | MECH | Publishing | 131.223 | P-101 | Alan Dixon | Writer | 50 | 100 | 65.6115 |
| RC-30110 | Q4 2025 | DR-1001 | MECH | Publishing | 131.223 | P-102 | Dixon Praise Publishing | Publisher | 50 | 100 | 65.6115 |
| RC-30111 | Q4 2025 | DR-1002 | MECH | Publishing | 177.421 | P-106 | Mount Nebo Tabernacle Music Ministry | Writer | 50 | 100 | 88.7103 |
| RC-30111 | Q4 2025 | DR-1002 | MECH | Publishing | 177.421 | P-131 | Bon Secour Music Trust | Publisher | 50 | 100 | 88.7103 |
| RC-30112 | Q4 2025 | DR-1003 | MECH | Publishing | 309.596 | P-127 | Spring Hill Strings | Writer | 50 | 100 | 154.798 |
| RC-30112 | Q4 2025 | DR-1003 | MECH | Publishing | 309.596 | P-133 | Blakeley Songs | Publisher | 50 | 100 | 154.798 |
| RC-30113 | Q4 2025 | DR-1004 | MECH | Publishing | 182.929 | P-124 | Saraland Spirituals | Writer | 25 | 100 | 45.7321 |
| RC-30113 | Q4 2025 | DR-1004 | MECH | Publishing | 182.929 | P-105 | Toulminville Harmonaires | Writer | 25 | 100 | 45.7321 |
| RC-30113 | Q4 2025 | DR-1004 | MECH | Publishing | 182.929 | P-122 | Chickasabogue Music | Publisher | 50 | 100 | 91.4643 |
| RC-30114 | Q4 2025 | DR-1005 | MECH | Publishing | 329.911 | P-110 | Bayfront Gospel Singers | Writer | 50 | 100 | 164.955 |
| RC-30114 | Q4 2025 | DR-1005 | MECH | Publishing | 329.911 | P-102 | Dixon Praise Publishing | Publisher | 25 | 100 | 82.4776 |
| RC-30114 | Q4 2025 | DR-1005 | MECH | Publishing | 329.911 | P-114 | Dauphin Way Choral Press | Publisher | 25 | 100 | 82.4776 |
| RC-30115 | Q4 2025 | DR-1006 | MECH | Publishing | 176.205 | P-108 | Crichton Brass Society | Writer | 16.6667 | 100 | 29.3676 |
| RC-30115 | Q4 2025 | DR-1006 | MECH | Publishing | 176.205 | P-104 | Hassan Sanders | Writer | 16.6667 | 100 | 29.3676 |
| RC-30115 | Q4 2025 | DR-1006 | MECH | Publishing | 176.205 | P-121 | Bellefontaine Songs | Writer | 16.6666 | 100 | 29.3674 |
| RC-30115 | Q4 2025 | DR-1006 | MECH | Publishing | 176.205 | P-135 | Coden Harmony Trust | Publisher | 50 | 100 | 88.1025 |
| RC-30116 | Q4 2025 | DR-1007 | MECH | Publishing | 149.838 | P-112 | Eight Mile Echoes | Writer | 40 | 100 | 59.9352 |
| RC-30116 | Q4 2025 | DR-1007 | MECH | Publishing | 149.838 | P-132 | Semmes Avenue Singers | Writer | 20 | 100 | 29.9676 |
| RC-30116 | Q4 2025 | DR-1007 | MECH | Publishing | 149.838 | P-130 | Loxley Lane Publishing | Publisher | 40 | 100 | 59.9352 |
| RC-30117 | Q4 2025 | DR-1008 | MECH | Publishing | 140.701 | P-103 | Benjamin Pruitt | Writer | 35 | 100 | 49.2452 |
| RC-30117 | Q4 2025 | DR-1008 | MECH | Publishing | 140.701 | P-112 | Eight Mile Echoes | Writer | 25 | 100 | 35.1751 |
| RC-30117 | Q4 2025 | DR-1008 | MECH | Publishing | 140.701 | P-133 | Blakeley Songs | Publisher | 40 | 100 | 56.2802 |
| RC-30118 | Q4 2025 | DR-1009 | MECH | Publishing | 137.488 | P-136 | Wragg Swamp Brass | Writer | 25 | 100 | 34.3719 |
| RC-30118 | Q4 2025 | DR-1009 | MECH | Publishing | 137.488 | P-123 | Prichard Jubilee Choir | Writer | 25 | 100 | 34.3719 |
| RC-30118 | Q4 2025 | DR-1009 | MECH | Publishing | 137.488 | P-109 | Halls Mill Songs | Publisher | 50 | 100 | 68.7438 |
| RC-30119 | Q4 2025 | DR-1010 | MECH | Publishing | 179.571 | P-121 | Bellefontaine Songs | Writer | 25 | 100 | 44.8927 |
| RC-30119 | Q4 2025 | DR-1010 | MECH | Publishing | 179.571 | P-105 | Toulminville Harmonaires | Writer | 25 | 100 | 44.8927 |
| RC-30119 | Q4 2025 | DR-1010 | MECH | Publishing | 179.571 | P-114 | Dauphin Way Choral Press | Publisher | 50 | 100 | 89.7855 |
| RC-30120 | Q4 2025 | DR-1011 | MECH | Publishing | 81.0475 | P-101 | Alan Dixon | Writer | 30 | 100 | 24.3143 |
| RC-30120 | Q4 2025 | DR-1011 | MECH | Publishing | 81.0475 | P-110 | Bayfront Gospel Singers | Writer | 20 | 100 | 16.2095 |
| RC-30120 | Q4 2025 | DR-1011 | MECH | Publishing | 81.0475 | P-109 | Halls Mill Songs | Publisher | 25 | 100 | 20.2619 |
| RC-30120 | Q4 2025 | DR-1011 | MECH | Publishing | 81.0475 | P-135 | Coden Harmony Trust | Publisher | 25 | 100 | 20.2619 |
| RC-30121 | Q4 2025 | DR-1012 | MECH | Publishing | 161.024 | P-105 | Toulminville Harmonaires | Writer | 50 | 100 | 80.512 |
| RC-30121 | Q4 2025 | DR-1012 | MECH | Publishing | 161.024 | P-109 | Halls Mill Songs | Publisher | 50 | 100 | 80.512 |
| RC-30122 | Q4 2025 | DR-1013 | MECH | Publishing | 70.635 | P-112 | Eight Mile Echoes | Writer | 16.6667 | 100 | 11.7725 |
| RC-30122 | Q4 2025 | DR-1013 | MECH | Publishing | 70.635 | P-127 | Spring Hill Strings | Writer | 16.6667 | 100 | 11.7725 |
| RC-30122 | Q4 2025 | DR-1013 | MECH | Publishing | 70.635 | P-108 | Crichton Brass Society | Writer | 16.6666 | 100 | 11.7725 |
| RC-30122 | Q4 2025 | DR-1013 | MECH | Publishing | 70.635 | P-102 | Dixon Praise Publishing | Publisher | 50 | 100 | 35.3175 |
| RC-30123 | Q4 2025 | DR-1014 | MECH | Publishing | 59.4745 | P-105 | Toulminville Harmonaires | Writer | 16.6667 | 100 | 9.9124 |
| RC-30123 | Q4 2025 | DR-1014 | MECH | Publishing | 59.4745 | P-112 | Eight Mile Echoes | Writer | 16.6667 | 100 | 9.9124 |
| RC-30123 | Q4 2025 | DR-1014 | MECH | Publishing | 59.4745 | P-121 | Bellefontaine Songs | Writer | 16.6666 | 100 | 9.9124 |
| RC-30123 | Q4 2025 | DR-1014 | MECH | Publishing | 59.4745 | P-131 | Bon Secour Music Trust | Publisher | 50 | 100 | 29.7372 |
| RC-30124 | Q4 2025 | DR-1015 | MECH | Publishing | 456.101 | P-123 | Prichard Jubilee Choir | Writer | 30 | 100 | 136.831 |
| RC-30124 | Q4 2025 | DR-1015 | MECH | Publishing | 456.101 | P-124 | Saraland Spirituals | Writer | 20 | 100 | 91.2203 |
| RC-30124 | Q4 2025 | DR-1015 | MECH | Publishing | 456.101 | P-122 | Chickasabogue Music | Publisher | 25 | 100 | 114.025 |
| RC-30124 | Q4 2025 | DR-1015 | MECH | Publishing | 456.101 | P-125 | St. Elmo Songcraft | Publisher | 25 | 100 | 114.025 |
| RC-30125 | Q4 2025 | DR-1016 | MECH | Publishing | 183.863 | P-104 | Hassan Sanders | Writer | 50 | 100 | 91.9317 |
| RC-30125 | Q4 2025 | DR-1016 | MECH | Publishing | 183.863 | P-130 | Loxley Lane Publishing | Publisher | 50 | 100 | 91.9317 |
| RC-30126 | Q4 2025 | DR-1017 | MECH | Publishing | 556.146 | P-107 | Satsuma Road Publishing | Publisher | 60 | 100 | 333.688 |
| RC-30126 | Q4 2025 | DR-1017 | MECH | Publishing | 556.146 | P-108 | Crichton Brass Society | Writer | 20 | 100 | 111.229 |
| RC-30126 | Q4 2025 | DR-1017 | MECH | Publishing | 556.146 | P-121 | Bellefontaine Songs | Writer | 20 | 100 | 111.229 |
| RC-30127 | Q4 2025 | DR-1018 | MECH | Publishing | 87.006 | P-132 | Semmes Avenue Singers | Writer | 50 | 100 | 43.503 |
| RC-30127 | Q4 2025 | DR-1018 | MECH | Publishing | 87.006 | P-126 | Northgate Hymns Ltd | Publisher | 30 | 100 | 26.1018 |
| RC-30127 | Q4 2025 | DR-1018 | MECH | Publishing | 87.006 | P-109 | Halls Mill Songs | Publisher | 20 | 100 | 17.4012 |
| RC-30128 | Q4 2025 | DR-1019 | MECH | Publishing | 30.5745 | P-117 | Magazine Point Quartet | Writer | 50 | 100 | 15.2873 |
| RC-30128 | Q4 2025 | DR-1019 | MECH | Publishing | 30.5745 | P-122 | Chickasabogue Music | Publisher | 50 | 100 | 15.2873 |
| RC-30129 | Q4 2025 | DR-1020 | MECH | Publishing | 65.909 | P-108 | Crichton Brass Society | Writer | 40 | 100 | 26.3636 |

… (1,364 more rows in the original file)

**Sheet: DR-1017 correction**

| "High Water Hallelujah" (DR-1017): Q4 2025 restated on the correct split |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The signed split sheet of September 12, 2025 was misfiled and found on February 24, 2026. The correct shares apply from September 12, 2025 (section 6). |   |   |   |   |   |   |   |   |   |   |   |
| Q1 2026 receipts on this song already use the correct shares on the Allocation sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Receipt | Date | Code | Net to share out | Satsuma Road P-107, issued (60 Pub) | P-107, correct (25 Pub) | Crichton Brass P-108, issued (20 Wr) | P-108, correct (30 Wr) | Bellefontaine P-121, issued (20 Wr) | P-121, correct (20 Wr) | Halls Mill P-109, issued (none) | P-109, correct (25 Pub) |
| RC-30126 | 2025-10-15 | MECH | 556.146 | 333.688 | 139.037 | 111.229 | 166.844 | 111.229 | 111.229 | 0 | 139.037 |
| RC-30182 | 2025-11-07 | SYNC-P | 6750 | 4050 | 1687.5 | 1350 | 2025 | 1350 | 1350 | 0 | 1687.5 |
| RC-30199 | 2025-11-17 | MECH | 559.989 | 335.993 | 139.997 | 111.998 | 167.997 | 111.998 | 111.998 | 0 | 139.997 |
| RC-30234 | 2025-11-21 | PERF | 1827.2 | 1827.2 | 913.601 | 0 | 0 | 0 | 0 | 0 | 913.601 |
| RC-30299 | 2025-12-15 | MECH | 414.341 | 248.605 | 103.585 | 82.8682 | 124.302 | 82.8682 | 82.8682 | 0 | 103.585 |
| Total |   |   | 10107.7 | 6795.49 | 2983.72 | 1656.1 | 2484.14 | 1656.1 | 1656.1 | 0 | 2983.72 |
| Result |   |   |   |   |   |   |   |   |   |   |   |
| Halls Mill (P-109): owed |   |   | 2983.72 | Paid in full on this statement. |   |   |   |   |   |   |   |
| Crichton Brass (P-108): owed |   |   | 828.048 | Goes to the publishing account, which is still paying off advance AD-11, so it all reduces the advance. |   |   |   |   |   |   |   |
| Bellefontaine (P-121): change |   |   | 0 | Share was already right. |   |   |   |   |   |   |   |
| Satsuma Road (P-107): overpaid |   |   | 3811.77 | Taken back over time, never more than half of any one statement (section 9). |   |   |   |   |   |   |   |
| taken back this quarter |   |   | 557.95 | Half of the amount otherwise payable, \$1,115.91, rounded in the client's favor. |   |   |   |   |   |   |   |
| still to come back |   |   | 3253.82 | Paid out now from the operating account, because Halls Mill may not be made to wait for it (section 9). |   |   |   |   |   |   |   |

**Sheet: DR-1031 hold**

| "Come On In the House" (DR-1031): what is held for the Sanders claim (CL-0412) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hassan Sanders claims half of the Whistler Street writer share, 25% of the song. Notice received April 2, 2026, before any Q1 money was paid. |   |   |   |   |   |   |
| Only that share is held (section 10). PERF money on this song is publisher money, so nothing is held from it. The recording (DM-2022) is not in dispute. |   |   |   |   |   |   |
| Receipt | Date | Code | Gross | Net to share out | Share held % | Held |
| RC-30396 | 2026-01-15 | MECH | 291.23 | 247.546 | 25 | 61.8864 |
| RC-30408 | 2026-01-22 | SYNC-P | 6400 | 4800 | 25 | 1200 |
| RC-30439 | 2026-02-10 | PRINT | 880 | 748 | 25 | 187 |
| RC-30470 | 2026-02-17 | MECH | 194.71 | 165.504 | 25 | 41.3759 |
| RC-30500 | 2026-02-20 | PERF | 387.12 | 329.052 | 0 | 0 |
| RC-30599 | 2026-03-16 | MECH | 283.04 | 240.584 | 25 | 60.146 |
| Held in the client trust account |   |   | 8436.1 | 6530.69 |   | 1550.41 |
| Carlos suggested freezing the whole song. That would also hold back Chickasabogue Music, Northgate Hymns and the undisputed half of the Whistler Street share; section 10 says those are paid as usual. |   |   |   |   |   |   |
| The April 8 MLC receipt on this song counts in Q2; the same share will be held from it. |   |   |   |   |   |   |

**Sheet: Advances**

| Advances: what Q1 takes off each balance |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each advance is recouped only from the account or accounts named for it (section 7). Recoupment is in whole cents, as in Q4. |   |   |   |   |   |   |   |   |   |   |
| Advance | Payee | Name | Recouped from | Balance 12/31/2025 | Publishing, with Q4 correction | Recording | Available to recoup | Recouped Q1 2026 | Balance 3/31/2026 | Note |
| AD-07 | P-105 | Toulminville Harmonaires | Recording | 13785.4 | 639.127 | 989.23 | 989.23 | 989.23 | 12796.2 |   |
| AD-11 | P-108 | Crichton Brass Society | Publishing | 5744.26 | 1857.7 | 1473.1 | 1857.7 | 1857.7 | 3886.56 | Includes the Q4 correction on DR-1017. |
| AD-12 | P-117 | Magazine Point Quartet | Publishing and recording | 4003.04 | 122.493 | 3093.31 | 3215.8 | 3215.79 | 787.25 | All Q1 money goes to the advance. |
| AD-14 | P-128 | Tensaw Delta Records | Recording | 7304.5 | 0 | 5352.96 | 5352.96 | 5352.96 | 1951.54 | All Q1 money goes to the advance. |
| AD-15 | P-123 | Prichard Jubilee Choir | Publishing | 7970.85 | 724.457 | 604.115 | 724.457 | 724.45 | 7246.4 |   |
| AD-17 | P-124 | Saraland Spirituals | Publishing and recording | 1449.07 | 440.172 | 1285.58 | 1725.75 | 1449.07 | 0 | Paid off this quarter. Saraland is paid again from here on. |
| Total |   |   |   | 40257.2 |   |   |   | 13589.2 | 26668 |   |

**Sheet: Q4 recheck**

| Q4 2025 worked out again from the receipts, against the statement as issued |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Proof of method: the same steps, on the shares in use at the time, reproduce the account columns of ST-2025Q4-01 for all 36 clients. |   |   |   |   |   |   |
| Payee | Name | Publishing, recomputed | Publishing, as issued | Recording, recomputed | Recording, as issued | Difference |
| P-101 | Alan Dixon | 499.905 | 499.91 | 0 | 0 | 0 |
| P-102 | Dixon Praise Publishing | 2610.65 | 2610.65 | 0 | 0 | 0 |
| P-103 | Benjamin Pruitt | 393.305 | 393.31 | 0 | 0 | 0 |
| P-104 | Hassan Sanders | 939.657 | 939.66 | 348.003 | 348 | 0 |
| P-105 | Toulminville Harmonaires | 868.913 | 868.91 | 1034.56 | 1034.56 | 0 |
| P-106 | Mount Nebo Tabernacle Music Ministry | 231.323 | 231.32 | 1746.89 | 1746.89 | 0 |
| P-107 | Satsuma Road Publishing | 6965.71 | 6965.71 | 0 | 0 | 0 |
| P-108 | Crichton Brass Society | 2205.75 | 2205.75 | 1547.7 | 1547.7 | 0 |
| P-109 | Halls Mill Songs | 1457.72 | 1457.72 | 0 | 0 | 0 |
| P-110 | Bayfront Gospel Singers | 1060.16 | 1060.16 | 5111.19 | 5111.19 | 0 |
| P-111 | Whistler Street Music | 528.63 | 528.63 | 0 | 0 | 0 |
| P-112 | Eight Mile Echoes | 727.735 | 727.74 | 228.432 | 228.43 | 0 |
| P-113 | Fowl River Recordings | 0 | 0 | 2484.77 | 2484.77 | 0 |
| P-114 | Dauphin Way Choral Press | 1613.42 | 1613.42 | 0 | 0 | 0 |
| P-115 | Plateau Hill Records | 0 | 0 | 2557.77 | 2557.77 | 0 |
| P-116 | Old Shell Road Records | 0 | 0 | 2672.42 | 2672.42 | 0 |
| P-117 | Magazine Point Quartet | 351.929 | 351.93 | 855.438 | 855.44 | 0 |
| P-118 | Azalea City Horns | 0 | 0 | 524.025 | 524.03 | 0 |
| P-119 | Theodore Sound Works | 0 | 0 | 497.545 | 497.54 | 0 |
| P-120 | Grand Bay Audio | 0 | 0 | 216.332 | 216.33 | 0 |
| P-121 | Bellefontaine Songs | 2161.69 | 2161.69 | 0 | 0 | 0 |
| P-122 | Chickasabogue Music | 3049.12 | 3049.12 | 0 | 0 | 0 |
| P-123 | Prichard Jubilee Choir | 669.254 | 669.25 | 751.406 | 751.41 | 0 |
| P-124 | Saraland Spirituals | 693.405 | 693.41 | 1257.53 | 1257.53 | 0 |
| P-125 | St. Elmo Songcraft | 1231.5 | 1231.5 | 0 | 0 | 0 |
| P-126 | Northgate Hymns Ltd | 1862.96 | 1862.96 | 0 | 0 | 0 |
| P-127 | Spring Hill Strings | 1034.32 | 1034.32 | 1063.13 | 1063.13 | 0 |
| P-128 | Tensaw Delta Records | 0 | 0 | 2621.25 | 2621.25 | 0 |
| P-129 | Little Zion Sunday Band | 15.6837 | 15.68 | 0 | 0 | 0 |
| P-130 | Loxley Lane Publishing | 2989.76 | 2989.76 | 0 | 0 | 0 |
| P-131 | Bon Secour Music Trust | 2562.52 | 2562.52 | 0 | 0 | 0 |
| P-132 | Semmes Avenue Singers | 866.962 | 866.96 | 616.32 | 616.32 | 0 |
| P-133 | Blakeley Songs | 1846.48 | 1846.48 | 0 | 0 | 0 |
| P-134 | Cottage Hill Productions | 0 | 0 | 7869.53 | 7869.53 | 0 |
| P-135 | Coden Harmony Trust | 1619.06 | 1619.06 | 0 | 0 | 0 |
| P-136 | Wragg Swamp Brass | 674.401 | 674.4 | 340.666 | 340.67 | 0 |
|   | Total | 41731.9 | 41731.9 | 34344.9 | 34344.9 | 0 |

**Sheet: Pilot**

| Pilot contract: what is still uncollected |   |   |   |   |   |
|---|---|---|---|---|---|
| From the activity export of April 13, 2026. This is Q4 2025 money and is not part of the Q1 figures. |   |   |   |   |   |
| Wallet | Client | Loaded | Collected | Still there | What happens |
| 0x961aB068e6600Bc0D2c1A41B7b4251B6702CD768 | Alan Dixon and Dixon Praise Publishing | 3110.54 | 3110.54 | 0 |   |
| 0x5d0f3B7032199225bE89963232cAc3dCF6B1262e | Benjamin Pruitt (old, lost wallet) | 393.3 | 0 | 393.3 | Only the lost wallet can collect it. Comes out when the pilot closes on July 1; check to him by July 10. |
| 0x42E72be83cFeC6Bc3A6Eca53e59B844e130235f8 | Mount Nebo Tabernacle Music Ministry | 1978.21 | 0 | 1978.21 | Cannot collect: wallet is not on Base. Comes out when the pilot closes on July 1; check by July 10. |
| 0x8692495Acea1d1Fd92C4bD167564CCacbad01c37 | Satsuma Road Publishing | 6965.71 | 6965.71 | 0 |   |
| 0xaA1271337Cad8534AB652b3a269453D8217d22dc | Bayfront Gospel Singers | 6171.34 | 6171.34 | 0 |   |
| 0x34Ea589de28572aeB61A104Da55a8f1fae7dd348 | Whistler Street Music | 528.62 | 528.62 | 0 |   |
| 0x5d1c1Bcd127f5Ba59e2283416351774fDFF42401 | Fowl River Recordings | 2484.77 | 2484.77 | 0 |   |
| 0x7f8c21966fC65c93752097fad69779e08Bb4D579 | Plateau Hill Records | 2557.76 | 2557.76 | 0 |   |
| 0xE8263cA2A2d50c1670Af9B7250Ae20FD6F2ff8f3 | Old Shell Road Records | 2672.42 | 0 | 2672.42 | Can collect as soon as he is home in mid-June. Must do it by June 30. If he does not, check by July 10. |
| 0x40bF80715Dece25BF6Be5d19ebEb8B1Ad8C01eE0 | Theodore Sound Works | 497.54 | 497.54 | 0 |   |
| Total |   | 27360.2 | 22316.3 | 5043.93 |   |
| The pilot pays until it is swept. Sweeping is possible from 12:00 a.m. Central on July 1, 2026, takes everything at once, and can only be done with the one key on Aaron's laptop. |   |   |   |   |   |
| This money belongs to the three clients. Sweep it to the client trust account, not the operating account (section 11). |   |   |   |   |   |
| It is kept out of the Q1 statement because, until the sweep, the pilot could still pay it and we would pay twice. |   |   |   |   |   |

**Sheet: Cross-checks**

| Cross-checks |   |   |   |   |
|---|---|---|---|---|
| Each line compares two figures reached by different routes. "OK" means they agree. |   |   |   |   |
| Check | Figure A | Figure B | Difference | Result |
| Net receipts for Q1, against the sum of every client share | 83564.8 | 83564.8 | 0 | OK |
| Net receipts for Q4, against the sum of every client share | 76076.9 | 76076.9 | 0 | OK |
| Q4 recomputed against Q4 as issued: sum of differences over 36 clients, ignoring sign | 0 | 0 | 0 | OK |
| Total in against total out | 107761 | 107761 | 0 | OK |
| USDC plus checks, against everything payable on Client totals | 71896.2 | 71896.2 | 0 | OK |
| USDC lines in raw units, against the total in the data file (typed in from the file) | 52689260000 | 52689260000 | 0 | OK |
| DR-1017: what the overpayment was, against what the others were short | 3811.77 | 3811.77 | 0 | OK |
| Satsuma Road: taken back, against the most allowed (half of what was otherwise payable), must not be more | 0 | 0 | 0 | OK |
| Advance balances at 3/31 plus Q1 recoupment, against balances at 12/31 | 40257.2 | 40257.2 | 0 | OK |
| Pilot: total loaded, against the amount locked in the contract (from the export) | 27360.2 | 27360.2 | 0 | OK |
| Clients accounted for: 20 in USDC, 14 by check, 2 with nothing due | 36 | 36 | 0 | OK |

… (1 more sheets in the original file: Notes)

## ST-2026Q1-01.json

[Open the file](output/ST-2026Q1-01.json) · JSON data, 13 KB

```
{
  "format": "standard-v1",
  "leafEncoding": [
    "bytes32",
    "bytes32",
    "uint256",
    "bytes32"
  ],
  "tree": [
    "0x6bfcbc958a52c68c510829b33d25791e6fe455a09fb2b04a3791a09d91295210",
    "0x15bf3e43fb47416ae712a01028213cd3881286944574a1434316b3e60e083bee",
    "0x2e6ed2cb52a2bc70fb24ea1d7bc803351347f96150415af9e74b7ff1800f2ee0",
    "0xb08f44fa7fd42347a73259522339b51989e73633af23372649e60746005e194c",
    "0x96a50ec8660f29c72d815388df48eb76f4abe96ac5a60b4ded98a9985921f044",
    "0x8ec9925730280fdca676d38f6802de984d5c0941e1688d6990cd23de1ab385a1",
    "0xef2dfc21a69e712a8034512691d6bc698887ca9cb82d1c2f42e89c696781aa9b",
    "0x40f695f6d6bcc7b32e11a90ccc647f7fc8eb5820a81f42a229cb12922f59360b",
    "0x1b7f5ef93eb6fd2ee4fbfe6662727a9bbdc9004d5cbdb74dff66a001ea210753",
    "0x06731c382abaa781275f5e49f0774b398fb15011331835a78e848a53a76d5b3c",
    "0xa45162d21642e24bbb53921b4b266b75f6daffced9952642bd20232bd5faeb5f",
    "0xcb21dd9dba824ef839bfa686a4c011fc2d274033a279bf156443813ec99a6aa0",
    "0xb2f736549c865d846d98e38870f86e20dfea7bc74fa95a4cec4f940983fc8064",
    "0xf4981a74b23ee13d2061463bdb8dd31af300cdb22e9d4d9c0dc8d133ec015a65",
    "0xb4c5737c51562e4c8c88d02da9c3cb583b79af47a678cbc9e78b8eb68ade29ec",
    "0x2b11ca0241de2489d6242fd3a54d1c14a96611d1e69f81bff93cb8cc2b5c88e7",
    "0xdb8d6bcf6324c0589327f41e748c2d4faeedd9b4d4687070898cf993eb81de4a",
    "0x15321644d3222d2254b11ee43e1775db315b724009f0d1c52e96ce024a6e99e5",
    "0x29d0947f60c78a8c967b8baece7c732d2fd81872ad0450fca698f6e1b8d0df3d",
    "0xf796f2451deb108626a89078c1b835ef38af221a6a388b1654f9be58eafdb3f3",
    "0xc87add9f9086500d08852df0c2b1d22bb82569fdb3a4600304f8a78722701ce7",
    "0x9a6033933452aee8c5e075ba3b41f5577896e4a28b079a3155c6c4cc9ddf1676",
    "0x98d8c6d8c56fc05cccea83ede856057aca8f584db164127b2fd778839b8fba73",
    "0x97c1577a2f932726c307487d849085aec51de970624f7bdae629221e8831e170",
    "0x88ac46ecbadbbd4156fbc691d12141961ffb99ab8a3c06e41f1ea889258914fa",
    "0x7912bf3d83299694e9de7243e92f1b966d209a6ba53c33e33f6882164624b9cd",
    "0x72374f545b83d92e869adb950537105eb5df5533e074af603c20bc3423bf40a2",
    "0x6d4012e10f4c498a07dcb1843465f73a5977352bfa602a52985bebb6a4f43910",
    "0x64906f018c3fd1d2d612ecc16b53003df7f5df58cc7730b06a984ba33e27d1ea",
    "0x557e2b5dd46f179de50b8f6d3fa2dd35961c3eade2656aaf795f565dde048a79",
    "0x48b92af7e05cf60b15ce4794c293a7b0facb45c041263f64de321a9e335f1660",
    "0x3e83e64fb5e23900386e618d52c17f386efb789850baa420dc47ae5eda1a622e",
    "0x3c51e8177508842c9c44be1fdce582d9405c4a0ae32a777b22943cb201045d75",
    "0x2dd556c5f93bd0d391420d48fd9c4655252b16cfbed6182af29391755e5d2549",
    "0x29ffa65247a1ef279d2a9b32f75e8d5a5ad243e87c5660afe0a72997b1233827",
    "0x27ee66675680af4d589af200011453466886aa95db11ea495107a05ad6057c83",
    "0x26196d450dc47e778c28bcc1dc3f772bf52e0e999667eddde22fabf87a145af5",
    "0x093b260fda05f5ff926897ef7ee2dcedfbc8c86137491800ee27332efb60dbdc",
    "0x06bac8ebd93b1a66809310c9616fc76cfb19bf6ef7a03451c4f2900f46c67f21"
  ],
  "values": [
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x057ecbd56db5d5c5559463ada2654941ff3a9e7a4d6b3a03b75e21dd3779a2f6",
        "419980000",
        "0x7a1274d176f626312fc4c249f95353e2478d8e0ef69889855a12ad6eb0b99fd7"
      ],
      "treeIndex": 22
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x3f75ac28793cf84a417a65c07259ae90837fe1c0a3f66677bbb9d3a4657dcce1",
        "3899240000",
        "0x6946259bf18fd4b21e4f3b1e410680e8fc0e56cc20be846c55de8c204e3187f7"
      ],
      "treeIndex": 26
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x43b76df32c2ffe49b1fd5f2e598903bfb80d012d5b340eaf061fb5d359b0d3e5",
        "4270140000",
        "0xbd96f65c4b17fe9f21164e40cabb0d2505c3ce541f322d112147d50d989b0340"
      ],
      "treeIndex": 29
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x44d121b5a29633c4baece49cce1e7c92d485bfcc70d6f2b1ca7806df6d89dd9f",
        "2761230000",
        "0xe638b0e9ae5a3478f83c893bdc32c357f8adc2511d2965fd951b2e738ce76e49"
      ],
      "treeIndex": 23
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x58e6a8ccfb04ce09cda9eb2d47768317ed26e1d9ee70ba9c98d0d7efd48979d0",
        "1271110000",
        "0x842a8a619930bfccdf77aaa7dc3194e214cba07772fcfee9aa9c726f3861ab43"
      ],
      "treeIndex": 30
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x5a653605edc39a2e910581891fa7f04face6efd782bdb71643be4449065fcc14",
        "5649570000",
        "0x3c6b9359dce2a050110a6fdf15b896dd36483f3bbf7814c72d400aea57d52af6"
      ],
      "treeIndex": 35
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x6fdda2abfaa49eb1f0e72ebef41f380344fb2810a0e9011b8f1fd4228b6e30dd",
        "5127140000",
        "0xcd43ed50e56844b6c4f2c16843f738b5a164c93c5c019a87e082f39cd1f6d7ad"
      ],
      "treeIndex": 34
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x70199348f9acee949286797fe9e63cca8d62098910f3b62d7b15de4ed58b7be6",
        "1473100000",
        "0x5cd725dfa03eed9d0b4858ae623d50a4558f31517b150ae25f0ce107833b57ef"
      ],
      "treeIndex": 25
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x7f42ee2db346e27a376832a55f30d5e2be8a33782203b1eeebe05735ceac40f0",
        "276670000",
        "0x93df5b3221d389a6288dda6c20ff1cf3897327046c165a09cab417b5e20eaf7e"
      ],
      "treeIndex": 19
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x90bb852e89031ad0a426dc3c8c601b9c8e74408d4c9e39ba4e9e4786d680250f",
        "3898890000",
        "0xfd15841a8c5b338bd65a5eb6cf1a7717e1e49d1e63e23be06318bedf387adf4a"
      ],
      "treeIndex": 37
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0x96e7dd4578a3faeaa125ab3c704082e3a9ddd9009b797d250442f20aba88df0a",
        "9896870000",
        "0x579276c28c9b67b3fb8ea1e007e6e387617e555721ea4c01adcc0954ae84b7cd"
      ],
      "treeIndex": 28
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0xb4cff753e12c389f64d6915092330f2b526e898fb6870770b813a22851347132",
        "218420000",
        "0x753f5f0799ada3234a585dd7994b30908f56b5af9ec7ffe265e58e742ce1aad3"
      ],
      "treeIndex": 36
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0xb94c9b792f4b0e4b53ec2077847183b1f198be3a1cac8c3b59d05b6892839094",
        "1373940000",
        "0xccafe06f36843e37cca6535ed7e5340bae57de5d4b86411dfc1fbecbc991c814"
      ],
      "treeIndex": 31
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0xc686491773a7b814d239979b5d569fca4874af3e5bf12b491e9cb9c29b93f29c",
        "2292810000",
        "0x2f9714e165a972b92c67ce7c30d37da159bd7f1c34875ce16d52124004f3f98f"
      ],
      "treeIndex": 20
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0xc8c1f020f625d650d6b5dbff48dc37757982fa5a5f86941086cd263c8bb65392",
        "2053750000",
        "0x80d151d60d738942510b3c26e94080b5a85323192df78166a839817647ad7e7a"
      ],
      "treeIndex": 38
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0xdb8503450d7f1a3d6a07e82ab8a6ec0a42bc98ab60f2134a9d58cf53b9e0bf5a",
        "557960000",
        "0x5cf85a5cab49b1ea6d1a49b0fc72df86dc31fe0b4598eb589359471d01100f06"
      ],
      "treeIndex": 27
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0xdbc97630c9e11645f49481f75ea4ccbf30d42a2b30087284ca58fb850be44b8f",
        "1672990000",
        "0xe2969c479bd10d1a47a522777e96cd713a10958cd2c0a18b6f17478a5d712835"
      ],
      "treeIndex": 24
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0xe1b1207d69994ad84a2a71ad7351daee0d895145f2c871ebaa761c6d25cea1b1",
        "205430000",
        "0x34a46a2c676e8ed650832f0a6623e6d7b5085faa77472786cd400e0a5c368904"
      ],
      "treeIndex": 33
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0xf658bb178258ec62044537a805b3c7d49b21f9e9939267c7b363df283799b557",
        "4549360000",
        "0x88d6a9c80eda8f137c4ca25686dd31a5d29e09004650f2c27144b118387dd228"
      ],
      "treeIndex": 21
    },
    {
      "value": [
        "0x53542d3230323651312d30310000000000000000000000000000000000000000",
        "0xf94e65b31e2dd60674a9aac9aa21160c45de2b0ae5c01e9ab41ea505394e5b25",
        "820660000",
        "0x8aac7b3a1c3a197fc92575b5058fec7d1c46676fcd72fbd8ec0b511bd8fee904"
      ],
      "treeIndex": 32
    }
  ],
  "statement": {
    "note": "PRIVATE. Do not put this file in the public bucket. See Aaron_build_notes.md.",
    "label": "ST-2026Q1-01",
    "period": "Q1 2026 (money received January 1 to March 31, 2026)",
    "statementId": "0x53542d3230323651312d30310000000000000000000000000000000000000000",
    "root": "0x6bfcbc958a52c68c510829b33d25791e6fe455a09fb2b04a3791a09d91295210",
    "total": "52689260000",
    "lineCount": 20,
    "opensAt": 1778853600,
    "opensAtLocal": "2026-05-15 09:00 America/Chicago",
    "latestPosting": 1778248800,
    "recordHash": "0x5a0898d1632b9d97ccec54baa19a754744b594ca03ae4f74ec51b68cb5cf75b6",
    "valueFields": [
      "statementId",
      "payee",
      "amount",
      "salt"
    ],
    "chainId": 8453,
    "usdc": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    "decimals": 6
  },
  "wallets": [
    {
      "payee": "0x057ecbd56db5d5c5559463ada2654941ff3a9e7a4d6b3a03b75e21dd3779a2f6",
      "wallet": "0xde4a21d2608A51Aef3C42d8040E2E484c1177572"
    },
    {
      "payee": "0x3f75ac28793cf84a417a65c07259ae90837fe1c0a3f66677bbb9d3a4657dcce1",
      "wallet": "0xaA1271337Cad8534AB652b3a269453D8217d22dc"
    },
    {
      "payee": "0x43b76df32c2ffe49b1fd5f2e598903bfb80d012d5b340eaf061fb5d359b0d3e5",
      "wallet": "0x5d1c1Bcd127f5Ba59e2283416351774fDFF42401"
    },
    {
      "payee": "0x44d121b5a29633c4baece49cce1e7c92d485bfcc70d6f2b1ca7806df6d89dd9f",
      "wallet": "0x5A1E83703407CDB0897741f018aD21C83d5ADBB3"
    },
    {
      "payee": "0x58e6a8ccfb04ce09cda9eb2d47768317ed26e1d9ee70ba9c98d0d7efd48979d0",
      "wallet": "0xd016BEBcDE7B85663F0388FEA9d572ED576962C3"
    },
    {
      "payee": "0x5a653605edc39a2e910581891fa7f04face6efd782bdb71643be4449065fcc14",
      "wallet": "0xf1C28b0b7552b00a0B6e3f624d8C112c99c6F501"
    },
    {
      "payee": "0x6fdda2abfaa49eb1f0e72ebef41f380344fb2810a0e9011b8f1fd4228b6e30dd",
      "wallet": "0xE8263cA2A2d50c1670Af9B7250Ae20FD6F2ff8f3"
    },
    {
      "payee": "0x70199348f9acee949286797fe9e63cca8d62098910f3b62d7b15de4ed58b7be6",
      "wallet": "0x904c23b546C2685E7A90C053548E3Ab80048CDe7"
    },
    {
      "payee": "0x7f42ee2db346e27a376832a55f30d5e2be8a33782203b1eeebe05735ceac40f0",
      "wallet": "0xd815C9C5289625D9606Da23f597dDd2fC9Ca628d"
    },
    {
      "payee": "0x90bb852e89031ad0a426dc3c8c601b9c8e74408d4c9e39ba4e9e4786d680250f",
      "wallet": "0x06e41B87a061451E3fe53cf727dB01289D07224C"
    },
    {
      "payee": "0x96e7dd4578a3faeaa125ab3c704082e3a9ddd9009b797d250442f20aba88df0a",
      "wallet": "0x5A30F9f61E9a492183f8326c5d54a85e3BC2872F"
    },
    {

… (the rest is in the original file)
```
