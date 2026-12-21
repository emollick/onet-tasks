# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PayoutRelay.sol

[Open the file](inputs/PayoutRelay.sol) · SOL file, 2 KB

```
// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.24;

import {AccessControl} from "@openzeppelin/contracts/access/AccessControl.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {IMessageTransmitter} from "./interfaces/IMessageTransmitter.sol";

/// @title  PayoutRelay
/// @author Tallo Trade Settlement, contracts team (H. Cunningham)
/// @notice Destination side of a cross-chain payout. The source escrow burns USDC
///         through StemRouter; our relayer picks up the attestation and calls
///         deliver(), which mints here and forwards to the grower in one go.
/// @dev    Base only for now (domain 6). Polygon PoS is domain 7.
contract PayoutRelay is AccessControl {
    using SafeERC20 for IERC20;

    bytes32 public constant RELAYER_ROLE = keccak256("RELAYER_ROLE");

    IERC20 public immutable usdc;
    IMessageTransmitter public immutable transmitter;

    event PayoutDelivered(bytes32 indexed invoiceId, address indexed grower, uint256 amount);

    error ReceiveFailed(bytes32 invoiceId);

    constructor(IERC20 usdc_, IMessageTransmitter transmitter_, address admin) {
        usdc = usdc_;
        transmitter = transmitter_;
        _grantRole(DEFAULT_ADMIN_ROLE, admin);
    }

    function deliver(bytes32 invoiceId, address grower, bytes calldata message, bytes calldata attestation)
        external
        onlyRole(RELAYER_ROLE)
    {
        uint256 before = usdc.balanceOf(address(this));
        if (!transmitter.receiveMessage(message, attestation)) revert ReceiveFailed(invoiceId);
        uint256 minted = usdc.balanceOf(address(this)) - before;
        usdc.safeTransfer(grower, minted);
        emit PayoutDelivered(invoiceId, grower, minted);
    }
}
```

## README\_logs.txt

[Open the file](inputs/README_logs.txt) · text, 1 KB

```
polygon_logs.csv / base_logs.csv
Samir Carlson, 9 March 2026

What it is
  Our own contracts only: the StemEscrow proxy on each chain, plus PayoutRelay
  on Base. All importers are in here, not just Cutler Bay.
  Straight save of our eth_subscribe "logs" feed, one row per message, in the
  order the node sent them. The feed has been up since before go-live with no
  gaps. Stopped at Mon 9 March 04:00 UTC, which is midnight Sunday in Miami.

Columns
  seq               running number, per file
  received_at       when the message reached us, UTC
  block_number, block_timestamp (unix seconds), block_hash
  tx_hash, tx_index, log_index, address
  topic0..topic3, data    raw hex, not decoded
  removed           as sent by the node

Odds and ends
  - invoiceId is the invoice number in ASCII, right-padded with zeros to 32
    bytes. CBF- is Cutler Bay.
  - Addresses, topic hashes and the escrow balances I read at the head block
    are in deployments.json. Contract source is Hiroshi's .sol files.
  - grower_payout_profiles.csv is from onboarding. payout_chain_since says
    when the farm moved to its current chain.
  - Cutler Bay sometimes funds on Polygon for a farm that takes payment on
    Base. Those go through the router and come out of PayoutRelay.
  - Next dump will be the same layout, same file names, every Monday.
```

## RE\_weekly\_snapshot.eml

[Open the file](inputs/RE_weekly_snapshot.eml) · email, 139 KB

```
From: Linh Jenkins <linh.jenkins@cutlerbayfloral.com>
To: Ethan Kennedy <ethan.kennedy@tallosettlement.com>
Cc: Frank Espinoza <frank.espinoza@cutlerbayfloral.com>
Date: Tue, 03 Mar 2026 08:52:17 -0500
Subject: Re: Cutler Bay weekly snapshot, through 1 March

Morning Ethan,

Thanks. Good to see. I used the $8,264,060 paid-to-farms figure in the package
for our line renewal at the bank yesterday afternoon, and Harold has been
telling everyone about the 3.1 days.

Two things for next week's call. Frank still gets farms calling him about
invoices they say haven't landed, a couple from Tabacundo and one from the
Páramo Blanco people. I told him your page has them as paid. And can we
please get something better than a picture? I want to click on things.

Linh

Linh Jenkins
CFO, Cutler Bay Floral Imports


On Mon, Mar 2, 2026 at 9:14 AM Ethan Kennedy <ethan.kennedy@tallosettlement.com> wrote:

> Hi Linh,
>
> Snapshot attached, through last night. Highlights:
>
>   - $8,264,060 paid to farms since go-live
>   - 847 invoices paid
>   - last week's invoices paid in 3.1 days on average, the best week yet
>
> Coming down nicely after the Valentine's bump. Shout with any questions.
>
> Ethan

[Attachments: weekly_snapshot_2026-03-01.png]
```

## Schedule\_B\_Reporting.docx

[Open the file](inputs/Schedule_B_Reporting.docx) · Word document, 38 KB

#### Schedule B: Reporting

Between Tallo Trade Settlement, Inc., Miami, Florida (“Tallo”) and Cutler Bay Floral Imports, LLC, Miami, Florida (“Customer”). This Schedule forms part of the Services Agreement and uses its defined terms.

##### B1. What Tallo reports

1.  Tallo will give Customer a settlement report at least once in each Reporting Week, covering all Invoices from the Go-Live Date (1 December 2025).

2.  The report will cover: amounts Paid to Growers by Reporting Week; amounts In Escrow and their age; Days to Pay and the 7-Day Rate; and quality Credits by Grower.

3.  The report must be readable by Customer’s staff without a Tallo account.

##### B2. Definitions used in reports

| Term           | Meaning                                                                                                                                                                                                                                    |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Reporting Week | Monday 00:00 to Sunday 24:00, Miami local time. An Invoice belongs to the week in which it was opened.                                                                                                                                     |
| Invoice Amount | The face amount of the Invoice when opened, in USDC. One USDC is reported as one US dollar.                                                                                                                                                |
| Paid           | USDC credited to the Grower’s payout wallet, after Credits and the Tallo fee. Paid amounts are reported in the week they are credited.                                                                                                     |
| Days to Pay    | Time elapsed from the block in which the Invoice was opened to the block in which the Grower was Paid, in 24-hour days. Reported as an average or a median, by week opened.                                                                |
| 7-Day Rate     | The share of Invoices opened in a week that were Paid within 7 × 24 hours of opening. Refunded Invoices are left out. The service target is 80%.                                                                                           |
| In Escrow      | Invoice Amount of Invoices that have been Funded and neither released nor refunded. Age runs from the Funded block.                                                                                                                        |
| Credit         | A quality credit agreed at inspection and recorded against an Invoice. A Grower’s credit rate is the number of its released Invoices carrying a Credit, divided by the number of its released Invoices. Dollar rates may be shown as well. |
| Tallo fee      | 35 basis points of the Invoice Amount less any Credit. Network fees are paid by Tallo and are not reported.                                                                                                                                |

##### B3. Confidentiality

B3.1 Information about a Grower, including prices, volumes, Credits, payment timing and payout details, is confidential to Customer and that Grower.

B3.2 Information about any other Tallo customer is confidential to that customer.

##### B4. Contacts

Tallo: Ethan Kennedy, Chief Operating Officer. Customer: Linh Jenkins, Chief Financial Officer; Frank Espinoza, Grower Relations.

Signed for Tallo: E. Kennedy, 18 Nov 2025 Signed for Customer: L. Jenkins, 20 Nov 2025

## StemEscrow\_v1.sol

[Open the file](inputs/StemEscrow_v1.sol) · SOL file, 7 KB

