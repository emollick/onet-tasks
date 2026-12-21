# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DeliveryEscrow-2.2.0-threat-review.docx

[Open the file](inputs/DeliveryEscrow-2.2.0-threat-review.docx) · Word document, 41 KB

**Threat review: DeliveryEscrow 2.2.0**

| **Release**  | 2.2.0 (tag v2.2.0-rc3), planned for Tuesday 10/21/2025                         |
|--------------|--------------------------------------------------------------------------------|
| **Reviewer** | Vikram Santos                                                                  |
| **Date**     | 10/17/2025                                                                     |
| **For**      | Aaron Rogers, Angela Patterson. Fixes: Kwame Hudson, Jason Hansen, Ashley Ryan |
| **Network**  | Base mainnet, USDC                                                             |

#### 1. Decision

**Go for 10/21, with two dated exceptions.**

The release adds a payee to each ticket so we can pay a lienholder directly. I found nothing in the new code that lets an outsider take money. Two keys could: the deployer key, which still has full control of the contract, and the ticket-signing key, which sits in a plain file on the two production servers. Neither is new in this release and neither can be fixed by Tuesday. Aaron has signed an exception for each, with an end date.

Escrow held on 10/16/2025: \$2,308,415.12 across 63 open contracts. That is the most either key could cost us today.

| **ID**        | **Severity** | **Finding**                                        | **Status**                       |
|---------------|--------------|----------------------------------------------------|----------------------------------|
| TR-2025-10-01 | High         | Deployer key has admin and upgrade rights          | Exception, ends when 2.3.0 ships |
| TR-2025-10-02 | High         | Ticket-signing key in a plain file on prod servers | Exception, ends 1/31/2026        |
| TR-2025-10-03 | Medium       | Emergency withdrawal can move growers' money       | Accepted to 3/31/2026            |
| TR-2025-10-04 | Medium       | No test for a forged or repeated ticket            | Open, due 11/14/2025             |
| TR-2025-10-05 | Medium       | Upgrade itself has no automated test               | Open, due with 2.3.0             |
| TR-2025-10-06 | Low          | Closing a contract leaves no event                 | Open, due with 2.3.0             |

#### 2. What I looked at

- DeliveryEscrow.sol at v2.2.0-rc3, read line by line, with the diff from 2.1.0

- Test file, coverage report and Slither output from CI run \#1046

- release.yml, the deploy workflow

- Key register dated 10/14/2025

Not covered: the scale API and scale-head firmware, the buyer web app, and USDC itself. Role holders are taken from the key register. I did not read them back from the chain. Ashley is writing a script for that and the next review should use it.

#### 3. Findings

##### TR-2025-10-01 Deployer key has admin and upgrade rights

| **Severity**        | High                                                                                                                                                                                                                                                          |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**           | Role grants made at deployment; DEPLOYER_PRIVATE_KEY in GitHub Actions; K-01 in the key register                                                                                                                                                              |
| **What can happen** | Whoever holds this one key can replace the contract code or call emergencyWithdraw, and take all of the escrow in one transaction. The 2-of-3 Safe does not protect us while a single key has the same rights.                                                |
| **Who could do it** | Anyone who gets the GitHub secret: a write-access account, or an action in the workflow.                                                                                                                                                                      |
| **Fix**             | From the Safe, grant UPGRADER_ROLE to the Safe. Confirm the Safe can upgrade on staging. Then revoke DEFAULT_ADMIN_ROLE and UPGRADER_ROLE from the deployer address. Change release.yml so it deploys the implementation only and the Safe sends the upgrade. |
| **Owner, due**      | Ashley Ryan, before 2.3.0 ships                                                                                                                                                                                                                               |
| **Status**          | Exception signed by A. Rogers 10/17/2025. Ends when 2.3.0 ships.                                                                                                                                                                                              |

##### TR-2025-10-02 Ticket-signing key in a plain file on prod servers

| **Severity**        | High                                                                                                                                                                                                      |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**           | /opt/scale-api/.env on scale-api-01 and -02; K-02 in the key register                                                                                                                                     |
| **What can happen** | The holder can sign made-up tickets with any payee and draw down every funded contract, up to the bushels and money left on each.                                                                         |
| **Who could do it** | Anyone with a shell on either production server, or with a copy of a VM snapshot. Nine people have prod SSH. Staging has its own key, so the larger staging group is not exposed to this one.             |
| **Fix**             | Create a secp256k1 signing key in AWS KMS that cannot be exported. Let only the scale API's instance role use it. Grant ATTESTOR_ROLE to the new address, revoke the old one, then delete the .env entry. |
| **Owner, due**      | Jason Hansen, 1/31/2026 (PLAT-612)                                                                                                                                                                        |
| **Status**          | Exception signed by A. Rogers 10/17/2025. Ends 1/31/2026.                                                                                                                                                 |

##### TR-2025-10-03 Emergency withdrawal can move growers' money

| **Severity**        | Medium                                                                                                         |
|---------------------|----------------------------------------------------------------------------------------------------------------|
| **Where**           | emergencyWithdraw(), DeliveryEscrow.sol lines 196-198                                                          |
| **What can happen** | An admin can send escrowed USDC anywhere, with no delay and no event. Through the Safe this takes two signers. |
| **Who could do it** | Two Safe signers acting together. The deployer key alone can also do it, which is covered in TR-2025-10-01.    |
| **Fix**             | Put admin behind a 48-hour timelock, and emit an event.                                                        |
| **Owner, due**      | Aaron Rogers, 3/31/2026                                                                                        |
| **Status**          | Accepted to 3/31/2026 so we keep a way out if the contract locks up.                                           |

##### TR-2025-10-04 No test for a forged or repeated ticket

| **Severity**        | Medium                                                                                                          |
|---------------------|-----------------------------------------------------------------------------------------------------------------|
| **Where**           | settle(), lines 138-143; DeliveryEscrow.t.sol                                                                   |
| **What can happen** | The code does reject both today. Nothing would tell us if a later change broke that.                            |
| **Who could do it** | Not applicable                                                                                                  |
| **Fix**             | Add one test that settles the same ticket twice and one with a signature from an unknown key. Both must revert. |
| **Owner, due**      | Kwame Hudson, 11/14/2025                                                                                        |
| **Status**          | Open                                                                                                            |

##### TR-2025-10-05 Upgrade itself has no automated test

| **Severity**        | Medium                                                                                                                                                |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**           | \_authorizeUpgrade(), line 200; no upgrade test in DeliveryEscrow.t.sol                                                                               |
| **What can happen** | A bad upgrade could leave balances unreadable or the contract locked. I rehearsed 2.1.0 to 2.2.0 by hand on Base Sepolia on 10/16/2025 and it worked. |
| **Who could do it** | Not applicable                                                                                                                                        |
| **Fix**             | Add a test that forks Base, upgrades the live proxy to the new code, and checks an open contract's funded and paid amounts before and after.          |
| **Owner, due**      | Kwame Hudson, with 2.3.0                                                                                                                              |
| **Status**          | Open                                                                                                                                                  |

##### TR-2025-10-06 Closing a contract leaves no event

| **Severity**        | Low                                                               |
|---------------------|-------------------------------------------------------------------|
| **Where**           | closeContract(), lines 124-133                                    |
| **What can happen** | Refunds to buyers have to be pieced together from USDC transfers. |
| **Who could do it** | Not applicable                                                    |
| **Fix**             | Emit ContractClosed(id, refund).                                  |
| **Owner, due**      | Kwame Hudson, with 2.3.0                                          |
| **Status**          | Open                                                              |

#### 4. Untested code

Coverage in run \#1046 was 88% of lines. What the tests never reach:

| **Code**                                  | **Moves money?**   | **Test needed**                                           |
|-------------------------------------------|--------------------|-----------------------------------------------------------|
| emergencyWithdraw(), lines 196-198        | Yes                | Admin can withdraw; anyone else is refused                |
| \_authorizeUpgrade(), line 200            | Controls all of it | See TR-2025-10-05                                         |
| unpause(), lines 191-193                  | No                 | Admin can unpause; pauser cannot                          |
| settle() with a forged or repeated ticket | Yes                | See TR-2025-10-04. The lines are covered, the case is not |

Slither reported four results: two block-timestamp comparisons, and a naming note and an unused-variable note on the storage gap. Expiry dates are in days, so a few seconds of drift does not matter. None needs a change.

#### 5. Keys and roles

| **Role** | **Held by**             | **OK?**                   |
|----------|-------------------------|---------------------------|
| Admin    | Safe (2 of 3); deployer | No. Remove deployer (01)  |
| Upgrader | Deployer                | No. Move to Safe (01)     |
| Pauser   | Safe; ops-pager         | Yes. Pager can only pause |
| Attestor | attestor-prod-1         | No. Move to KMS (02)      |
| No role  | Relayer                 | Yes. Pays gas only        |

#### 6. Carried forward

From the 2.1.0 review (4/2025): TR-2025-04-02, floating compiler version, is closed. The pragma is now pinned to 0.8.26. Nothing else was open.

#### 7. Before deployment

1.  Aaron signs both exceptions. Done 10/17/2025.

2.  Ashley confirms ops-pager can pause on Base before the upgrade goes out.

3.  Kwame checks three open contracts against the database after the upgrade.

#### Severity scale

| **Level** | **Meaning**                                                                            | **Rule**                                              |
|-----------|----------------------------------------------------------------------------------------|-------------------------------------------------------|
| Critical  | Escrowed money can be lost to someone with no special access, or lost in normal use    | Do not deploy. No exceptions.                         |
| High      | Escrowed money can be lost through one key, one insider, or a short window of exposure | Do not deploy unless the CTO signs a dated exception. |
| Medium    | Loss needs two or more things to go wrong, or a safeguard is missing or untested       | Can deploy with an owner and a due date.              |
| Low       | No path to loss. Hygiene, monitoring, clarity                                          | Backlog.                                              |

## DeliveryEscrow.sol

[Open the file](inputs/DeliveryEscrow.sol) · SOL file, 11 KB