```
// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.24;

import {Initializable} from "@openzeppelin/contracts-upgradeable/proxy/utils/Initializable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {IStemRouter} from "./interfaces/IStemRouter.sol";

/// @title  StemEscrow
/// @author Tallo Trade Settlement, contracts team (H. Cunningham)
/// @notice Holds an importer's USDC against a flower invoice from the time the
///         importer funds it until the importer signs off on the inspection.
/// @dev    Shared by all importers. One proxy per chain. Amounts are USDC base units.
contract StemEscrow is Initializable, UUPSUpgradeable, AccessControlUpgradeable, PausableUpgradeable {
    using SafeERC20 for IERC20;

    bytes32 public constant RELAYER_ROLE = keccak256("RELAYER_ROLE");
    bytes32 public constant UPGRADER_ROLE = keccak256("UPGRADER_ROLE");
    uint256 public constant FEE_BPS = 35;
    uint256 public constant MAX_BATCH = 20;

    enum Status { None, Opened, Funded, Released, Refunded }

    enum CreditReason { Unspecified, Botrytis, TemperatureDamage, ShortCount, WrongVariety }

    struct Invoice {
        address importer;
        address grower;
        uint256 amount;       // invoice face
        uint256 credited;     // quality credit agreed at inspection
        uint32  payoutDomain; // domain the grower takes payment on
        Status  status;
    }

    IERC20 public usdc;
    IStemRouter public router;
    address public treasury;
    uint32 public localDomain;
    mapping(bytes32 => Invoice) public invoices;

    event InvoiceOpened(bytes32 indexed invoiceId, address indexed importer, address indexed grower, uint256 amount);
    event Funded(bytes32 indexed invoiceId, address indexed importer, uint256 amount);
    event CreditApplied(bytes32 indexed invoiceId, uint256 amount, uint8 reason);
    event Released(bytes32 indexed invoiceId, address indexed grower, uint256 amount, uint256 fee);
    event PayoutRouted(bytes32 indexed invoiceId, uint32 indexed destinationDomain, uint256 amount);
    event Refunded(bytes32 indexed invoiceId, address indexed importer, uint256 amount);

    error BadStatus(bytes32 invoiceId, Status status);
    error BatchTooLarge(uint256 size);
    error CreditTooLarge(bytes32 invoiceId);

    /// @custom:oz-upgrades-unsafe-allow constructor
    constructor() { _disableInitializers(); }

    function initialize(IERC20 usdc_, IStemRouter router_, address treasury_, uint32 localDomain_, address admin)
        external
        initializer
    {
        __AccessControl_init();
        __Pausable_init();
        __UUPSUpgradeable_init();
        usdc = usdc_;
        router = router_;
        treasury = treasury_;
        localDomain = localDomain_;
        _grantRole(DEFAULT_ADMIN_ROLE, admin);
        _grantRole(UPGRADER_ROLE, admin);
    }

    // --------------------------------------------------------------------- //
    //  Importer side                                                         //
    // --------------------------------------------------------------------- //

    function openInvoice(bytes32 invoiceId, address importer, address grower, uint256 amount, uint32 payoutDomain)
        external
        whenNotPaused
        onlyRole(RELAYER_ROLE)
    {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.None) revert BadStatus(invoiceId, inv.status);
        inv.importer = importer;
        inv.grower = grower;
        inv.amount = amount;
        inv.payoutDomain = payoutDomain;
        inv.status = Status.Opened;
        emit InvoiceOpened(invoiceId, importer, grower, amount);
    }

    function fundBatch(bytes32[] calldata ids) external whenNotPaused onlyRole(RELAYER_ROLE) {
        if (ids.length > MAX_BATCH) revert BatchTooLarge(ids.length);
        for (uint256 i; i < ids.length; ++i) {
            Invoice storage inv = invoices[ids[i]];
            if (inv.status != Status.Opened) revert BadStatus(ids[i], inv.status);
            inv.status = Status.Funded;
            usdc.safeTransferFrom(inv.importer, address(this), inv.amount);
            emit Funded(ids[i], inv.importer, inv.amount);
        }
    }

    function applyCredit(bytes32 invoiceId, uint256 amount, CreditReason reason) external onlyRole(RELAYER_ROLE) {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.Funded) revert BadStatus(invoiceId, inv.status);
        if (amount == 0 || amount >= inv.amount) revert CreditTooLarge(invoiceId);
        inv.credited = amount;
        emit CreditApplied(invoiceId, amount, uint8(reason));
    }

    function refund(bytes32 invoiceId) external onlyRole(RELAYER_ROLE) {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.Funded) revert BadStatus(invoiceId, inv.status);
        inv.status = Status.Refunded;
        usdc.safeTransfer(inv.importer, inv.amount);
        emit Refunded(invoiceId, inv.importer, inv.amount);
    }

    // --------------------------------------------------------------------- //
    //  Release                                                               //
    // --------------------------------------------------------------------- //

    function releaseBatch(bytes32[] calldata ids) external whenNotPaused onlyRole(RELAYER_ROLE) {
        if (ids.length > MAX_BATCH) revert BatchTooLarge(ids.length);
        for (uint256 i; i < ids.length; ++i) {
            _release(ids[i]);
        }
    }

    function _release(bytes32 invoiceId) internal {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.Funded) revert BadStatus(invoiceId, inv.status);
        inv.status = Status.Released;

        uint256 payable_ = inv.amount - inv.credited;
        uint256 fee = (payable_ * FEE_BPS) / 10_000;

        if (inv.credited != 0) usdc.safeTransfer(inv.importer, inv.credited);
        usdc.safeTransfer(treasury, fee);
        emit Released(invoiceId, inv.grower, inv.amount, fee);

        _payout(invoiceId, inv, payable_ - fee);
    }

    function _payout(bytes32 invoiceId, Invoice storage inv, uint256 value) internal {
        if (inv.payoutDomain == localDomain) {
            usdc.safeTransfer(inv.grower, value);
        } else {
            // burns here; PayoutRelay on the destination chain receives the mint
            usdc.forceApprove(address(router), value);
            router.burnAndRoute(invoiceId, inv.payoutDomain, inv.grower, value);
            emit PayoutRouted(invoiceId, inv.payoutDomain, value);
        }
    }

    function pause() external onlyRole(RELAYER_ROLE) { _pause(); }

    function unpause() external onlyRole(RELAYER_ROLE) { _unpause(); }

    function _authorizeUpgrade(address) internal override onlyRole(UPGRADER_ROLE) {}
}
```

## StemEscrow\_v2.sol

[Open the file](inputs/StemEscrow_v2.sol) · SOL file, 7 KB

```
// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.24;

import {Initializable} from "@openzeppelin/contracts-upgradeable/proxy/utils/Initializable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {IStemRouter} from "./interfaces/IStemRouter.sol";

/// @title  StemEscrow
/// @author Tallo Trade Settlement, contracts team (H. Cunningham)
/// @notice Holds an importer's USDC against a flower invoice from the time the
///         importer funds it until the importer signs off on the inspection.
/// @dev    Shared by all importers. One proxy per chain. Amounts are USDC base units.
///
///         v2
///          - MAX_BATCH 20 -> 25
///          - settlement arithmetic pulled out into _split() so the router team can reuse it
///          - unpause() now needs admin
///          - no storage layout change, event topics unchanged
contract StemEscrow is Initializable, UUPSUpgradeable, AccessControlUpgradeable, PausableUpgradeable {
    using SafeERC20 for IERC20;

    bytes32 public constant RELAYER_ROLE = keccak256("RELAYER_ROLE");
    bytes32 public constant UPGRADER_ROLE = keccak256("UPGRADER_ROLE");
    uint256 public constant FEE_BPS = 35;
    uint256 public constant MAX_BATCH = 25;

    enum Status { None, Opened, Funded, Released, Refunded }

    enum CreditReason { Unspecified, Botrytis, TemperatureDamage, ShortCount, WrongVariety }

    struct Invoice {
        address importer;
        address grower;
        uint256 amount;       // invoice face
        uint256 credited;     // quality credit agreed at inspection
        uint32  payoutDomain; // domain the grower takes payment on
        Status  status;
    }

    IERC20 public usdc;
    IStemRouter public router;
    address public treasury;
    uint32 public localDomain;
    mapping(bytes32 => Invoice) public invoices;

    event InvoiceOpened(bytes32 indexed invoiceId, address indexed importer, address indexed grower, uint256 amount);
    event Funded(bytes32 indexed invoiceId, address indexed importer, uint256 amount);
    event CreditApplied(bytes32 indexed invoiceId, uint256 amount, uint8 reason);
    event Released(bytes32 indexed invoiceId, address indexed grower, uint256 amount, uint256 fee);
    event PayoutRouted(bytes32 indexed invoiceId, uint32 indexed destinationDomain, uint256 amount);
    event Refunded(bytes32 indexed invoiceId, address indexed importer, uint256 amount);

    error BadStatus(bytes32 invoiceId, Status status);
    error BatchTooLarge(uint256 size);
    error CreditTooLarge(bytes32 invoiceId);

    /// @custom:oz-upgrades-unsafe-allow constructor
    constructor() { _disableInitializers(); }

    function initialize(IERC20 usdc_, IStemRouter router_, address treasury_, uint32 localDomain_, address admin)
        external
        initializer
    {
        __AccessControl_init();
        __Pausable_init();
        __UUPSUpgradeable_init();
        usdc = usdc_;
        router = router_;
        treasury = treasury_;
        localDomain = localDomain_;
        _grantRole(DEFAULT_ADMIN_ROLE, admin);
        _grantRole(UPGRADER_ROLE, admin);
    }

    // --------------------------------------------------------------------- //
    //  Importer side                                                         //
    // --------------------------------------------------------------------- //

    function openInvoice(bytes32 invoiceId, address importer, address grower, uint256 amount, uint32 payoutDomain)
        external
        whenNotPaused
        onlyRole(RELAYER_ROLE)
    {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.None) revert BadStatus(invoiceId, inv.status);
        inv.importer = importer;
        inv.grower = grower;
        inv.amount = amount;
        inv.payoutDomain = payoutDomain;
        inv.status = Status.Opened;
        emit InvoiceOpened(invoiceId, importer, grower, amount);
    }

    function fundBatch(bytes32[] calldata ids) external whenNotPaused onlyRole(RELAYER_ROLE) {
        if (ids.length > MAX_BATCH) revert BatchTooLarge(ids.length);
        for (uint256 i; i < ids.length; ++i) {
            Invoice storage inv = invoices[ids[i]];
            if (inv.status != Status.Opened) revert BadStatus(ids[i], inv.status);
            inv.status = Status.Funded;
            usdc.safeTransferFrom(inv.importer, address(this), inv.amount);
            emit Funded(ids[i], inv.importer, inv.amount);
        }
    }

    function applyCredit(bytes32 invoiceId, uint256 amount, CreditReason reason) external onlyRole(RELAYER_ROLE) {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.Funded) revert BadStatus(invoiceId, inv.status);
        if (amount == 0 || amount >= inv.amount) revert CreditTooLarge(invoiceId);
        inv.credited = amount;
        emit CreditApplied(invoiceId, amount, uint8(reason));
    }

    function refund(bytes32 invoiceId) external onlyRole(RELAYER_ROLE) {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.Funded) revert BadStatus(invoiceId, inv.status);
        inv.status = Status.Refunded;
        usdc.safeTransfer(inv.importer, inv.amount);
        emit Refunded(invoiceId, inv.importer, inv.amount);
    }

    // --------------------------------------------------------------------- //
    //  Release                                                               //
    // --------------------------------------------------------------------- //

    function releaseBatch(bytes32[] calldata ids) external whenNotPaused onlyRole(RELAYER_ROLE) {
        if (ids.length > MAX_BATCH) revert BatchTooLarge(ids.length);
        for (uint256 i; i < ids.length; ++i) {
            _release(ids[i]);
        }
    }

    function _release(bytes32 invoiceId) internal {
        Invoice storage inv = invoices[invoiceId];
        if (inv.status != Status.Funded) revert BadStatus(invoiceId, inv.status);
        inv.status = Status.Released;

        (uint256 amount, uint256 fee) = _split(inv);

        if (inv.credited != 0) usdc.safeTransfer(inv.importer, inv.credited);
        usdc.safeTransfer(treasury, fee);
        emit Released(invoiceId, inv.grower, amount, fee);

        _payout(invoiceId, inv, amount);
    }

    function _split(Invoice storage inv) internal view returns (uint256 amount, uint256 fee) {
        uint256 base = inv.amount - inv.credited;
        fee = (base * FEE_BPS) / 10_000;
        amount = base - fee;
    }

    function _payout(bytes32 invoiceId, Invoice storage inv, uint256 value) internal {
        if (inv.payoutDomain == localDomain) {
            usdc.safeTransfer(inv.grower, value);
        } else {
            // burns here; PayoutRelay on the destination chain receives the mint
            usdc.forceApprove(address(router), value);
            router.burnAndRoute(invoiceId, inv.payoutDomain, inv.grower, value);
            emit PayoutRouted(invoiceId, inv.payoutDomain, value);
        }
    }

    function pause() external onlyRole(RELAYER_ROLE) { _pause(); }

    function unpause() external onlyRole(DEFAULT_ADMIN_ROLE) { _unpause(); }

    function _authorizeUpgrade(address) internal override onlyRole(UPGRADER_ROLE) {}
}
```