```
// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.26;

import {Initializable} from "@openzeppelin/contracts-upgradeable/proxy/utils/Initializable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {ReentrancyGuardUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/ReentrancyGuardUpgradeable.sol";
import {EIP712Upgradeable} from "@openzeppelin/contracts-upgradeable/utils/cryptography/EIP712Upgradeable.sol";
import {ECDSA} from "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";

/**
 * @title  DeliveryEscrow
 * @notice Holds a grain buyer's USDC against a purchase contract and pays it out
 *         one scale ticket at a time as loads are delivered.
 *
 *         Bushels are in hundredths (90312 = 903.12 bu). Prices and discounts are
 *         USDC per bushel, 6 decimals.
 *
 * Changes
 *   2.3.0  settleBatch() so the scale API can send a day's tickets in one tx
 *          Deferred payment: ticket carries deferUntil, grower claims on or after that date
 *          Service fee taken from each payout (feeBps / feeRecipient)
 *          Ticket type gains deferUntil, so 2.2 signatures do not verify on 2.3
 *          ContractClosed event
 *   2.2.0  Ticket carries payee (grower, or lienholder where there is an assignment)
 *   2.1.0  Per-ticket discount
 */
contract DeliveryEscrow is
    Initializable,
    UUPSUpgradeable,
    AccessControlUpgradeable,
    PausableUpgradeable,
    ReentrancyGuardUpgradeable,
    EIP712Upgradeable
{
    using SafeERC20 for IERC20;

    bytes32 public constant UPGRADER_ROLE = keccak256("UPGRADER_ROLE");
    bytes32 public constant PAUSER_ROLE = keccak256("PAUSER_ROLE");
    bytes32 public constant ATTESTOR_ROLE = keccak256("ATTESTOR_ROLE");
    bytes32 public constant BUYER_ROLE = keccak256("BUYER_ROLE");

    bytes32 public constant TICKET_TYPEHASH = keccak256(
        "Ticket(bytes32 ticketNo,uint256 contractId,uint64 netBushels,uint96 discount,address payee,uint48 deferUntil)"
    );

    uint16 public constant MAX_FEE_BPS = 50;

    enum Status { None, Open, Closed }

    struct PurchaseContract {
        address buyer;
        uint48 expiresAt;
        Status status;
        address grower;
        uint96 pricePerBu;
        uint64 contractedBu;
        uint64 deliveredBu;
        uint256 funded;
        uint256 paid;
    }

    struct Ticket {
        bytes32 ticketNo;    // keccak256(elevator code, ticket number)
        uint256 contractId;
        uint64 netBushels;
        uint96 discount;
        address payee;
        uint48 deferUntil;   // 0 = pay now
    }

    // ---- storage, 2.2.0 and earlier: do not reorder ----
    IERC20 public usdc;
    uint256 public nextContractId;
    mapping(uint256 => PurchaseContract) public contracts;
    mapping(bytes32 => bool) public usedTickets;
    // ---- added 2.3.0 ----
    address public feeRecipient;
    uint16 public feeBps;
    mapping(uint256 => mapping(address => mapping(uint48 => uint256))) public deferredOwed;
    uint256[44] private __gap;

    event ContractOpened(uint256 indexed id, address indexed buyer, address indexed grower);
    event ContractFunded(uint256 indexed id, uint256 amount);
    event ContractClosed(uint256 indexed id, uint256 refund);
    event TicketPaid(bytes32 indexed ticketNo, uint256 indexed id, address indexed payee, uint256 gross);
    event TicketDeferred(bytes32 indexed ticketNo, uint256 indexed id, address indexed payee, uint256 gross, uint48 until);
    event DeferredClaimed(uint256 indexed id, address indexed payee, uint256 gross);
    event FeeSet(address recipient, uint16 bps);

    error BadTerms();
    error NotOpen(uint256 id);
    error NotBuyer();
    error StillRunning(uint256 id);
    error TicketAlreadySettled(bytes32 ticketNo);
    error BadAttestation(address signer);
    error LengthMismatch();
    error OverContract(uint256 id);
    error Underfunded(uint256 id);
    error NotYetReleased(uint48 until);
    error NothingOwed();
    error FeeTooHigh();

    /// @custom:oz-upgrades-unsafe-allow constructor
    constructor() {
        _disableInitializers();
    }

    function initialize(address usdc_, address admin) external initializer {
        __UUPSUpgradeable_init();
        __AccessControl_init();
        __Pausable_init();
        __ReentrancyGuard_init();
        __EIP712_init("DeliveryEscrow", "2");
        usdc = IERC20(usdc_);
        nextContractId = 1;
        _grantRole(DEFAULT_ADMIN_ROLE, admin);
    }

    /// @notice Run once after the 2.3.0 upgrade.
    function initializeV2_3(address feeRecipient_, uint16 feeBps_) external reinitializer(3) {
        feeRecipient = feeRecipient_;
        feeBps = feeBps_;
        emit FeeSet(feeRecipient_, feeBps_);
    }

    // ------------------------------------------------------------------ buyers

    function openContract(address grower, uint96 pricePerBu, uint64 contractedBu, uint48 expiresAt)
        external
        onlyRole(BUYER_ROLE)
        whenNotPaused
        returns (uint256 id)
    {
        if (grower == address(0) || pricePerBu == 0 || contractedBu == 0) revert BadTerms();
        if (expiresAt <= block.timestamp) revert BadTerms();
        id = nextContractId++;
        PurchaseContract storage c = contracts[id];
        c.buyer = msg.sender;
        c.grower = grower;
        c.pricePerBu = pricePerBu;
        c.contractedBu = contractedBu;
        c.expiresAt = expiresAt;
        c.status = Status.Open;
        emit ContractOpened(id, msg.sender, grower);
    }

    function fund(uint256 id, uint256 amount) external whenNotPaused nonReentrant {
        PurchaseContract storage c = contracts[id];
        if (c.status != Status.Open) revert NotOpen(id);
        if (c.buyer != msg.sender) revert NotBuyer();
        c.funded += amount;
        usdc.safeTransferFrom(msg.sender, address(this), amount);
        emit ContractFunded(id, amount);
    }

    /// @notice Buyer takes back what is left once the contract is fully delivered or has expired.
    function closeContract(uint256 id) external whenNotPaused nonReentrant {
        PurchaseContract storage c = contracts[id];
        if (c.status != Status.Open) revert NotOpen(id);
        if (c.buyer != msg.sender) revert NotBuyer();
        if (block.timestamp <= c.expiresAt && c.deliveredBu < c.contractedBu) revert StillRunning(id);
        c.status = Status.Closed;
        uint256 refund = c.funded - c.paid;
        if (refund > 0) usdc.safeTransfer(c.buyer, refund);
        emit ContractClosed(id, refund);
    }

    // -------------------------------------------------------------- settlement

    /// @notice Pay one ticket. Anyone can submit it; the attestor's signature is what counts.
    function settle(Ticket calldata t, bytes calldata sig) external whenNotPaused nonReentrant {
        if (usedTickets[t.ticketNo]) revert TicketAlreadySettled(t.ticketNo);
        usedTickets[t.ticketNo] = true;
        _verify(t, sig);
        _pay(t);
    }

    /// @notice Pay a run of tickets in one transaction. One bad ticket reverts the run.
    function settleBatch(Ticket[] calldata ts, bytes[] calldata sigs) external whenNotPaused nonReentrant {
        if (ts.length != sigs.length) revert LengthMismatch();
        for (uint256 i = 0; i < ts.length; ++i) {
            _verify(ts[i], sigs[i]);
            _pay(ts[i]);
            usedTickets[ts[i].ticketNo] = true;
        }
    }

    /// @notice Pay out a deferred amount on or after its release date. Anyone can call; funds go to the payee.
    function claimDeferred(uint256 id, address payee, uint48 until) external whenNotPaused nonReentrant {
        if (block.timestamp < until) revert NotYetReleased(until);
        uint256 owed = deferredOwed[id][payee][until];
        if (owed == 0) revert NothingOwed();
        deferredOwed[id][payee][until] = 0;
        contracts[id].paid += owed;
        _disburse(payee, owed);
        emit DeferredClaimed(id, payee, owed);
    }

    function ticketDigest(Ticket calldata t) public view returns (bytes32) {
        return _hashTypedDataV4(
            keccak256(
                abi.encode(
                    TICKET_TYPEHASH, t.ticketNo, t.contractId, t.netBushels, t.discount, t.payee, t.deferUntil
                )
            )
        );
    }

    function _verify(Ticket calldata t, bytes calldata sig) internal view {
        address signer = ECDSA.recover(ticketDigest(t), sig);
        if (!hasRole(ATTESTOR_ROLE, signer)) revert BadAttestation(signer);
    }

    function _pay(Ticket calldata t) internal {
        PurchaseContract storage c = contracts[t.contractId];
        if (c.status != Status.Open) revert NotOpen(t.contractId);
        if (c.deliveredBu + t.netBushels > c.contractedBu) revert OverContract(t.contractId);
        c.deliveredBu += t.netBushels;

        uint256 gross = uint256(t.netBushels) * (c.pricePerBu - t.discount) / 100;
        if (c.funded - c.paid < gross) revert Underfunded(t.contractId);

        if (t.deferUntil > block.timestamp) {
            deferredOwed[t.contractId][t.payee][t.deferUntil] += gross;
            emit TicketDeferred(t.ticketNo, t.contractId, t.payee, gross, t.deferUntil);
            return;
        }
        c.paid += gross;
        _disburse(t.payee, gross);
        emit TicketPaid(t.ticketNo, t.contractId, t.payee, gross);
    }

    function _disburse(address payee, uint256 gross) internal {
        uint256 fee = gross * feeBps / 10_000;
        if (fee > 0) {
            usdc.safeTransfer(feeRecipient, fee);
        }
        usdc.safeTransfer(payee, gross - fee);
    }

    // ------------------------------------------------------------------- admin

    function setFee(address recipient, uint16 bps) external onlyRole(DEFAULT_ADMIN_ROLE) {
        if (bps > MAX_FEE_BPS) revert FeeTooHigh();
        if (recipient == address(0)) revert BadTerms();
        feeRecipient = recipient;
        feeBps = bps;
        emit FeeSet(recipient, bps);
    }

    function pause() external onlyRole(PAUSER_ROLE) {
        _pause();
    }

    function unpause() external onlyRole(DEFAULT_ADMIN_ROLE) {
        _unpause();
    }

    /// @notice Break-glass. Moves any token, escrowed USDC included.
    function emergencyWithdraw(IERC20 token, address to, uint256 amount) external onlyRole(DEFAULT_ADMIN_ROLE) {
        token.safeTransfer(to, amount);
    }

    function _authorizeUpgrade(address) internal override onlyRole(UPGRADER_ROLE) {}
}
```