## base\_logs.csv

[Open the file](inputs/base_logs.csv) · CSV table, 310 KB

| seq | received\_at | block\_number | block\_timestamp | block\_hash | tx\_hash | tx\_index | log\_index | address | topic0 | topic1 | topic2 | topic3 | data | removed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-01-09T15:52:01.730Z | 40592287 | 1767973921 | 0x8f41602488173a6f9fe6e2c3751b3f4d43714d5d74cf8e40ad95c111c30b07b8 | 0x159a9b4f4b727abbb40d8efa4da73b4be186a9f010efabf29426c26e1f2a35d4 | 123 | 173 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xbc7cd75a20ee27fd9adebab32041f755214dbc6bffa90cc0225b39da2e5c2d3b | 0x000000000000000000000000431dd1724d51e05d5d55eef17fe20e9b919bc381 |   |   | 0x | false |
| 2 | 2026-01-13T12:14:17.106Z | 40758554 | 1768306455 | 0xd73b16fdd0f1a77d65556da8ec87389b2d2f5dd5a581b710fba1f0c347ff5b60 | 0xcc732d7f40b6809ca3de4da467ac1b944154480b954e8de6aea4eb18fcd582ed | 175 | 310 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303037340000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x00000000000000000000000000000000000000000000000000000001bd962120 | false |
| 3 | 2026-01-13T15:42:07.151Z | 40764789 | 1768318925 | 0x168564e345355675dd8330033b0129b08e8afb52454b7bb0e7da9f34af862a23 | 0x8e5e3e87132894caf2861478a66e156615c2524bdc63d0282623f4e9207152fb | 42 | 43 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303037390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x0000000000000000000000001c2249b1071f3eea6b91228e945c0a9f76638d65 | 0x0000000000000000000000000000000000000000000000000000000569527c90 | false |
| 4 | 2026-01-13T15:46:09.787Z | 40764911 | 1768319169 | 0x1a771792950206e2f47b15f4750df44d0277b18c79f38f2d28935e3e8178b1ef | 0x36b3ce4d1a72e9a3f1c3081f6ff77d9566145fe4c4d41208d9909f8b16f005b0 | 72 | 419 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303038300000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x00000000000000000000000000000000000000000000000000000003107bca10 | false |
| 5 | 2026-01-13T15:46:09.787Z | 40764911 | 1768319169 | 0x1a771792950206e2f47b15f4750df44d0277b18c79f38f2d28935e3e8178b1ef | 0x36b3ce4d1a72e9a3f1c3081f6ff77d9566145fe4c4d41208d9909f8b16f005b0 | 72 | 420 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303038310000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x000000000000000000000000000000000000000000000000000000029b9de1b0 | false |
| 6 | 2026-01-13T16:32:34.140Z | 40766303 | 1768321953 | 0xe67070ca72e3d43e7a124c9129f6a2478f377cc26cd4b0b99d63b0b519d40400 | 0x317299f1bfd9e5378b28164abea8e897871ac4192d8540aff6c594093f20ed8c | 122 | 134 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303038330000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000065f1f7f0d5010d6673a676aff3f8eeef1742eec | 0x0000000000000000000000000000000000000000000000000000000269227340 | false |
| 7 | 2026-01-13T20:10:06.513Z | 40772829 | 1768335005 | 0xd32832128413c154cc2543fcce32999370a2e1bb188bacda14273add40d9f5b3 | 0x3c2bf519698e3caf096463f3c253b7a405540d123c804eb1064b615eb534397d | 174 | 268 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303037340000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000001bd962120 | false |
| 8 | 2026-01-14T12:47:37.081Z | 40802754 | 1768394855 | 0x6de71026f21571c014120950e362e7d1cb33658c62ad45fd902f380cf7a53814 | 0x94209235de815afe05e9ebfecb4303a405916d6df6626075fbd2059185e1b38f | 11 | 229 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303038390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x000000000000000000000000000000000000000000000000000000035abba9b0 | false |
| 9 | 2026-01-14T14:41:08.329Z | 40806160 | 1768401667 | 0xc356462757365e630cc34dc0425a9f5ee0ccba915b436b4bec73bffa9be815c5 | 0x1da567e5b8268ddadd94028c7eba4488eb46bc637acd783c0acfb17fb6d60b94 | 7 | 132 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303038330000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x0000000000000000000000000000000000000000000000000000000269227340 | false |
| 10 | 2026-01-14T14:41:08.329Z | 40806160 | 1768401667 | 0xc356462757365e630cc34dc0425a9f5ee0ccba915b436b4bec73bffa9be815c5 | 0x1da567e5b8268ddadd94028c7eba4488eb46bc637acd783c0acfb17fb6d60b94 | 7 | 134 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303037390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x0000000000000000000000000000000000000000000000000000000569527c90 | false |
| 11 | 2026-01-14T14:41:08.329Z | 40806160 | 1768401667 | 0xc356462757365e630cc34dc0425a9f5ee0ccba915b436b4bec73bffa9be815c5 | 0x1da567e5b8268ddadd94028c7eba4488eb46bc637acd783c0acfb17fb6d60b94 | 7 | 136 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303038310000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x000000000000000000000000000000000000000000000000000000029b9de1b0 | false |
| 12 | 2026-01-14T14:41:08.329Z | 40806160 | 1768401667 | 0xc356462757365e630cc34dc0425a9f5ee0ccba915b436b4bec73bffa9be815c5 | 0x1da567e5b8268ddadd94028c7eba4488eb46bc637acd783c0acfb17fb6d60b94 | 7 | 138 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303038300000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000003107bca10 | false |
| 13 | 2026-01-14T15:56:04.255Z | 40808408 | 1768406163 | 0x0cb01340faf6ceed471c7382e32631f25d6e8cb543ef44418322e27d59de1dfe | 0xe261d209d3ea2f7c4794efe7b5d0890ed86a1fbd916409003459c87a4bde6ee4 | 165 | 624 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303039370000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x0000000000000000000000000b6d21ca400d4c917b0eba7326cc3e4359c5a330 | 0x000000000000000000000000000000000000000000000000000000028b9173e0 | false |
| 14 | 2026-01-15T00:27:04.590Z | 40823738 | 1768436823 | 0xcd784216d1f49db6e25fecc97351289b19c99b5c987016aada554f87d01620d4 | 0x4ba8d8d70cf0e2b67a30f8f4ce42b9d03137dfbc3888ca2050fdc2521271feb1 | 125 | 762 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x5054522d30303034313400000000000000000000000000000000000000000000 | 0x00000000000000000000000073ce349c30afbc5ccd84bf25b25bfe0d84dcc50f | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x00000000000000000000000000000000000000000000000000000001aaa8b370 | false |
| 15 | 2026-01-15T02:36:14.647Z | 40827613 | 1768444573 | 0x7a1b60702d1a77d8b925851c50d1f327dd7ab3109b8b554ee9acd6c52ff69965 | 0x59723e798febab975d3d7999bbb024fa649a1de745b34b02d8fe6d3acd6b88c6 | 130 | 504 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303130310000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x0000000000000000000000001c2249b1071f3eea6b91228e945c0a9f76638d65 | 0x000000000000000000000000000000000000000000000000000000026cf54d30 | false |
| 16 | 2026-01-15T14:40:40.590Z | 40849346 | 1768488039 | 0x99b8b0e714c3ed794374d36e764e88c144c055c0f447e3bd73da7c60e5269700 | 0x0136673c6dcf4ef05cfa82c520238ae2ee232e9e799ab280c8646eb231d1cdcd | 66 | 750 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303039370000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x000000000000000000000000000000000000000000000000000000028b9173e0 | false |
| 17 | 2026-01-15T20:10:14.409Z | 40859233 | 1768507813 | 0xab0a55e70b47b7d4af07d717877cb22b81eb88306ae94c2996466635bc13a3eb | 0xc3eb13686b787c63a1dfff1c22c70bab2586a0df61ab0ffc4ca5f3f7b7ca1d6b | 48 | 211 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303038390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x000000000000000000000000000000000000000000000000000000035abba9b0 | false |
| 18 | 2026-01-15T20:10:14.409Z | 40859233 | 1768507813 | 0xab0a55e70b47b7d4af07d717877cb22b81eb88306ae94c2996466635bc13a3eb | 0xc3eb13686b787c63a1dfff1c22c70bab2586a0df61ab0ffc4ca5f3f7b7ca1d6b | 48 | 213 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x5054522d30303034313400000000000000000000000000000000000000000000 | 0x00000000000000000000000073ce349c30afbc5ccd84bf25b25bfe0d84dcc50f |   | 0x00000000000000000000000000000000000000000000000000000001aaa8b370 | false |
| 19 | 2026-01-15T21:20:45.817Z | 40861349 | 1768512045 | 0x537a81f3ba312a117d29e5a180d063978c3fdba870bd05cb5502a2f0ea700409 | 0x1080b75601c69940b31ea0fe2ebc89d247a2749ded0ec61d5502536b4266f5cd | 43 | 600 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xbaa21fb6000fbb6d014fac9cd1b0726799e6f352a967157a59f4b2da8ef32211 | 0x4342462d32362d30303038310000000000000000000000000000000000000000 | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 |   | 0x000000000000000000000000000000000000000000000000000000029b9de1b00000000000000000000000000000000000000000000000000000000002562f41 | false |
| 20 | 2026-01-16T00:05:10.295Z | 40866281 | 1768521909 | 0x1cdf695e43e5a8b27b6180fd3ee7bd20678460b867b1bd9c8c21a920dc35d246 | 0xcfae838534b375175db5278412c52e5b2b67f180d1f060e38c9a51cec41a8b02 | 136 | 458 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303130390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000065f1f7f0d5010d6673a676aff3f8eeef1742eec | 0x0000000000000000000000000000000000000000000000000000000188421740 | false |
| 21 | 2026-01-16T12:10:15.792Z | 40888034 | 1768565415 | 0x052783036709440ab73555a9cef9071b253c18cf57b2d1bac9b09197119e8f35 | 0xf2a6a7037d87db68241b2e5eb85fbd94c27fff9406f183c3483c5ba034c07999 | 49 | 384 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303131370000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x0000000000000000000000000b6d21ca400d4c917b0eba7326cc3e4359c5a330 | 0x00000000000000000000000000000000000000000000000000000000d03f2840 | false |
| 22 | 2026-01-16T13:34:28.834Z | 40890560 | 1768570467 | 0x26bd47d5c5ed62f0d4286f65e48105f72c920756c05ee7546e030651aad7029c | 0x67ec70b7461a403ad9c89bf805072ed3ecd4c66fd55764e73df7b97468baa762 | 174 | 760 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303131380000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x00000000000000000000000000000000000000000000000000000005bcdf7e80 | false |
| 23 | 2026-01-16T13:34:28.834Z | 40890560 | 1768570467 | 0x26bd47d5c5ed62f0d4286f65e48105f72c920756c05ee7546e030651aad7029c | 0x67ec70b7461a403ad9c89bf805072ed3ecd4c66fd55764e73df7b97468baa762 | 174 | 761 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303131390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x00000000000000000000000000000000000000000000000000000001099dbde0 | false |
| 24 | 2026-01-16T14:40:07.830Z | 40892530 | 1768574407 | 0x4d9578c47fb96b7854f07bda7732e2fad44393e811299e65b8171823f85d07a3 | 0xcbbc8bcfc5c97cfb86cf74f8274539ae14c0e08cd535a4fd9f6a9f2f9af9728b | 141 | 75 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303130390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x0000000000000000000000000000000000000000000000000000000188421740 | false |
| 25 | 2026-01-16T14:40:07.830Z | 40892530 | 1768574407 | 0x4d9578c47fb96b7854f07bda7732e2fad44393e811299e65b8171823f85d07a3 | 0xcbbc8bcfc5c97cfb86cf74f8274539ae14c0e08cd535a4fd9f6a9f2f9af9728b | 141 | 77 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303130310000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x000000000000000000000000000000000000000000000000000000026cf54d30 | false |
| 26 | 2026-01-16T16:24:04.368Z | 40895648 | 1768580643 | 0x00a58680b313bc8d8771554f2f822787bb43c06538277f1b0c89df766e217194 | 0x3bcf9b7f197e8e9d9eddcafc7e4cd57fea2439e32eb17822d56e7ef827e98326 | 122 | 594 | 0x35e77f0d65196245d5561945140cf01003f23ad0 | 0x4e13cddbde3166045b9279aa7c086088562ecc2b64d87797cd9d77553ed8619f | 0x4342462d32362d30303037350000000000000000000000000000000000000000 | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 |   | 0x000000000000000000000000000000000000000000000000000000022344e196 | false |
| 27 | 2026-01-16T20:10:55.030Z | 40902453 | 1768594253 | 0x9210329b74e98a348da6f105b711a8fe12a767dbb9730e1162f6309b5474667a | 0xab163442bd241205c0212da9d782ac8fe11059205ced169b6ed0f789349b8871 | 165 | 782 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303131380000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000005bcdf7e80 | false |
| 28 | 2026-01-16T20:10:55.030Z | 40902453 | 1768594253 | 0x9210329b74e98a348da6f105b711a8fe12a767dbb9730e1162f6309b5474667a | 0xab163442bd241205c0212da9d782ac8fe11059205ced169b6ed0f789349b8871 | 165 | 784 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303131370000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000000d03f2840 | false |
| 29 | 2026-01-16T21:43:33.993Z | 40905233 | 1768599813 | 0xca5af220a6fc0e8423962eb2386a108535c24e5f943f8c57cbf1bd9d7d5b71e7 | 0x776a3a08983d9e90ee68f1f90aba2ac11d9bdb568240cf2c4ed3825bab078e37 | 76 | 229 | 0x35e77f0d65196245d5561945140cf01003f23ad0 | 0x4e13cddbde3166045b9279aa7c086088562ecc2b64d87797cd9d77553ed8619f | 0x4342462d32362d30303039330000000000000000000000000000000000000000 | 0x0000000000000000000000000b6d21ca400d4c917b0eba7326cc3e4359c5a330 |   | 0x00000000000000000000000000000000000000000000000000000000f6952616 | false |
| 30 | 2026-01-17T02:08:52.295Z | 40913192 | 1768615731 | 0x89284008db4cfc83af6ee51f7cd9263a155596a7f57597d5f5d3fe791bd19b34 | 0x018b79733e21f50d8adacddfe42e1eeea32ab983ad0d405684990982b1cee254 | 127 | 656 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32362d30303132340000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x00000000000000000000000000000000000000000000000000000000877f0ad0 | false |
| 31 | 2026-01-19T14:40:16.806Z | 41022134 | 1768833615 | 0x6c4a330356d1e3aefbf81651267bd57afa9b35419532f2e65ade52dd34d41397 | 0x23d90527581dd53c0baa9d9c95a6f989727cba1b51277037b3e2429701e325fb | 124 | 325 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303131390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000001099dbde0 | false |
| 32 | 2026-01-19T14:40:16.806Z | 41022134 | 1768833615 | 0x6c4a330356d1e3aefbf81651267bd57afa9b35419532f2e65ade52dd34d41397 | 0x23d90527581dd53c0baa9d9c95a6f989727cba1b51277037b3e2429701e325fb | 124 | 327 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32362d30303132340000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000000877f0ad0 | false |
| 33 | 2026-01-19T16:05:29.103Z | 41024690 | 1768838727 | 0x2c91b21b658791a8e864eff71ede5ecc7bb0994bc256754bef62b0096b03bcf0 | 0x21a2eeff5682d7acdb8b0804f40404658bf8102a17a6daa246b2f766260326aa | 62 | 244 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xbaa21fb6000fbb6d014fac9cd1b0726799e6f352a967157a59f4b2da8ef32211 | 0x4342462d32362d30303038330000000000000000000000000000000000000000 | 0x000000000000000000000000065f1f7f0d5010d6673a676aff3f8eeef1742eec |   | 0x0000000000000000000000000000000000000000000000000000000269227340000000000000000000000000000000000000000000000000000000000228f3dc | false |
| 34 | 2026-01-19T16:05:29.103Z | 41024690 | 1768838727 | 0x2c91b21b658791a8e864eff71ede5ecc7bb0994bc256754bef62b0096b03bcf0 | 0x21a2eeff5682d7acdb8b0804f40404658bf8102a17a6daa246b2f766260326aa | 62 | 246 | 0x2e5a04ae179489838f33abb1261915be0631a0aa | 0xbaa21fb6000fbb6d014fac9cd1b0726799e6f352a967157a59f4b2da8ef32211 | 0x4342462d32362d30303131380000000000000000000000000000000000000000 | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 |   | 0x00000000000000000000000000000000000000000000000000000005bcdf7e800000000000000000000000000000000000000000000000000000000005241c38 | false |