## DeliveryEscrow.t.sol

[Open the file](inputs/DeliveryEscrow.t.sol) · SOL file, 7 KB

```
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
```

## ci-run-1187.log

[Open the file](inputs/ci-run-1187.log) · log, 5 KB

```
Run: contracts / ci.yml #1187
Branch: rc/2.3.0   Commit: 8f41c2e   Tag: v2.3.0-rc2
Triggered by: khudson   2026-02-12 16:22:07 CST
Conclusion: success

=== [1/5] forge build ===
Compiling 61 files with Solc 0.8.26
Solc 0.8.26 finished in 7.94s
Compiler run successful!

=== [2/5] forge test ===
Ran 12 tests for test/DeliveryEscrow.t.sol:DeliveryEscrowTest
[PASS] test_ClaimDeferred_early_reverts() (gas: 246092)
[PASS] test_Close_afterExpiry_refundsBuyer() (gas: 379380)
[PASS] test_Close_beforeExpiry_reverts() (gas: 248655)
[PASS] test_Close_notBuyer_reverts() (gas: 248907)
[PASS] test_OpenAndFund() (gas: 243118)
[PASS] test_SettleBatch_threeTickets() (gas: 486213)
[PASS] test_Settle_deferred_recordsOwed() (gas: 349871)
[PASS] test_Settle_overContract_reverts() (gas: 281027)
[PASS] test_Settle_paysPayee() (gas: 371904)
[PASS] test_Settle_replay_reverts() (gas: 378566)
[PASS] test_Settle_whenPaused_reverts() (gas: 287455)
[PASS] test_Settle_wrongSigner_reverts() (gas: 279340)
Suite result: ok. 12 passed; 0 failed; 0 skipped; finished in 6.81ms (11.32ms CPU time)

Ran 1 test suite in 121.40ms (6.81ms CPU time): 12 tests passed, 0 failed, 0 skipped (12 total tests)

=== [3/5] forge coverage --report summary --report lcov --no-match-coverage "(test|script)" ===
Analysing contracts...
Running tests...

╭------------------------┬----------------┬----------------┬---------------┬----------------╮
| File                   | % Lines        | % Statements   | % Branches    | % Funcs        |
+===========================================================================================+
| src/DeliveryEscrow.sol | 81.82% (81/99) | 74.75% (74/99) | 40.00% (8/20) | 77.78% (14/18) |
|------------------------+----------------+----------------+---------------+----------------|
| Total                  | 81.82% (81/99) | 74.75% (74/99) | 40.00% (8/20) | 77.78% (14/18) |
╰------------------------┴----------------┴----------------┴---------------┴----------------╯
Wrote LCOV report.

=== [4/5] npx @openzeppelin/upgrades-core validate --contract DeliveryEscrow --reference build-info-2.2.0:DeliveryEscrow ===
 ✔  src/DeliveryEscrow.sol:DeliveryEscrow (upgrades from build-info-2.2.0:src/DeliveryEscrow.sol:DeliveryEscrow)

SUCCESS

=== [5/5] slither . --filter-paths "lib|test|script"   (continue-on-error: true) ===
INFO:Detectors:
DeliveryEscrow.initializeV2_3(address,uint16).feeRecipient_ (src/DeliveryEscrow.sol#124) lacks a zero-check on :
		- feeRecipient = feeRecipient_ (src/DeliveryEscrow.sol#125)
Reference: https://github.com/crytic/slither/wiki/Detector-Documentation#missing-zero-address-validation
INFO:Detectors:
DeliveryEscrow._disburse(address,uint256) (src/DeliveryEscrow.sol#237-243) has external calls inside a loop: usdc.safeTransfer(feeRecipient,fee) (src/DeliveryEscrow.sol#240)
	Calls stack containing the loop:
		DeliveryEscrow.settleBatch(DeliveryEscrow.Ticket[],bytes[])
		DeliveryEscrow._pay(DeliveryEscrow.Ticket)
DeliveryEscrow._disburse(address,uint256) (src/DeliveryEscrow.sol#237-243) has external calls inside a loop: usdc.safeTransfer(payee,gross - fee) (src/DeliveryEscrow.sol#242)
	Calls stack containing the loop:
		DeliveryEscrow.settleBatch(DeliveryEscrow.Ticket[],bytes[])
		DeliveryEscrow._pay(DeliveryEscrow.Ticket)
Reference: https://github.com/crytic/slither/wiki/Detector-Documentation/#calls-inside-a-loop
INFO:Detectors:
DeliveryEscrow.openContract(address,uint96,uint64,uint48) (src/DeliveryEscrow.sol#132-149) uses timestamp for comparisons
	Dangerous comparisons:
	- expiresAt <= block.timestamp (src/DeliveryEscrow.sol#139)
DeliveryEscrow.closeContract(uint256) (src/DeliveryEscrow.sol#161-170) uses timestamp for comparisons
	Dangerous comparisons:
	- block.timestamp <= c.expiresAt && c.deliveredBu < c.contractedBu (src/DeliveryEscrow.sol#165)
DeliveryEscrow.claimDeferred(uint256,address,uint48) (src/DeliveryEscrow.sol#193-201) uses timestamp for comparisons
	Dangerous comparisons:
	- block.timestamp < until (src/DeliveryEscrow.sol#194)
DeliveryEscrow._pay(DeliveryEscrow.Ticket) (src/DeliveryEscrow.sol#218-235) uses timestamp for comparisons
	Dangerous comparisons:
	- t.deferUntil > block.timestamp (src/DeliveryEscrow.sol#227)
Reference: https://github.com/crytic/slither/wiki/Detector-Documentation#block-timestamp
INFO:Detectors:
Function DeliveryEscrow.initializeV2_3(address,uint16) (src/DeliveryEscrow.sol#124-128) is not in mixedCase
Variable DeliveryEscrow.__gap (src/DeliveryEscrow.sol#84) is not in mixedCase
Reference: https://github.com/crytic/slither/wiki/Detector-Documentation#conformance-to-solidity-naming-conventions
INFO:Detectors:
DeliveryEscrow.__gap (src/DeliveryEscrow.sol#84) is never used in DeliveryEscrow (src/DeliveryEscrow.sol#31-269)
Reference: https://github.com/crytic/slither/wiki/Detector-Documentation#unused-state-variable
INFO:Slither:. analyzed (34 contracts with 99 detectors), 10 result(s) found
```

## key-register.xlsx

[Open the file](inputs/key-register.xlsx) · Excel workbook, 10 KB

**Sheet: Keys**

| Sheyenne Grain Settlement - blockchain key register, as of 2/13/2026 (L. Alvarado) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key ID | Name | Network | Address | Used for | Where the key lives | Who can get at it | Created | Last rotated | Backup | Owner | Status | Notes |
| K-01 | deployer-prod | Base | 0x77C46026471461a9A09a30748E9677CB158cc08e | Deploys, upgrades, role grants | GitHub Actions secret DEPLOYER\_PRIVATE\_KEY (contracts repo, repo-level). Also in a Foundry keystore on K. Hudson's laptop. | GitHub write group; K. Hudson | 2024-09-03 |   | None | Ashley Ryan | Active | Admin to move to the Safe, see TR-2025-10-01. |
| K-02 | attestor-prod-1 | Base | 0x30684F36A0BA85dcAD383A0743Dd74680f389596 | Signs scale tickets for payment | ATTESTOR\_PK in /opt/scale-api/.env on scale-api-01 and scale-api-02 | Prod SSH group | 2024-11-18 |   | Copy of .env in nightly VM snapshot | Jason Hansen | Active | KMS ticket PLAT-612 in backlog. |
| K-03 | attestor-pilot | Base | 0x49FCf8D2cF0059f08AE0a01014c6450dE31C361C | Signed tickets during the Casselton pilot | scripts/pilot/seed.ts, contracts repo (file deleted 11/2024) | GitHub read group | 2024-09-03 |   | None | Jorge Phillips | Retired 11/18/2024 | Replaced by K-02 at go-live. |
| K-04 | escrow-admin Safe | Base | 0x028669492947120F517fb34Dd50759C51833cA84 | Contract admin, pause, unpause | Safe, 2 of 3: K-05, K-06, K-07 | Signers | 2024-11-18 |   | n/a | Aaron Rogers | Active |   |
| K-05 | safe-signer-1 | Base | 0x87ACA5fCEb672335963a4f8f25F404BbF717D8ee | Safe signer | Ledger Nano X, held by A. Cooper | A. Cooper | 2024-11-12 |   | Seed on steel plate, bank box | Anna Cooper | Active |   |
| K-06 | safe-signer-2 | Base | 0x79eAb0A464886815361d3Ef0F7475c46C437D3C9 | Safe signer | Ledger Nano X, IT cage shelf 4 (returned 12/19/2025) | 1Password vault Platform-Shared (PIN and seed phrase) | 2024-11-12 |   | 1Password, Platform-Shared | Jorge Phillips | Active | J. Phillips left 12/19/2025. PIN and seed saved to the vault at offboarding. Replacement signer TBD. |
| K-07 | safe-signer-3 | Base | 0x5bC9AE5452F56CcceD09512B54D33F3804AE164c | Safe signer | Ledger Nano X, held by A. Rogers | A. Rogers | 2024-11-12 |   | Seed on steel plate, home safe | Aaron Rogers | Active |   |
| K-08 | ops-pager | Base | 0x341F3011DD5A300AFC40E5A60b628EC05e67aa7f | Pause only | AWS Secrets Manager, prod account | On-call group | 2025-12-22 | 2025-12-22 | Secrets Manager versioning | Ashley Ryan | Active | Rotated after J. Phillips left. |
| K-09 | relayer-prod | Base | 0xfba149e7D50A5a8C1eD0f580B50Ee3133D640dF9 | Submits settle transactions, pays gas | AWS Secrets Manager, prod account | Prod SSH group | 2024-11-18 | 2025-11-20 | Secrets Manager versioning | Jason Hansen | Active | No contract role. Holds about 0.08 ETH. |
| K-10 | treasury-fees | Base | 0xdb2A042a571209c31fCCD7D790e85f23C6aD7705 | Receives service fee from 2.3.0 | Custody account, dual approval | A. Patterson, L. Alvarado | 2026-01-29 |   | Custodian | Angela Patterson | Active | Test receipt confirmed 2/3/2026. |
| K-11 | deployer-staging | Base Sepolia | 0x414214684031a205b665f8c715Fe7f970E5872fB | Staging deploys | GitHub Actions secret STAGING\_DEPLOYER\_PK | GitHub write group | 2025-03-10 |   | None | Ashley Ryan | Active | Test funds only. |
| K-12 | attestor-staging | Base Sepolia | 0x30684F36A0BA85dcAD383A0743Dd74680f389596 | Signs staging scale tickets | ATTESTOR\_PK in /opt/scale-api/.env on scale-api-stg-01 | Staging SSH group | 2025-03-10 | 2026-01-14 | None | Jason Hansen | Active | Set to same key as K-02 on 1/14, scale-head firmware only takes one attestor. |