… (the rest is in the original file)

## cutlerbay\_invoice\_register.xlsx

[Open the file](inputs/cutlerbay_invoice_register.xlsx) · Excel workbook, 78 KB

**Sheet: Invoices**

| Cutler Bay Floral Imports, farm invoice register |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Arrivals 1 Dec 2025 to 8 Mar 2026, exported 9 Mar 2026 (F. Espinoza) |   |   |   |   |   |   |   |   |   |   |   |
| Invoice no. | PO | Arrived MIA | Farm code | Farm | AWB | Cooler | Product | Boxes | Stems | Invoice USD | Buyer |
| CBF-25-04108 | PO-88121 | 2025-12-01 | G10 | Flores El Retiro Norte | 406-87835285 | MIA-1 | Pompon | 29 | 7275 | 3318.1 | FE |
| CBF-25-04109 | PO-88122 | 2025-12-01 | G10 | Flores El Retiro Norte | 145-51858914 | MIA-1 | Pompon | 123 | 36775 | 15894.9 | MR |
| CBF-25-04110 | PO-88123 | 2025-12-01 | G01 | Flores Altos de Subachoque | 985-53114320 | MIA-1 | Spray rose | 72 | 21600 | 8365.7 | FE |
| CBF-25-04111 | PO-88123 | 2025-12-01 | G01 | Flores Altos de Subachoque | 985-53114320 | MIA-1 | Spray rose | 78 | 19425 | 8036.35 | MR |
| CBF-25-04112 | PO-88125 | 2025-12-01 | G05 | Claveles del Tequendama | 729-22462285 | MIA-1 | Mini carnation | 55 | 22100 | 7507.55 | MR |
| CBF-25-04113 | PO-88125 | 2025-12-01 | G06 | Hacienda San Telmo Flowers | 729-74846214 | MIA-1 | Hypericum | 31 | 12525 | 3816.45 | MR |
| CBF-25-04114 | PO-88126 | 2025-12-03 | G13 | Jardines de Nemocón | 406-55260833 | DOR-2 | Stock | 89 | 22175 | 5996.35 | MR |
| CBF-25-04115 | PO-88127 | 2025-12-03 | G01 | Flores Altos de Subachoque | 145-17459971 | MIA-1 | Standard rose | 48 | 14325 | 7309.35 | MR |
| CBF-25-04116 | PO-88128 | 2025-12-03 | G05 | Claveles del Tequendama | 729-61027083 | DOR-2 | Mini carnation | 93 | 27775 | 9674.2 | MR |
| CBF-25-04117 | PO-88129 | 2025-12-03 | G01 | Flores Altos de Subachoque | 729-26952752 | MIA-1 | Spray rose | 51 | 15250 | 7705.65 | FE |
| CBF-25-04118 | PO-88130 | 2025-12-03 | G08 | Agrícola Piedra Lisa | 145-62894731 | MIA-1 | Statice | 172 | 68725 | 18925.2 | MR |
| CBF-25-04119 | PO-88131 | 2025-12-03 | G03 | Rosas Nevado Azul | 145-34554892 | MIA-1 | Standard rose | 68 | 23825 | 8002.2 | JP |
| CBF-25-04120 | PO-88131 | 2025-12-04 | G03 | Rosas Nevado Azul | 729-32075212 | DOR-2 | Garden rose | 102 | 35750 | 14984.2 | MR |
| CBF-25-04121 | PO-88132 | 2025-12-04 | G10 | Flores El Retiro Norte | 145-31206431 | MIA-1 | Hydrangea | 21 | 7200 | 2580.45 | FE |
| CBF-25-04122 | PO-88133 | 2025-12-04 | G10 | Flores El Retiro Norte | 145-31206431 | MIA-1 | Hydrangea | 63 | 25275 | 7992.75 | MR |
| CBF-25-04123 | PO-88133 | 2025-12-04 | G10 | Flores El Retiro Norte | 145-31206431 | MIA-1 | Hydrangea | 227 | 56700 | 18937.8 | JP |
| CBF-25-04124 | PO-88135 | 2025-12-04 | G12 | Florícola Páramo Blanco | 985-22555002 | MIA-1 | Standard rose | 16 | 6225 | 1705.9 | JP |
| CBF-25-04125 | PO-88137 | 2025-12-04 | G12 | Florícola Páramo Blanco | 985-22555002 | MIA-1 | Delphinium | 91 | 22800 | 9448.9 | FE |
| CBF-25-04126 | PO-88137 | 2025-12-04 | G12 | Florícola Páramo Blanco | 985-22555002 | MIA-1 | Standard rose | 22 | 6625 | 2959.85 | MR |
| CBF-25-04127 | PO-88138 | 2025-12-04 | G11 | Hortensias La Ceja Verde | 729-22121385 | MIA-1 | Hydrangea | 58 | 23175 | 11649.2 | JP |
| CBF-25-04128 | PO-88139 | 2025-12-04 | G10 | Flores El Retiro Norte | 729-33789276 | MIA-1 | Pompon | 21 | 7200 | 3555.2 | FE |
| CBF-25-04129 | PO-88139 | 2025-12-04 | G05 | Claveles del Tequendama | 145-41860276 | DOR-2 | Carnation | 89 | 31025 | 12948.9 | JP |
| CBF-25-04130 | PO-88139 | 2025-12-05 | G03 | Rosas Nevado Azul | 985-31344154 | MIA-1 | Standard rose | 141 | 35225 | 13325.4 | MR |
| CBF-25-04131 | PO-88140 | 2025-12-05 | G02 | Cultivos Quebrada Clara | 985-23169742 | MIA-1 | Standard rose | 96 | 33525 | 13354.3 | MR |
| CBF-25-04132 | PO-88141 | 2025-12-05 | G02 | Cultivos Quebrada Clara | 985-23169742 | MIA-1 | Standard rose | 171 | 42675 | 14459.7 | JP |
| CBF-25-04133 | PO-88142 | 2025-12-05 | G02 | Cultivos Quebrada Clara | 985-23169742 | MIA-1 | Alstroemeria | 23 | 5675 | 1965.4 | MR |
| CBF-25-04134 | PO-88143 | 2025-12-05 | G06 | Hacienda San Telmo Flowers | 729-12780784 | MIA-1 | Hypericum | 49 | 14725 | 7647.05 | MR |
| CBF-25-04135 | PO-88143 | 2025-12-06 | G13 | Jardines de Nemocón | 985-88850786 | MIA-1 | Stock | 19 | 7525 | 3888.75 | MR |
| CBF-25-04136 | PO-88144 | 2025-12-06 | G13 | Jardines de Nemocón | 985-88850786 | MIA-1 | Snapdragon | 55 | 19200 | 8744.2 | JP |
| CBF-25-04137 | PO-88146 | 2025-12-06 | G13 | Jardines de Nemocón | 985-88850786 | MIA-1 | Snapdragon | 40 | 11975 | 5176.8 | MR |
| CBF-25-04138 | PO-88146 | 2025-12-06 | G01 | Flores Altos de Subachoque | 145-41991530 | DOR-2 | Standard rose | 35 | 12350 | 5804.55 | MR |
| CBF-25-04139 | PO-88147 | 2025-12-06 | G10 | Flores El Retiro Norte | 729-79986686 | MIA-1 | Hydrangea | 40 | 11925 | 6151.3 | FE |
| CBF-25-04140 | PO-88147 | 2025-12-06 | G04 | Florícola Tres Volcanes | 729-33546354 | DOR-2 | Standard rose | 67 | 23275 | 7269.1 | MR |
| CBF-25-04141 | PO-88147 | 2025-12-06 | G04 | Florícola Tres Volcanes | 729-33546354 | DOR-2 | Spray rose | 103 | 35925 | 17290.5 | MR |
| CBF-25-04142 | PO-88149 | 2025-12-06 | G05 | Claveles del Tequendama | 985-24258743 | MIA-1 | Mini carnation | 62 | 18700 | 9362.3 | FE |
| CBF-25-04143 | PO-88151 | 2025-12-06 | G06 | Hacienda San Telmo Flowers | 729-36423122 | MIA-1 | Standard rose | 45 | 15575 | 6889.8 | FE |
| CBF-25-04144 | PO-88152 | 2025-12-06 | G06 | Hacienda San Telmo Flowers | 729-36423122 | MIA-1 | Hypericum | 65 | 26100 | 8949.65 | MR |
| CBF-25-04145 | PO-88152 | 2025-12-06 | G06 | Hacienda San Telmo Flowers | 729-36423122 | MIA-1 | Hypericum | 141 | 42375 | 15433.9 | FE |
| CBF-25-04146 | PO-88153 | 2025-12-08 | G01 | Flores Altos de Subachoque | 985-86798670 | MIA-1 | Spray rose | 51 | 20200 | 6364.2 | JP |
| CBF-25-04147 | PO-88154 | 2025-12-08 | G01 | Flores Altos de Subachoque | 985-86798670 | MIA-1 | Standard rose | 66 | 23150 | 6618.85 | MR |
| CBF-25-04148 | PO-88155 | 2025-12-08 | G06 | Hacienda San Telmo Flowers | 145-14766463 | MIA-1 | Standard rose | 122 | 42775 | 15439.8 | FE |
| CBF-25-04149 | PO-88156 | 2025-12-08 | G06 | Hacienda San Telmo Flowers | 145-14766463 | MIA-1 | Hypericum | 17 | 6000 | 2769.05 | JP |
| CBF-25-04150 | PO-88157 | 2025-12-08 | G10 | Flores El Retiro Norte | 985-74180923 | MIA-1 | Hydrangea | 112 | 27925 | 11593 | FE |
| CBF-25-04151 | PO-88158 | 2025-12-08 | G04 | Florícola Tres Volcanes | 985-84143964 | MIA-1 | Spray rose | 125 | 43675 | 15350.5 | FE |
| CBF-25-04152 | PO-88159 | 2025-12-08 | G10 | Flores El Retiro Norte | 985-33572022 | DOR-2 | Hydrangea | 41 | 14450 | 6853.55 | JP |
| CBF-25-04153 | PO-88160 | 2025-12-08 | G05 | Claveles del Tequendama | 985-29344943 | MIA-1 | Mini carnation | 24 | 9450 | 4075 | JP |
| CBF-25-04154 | PO-88161 | 2025-12-08 | G05 | Claveles del Tequendama | 985-29344943 | MIA-1 | Carnation | 35 | 14125 | 6884.5 | JP |
| CBF-25-04155 | PO-88162 | 2025-12-09 | G08 | Agrícola Piedra Lisa | 985-32797074 | MIA-1 | Statice | 86 | 25850 | 10330.5 | MR |
| CBF-25-04156 | PO-88163 | 2025-12-09 | G08 | Agrícola Piedra Lisa | 985-32797074 | MIA-1 | Alstroemeria | 27 | 10800 | 5441.55 | JP |
| CBF-25-04157 | PO-88163 | 2025-12-09 | G09 | Rosales de Tabacundo Alto | 406-95642492 | MIA-1 | Garden rose | 43 | 17025 | 7655.05 | MR |
| CBF-25-04158 | PO-88165 | 2025-12-09 | G09 | Rosales de Tabacundo Alto | 406-95642492 | MIA-1 | Garden rose | 51 | 17900 | 6190.7 | MR |
| CBF-25-04159 | PO-88166 | 2025-12-09 | G07 | Flores Valle Umbrío | 729-14656600 | MIA-1 | Cushion pompon | 41 | 16500 | 5112.1 | MR |
| CBF-25-04160 | PO-88167 | 2025-12-09 | G10 | Flores El Retiro Norte | 145-16069152 | DOR-2 | Hydrangea | 65 | 19550 | 8992.15 | MR |
| CBF-25-04161 | PO-88169 | 2025-12-10 | G09 | Rosales de Tabacundo Alto | 406-37573406 | DOR-2 | Garden rose | 32 | 9625 | 4953.75 | MR |
| CBF-25-04162 | PO-88170 | 2025-12-10 | G09 | Rosales de Tabacundo Alto | 406-37573406 | DOR-2 | Standard rose | 59 | 17550 | 5227.65 | FE |
| CBF-25-04163 | PO-88171 | 2025-12-10 | G11 | Hortensias La Ceja Verde | 985-45934991 | MIA-1 | Hydrangea | 139 | 55650 | 22649 | FE |
| CBF-25-04164 | PO-88172 | 2025-12-10 | G11 | Hortensias La Ceja Verde | 985-45934991 | MIA-1 | Hydrangea | 83 | 20850 | 7614.6 | MR |