**Sheet: Access groups**

| Who is in each group |   |   |   |   |
|---|---|---|---|---|
| Group | Members | Of which contractors | Last reviewed | Notes |
| GitHub write (contracts repo) | 14 | 2 | 2025-09-30 | No branch protection on release/\*\* (rule covers main only) |
| GitHub read (contracts repo) | 31 | 6 | 2025-09-30 | Includes write group |
| Prod SSH (scale-api-01, -02) | 9 | 0 | 2025-11-20 |   |
| Staging SSH (scale-api-stg-01) | 23 | 8 | 2025-06-12 | Includes the scale-head firmware vendor |
| 1Password Platform-Shared | 19 | 1 | 2025-06-12 |   |
| AWS on-call (Secrets Manager read, ops-pager) | 4 | 0 | 2025-12-22 |   |

**Sheet: Change log**

| Register changes since October review |   |   |   |
|---|---|---|---|
| Date | Key | Change | By |
| 2025-10-14 | all | Register refreshed for 2.2.0 threat review | L. Alvarado |
| 2025-11-20 | K-09 | Rotated, moved from .env to Secrets Manager | J. Hansen |
| 2025-12-19 | K-06 | Ledger returned at offboarding, PIN and seed to 1Password | L. Alvarado |
| 2025-12-22 | K-08 | New key generated, old address revoked on chain | A. Ryan |
| 2026-01-14 | K-12 | Staging attestor changed to the K-02 key | J. Hansen |
| 2026-02-03 | K-10 | Added | A. Patterson |
| 2026-02-13 | all | Checked with owners, no other changes | L. Alvarado |

## lcov.info

[Open the file](inputs/lcov.info) · INFO file, 2 KB

```
TN:
SF:src/DeliveryEscrow.sol
DA:108,12
FN:108,DeliveryEscrow.constructor
FNDA:12,DeliveryEscrow.constructor
DA:109,12
DA:112,12
FN:112,DeliveryEscrow.initialize
FNDA:12,DeliveryEscrow.initialize
DA:113,12
DA:114,12
DA:115,12
DA:116,12
DA:117,12
DA:118,12
DA:119,12
DA:120,12
DA:124,12
FN:124,DeliveryEscrow.initializeV2_3
FNDA:12,DeliveryEscrow.initializeV2_3
DA:125,12
DA:126,12
DA:127,12
DA:132,12
FN:132,DeliveryEscrow.openContract
FNDA:12,DeliveryEscrow.openContract
DA:138,12
BRDA:138,0,0,0
DA:139,12
BRDA:139,1,0,0
DA:140,12
DA:141,12
DA:142,12
DA:143,12
DA:144,12
DA:145,12
DA:146,12
DA:147,12
DA:148,12
DA:151,12
FN:151,DeliveryEscrow.fund
FNDA:12,DeliveryEscrow.fund
DA:152,12
DA:153,12
BRDA:153,2,0,0
DA:154,12
BRDA:154,3,0,0
DA:155,12
DA:156,12
DA:157,12
DA:161,3
FN:161,DeliveryEscrow.closeContract
FNDA:3,DeliveryEscrow.closeContract
DA:162,3
DA:163,3
BRDA:163,4,0,0
DA:164,3
BRDA:164,5,0,1
DA:165,2
BRDA:165,6,0,1
DA:166,1
DA:167,1
DA:168,1
BRDA:168,7,0,1
DA:169,1
DA:175,7
FN:175,DeliveryEscrow.settle
FNDA:7,DeliveryEscrow.settle
DA:176,7
BRDA:176,8,0,1
DA:177,6
DA:178,6
DA:179,5
DA:183,1
FN:183,DeliveryEscrow.settleBatch
FNDA:1,DeliveryEscrow.settleBatch
DA:184,1
BRDA:184,9,0,0
DA:185,1
DA:186,3
DA:187,3
DA:188,3
DA:193,1
FN:193,DeliveryEscrow.claimDeferred
FNDA:1,DeliveryEscrow.claimDeferred
DA:194,1
BRDA:194,10,0,1
DA:195,0
DA:196,0
BRDA:196,11,0,-
DA:197,0
DA:198,0
DA:199,0
DA:200,0
DA:203,19
FN:203,DeliveryEscrow.ticketDigest
FNDA:19,DeliveryEscrow.ticketDigest
DA:204,19
DA:213,9
FN:213,DeliveryEscrow._verify
FNDA:9,DeliveryEscrow._verify
DA:214,9
DA:215,9
BRDA:215,12,0,1
DA:218,8
FN:218,DeliveryEscrow._pay
FNDA:8,DeliveryEscrow._pay
DA:219,8
DA:220,8
BRDA:220,13,0,0
DA:221,8
BRDA:221,14,0,1
DA:222,7
DA:224,7
DA:225,7
BRDA:225,15,0,0
DA:227,7
BRDA:227,16,0,1
DA:228,1
DA:229,1
DA:230,1
DA:232,6
DA:233,6
DA:234,6
DA:237,6
FN:237,DeliveryEscrow._disburse
FNDA:6,DeliveryEscrow._disburse
DA:238,6
DA:239,6
BRDA:239,17,0,0
DA:240,0
DA:242,6
DA:247,0
FN:247,DeliveryEscrow.setFee
FNDA:0,DeliveryEscrow.setFee
DA:248,0
BRDA:248,18,0,-
DA:249,0
BRDA:249,19,0,-
DA:250,0
DA:251,0
DA:252,0
DA:255,1
FN:255,DeliveryEscrow.pause
FNDA:1,DeliveryEscrow.pause
DA:256,1
DA:259,0
FN:259,DeliveryEscrow.unpause
FNDA:0,DeliveryEscrow.unpause
DA:260,0
DA:264,0
FN:264,DeliveryEscrow.emergencyWithdraw
FNDA:0,DeliveryEscrow.emergencyWithdraw
DA:265,0
DA:268,0
FN:268,DeliveryEscrow._authorizeUpgrade
FNDA:0,DeliveryEscrow._authorizeUpgrade
FNF:18
FNH:14
LF:99
LH:81
BRF:20
BRH:8
end_of_record
```