… (978 more rows in the original file)

**Sheet: Coolers**

| Code | Location | Doors | In use | Notes |
|---|---|---|---|---|
| MIA-1 | NW 25th St, main dock | 6 | all season | Our own building. Forced-air pre-cool. |
| DOR-2 | Doral, NW 82nd Ave | 3 | all season | Forced-air pre-cool. |
| HIA-3 | Hialeah, E 10th Ct | 2 | from 12 Jan | Leased overflow, shared dock. Holding room only. |

## deployments.json

[Open the file](inputs/deployments.json) · JSON data, 2 KB

```
{
  "as_of": "2026-03-09T04:00:00Z",
  "note": "read at head_block on each chain",
  "networks": {
    "polygon": {
      "chain_id": 137,
      "domain": 7,
      "usdc": "0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359",
      "usdc_decimals": 6,
      "stem_escrow_proxy": "0xCb85A3B4e44AeFD554C47dd5b706044C237F1eA1",
      "head_block": 83844199,
      "head_block_timestamp": 1773028798,
      "usdc_balance_of_escrow_proxy_raw": "942296550000"
    },
    "base": {
      "chain_id": 8453,
      "domain": 6,
      "usdc": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
      "usdc_decimals": 6,
      "stem_escrow_proxy": "0x2e5a04AE179489838F33abb1261915Be0631a0aa",
      "head_block": 43119726,
      "head_block_timestamp": 1773028799,
      "usdc_balance_of_escrow_proxy_raw": "249375600000",
      "payout_relay": "0x35e77f0d65196245D5561945140cf01003f23aD0"
    }
  },
  "implementations": {
    "StemEscrow_v1.sol": "0x431dD1724D51e05d5d55eeF17Fe20e9b919bC381",
    "StemEscrow_v2.sol": "0x20BB2147635B6C18B2177C4f9D81a5c08392abc9"
  },
  "event_topics": {
    "InvoiceOpened(bytes32,address,address,uint256)": "0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4",
    "Funded(bytes32,address,uint256)": "0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368",
    "CreditApplied(bytes32,uint256,uint8)": "0x9befec9c06f3913996d0e67c7da13429eb096fcca650f19e269a74f65a9c7231",
    "Released(bytes32,address,uint256,uint256)": "0xbaa21fb6000fbb6d014fac9cd1b0726799e6f352a967157a59f4b2da8ef32211",
    "PayoutRouted(bytes32,uint32,uint256)": "0xd96a000bfa319994d8e4536d34aa0df512524f4283b6dd5a9f94aae7bad4b8b6",
    "Refunded(bytes32,address,uint256)": "0xf552ca82e113ac3c539c3d617f29fcd19c172a0c75dad017555c9e109f7fe183",
    "Upgraded(address)": "0xbc7cd75a20ee27fd9adebab32041f755214dbc6bffa90cc0225b39da2e5c2d3b",
    "PayoutDelivered(bytes32,address,uint256)": "0x4e13cddbde3166045b9279aa7c086088562ecc2b64d87797cd9d77553ed8619f"
  }
}
```