## onchain-roles-2026-02-12.json

[Open the file](inputs/onchain-roles-2026-02-12.json) · JSON data, 10 KB

```
{
  "generatedBy": "scripts/roles-dump.ts (replays RoleGranted / RoleRevoked, then checks each with hasRole)",
  "generatedAt": "2026-02-12T21:05:40Z",
  "chainId": 8453,
  "blockNumber": 42070452,
  "proxy": "0xcd8bdCF91be1d686a2Ac55298eb89192bebAcfF4",
  "implementation": "0xF8964fad24C1FF9F1ee1eeeFdE9c27eeb4F11400",
  "implementationVersion": "2.2.0",
  "initializedVersion": 2,
  "paused": false,
  "usdc": {
    "token": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    "proxyBalance": "1846220.370000"
  },
  "openContracts": {
    "count": 41,
    "funded": "4912350.000000",
    "paid": "3066129.630000"
  },
  "roles": {
    "DEFAULT_ADMIN_ROLE": {
      "hash": "0x0000000000000000000000000000000000000000000000000000000000000000",
      "members": [
        {
          "account": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "grantedBlock": 19293491,
          "grantedAt": "2024-09-03T15:12:09Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x22fb84cb481b3406105675dc240a45ef05584a1d645af9aa0ced18146dbd24b0"
        },
        {
          "account": "0x028669492947120F517fb34Dd50759C51833cA84",
          "grantedBlock": 22579342,
          "grantedAt": "2024-11-18T16:40:31Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xdd8517b2997511e99e8f90f7b933e7a3b96f947e8702c1bb906744cef247f331"
        }
      ]
    },
    "UPGRADER_ROLE": {
      "hash": "0x189ab7a9244df0848122154315af71fe140f3db0fe014031783b0946b8c9d2e3",
      "members": [
        {
          "account": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "grantedBlock": 19293527,
          "grantedAt": "2024-09-03T15:13:21Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x53cedd38e1a4b0ee8319dda4d5292cf6283f0ff503869b79f9fdd2ea6c2a121f"
        }
      ]
    },
    "PAUSER_ROLE": {
      "hash": "0x65d7a28e3265b37a6474929f336521b332c1681b933f6cb9f3376673440d862a",
      "members": [
        {
          "account": "0x028669492947120F517fb34Dd50759C51833cA84",
          "grantedBlock": 22579360,
          "grantedAt": "2024-11-18T16:41:07Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x59a0458b6da9633fb055d2c16bc5e34898dbc7725ee6e57449f4e21fc195a650"
        },
        {
          "account": "0x341F3011DD5A300AFC40E5A60b628EC05e67aa7f",
          "grantedBlock": 39820954,
          "grantedAt": "2025-12-22T19:20:55Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xfc83970499a6f5ce6d1dbaaf711d1e96552fb3dd3f0ada8fa341ebee43edc324"
        }
      ]
    },
    "ATTESTOR_ROLE": {
      "hash": "0xa7e0cd0f2772b23ee4c329892293a6bd99d48c306b094d6d008c9a8bb8b731e4",
      "members": [
        {
          "account": "0x49FCf8D2cF0059f08AE0a01014c6450dE31C361C",
          "grantedBlock": 19293564,
          "grantedAt": "2024-09-03T15:14:35Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xe407a2f13a4bb428ea98859e9f43ad48be8f3fa636d5d55bc6ff55b9881d00d1"
        },
        {
          "account": "0x30684F36A0BA85dcAD383A0743Dd74680f389596",
          "grantedBlock": 22579393,
          "grantedAt": "2024-11-18T16:42:13Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x087c94dd2f2de5aac6af4359af342c989eb35cbcfe9973420c0ce29cfa4ecae4"
        }
      ]
    },
    "BUYER_ROLE": {
      "hash": "0xf8cd32ed93fc2f9fc78152a14807c9609af3d99c5fe4dc6b106a801aaddfe90e",
      "members": [
        {
          "account": "0xd4Da55DB51EC2a027811e2821bcF84D3A516Bfd2",
          "grantedBlock": 22580082,
          "grantedAt": "2024-11-18T17:05:11Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x264d62ec141a2ecd919e6d2efec50890689e09ba8298e5e56846ce8043413744"
        },
        {
          "account": "0xEf7fbc9c0D3E40236BB6e49aB8D21f6BBB3d991B",
          "grantedBlock": 22580082,
          "grantedAt": "2024-11-18T17:05:11Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x264d62ec141a2ecd919e6d2efec50890689e09ba8298e5e56846ce8043413744"
        },
        {
          "account": "0xED0a6b30e4F1A88B1357E5622A5a31B8201B3A75",
          "grantedBlock": 22580082,
          "grantedAt": "2024-11-18T17:05:11Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x264d62ec141a2ecd919e6d2efec50890689e09ba8298e5e56846ce8043413744"
        },
        {
          "account": "0x31aBDd0602F1306dc09f86953311a03D69b43327",
          "grantedBlock": 23268179,
          "grantedAt": "2024-12-04T15:21:45Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xceebe5882fc8e34af7f1a740ce959be8b0b0ff65f04be31d1c429ea023bb7c49"
        },
        {
          "account": "0x5ae9dc2Bb33dB96B6c016b655460924F33476A08",
          "grantedBlock": 25393628,
          "grantedAt": "2025-01-22T20:10:03Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xac25b226896c9cdec1f930b6939341e5b008f3ece83b5cf156af020533bad53f"
        },
        {
          "account": "0x3422f43D44d5Ce8261A81E8C1918483A8012Fd7C",
          "grantedBlock": 26251130,
          "grantedAt": "2025-02-11T16:33:27Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x37fc646e401ebedec4813a30d2ee1ba9c40fd234e8f305ab21409bacfac4f025"
        },
        {
          "account": "0x52Aaba57140904eB485dbAA86877609DDD7Fe0aE",
          "grantedBlock": 27241892,
          "grantedAt": "2025-03-06T14:58:51Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x4470049b66b92a0aa7babeb3590bb8709bcc8c885caffb0a373f9657308759af"
        },
        {
          "account": "0xb3454d830BD39101BEf276f1422f76d3F3355Cc6",
          "grantedBlock": 30446003,
          "grantedAt": "2025-05-19T19:02:33Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x76045a0e2d9fe9499fd6e24a28c90fec0dbf68a961d490a0214dc8290f74d60f"
        },
        {
          "account": "0xCFE8a7Ce6cE16F969B7669e0D16e49d2a44B682D",
          "grantedBlock": 31088080,
          "grantedAt": "2025-06-03T15:45:07Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x7d99866943351823b3dae3de3be877099f750152a33b3fc72e44d607d4e5fe97"
        },
        {
          "account": "0x2Fbe3DAa73794D9C73F5eF5A092aE5CB6bED1cC0",
          "grantedBlock": 32907346,
          "grantedAt": "2025-07-15T18:27:19Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xddcbe8b5385276583dd555c80d481772a4d06a7c8559235fa33e825d25fc8d7c"
        },
        {
          "account": "0x622F4E3038048B5D2e008ED58B98D91791A30d48",
          "grantedBlock": 34108684,
          "grantedAt": "2025-08-12T13:51:55Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xf6425b804618fb5a8ed02dea6b42a9e02415086611fd9bd680f00112cf9ba9a6"
        },
        {
          "account": "0xC8fDfc5110C31eF7AB1C68383bFAAb87976B1888",
          "grantedBlock": 34108717,
          "grantedAt": "2025-08-12T13:53:01Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xc094d8f78fe8044d102d0f7f9dcd273afae2f46dd93bb5556fa6ee2a6889b9ec"
        },
        {
          "account": "0x7480B92F6089147c05eAE8Ccd8332e3c0293C627",
          "grantedBlock": 34811126,
          "grantedAt": "2025-08-28T20:06:39Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x3400fa6b9434b7db1c0799a3e81c6bf404dd0e2950d21e499e67f5395bb838d2"
        },
        {
          "account": "0x28D523f8DA9453aa6fef909D3193419d8d4DC196",
          "grantedBlock": 35320784,
          "grantedAt": "2025-09-09T15:15:15Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x5f79d903ae4b97087edf723556ae437b2083f81ae07b3904497439b4525f2e66"
        },
        {
          "account": "0xEefe714976af786BDd0BBDf0BF0e352932a84940",
          "grantedBlock": 37526657,
          "grantedAt": "2025-10-30T16:44:21Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xad56be3c1146c9278e324ca1855dc2e632c56bf33d7b857021264c93855b1c67"
        },
        {
          "account": "0x9403418C9Eca19f2C068002Bd31A76D676119d1E",
          "grantedBlock": 38996841,
          "grantedAt": "2025-12-03T17:30:29Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0xbf9ea64a687bbd6801716b5bbcb8585c0e640fc1238a989785f42d8b4d4bb92a"
        },
        {
          "account": "0x4B2A5eDd1214c513C8de47F47116A3C0f3dD2401",
          "grantedBlock": 41368590,
          "grantedAt": "2026-01-27T15:08:47Z",
          "grantedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
          "tx": "0x4553d7d3aa8a547b7fbd9e0a631fa0f825832390fe32b51873e8318a86d834a5"
        }
      ]
    }
  },
  "revocations": [
    {
      "role": "PAUSER_ROLE",
      "account": "0x253987d018d15cF882F66C38dc084516795412c6",
      "revokedAt": "2025-12-22T19:22:17Z",
      "revokedBlock": 39820995,
      "revokedBy": "0x77C46026471461a9A09a30748E9677CB158cc08e",
      "tx": "0x0f781b2bb6f4d123b070ae3aa85316cb5a3844bc469248826f7d306b32f852ce"
    }
  ],
  "safe": {
    "address": "0x028669492947120F517fb34Dd50759C51833cA84",
    "version": "1.4.1",
    "threshold": 2,
    "owners": [
      "0x87ACA5fCEb672335963a4f8f25F404BbF717D8ee",
      "0x79eAb0A464886815361d3Ef0F7475c46C437D3C9",
      "0x5bC9AE5452F56CcceD09512B54D33F3804AE164c"
    ],
    "modules": [],
    "nonce": 7
  }
}
```