## grower\_payout\_profiles.csv

[Open the file](inputs/grower_payout_profiles.csv) · CSV table, 2 KB

| farm\_code | farm | location | country | payout\_wallet | payout\_chain | payout\_chain\_since | kyb\_status | kyb\_reviewed |
|---|---|---|---|---|---|---|---|---|
| G01 | Flores Altos de Subachoque | Subachoque, Cundinamarca | CO | 0xfFEB18eee9C6bF647da392e55791eb8bC73C5719 | polygon | 2025-12-01 | approved | 2025-11-06 |
| G02 | Cultivos Quebrada Clara | El Rosal, Cundinamarca | CO | 0x5380dE8CA8ae3516d1c37dD70257554bf983f435 | polygon | 2025-12-01 | approved | 2025-10-05 |
| G03 | Rosas Nevado Azul | Cayambe, Pichincha | EC | 0xB409203af12A9AB0D30CfA33E06c3e1dD3E21874 | base | 2026-01-12 | approved | 2025-10-03 |
| G04 | Florícola Tres Volcanes | Latacunga, Cotopaxi | EC | 0x5dA71d74D02eFF2c2146a90D41ACd832D42Af3D3 | polygon | 2025-12-01 | approved | 2025-11-22 |
| G05 | Claveles del Tequendama | Madrid, Cundinamarca | CO | 0xe005850C564851aD983D261D5ec2340cecda6585 | polygon | 2025-12-01 | approved | 2025-10-03 |
| G06 | Hacienda San Telmo Flowers | Tabacundo, Pichincha | EC | 0x1c2249b1071F3EeA6B91228E945c0A9f76638d65 | base | 2026-01-12 | approved | 2025-11-07 |
| G07 | Flores Valle Umbrío | Facatativá, Cundinamarca | CO | 0x3b8EbDE54d7B1B2cf3663Ee5BC162a4cB31f235D | polygon | 2025-12-01 | approved | 2025-09-27 |
| G08 | Agrícola Piedra Lisa | Funza, Cundinamarca | CO | 0x57dE1c044371CfB1004B8c4Ed9676aE12AFBCf70 | polygon | 2025-12-01 | approved | 2025-09-11 |
| G09 | Rosales de Tabacundo Alto | Tabacundo, Pichincha | EC | 0x0B6d21CA400D4C917b0ebA7326CC3E4359C5A330 | base | 2026-01-12 | approved | 2025-11-09 |
| G10 | Flores El Retiro Norte | El Retiro, Antioquia | CO | 0xa9F39969755c845553e0C36F212C3c5F23B0bFbb | polygon | 2025-12-01 | approved | 2025-09-04 |
| G11 | Hortensias La Ceja Verde | La Ceja, Antioquia | CO | 0xb7B6fA0646CC7261Dc5761ae572A9DfaC2eA15eF | polygon | 2025-12-01 | approved | 2025-11-19 |
| G12 | Florícola Páramo Blanco | Pedro Moncayo, Pichincha | EC | 0x065F1F7f0D5010d6673A676AFf3f8EeeF1742EEC | base | 2026-01-12 | approved | 2025-11-03 |
| G13 | Jardines de Nemocón | Nemocón, Cundinamarca | CO | 0xf46Ad6CD6a134FaFEC0f9153f59A94bF2e3154d6 | polygon | 2025-12-01 | approved | 2025-09-11 |
| G14 | Gypsophila Cotacachi | Cotacachi, Imbabura | EC | 0x60349831dE263D7326Fc8048Ba8845F4E0acb18F | base | 2026-01-12 | approved | 2025-09-22 |

## polygon\_logs.csv

[Open the file](inputs/polygon_logs.csv) · CSV table, 2.0 MB