## release.yml

[Open the file](inputs/release.yml) · YAML, 2 KB

```
# .github/workflows/release.yml
# Deploys DeliveryEscrow to Base and moves the production proxy to it.
# Lint, tests, coverage and slither run in ci.yml on pull requests.
name: release

on:
  push:
    branches:
      - "release/**"

permissions:
  contents: read

env:
  RPC_URL: ${{ secrets.BASE_RPC_URL }}
  DEPLOYER_PRIVATE_KEY: ${{ secrets.DEPLOYER_PRIVATE_KEY }}
  BASESCAN_API_KEY: ${{ secrets.BASESCAN_API_KEY }}
  PROXY: "0xcd8bdCF91be1d686a2Ac55298eb89192bebAcfF4"
  FEE_RECIPIENT: "0xdb2A042a571209c31fCCD7D790e85f23C6aD7705"
  FEE_BPS: "25"

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          submodules: recursive

      - uses: foundry-rs/foundry-toolchain@v1

      - name: Build
        run: forge build --sizes

      - name: Deploy implementation
        run: |
          IMPL=$(forge create src/DeliveryEscrow.sol:DeliveryEscrow \
            --rpc-url "$RPC_URL" --private-key "$DEPLOYER_PRIVATE_KEY" \
            --broadcast --json | jq -r .deployedTo)
          echo "IMPL=$IMPL" >> "$GITHUB_ENV"

      - name: Upgrade proxy
        run: |
          cast send "$PROXY" "upgradeToAndCall(address,bytes)" "$IMPL" 0x \
            --rpc-url "$RPC_URL" --private-key "$DEPLOYER_PRIVATE_KEY"

      - name: Verify source on Basescan
        run: |
          forge verify-contract "$IMPL" src/DeliveryEscrow.sol:DeliveryEscrow \
            --chain base --etherscan-api-key "$BASESCAN_API_KEY" --watch

      - name: Initialize 2.3
        run: |
          cast send "$PROXY" "initializeV2_3(address,uint16)" "$FEE_RECIPIENT" "$FEE_BPS" \
            --rpc-url "$RPC_URL" --private-key "$DEPLOYER_PRIVATE_KEY"

      - name: Post to Slack
        if: always()
        uses: slackapi/slack-github-action@main
        with:
          webhook: ${{ secrets.SLACK_RELEASES_WEBHOOK }}
          webhook-type: incoming-webhook
          payload: |
            text: "DeliveryEscrow ${{ github.ref_name }}: ${{ job.status }}"
```