| seq | received\_at | block\_number | block\_timestamp | block\_hash | tx\_hash | tx\_index | log\_index | address | topic0 | topic1 | topic2 | topic3 | data | removed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025-11-17T19:06:01.921Z | 79032980 | 1763406360 | 0x9e8329239a87c601353158f3d443211973ed2b6633b4477980524d5032d4ab30 | 0x180807b1948f9fa2fe0e2444f20fc325b888c8533d14428b7fa39efeb229a612 | 5 | 240 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xbc7cd75a20ee27fd9adebab32041f755214dbc6bffa90cc0225b39da2e5c2d3b | 0x000000000000000000000000431dd1724d51e05d5d55eef17fe20e9b919bc381 |   |   | 0x | false |
| 2 | 2025-12-01T10:14:09.631Z | 79621824 | 1764584048 | 0x832042efb5988b55ce19ecc285adb7c6dbd67db4466374e8caa2f9273e5da5ff | 0x450c669efb510e9427747507c1a189901db4257b33b4ed3febaad6d5593777f1 | 24 | 370 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343130380000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000a9f39969755c845553e0c36f212c3c5f23b0bfbb | 0x00000000000000000000000000000000000000000000000000000000c5c63020 | false |
| 3 | 2025-12-01T11:39:08.181Z | 79624373 | 1764589146 | 0x46dee8f423471260bfd66e08b03909498d427fd8c86e0108cb63de37e5300e1b | 0x60329cb04c41fcd4901758831094ef28a6391c52b97c4f6b1c5984131112e6c2 | 27 | 198 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x5342462d30303232313100000000000000000000000000000000000000000000 | 0x00000000000000000000000073eb69304f6050c7c4bab0888d66ec4a3b9705a0 | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x0000000000000000000000000000000000000000000000000000000183913960 | false |
| 4 | 2025-12-01T16:13:04.800Z | 79632592 | 1764605584 | 0x295f3109b3c92563805405a8e4742af8b5646d89728d60778b16aadb7ab85ca8 | 0x3843b5cfcbbfe00a4daf9147d2352ed1c017a6249c3d867bbb94e6695583de80 | 3 | 102 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343130390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000a9f39969755c845553e0c36f212c3c5f23b0bfbb | 0x00000000000000000000000000000000000000000000000000000003b368ed20 | false |
| 5 | 2025-12-01T20:17:26.096Z | 79639922 | 1764620244 | 0x026a722bbf1a77ae19a761d1d46ea7b9ca53f46ac46afb4c8eb7ddce0dd3fc0f | 0x475b0775c61e8a29405b3e7dddc187a8ee0451e1d282f28e7ebe9e0070a1e48c | 23 | 120 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131300000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000ffeb18eee9c6bf647da392e55791eb8bc73c5719 | 0x00000000000000000000000000000000000000000000000000000001f2a273a0 | false |
| 6 | 2025-12-01T20:17:26.096Z | 79639922 | 1764620244 | 0x026a722bbf1a77ae19a761d1d46ea7b9ca53f46ac46afb4c8eb7ddce0dd3fc0f | 0x475b0775c61e8a29405b3e7dddc187a8ee0451e1d282f28e7ebe9e0070a1e48c | 23 | 121 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131310000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000ffeb18eee9c6bf647da392e55791eb8bc73c5719 | 0x00000000000000000000000000000000000000000000000000000001df00f830 | false |
| 7 | 2025-12-01T22:22:54.133Z | 79643686 | 1764627772 | 0xf62d3eb030a8ef99647fba8723f80b0d0e64b93533428d26fc7cac0d12973568 | 0xfb943bf8dc2b000014002197ff701f5e111685fc5b59f55c9eb4577ec680998e | 59 | 400 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131320000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000e005850c564851ad983d261d5ec2340cecda6585 | 0x00000000000000000000000000000000000000000000000000000001bf7c1f30 | false |
| 8 | 2025-12-01T22:49:52.111Z | 79644495 | 1764629390 | 0x3c5333e9883cdb5ed71a9cea224bfd99097dc6005c156e36b07f031c43145eba | 0x7b1d5e9f4d6eb3d66955123e01b234823e908bcb28b2016ea5b56284da0ac0c2 | 42 | 358 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131330000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x0000000000000000000000001c2249b1071f3eea6b91228e945c0a9f76638d65 | 0x00000000000000000000000000000000000000000000000000000000e37a67d0 | false |
| 9 | 2025-12-02T10:12:23.685Z | 79664971 | 1764670342 | 0xa56d58db8a4527277ac9c6fd01753c7d80e99155c16fa3e76c1cfb796e7076e8 | 0xe29db0dd2f34047962cfcef3f4285b85cc8aa137dcd549bc960c0e32720966d9 | 13 | 272 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x5342462d30303232313200000000000000000000000000000000000000000000 | 0x00000000000000000000000073eb69304f6050c7c4bab0888d66ec4a3b9705a0 | 0x000000000000000000000000a7db81257f73e61b534cd06bd6e763dbb7bec3b2 | 0x000000000000000000000000000000000000000000000000000000011a2eec10 | false |
| 10 | 2025-12-02T14:40:35.070Z | 79673017 | 1764686434 | 0x8dc7f9847decb749ac78965a2cf9c3abed9ccd30a5d308aefc038864f203280c | 0x02a2af19995b5a84379fcf6ac6e4b44850f5ed736d02c30ca7f0dad6d8c04a6f | 58 | 142 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32352d30343131300000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000001f2a273a0 | false |
| 11 | 2025-12-02T14:40:35.070Z | 79673017 | 1764686434 | 0x8dc7f9847decb749ac78965a2cf9c3abed9ccd30a5d308aefc038864f203280c | 0x02a2af19995b5a84379fcf6ac6e4b44850f5ed736d02c30ca7f0dad6d8c04a6f | 58 | 144 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x5342462d30303232313100000000000000000000000000000000000000000000 | 0x00000000000000000000000073eb69304f6050c7c4bab0888d66ec4a3b9705a0 |   | 0x0000000000000000000000000000000000000000000000000000000183913960 | false |
| 12 | 2025-12-02T14:40:35.070Z | 79673017 | 1764686434 | 0x8dc7f9847decb749ac78965a2cf9c3abed9ccd30a5d308aefc038864f203280c | 0x02a2af19995b5a84379fcf6ac6e4b44850f5ed736d02c30ca7f0dad6d8c04a6f | 58 | 146 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32352d30343131330000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000000e37a67d0 | false |
| 13 | 2025-12-02T14:40:35.070Z | 79673017 | 1764686434 | 0x8dc7f9847decb749ac78965a2cf9c3abed9ccd30a5d308aefc038864f203280c | 0x02a2af19995b5a84379fcf6ac6e4b44850f5ed736d02c30ca7f0dad6d8c04a6f | 58 | 148 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32352d30343131320000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000001bf7c1f30 | false |
| 14 | 2025-12-02T14:40:35.070Z | 79673017 | 1764686434 | 0x8dc7f9847decb749ac78965a2cf9c3abed9ccd30a5d308aefc038864f203280c | 0x02a2af19995b5a84379fcf6ac6e4b44850f5ed736d02c30ca7f0dad6d8c04a6f | 58 | 150 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32352d30343131310000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000001df00f830 | false |
| 15 | 2025-12-02T14:40:35.070Z | 79673017 | 1764686434 | 0x8dc7f9847decb749ac78965a2cf9c3abed9ccd30a5d308aefc038864f203280c | 0x02a2af19995b5a84379fcf6ac6e4b44850f5ed736d02c30ca7f0dad6d8c04a6f | 58 | 152 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32352d30343130390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000003b368ed20 | false |
| 16 | 2025-12-02T14:40:35.070Z | 79673017 | 1764686434 | 0x8dc7f9847decb749ac78965a2cf9c3abed9ccd30a5d308aefc038864f203280c | 0x02a2af19995b5a84379fcf6ac6e4b44850f5ed736d02c30ca7f0dad6d8c04a6f | 58 | 154 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x5342462d30303232313200000000000000000000000000000000000000000000 | 0x00000000000000000000000073eb69304f6050c7c4bab0888d66ec4a3b9705a0 |   | 0x000000000000000000000000000000000000000000000000000000011a2eec10 | false |
| 17 | 2025-12-02T20:10:15.593Z | 79682907 | 1764706214 | 0xd0f9bdafd451fdae6219099a8a40c23ad2e095737fafb59197e07bbc6839057a | 0xca541cbdad3817939ae32266d0d45e8b8fcf0bb05d6fbd434eb714b9c9939e55 | 16 | 235 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32352d30343130380000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x00000000000000000000000000000000000000000000000000000000c5c63020 | false |
| 18 | 2025-12-02T23:19:01.344Z | 79688570 | 1764717540 | 0xc3d4a904ffe53f99a5c4d2216818704a258ccb85b2c8ab73e308ac49dad4ab95 | 0x8780bc2b4f4df20654f430cbb8c156d12e849263371999483a5c1bd0e4df2841 | 1 | 125 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0x9befec9c06f3913996d0e67c7da13429eb096fcca650f19e269a74f65a9c7231 | 0x5342462d30303232313100000000000000000000000000000000000000000000 |   |   | 0x000000000000000000000000000000000000000000000000000000004a3160b00000000000000000000000000000000000000000000000000000000000000003 | false |
| 19 | 2025-12-03T11:37:43.285Z | 79710731 | 1764761862 | 0xf257a67617756b1b051851d33a390222c728a8b2e3db1160f1355fadeae642f8 | 0xffda3272cb7d1697076c2c85f0bcaa080a0c2ae4ddfc867e2f33bc305e1446a7 | 31 | 242 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131340000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000f46ad6cd6a134fafec0f9153f59a94bf2e3154d6 | 0x0000000000000000000000000000000000000000000000000000000165690a30 | false |
| 20 | 2025-12-03T12:05:25.590Z | 79711562 | 1764763524 | 0xda436cbfcf53f32adf8cf5ff690c2677226ac0cda8a074dc551732cffcf0f7d0 | 0x202126d1f453790c59a6a23ffc2c12460e206db0c86de4cf7ca6103cd5c230b4 | 20 | 352 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131350000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000ffeb18eee9c6bf647da392e55791eb8bc73c5719 | 0x00000000000000000000000000000000000000000000000000000001b3abd470 | false |
| 21 | 2025-12-03T12:08:47.596Z | 79711663 | 1764763726 | 0x0674dc76ba928e400951c22d374f98ee380d0e83a2ec9b0444b5872d078d2917 | 0x1cb7aa10f77234af665e99f656dce523598d7a16ceab868ca064549a795131c1 | 32 | 126 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x5342462d30303232313300000000000000000000000000000000000000000000 | 0x00000000000000000000000073eb69304f6050c7c4bab0888d66ec4a3b9705a0 | 0x0000000000000000000000003c510bb2d4fa0ea5e1d34990969edb0826d264e3 | 0x000000000000000000000000000000000000000000000000000000026ed2e6d0 | false |
| 22 | 2025-12-03T15:58:29.569Z | 79718554 | 1764777508 | 0x253d5397db273d67851fd98cdd37f78c3808099a9090fa6617f6ec6cbf4f7376 | 0x6ae521e78cc1f9c2196c87ffd09ba735761713ae89977491e8e6b28d9090ace0 | 33 | 277 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x5342462d30303232313400000000000000000000000000000000000000000000 | 0x00000000000000000000000073eb69304f6050c7c4bab0888d66ec4a3b9705a0 | 0x00000000000000000000000074ccc95db11b153858908d993b54575152443885 | 0x000000000000000000000000000000000000000000000000000000017a8edbb0 | false |
| 23 | 2025-12-03T16:26:55.005Z | 79719407 | 1764779214 | 0x7878f0c97ccd0cb66c0ad1723e45ea7d341e0a16665888b6c24e0f2477b29237 | 0xdb1d81c40e4c21afb7153bb31688e170845e48a58b8b27c635b80a587497d0f5 | 36 | 143 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131360000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000e005850c564851ad983d261d5ec2340cecda6585 | 0x0000000000000000000000000000000000000000000000000000000240a093c0 | false |
| 24 | 2025-12-03T16:50:23.905Z | 79720111 | 1764780622 | 0xd0d8b78dac3d7217924f3d69a1d4443bf514666c78e3be336f48c660a6fc5aa6 | 0x3a2bf52bbbfc0735592ad1729a0cb6ad544e9ccededa1efd8c5e1c84caeb47fb | 37 | 407 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131370000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000ffeb18eee9c6bf647da392e55791eb8bc73c5719 | 0x00000000000000000000000000000000000000000000000000000001cb4ae350 | false |
| 25 | 2025-12-03T20:10:21.606Z | 79726110 | 1764792620 | 0x429ba9f95209e92af9bfce711e6d69fc4e431a6b5b5816ffc26ab63b9abfc0cc | 0x1c46d382c48b9ab968c1660d2d69fcc9c624b92d809315d8900ea401e391b3c7 | 4 | 141 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x5342462d30303232313300000000000000000000000000000000000000000000 | 0x00000000000000000000000073eb69304f6050c7c4bab0888d66ec4a3b9705a0 |   | 0x000000000000000000000000000000000000000000000000000000026ed2e6d0 | false |
| 26 | 2025-12-03T20:10:21.606Z | 79726110 | 1764792620 | 0x429ba9f95209e92af9bfce711e6d69fc4e431a6b5b5816ffc26ab63b9abfc0cc | 0x1c46d382c48b9ab968c1660d2d69fcc9c624b92d809315d8900ea401e391b3c7 | 4 | 143 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xce7089d0668849fb9ca29778c0cbf1e764d9efb048d81fd71fb34c94f26db368 | 0x4342462d32352d30343131340000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c |   | 0x0000000000000000000000000000000000000000000000000000000165690a30 | false |
| 27 | 2025-12-03T21:00:53.003Z | 79727626 | 1764795652 | 0xdca2223d7aafa404b9295270499035ccfc94e108b8a79b1124b7717b5c1b9aac | 0x64233a8db172f078ecddeb747220627a21107af1b37cc3342ca09cc7f089939a | 17 | 146 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131380000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x00000000000000000000000057de1c044371cfb1004b8c4ed9676ae12afbcf70 | 0x000000000000000000000000000000000000000000000000000000046806df30 | false |
| 28 | 2025-12-03T21:20:48.727Z | 79728224 | 1764796848 | 0xd5274d5244250a5b9fa1981b38a57d9facf2133e25fbaa4f30b7c357fe6e1e89 | 0x35f01d58bc786cfac852c34347c3a1c1ffccc84c38ab36d942413c679a90f1c8 | 13 | 369 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xbaa21fb6000fbb6d014fac9cd1b0726799e6f352a967157a59f4b2da8ef32211 | 0x5342462d30303232313100000000000000000000000000000000000000000000 | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 |   | 0x0000000000000000000000000000000000000000000000000000000183913960000000000000000000000000000000000000000000000000000000000118c891 | false |
| 29 | 2025-12-03T21:20:48.727Z | 79728224 | 1764796848 | 0xd5274d5244250a5b9fa1981b38a57d9facf2133e25fbaa4f30b7c357fe6e1e89 | 0x35f01d58bc786cfac852c34347c3a1c1ffccc84c38ab36d942413c679a90f1c8 | 13 | 371 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xbaa21fb6000fbb6d014fac9cd1b0726799e6f352a967157a59f4b2da8ef32211 | 0x4342462d32352d30343131320000000000000000000000000000000000000000 | 0x000000000000000000000000e005850c564851ad983d261d5ec2340cecda6585 |   | 0x00000000000000000000000000000000000000000000000000000001bf7c1f30000000000000000000000000000000000000000000000000000000000190f249 | false |
| 30 | 2025-12-04T03:39:22.139Z | 79739580 | 1764819560 | 0xe1437c27343042bd9844380b8992390d729f3a4da86fc501299eacdda23b9b1b | 0x2f3bf5009090c92a8c2ba36e204643e88edd03525a85b5c6295073c0f2fa7da0 | 51 | 55 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343131390000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x00000000000000000000000000000000000000000000000000000001dcf7e1c0 | false |
| 31 | 2025-12-04T10:02:40.600Z | 79751080 | 1764842560 | 0x5df03f905e8ec11a5914fde17db6492cc94b790e169c43e78f4169d76a5759d1 | 0x5d80d5d2cc88d63c038099d074b08a11e0f836e9a40f1be23cab74f6c4472ea2 | 12 | 350 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343132300000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000b409203af12a9ab0d30cfa33e06c3e1dd3e21874 | 0x000000000000000000000000000000000000000000000000000000037d218290 | false |
| 32 | 2025-12-04T10:47:47.026Z | 79752433 | 1764845266 | 0x734c84b8efc4aea40dc74eedf1fe43865fcc6e848fa2a6f3a9e8e12d7a524f1a | 0xec439f36c209612ed85667eade6bedf2173da8540812ec0c79e0a558d27cbdee | 50 | 352 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x5054522d30303033383100000000000000000000000000000000000000000000 | 0x00000000000000000000000073ce349c30afbc5ccd84bf25b25bfe0d84dcc50f | 0x00000000000000000000000035e1e8dc2d475bbe8622438b2cf0ec3f554d3a4a | 0x00000000000000000000000000000000000000000000000000000000c465b5c0 | false |
| 33 | 2025-12-04T14:33:37.383Z | 79759208 | 1764858816 | 0xac91df9c53aa3ad31f5ce0647a38ad0fb6a10166c06294f10496e437ebf5c09d | 0x4ee3a3c8dacc33a8eeac027daa4d4f19f6449a784d20ad59b680236b74c48ff6 | 20 | 155 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343132310000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000a9f39969755c845553e0c36f212c3c5f23b0bfbb | 0x0000000000000000000000000000000000000000000000000000000099ce8ad0 | false |
| 34 | 2025-12-04T14:33:37.383Z | 79759208 | 1764858816 | 0xac91df9c53aa3ad31f5ce0647a38ad0fb6a10166c06294f10496e437ebf5c09d | 0x4ee3a3c8dacc33a8eeac027daa4d4f19f6449a784d20ad59b680236b74c48ff6 | 20 | 156 | 0xcb85a3b4e44aefd554c47dd5b706044c237f1ea1 | 0xa1c61ce626117cd5452dfea7e993f2cd4ba9fdd15283afba17b2df927da67cf4 | 0x4342462d32352d30343132320000000000000000000000000000000000000000 | 0x0000000000000000000000002d5d9c5d273b66df4b86b70776cf8080b05f5a8c | 0x000000000000000000000000a9f39969755c845553e0c36f212c3c5f23b0bfbb | 0x00000000000000000000000000000000000000000000000000000001dc67afb0 | false |

… (the rest is in the original file)

## weekly\_snapshot\_2026-03-01.png

[Open the file](inputs/weekly_snapshot_2026-03-01.png) · picture, 102 KB

Picture, 1210 x 682 pixels (102 KB).
