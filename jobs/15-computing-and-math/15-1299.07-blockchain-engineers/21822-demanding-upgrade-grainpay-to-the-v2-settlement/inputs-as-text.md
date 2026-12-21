# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GL-Interface-Spec-GP\_rev5.docx

[Open the file](inputs/GL-Interface-Spec-GP_rev5.docx) · Word document, 38 KB

#### GL Interface Spec: GrainPay (GP)

Midplains United Cooperative, Corporate Accounting. Owner: Doris Jenkins, Controller. Revision 5, October 30, 2026.

| **Rev** | **Date**   | **Change**                                                     |
|---------|------------|----------------------------------------------------------------|
| 1       | 2025-09-12 | First issue                                                    |
| 2       | 2025-12-03 | Party number on cash lines is whoever was paid, not the grower |
| 3       | 2026-02-02 | Voids. Account 7990.                                           |
| 4       | 2026-09-08 | Section 5 rewritten after the August 30 reversal               |
| 5       | 2026-10-30 | Accounts 1055, 1285 and 2150 opened for the cUSD changeover    |

##### 1. Batch file

One CSV per batch, header row, UTF-8. Batch number is GP-yy-mmdd for the day it goes in. Nothing goes in a batch until it is final on the network. ERP takes the whole batch or none of it: one document out of balance, or one document number it has seen before in this batch or any earlier one, and the batch bounces.

| **Column**        | **What goes in it**                                 |
|-------------------|-----------------------------------------------------|
| batch_id          | GP-yy-mmdd                                          |
| doc_no            | Up to 20 characters. Unique forever.                |
| line_no           | 1, 2, 3 within the document                         |
| posting_date      | yyyy-mm-dd, see section 4                           |
| account           | Section 2                                           |
| party_no          | Vendor number. Blank on 2230 and 7990.              |
| ticket            | Scale ticket number                                 |
| debit / credit    | Dollars and cents, one or the other, never negative |
| tx_hash, block_no | Where it happened on the network                    |
| memo              | Free text, 40 characters                            |

##### 2. Accounts

| **Account** | **Name**                         | **Use**                                                    |
|-------------|----------------------------------|------------------------------------------------------------|
| 1050        | Digital cash, PUSD               | PUSD that has left or come back to the treasury wallet     |
| 1055        | Digital cash, cUSD               | Same for cUSD                                              |
| 1285        | Grower overpayments receivable   | Paid out beyond what the ticket was worth                  |
| 1310        | Grain inventory                  | Gross value of the grain. Party is the grower who sold it. |
| 2150        | Grower settlements payable, held | Owed on a settled ticket but not sent. Party is the payee. |
| 2230        | Checkoff payable                 | Corn and soybean checkoff withheld                         |
| 7990        | Settlement rounding              | Pennies only                                               |

##### 3. Documents

- One document per ticket per network transaction. Grain and checkoff are one line each. Cash is one line per payee, because that is how the custodian statement shows it.

- Every line is rounded to the cent on its own, half a cent goes up. If the document then misses by a penny or two, the difference goes to 7990.

- Cash accounts follow the money. If the token did not move, 1050 and 1055 do not move.

- A void gets its own document that turns around the lines of the settlement it voids.

##### 4. Posting date

The calendar date in Grand Island when the block was sealed. Corrections under section 5 carry the date of the batch they go out in.

##### 5. Corrections

A document that has gone to ERP is never edited, deleted or sent again. If it should not be there, the next batch carries a new document that reverses it line for line, with the original transaction hash and block and the original document number in the memo. If something else should be there in its place, that is a separate document with its own date.

## GrainSettlementV2.sol

[Open the file](inputs/GrainSettlementV2.sol) · SOL file, 9 KB

```
// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {OwnableUpgradeable} from "@openzeppelin/contracts-upgradeable/access/OwnableUpgradeable.sol";
import {ECDSA} from "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";

/// @title GrainSettlement V2
/// @notice Upgrade in place of GrainSettlementV1 (CN-2026-07). Storage is append-only from V1.
///         New in V2: cUSD, more than one payee on an order, more than one payment on a
///         ticket, batches, held payouts.
contract GrainSettlementV2 is UUPSUpgradeable, OwnableUpgradeable {
    // ---------------------------------------------------------------- V1 types

    struct SettlementOrderV1 {
        bytes32 ticketId;
        address grower;
        address payee;
        uint256 gross;
        uint256 checkoff;
        uint256 nonce;
        uint256 deadline;
    }

    struct Settlement {
        address grower;
        address payee;
        uint256 gross;
        uint256 checkoff;
        uint8 state; // 0 none, 1 paid, 2 void
    }

    // ---------------------------------------------------------------- V2 types

    struct Payee {
        address payee;
        uint16 bps;
    }

    struct SettlementOrder {
        bytes32 ticketId;
        address grower;
        Payee[] payees;
        uint256 gross;
        uint256 checkoff;
        uint256 nonce;
        uint64 deadline;
        bytes32 site;
    }

    struct Leg {
        address grower;
        address payee;
        uint256 gross;
        uint256 checkoff;
        uint8 state; // 1 paid, 2 void, 3 held
    }

    bytes32 internal constant DOMAIN_TYPEHASH = keccak256(
        "EIP712Domain(string name,string version,uint256 chainId,address verifyingContract)"
    );
    bytes32 internal constant ORDER_V1_TYPEHASH = keccak256(
        "SettlementOrder(bytes32 ticketId,address grower,address payee,uint256 gross,uint256 checkoff,uint256 nonce,uint256 deadline)"
    );
    bytes32 internal constant PAYEE_TYPEHASH = keccak256("Payee(address payee,uint16 bps)");
    bytes32 internal constant ORDER_TYPEHASH = keccak256(
        "SettlementOrder(bytes32 ticketId,address grower,Payee[] payees,uint256 gross,uint256 checkoff,uint256 nonce,uint64 deadline,bytes32 site)Payee(address payee,uint16 bps)"
    );

    uint256 internal constant V1_SCALE = 1e12; // 18-decimal order amounts to 6
    uint256 public constant LEGACY_SUNSET = 1796083200;

    // ---------------------------------------------------------------- storage (V1 order, do not touch)

    IERC20 public token;
    address public treasury;
    mapping(address => bool) public siteSigner;
    mapping(address => mapping(uint256 => bool)) public usedNonce;
    mapping(bytes32 => Settlement) public settlements;

    // ---------------------------------------------------------------- storage added in V2

    IERC20 public cusd; // 6 decimals
    mapping(bytes32 => Leg[]) internal _legs;

    event SettlementPosted(
        bytes32 indexed ticketId, address grower, address indexed payee, uint256 gross, uint256 checkoff
    );
    event SettlementVoided(bytes32 indexed ticketId, address indexed payee, uint256 amount);
    event PayoutHeld(bytes32 indexed ticketId, address indexed payee, uint256 amount);
    event HeldReleased(bytes32 indexed ticketId, address indexed payee, uint256 amount);

    function initializeV2(IERC20 cusd_) external reinitializer(2) {
        cusd = cusd_;
    }

    function setSite(address signer, bool ok) external onlyOwner {
        siteSigner[signer] = ok;
    }

    // ---------------------------------------------------------------- settle

    /// @notice 2.x elevator orders. Same selector and signature as V1.
    function settle(SettlementOrderV1 calldata o, bytes calldata sig) external {
        require(block.timestamp < LEGACY_SUNSET, "LEGACY_CLOSED");
        require(block.timestamp < o.deadline, "EXPIRED");
        require(o.gross > o.checkoff, "AMOUNT");
        _spend(keccak256(abi.encodePacked(hex"1901", _domainSeparator("1"), _hashV1(o))), sig, o.nonce);
        _pay(o.ticketId, o.grower, o.payee, o.gross / V1_SCALE, o.checkoff / V1_SCALE);
    }

    function settle(SettlementOrder calldata o, bytes calldata sig) public {
        require(block.timestamp < o.deadline, "EXPIRED");
        require(o.gross > o.checkoff, "AMOUNT");
        _spend(keccak256(abi.encodePacked(hex"1901", _domainSeparator("2"), _hash(o))), sig, o.nonce);

        uint256 n = o.payees.length;
        uint256 grossLeft = o.gross;
        uint256 checkoffLeft = o.checkoff;
        uint256 bps;
        address prev;
        for (uint256 i; i < n; ++i) {
            Payee calldata p = o.payees[i];
            require(p.payee > prev, "PAYEE_ORDER");
            require(p.bps != 0, "PAYEE_BPS");
            prev = p.payee;
            bps += p.bps;
            uint256 g = i == n - 1 ? grossLeft : o.gross * p.bps / 10_000;
            uint256 c = i == n - 1 ? checkoffLeft : o.checkoff * p.bps / 10_000;
            grossLeft -= g;
            checkoffLeft -= c;
            _pay(o.ticketId, o.grower, p.payee, g, c);
        }
        require(bps == 10_000, "PAYEE_BPS");
    }

    function settleBatch(SettlementOrder[] calldata os, bytes[] calldata sigs) external {
        require(os.length == sigs.length, "LENGTH");
        for (uint256 i; i < os.length; ++i) settle(os[i], sigs[i]);
    }

    function _pay(bytes32 ticketId, address grower, address payee, uint256 gross, uint256 checkoff) internal {
        uint256 net = gross - checkoff;
        emit SettlementPosted(ticketId, grower, payee, gross, checkoff);
        bool sent = _tryTransfer(payee, net);
        _legs[ticketId].push(Leg(grower, payee, gross, checkoff, sent ? 1 : 3));
        if (!sent) emit PayoutHeld(ticketId, payee, net);
    }

    /// @dev cUSD reverts for a wallet the custodian has not cleared. One payee that isn't
    ///      cleared must not stop the others, so the leg is held and the money stays put.
    function _tryTransfer(address to, uint256 amount) internal returns (bool) {
        try cusd.transferFrom(treasury, to, amount) returns (bool ok) {
            return ok;
        } catch {
            return false;
        }
    }

    function releaseHeld(bytes32 ticketId, uint256 i) external {
        Leg storage l = _legs[ticketId][i];
        require(l.state == 3, "NOT_HELD");
        l.state = 1;
        uint256 net = l.gross - l.checkoff;
        emit HeldReleased(ticketId, l.payee, net);
        require(cusd.transferFrom(treasury, l.payee, net), "TRANSFER");
    }

    // ---------------------------------------------------------------- void

    function voidSettlement(bytes32 ticketId) external onlyOwner {
        Settlement storage s = settlements[ticketId];
        if (s.state == 1) {
            s.state = 2;
            uint256 amount = s.gross - s.checkoff;
            emit SettlementVoided(ticketId, s.payee, amount);
            require(token.transferFrom(s.payee, treasury, amount), "TRANSFER");
            return;
        }
        Leg[] storage ls = _legs[ticketId];
        uint256 hit;
        for (uint256 i; i < ls.length; ++i) {
            Leg storage l = ls[i];
            if (l.state == 2) continue;
            bool paid = l.state == 1;
            l.state = 2;
            uint256 net = l.gross - l.checkoff;
            emit SettlementVoided(ticketId, l.payee, net);
            if (paid) require(cusd.transferFrom(l.payee, treasury, net), "TRANSFER");
            ++hit;
        }
        require(hit != 0, "NOT_PAID");
    }

    // ---------------------------------------------------------------- views

    function legs(bytes32 ticketId) external view returns (Leg[] memory) {
        return _legs[ticketId];
    }

    // ---------------------------------------------------------------- hashing

    function _spend(bytes32 digest, bytes calldata sig, uint256 nonce) internal {
        address signer = ECDSA.recover(digest, sig);
        require(siteSigner[signer], "SIGNER");
        require(!usedNonce[signer][nonce], "NONCE");
        usedNonce[signer][nonce] = true;
    }

    function _hashV1(SettlementOrderV1 calldata o) internal pure returns (bytes32) {
        return keccak256(
            abi.encode(ORDER_V1_TYPEHASH, o.ticketId, o.grower, o.payee, o.gross, o.checkoff, o.nonce, o.deadline)
        );
    }

    function _hash(SettlementOrder calldata o) internal pure returns (bytes32) {
        bytes32[] memory ps = new bytes32[](o.payees.length);
        for (uint256 i; i < ps.length; ++i) {
            ps[i] = keccak256(abi.encode(PAYEE_TYPEHASH, o.payees[i].payee, o.payees[i].bps));
        }
        return keccak256(
            abi.encode(
                ORDER_TYPEHASH,
                o.ticketId,
                o.grower,
                keccak256(abi.encodePacked(ps)),
                o.gross,
                o.checkoff,
                o.nonce,
                o.deadline,
                o.site
            )
        );
    }

    function _domainSeparator(string memory version) internal view returns (bytes32) {
        return keccak256(
            abi.encode(
                DOMAIN_TYPEHASH, keccak256("GrainSettlement"), keccak256(bytes(version)), block.chainid, address(this)
            )
        );
    }

    function _authorizeUpgrade(address) internal override onlyOwner {}
}
```

## PSN\_CN-2026-07.pdf

[Open the file](inputs/PSN_CN-2026-07.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Plains Settlement Network  |  CN-2026-07  |  Issued October 22, 2026
Page 1
Plains Settlement Network
Change Notice CN-2026-07: GrainSettlement V2 and the move to cUSD
To
Member integration contacts
From
Guadalupe Richardson, Network Operations
Member proxy
Midplains United Cooperative
Window
Friday, November 13, 2026, from 6:00 pm Central. Expected at or about block 4,809,140.
1. What happens
Each member's GrainSettlement proxy is upgraded in place to the V2 implementation. The proxy address does not
change, storage carries over, and no member action is needed for the upgrade itself. Contract source for V2 is
attached to this notice and is the reference for anything not spelled out here.
New settlements pay in cUSD from the moment the upgrade lands. PUSD remains on the network, and the treasury
wallet keeps its PUSD balance and approvals until members ask us to close them.
2. Addresses
Item
Address
Notes
Settlement proxy
0x5d3437a221709310d584232104ABcDAB2DbC1c77
unchanged
V1 implementation
0x7fEc08faE2D49E4A4caE7BE707f4651d4E08b4ef
retired
V2 implementation
0xDC8F68E4bE51a7f1AdF5d6c6A7176C0a03972542
new
Treasury wallet
0x99a4Fa061c160B2a8D6e3fF40d57462F64374f03
unchanged
PUSD
0x753b4fAc0276969Ae9686bEfA32F445EeB4995A6
18 decimals
cUSD
0x0c657bb61854234621eBEA3b83EeEb6e10D13958
6 decimals
3. For integrators
Orders. V2 orders carry a list of payees in basis points instead of a single payee, and are signed under domain
version "2". The new site field is the member's own site code in ASCII, left aligned, the way ticket numbers
already are. Order amounts are in cUSD units.
Orders from 2.x-era clients. Orders signed in the V1 format will continue to be honored through the end of
November, so members do not need to change every location on the same night.
Part payments. A ticket may now be paid in more than one settlement.
Batches. Several orders can go in one transaction.
Events. SettlementPosted has the same fields in the same order. At the request of the lenders, payee is now an
indexed field so a bank can subscribe to its own payments. Two events are added for payouts the custodian will not
yet accept.
Operations console. Member desk staff can create V2 orders, releases and voids from the PSN console as soon as
the upgrade is in.

--- page 2 of 2 ---
Plains Settlement Network  |  CN-2026-07  |  Issued October 22, 2026
Page 2
4. Network parameters (unchanged)
Parameter
Value
Chain ID
48108
Consensus
Clique proof of authority, 11 sealers across 9 member sites
Block period
30 seconds
Finality
PSN does not publish a confirmation depth. Members set their own.
5. Back-out
If the upgrade fails validation the window closes at 10:00 pm with V1 still in place and a new date will be set. Once
V2 is accepting orders there is no back-out to V1, because V1 cannot read V2 settlement records.
Questions to psn-ops@plainssettlement.net before noon on Wednesday, November 11.
```

## RE\_RE\_GrainPay\_3.0.eml

[Open the file](inputs/RE_RE_GrainPay_3.0.eml) · email, 3 KB

```
From: Gloria Greene <ggreene@midplainsunited.coop>
To: Larry Burke <lburke@midplainsunited.coop>, Terry Wright <twright@midplainsunited.coop>
Cc: Doris Jenkins <djenkins@midplainsunited.coop>, Stephen Cunningham <scunningham@midplainsunited.coop>
Date: Sun, 15 Nov 2026 19:12:44 -0600
Subject: RE: RE: GrainPay 3.0 - few things before you build it

Larry,

Assignments file is current as of Friday, all of them, old ones too. The lender or landlord gets their percent of any grain delivered while the assignment was in force, so go by the delivery date on the scale ticket and not the day we get around to paying. The effective date counts, the released date doesn't. Whatever percent is left over belongs to the grower.

The scale house can only put one name on an order today, and on the split ones they've just been writing the grower. Those folks have been waiting on 3.0 to get paid right, or Stephen's desk has been doing them. Don't go by the name on the order for those.

Gloria Greene
Credit and Liens

-----Original Message-----
From: Stephen Cunningham
Sent: Sunday, November 15, 2026 4:40 PM
To: Doris Jenkins; Larry Burke; Terry Wright
Cc: Gloria Greene
Subject: RE: GrainPay 3.0 - few things before you build it

For what it's worth the desk was on the PSN console Friday night and most of Saturday. We did the split tickets that were loudest, a couple of part payments, and some voids Terry's people called in. Custodian hadn't cleared every wallet for cUSD yet so a few of those are sitting, I'm working that with them.

I'm leaving the PUSD wallet open through year end.

Stephen
Treasury

-----Original Message-----
From: Doris Jenkins
Sent: Sunday, November 15, 2026 2:15 PM
To: Terry Wright; Larry Burke
Cc: Stephen Cunningham; Gloria Greene
Subject: RE: GrainPay 3.0 - few things before you build it

Terry, I hear you on the wait, but I had the auditors in here over August 30 and I am not doing that again. Nothing goes to the ledger that might come back out.

Larry, 1112 is in and posted. Friday's batch never came and neither did Saturday's, so put it all in one for Monday. Rev 5 of the spec is the one to use.

Doris

-----Original Message-----
From: Terry Wright
Sent: Sunday, November 15, 2026 11:08 AM
To: Larry Burke
Cc: Doris Jenkins; Stephen Cunningham; Gloria Greene
Subject: GrainPay 3.0 - few things before you build it

Larry,

While you've got the hood up. Guys are standing at the counter three, four minutes waiting on "PAID" with a line of trucks behind them. It's the confirmations setting, right? Can we take it from 6 down to 2?

Other thing, rollout sheet is updated. West end isn't done cutting and I'm not pulling a scale house PC apart in the middle of harvest, so some of those slid. Old client works fine in the meantime as far as I can tell.

Terry
```

## client\_rollout\_3.0.xlsx

[Open the file](inputs/client_rollout_3.0.xlsx) · Excel workbook, 9 KB

**Sheet: 3.0 client rollout**

| GrainPay 3.0 client rollout, by site |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Terry Wright, Elevator Operations. Updated 11/15. Times are local to the site. |   |   |   |   |   |   |   |   |   |   |
| Site | Location | County | TZ | Client now | Upgrade date | Start | Done by | District lead | Signer wallet | Remarks |
| ALBN | Albion | Boone | CT | 2.8.3 | 2026-11-23 | 15:00 | 16:30 | Terry Wright | 0xEF552969E247A747FA0deD2661BBF366ED3e332D |   |
| ALDA | Alda | Hall | CT | 2.8.3 | 2026-11-18 | 07:00 | 08:30 | Stephanie Gilbert | 0xBb4Bc97CfD47108d10588292C7651d4Aa86FCA29 |   |
| ALLI | Alliance | Box Butte | MT | 2.8.3 | 2026-12-03 | 08:00 | 09:30 | Rebecca Perez | 0xedD2ecE8Cd25C3bE6105Fa8B79eDbb1011526184 |   |
| ANSL | Ansley | Custer | CT | 2.7.0 | 2026-11-20 | 13:00 | 14:30 | Terry Wright | 0x1993ec17af3D0E56e10Cb9f47bb6feB12906d3E3 |   |
| BRDG | Bridgeport | Morrill | MT | 2.8.2 | 2026-12-08 | 09:00 | 10:30 | Rebecca Perez | 0x2bf3F56D41CF0f2762C00D3b0d47ab1753d56024 |   |
| BROK | Broken Bow | Custer | CT | 2.8.3 | 2026-11-30 | 18:30 | 20:00 | Stephanie Gilbert | 0xE5c8Cd8bd1495a479624f7a541E1dAA4aD89582d | After close, they run till 6 |
| CAIR | Cairo | Hall | CT | 2.8.3 | 2026-11-17 | 07:00 | 08:30 | Stephanie Gilbert | 0xEd93cDa329142D55da6f957e9026321Ab404A6B1 | First one, I will be there |
| CENT | Central City | Merrick | CT | 2.8.3 | 2026-11-25 | 15:00 | 16:30 | Terry Wright | 0xeD0445Ac7a9AEd2F400Cf26017C0ce8dDE8aAEf8 |   |
| CHAP | Chapman | Merrick | CT | 2.8.3 | 2026-11-24 | 13:00 | 14:30 | Stephanie Gilbert | 0xc707AcEf77A415fb01aFFbB2a2e77A58f0f0925d |   |
| COZD | Cozad | Dawson | CT | 2.8.3 | 2026-11-23 | 15:00 | 16:30 | Rebecca Perez | 0xD70b4915e6b03cB39653EC927e6584bf419e3D02 |   |
| CURT | Curtis | Frontier | CT | 2.8.2 | 2026-11-30 | 16:30 | 17:45 | Rebecca Perez | 0xd8d20C1DC85b4931F6427F25CBF6894bAB4a0B4C | After corn is done |
| DANN | Dannebrog | Howard | CT | 2.8.3 | 2026-11-24 | 07:00 | 08:30 | Terry Wright | 0xd6136EceC5e236e908346d5120c8e5A472779278 | Scale house PC is being replaced the 23rd |
| DONI | Doniphan | Hall | CT | 2.8.3 | 2026-11-23 | 07:00 | 08:30 | Stephanie Gilbert | 0xe4496E395B3F6eDE0a04e51DeE8E80A3Dcad7756 |   |
| ELMC | Elm Creek | Buffalo | CT | 2.8.3 | 2026-11-18 | 07:00 | 08:30 | Terry Wright | 0x83C03f76d3818FA7f35cB237bbe3d7A9Ab19CC95 |   |
| FULL | Fullerton | Nance | CT | 2.8.2 | 2026-11-23 | 07:00 | 08:30 | Terry Wright | 0xbBaC71DF4D7B69937F1c03f87D1D2edB37255a23 |   |
| GENE | Geneva | Fillmore | CT | 2.8.3 | 2026-11-18 | 07:00 | 08:30 | Stephanie Gilbert | 0x40A8885F8D92c4B7957EE455Aa68f92004fCB422 | Two lanes, same PC |
| GIBB | Gibbon | Buffalo | CT | 2.8.3 | 2026-11-23 | 15:00 | 16:30 | Terry Wright | 0x423Fa2D14A31eaf87F3AC9554258AD9017a777f5 | Two lanes, same PC |
| GOTH | Gothenburg | Dawson | CT | 2.8.3 | 2026-11-23 | 07:00 | 08:30 | Rebecca Perez | 0xb029ff310f1E47b4977040160860e772705b99Fc | Call first |
| GRNT | Grant | Perkins | MT | 2.8.3 | 2026-11-30 | 13:30 | 15:00 | Rebecca Perez | 0x69D5DAD23bc5f004C3D23016D555f82fFbC888B7 |   |
| HAST | Hastings West | Adams | CT | 2.8.3 | 2026-11-25 | 15:00 | 16:30 | Terry Wright | 0x0bB29B0E04eB3AC128eA66dEE8304f273064075d | Call first |
| HOLD | Holdrege | Phelps | CT | 2.8.3 | 2026-11-24 | 09:30 | 11:00 | Terry Wright | 0x8DC27003dC3ADaA7406F8e97441950e67896811a | Call first |
| IMPR | Imperial | Chase | MT | 2.8.3 | 2026-11-30 | 16:00 | 17:30 | Rebecca Perez | 0x98a4b3603cad8594c38E227D0065C2120722F898 | Same crew as Grant, drives over |
| LOUP | Loup City | Sherman | CT | 2.8.3 | 2026-11-19 | 09:30 | 11:00 | Terry Wright | 0x94457F871526101132976106fc60D7612e2A97a7 | Call first |
| MIND | Minden | Kearney | CT | 2.8.3 | 2026-11-24 | 13:00 | 14:30 | Terry Wright | 0x2A341bA1c9039eF5730c9eC130Cc7a7303779f82 |   |
| OGAL | Ogallala | Keith | MT | 2.8.3 | 2026-11-24 | 09:30 | 11:00 | Rebecca Perez | 0xcBB14EB2D20B5Fe4Be42Ba25b0B56db7B7E114EB | Two lanes, same PC |
| ORDN | Ord | Valley | CT | 2.7.0 |   |   |   | Terry Wright | 0x49181Fc0B12757d5F2150D96d1A312C11BB732B1 | Waiting on a new box, no date yet |
| PHIL | Phillips | Hamilton | CT | 2.8.3 | 2026-11-24 | 09:30 | 11:00 | Terry Wright | 0x4938E5739f55Ad9135D55B520A729666bC215AFf | Two lanes, same PC |
| RAVN | Ravenna | Buffalo | CT | 2.8.3 | 2026-11-19 | 13:00 | 15:00 | Stephanie Gilbert | 0x4bC69A29591832aBa39e52766BCBcdC9d659D0d4 | Link is slow, allow extra |
| SHEL | Shelton | Buffalo | CT | 2.8.3 | 2026-11-20 | 13:00 | 14:30 | Terry Wright | 0xd7Be55692b929F3331aaCe9218E250b7cD590820 |   |
| SIDN | Sidney | Cheyenne | MT | 2.8.3 | 2026-12-02 | 08:00 | 09:30 | Rebecca Perez | 0x85d7199501ba3787e579fd02a4dDB2bdd868B744 | Sunflowers and late corn, not before December |
| STPL | St. Paul | Howard | CT | 2.8.3 | 2026-11-18 | 07:00 | 08:30 | Stephanie Gilbert | 0xd1427f9031bd816E7c03faea3Dfb353ACE845254 |   |
| SUTT | Sutton | Clay | CT | 2.8.3 | 2026-11-19 | 09:30 | 11:00 | Stephanie Gilbert | 0xEA11Ff44E9eE45Fe8f1E5fF461fD72078C4a0F73 |   |
| WOOD | Wood River | Hall | CT | 2.8.3 | 2026-11-19 | 09:30 | 11:00 | Stephanie Gilbert | 0xB04349e98cCB1C1Ce0868eEf853e8299dd1b0a0c |   |
| YORK | York North | York | CT | 2.8.3 | 2026-11-20 | 13:00 | 14:30 | Terry Wright | 0xCa0E9BD4d79f53e38a890b4B1d4a7Dc4f5aA8aa7 |   |

## erp\_batch\_GP-26-1112.csv

[Open the file](inputs/erp_batch_GP-26-1112.csv) · CSV table, 44 KB

| batch\_id | doc\_no | line\_no | posting\_date | account | party\_no | ticket | debit | credit | tx\_hash | block\_no | memo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GP-26-1112 | GP5DF0D0C411 | 1 | 2026-11-11 | 1310 | 411893 | GOTH-603674 | 14468.05 |   | 0x5df0d0c411e280d5f509371237a04123c770ad506610f41e4e3b320ffa4f7d16 | 4803890 | Grain settlement |
| GP-26-1112 | GP5DF0D0C411 | 2 | 2026-11-11 | 2230 |   | GOTH-603674 |   | 17.48 | 0x5df0d0c411e280d5f509371237a04123c770ad506610f41e4e3b320ffa4f7d16 | 4803890 | Grain settlement |
| GP-26-1112 | GP5DF0D0C411 | 3 | 2026-11-11 | 1050 | 410271 | GOTH-603674 |   | 14450.57 | 0x5df0d0c411e280d5f509371237a04123c770ad506610f41e4e3b320ffa4f7d16 | 4803890 | Grain settlement |
| GP-26-1112 | GP2D340FD119 | 1 | 2026-11-11 | 1310 | 410297 | CAIR-603848 | 10106.01 |   | 0x2d340fd1193ded5909b32f5316b8f7f3aac8fdbfbc8500903207519a0c95c7f1 | 4803917 | Grain settlement |
| GP-26-1112 | GP2D340FD119 | 2 | 2026-11-11 | 2230 |   | CAIR-603848 |   | 50.53 | 0x2d340fd1193ded5909b32f5316b8f7f3aac8fdbfbc8500903207519a0c95c7f1 | 4803917 | Grain settlement |
| GP-26-1112 | GP2D340FD119 | 3 | 2026-11-11 | 1050 | 410297 | CAIR-603848 |   | 10055.48 | 0x2d340fd1193ded5909b32f5316b8f7f3aac8fdbfbc8500903207519a0c95c7f1 | 4803917 | Grain settlement |
| GP-26-1112 | GPD91F98CAB8 | 1 | 2026-11-11 | 1310 | 411466 | GENE-603831 | 43162.73 |   | 0xd91f98cab8a2742175c37f746afd4afdf7c7490fcff8ef88dd31f203e12d84b7 | 4803921 | Grain settlement |
| GP-26-1112 | GPD91F98CAB8 | 2 | 2026-11-11 | 2230 |   | GENE-603831 |   | 215.81 | 0xd91f98cab8a2742175c37f746afd4afdf7c7490fcff8ef88dd31f203e12d84b7 | 4803921 | Grain settlement |
| GP-26-1112 | GPD91F98CAB8 | 3 | 2026-11-11 | 1050 | 411466 | GENE-603831 |   | 42946.92 | 0xd91f98cab8a2742175c37f746afd4afdf7c7490fcff8ef88dd31f203e12d84b7 | 4803921 | Grain settlement |
| GP-26-1112 | GP160EBAC0A4 | 1 | 2026-11-11 | 1310 | 411733 | GENE-603728 | 19326.86 |   | 0x160ebac0a4f813305b5065635894656b94bf0ec74065d5f412c0da79622bea94 | 4803926 | Grain settlement |
| GP-26-1112 | GP160EBAC0A4 | 2 | 2026-11-11 | 2230 |   | GENE-603728 |   | 96.63 | 0x160ebac0a4f813305b5065635894656b94bf0ec74065d5f412c0da79622bea94 | 4803926 | Grain settlement |
| GP-26-1112 | GP160EBAC0A4 | 3 | 2026-11-11 | 1050 | 411349 | GENE-603728 |   | 19230.23 | 0x160ebac0a4f813305b5065635894656b94bf0ec74065d5f412c0da79622bea94 | 4803926 | Grain settlement |
| GP-26-1112 | GP828AC2AEDA | 1 | 2026-11-11 | 1310 | 410297 | FULL-603647 | 3843.71 |   | 0x828ac2aedaba11f5b9fe4c6964e35164492c7d7bf1d924249b81a071d1a16ae1 | 4803928 | Grain settlement |
| GP-26-1112 | GP828AC2AEDA | 2 | 2026-11-11 | 2230 |   | FULL-603647 |   | 4.77 | 0x828ac2aedaba11f5b9fe4c6964e35164492c7d7bf1d924249b81a071d1a16ae1 | 4803928 | Grain settlement |
| GP-26-1112 | GP828AC2AEDA | 3 | 2026-11-11 | 1050 | 410297 | FULL-603647 |   | 3838.94 | 0x828ac2aedaba11f5b9fe4c6964e35164492c7d7bf1d924249b81a071d1a16ae1 | 4803928 | Grain settlement |
| GP-26-1112 | GP5F2E5ECF14 | 1 | 2026-11-11 | 1310 | 411014 | GRNT-603838 | 8305.84 |   | 0x5f2e5ecf14933252d17f4d53dfdf13aff1338e117b604c8ab93ffb47c4a7b853 | 4803931 | Grain settlement |
| GP-26-1112 | GP5F2E5ECF14 | 2 | 2026-11-11 | 2230 |   | GRNT-603838 |   | 10.46 | 0x5f2e5ecf14933252d17f4d53dfdf13aff1338e117b604c8ab93ffb47c4a7b853 | 4803931 | Grain settlement |
| GP-26-1112 | GP5F2E5ECF14 | 3 | 2026-11-11 | 1050 | 411014 | GRNT-603838 |   | 8295.38 | 0x5f2e5ecf14933252d17f4d53dfdf13aff1338e117b604c8ab93ffb47c4a7b853 | 4803931 | Grain settlement |
| GP-26-1112 | GPF0671500BD | 1 | 2026-11-11 | 1310 | 410458 | HAST-603656 | 3784.09 |   | 0xf0671500bdde7cc655f90e7462375856f5b9eba5289697e70515df601f65ccc6 | 4803933 | Grain settlement |
| GP-26-1112 | GPF0671500BD | 2 | 2026-11-11 | 2230 |   | HAST-603656 |   | 4.58 | 0xf0671500bdde7cc655f90e7462375856f5b9eba5289697e70515df601f65ccc6 | 4803933 | Grain settlement |
| GP-26-1112 | GPF0671500BD | 3 | 2026-11-11 | 1050 | 410458 | HAST-603656 |   | 3779.51 | 0xf0671500bdde7cc655f90e7462375856f5b9eba5289697e70515df601f65ccc6 | 4803933 | Grain settlement |
| GP-26-1112 | GP2C4F3DAF5C | 1 | 2026-11-11 | 1310 | 411299 | DONI-603436 | 9659.85 |   | 0x2c4f3daf5c04514ef16971ccf8776b65291efc179150615ec8e0239acc270962 | 4803936 | Grain settlement |
| GP-26-1112 | GP2C4F3DAF5C | 2 | 2026-11-11 | 2230 |   | DONI-603436 |   | 48.30 | 0x2c4f3daf5c04514ef16971ccf8776b65291efc179150615ec8e0239acc270962 | 4803936 | Grain settlement |
| GP-26-1112 | GP2C4F3DAF5C | 3 | 2026-11-11 | 1050 | 411299 | DONI-603436 |   | 9611.55 | 0x2c4f3daf5c04514ef16971ccf8776b65291efc179150615ec8e0239acc270962 | 4803936 | Grain settlement |
| GP-26-1112 | GP330690311D | 1 | 2026-11-11 | 1310 | 411376 | CENT-603918 | 21026.32 |   | 0x330690311d32f9d83650595ba4b6658b243541f9ce50a034aab2039cc54ee348 | 4803938 | Grain settlement |
| GP-26-1112 | GP330690311D | 2 | 2026-11-11 | 2230 |   | CENT-603918 |   | 105.13 | 0x330690311d32f9d83650595ba4b6658b243541f9ce50a034aab2039cc54ee348 | 4803938 | Grain settlement |
| GP-26-1112 | GP330690311D | 3 | 2026-11-11 | 1050 | 410856 | CENT-603918 |   | 20921.19 | 0x330690311d32f9d83650595ba4b6658b243541f9ce50a034aab2039cc54ee348 | 4803938 | Grain settlement |
| GP-26-1112 | GPB4646E4B29 | 1 | 2026-11-11 | 1310 | 410236 | LOUP-603723 | 52918.70 |   | 0xb4646e4b29c6a978b2f89ba17fba91db2e8226ca0f530f567c76e7280db4a4ab | 4803939 | Grain settlement |
| GP-26-1112 | GPB4646E4B29 | 2 | 2026-11-11 | 2230 |   | LOUP-603723 |   | 264.59 | 0xb4646e4b29c6a978b2f89ba17fba91db2e8226ca0f530f567c76e7280db4a4ab | 4803939 | Grain settlement |
| GP-26-1112 | GPB4646E4B29 | 3 | 2026-11-11 | 1050 | 410236 | LOUP-603723 |   | 52654.11 | 0xb4646e4b29c6a978b2f89ba17fba91db2e8226ca0f530f567c76e7280db4a4ab | 4803939 | Grain settlement |
| GP-26-1112 | GP5E30C0F16D | 1 | 2026-11-11 | 1310 | 411014 | CURT-603796 | 15806.93 |   | 0x5e30c0f16db358ebda720f52e1267be83698ccb880e1b44d539749bfbe0d96a3 | 4803942 | Grain settlement |
| GP-26-1112 | GP5E30C0F16D | 2 | 2026-11-11 | 2230 |   | CURT-603796 |   | 18.93 | 0x5e30c0f16db358ebda720f52e1267be83698ccb880e1b44d539749bfbe0d96a3 | 4803942 | Grain settlement |
| GP-26-1112 | GP5E30C0F16D | 3 | 2026-11-11 | 1050 | 411014 | CURT-603796 |   | 15788.00 | 0x5e30c0f16db358ebda720f52e1267be83698ccb880e1b44d539749bfbe0d96a3 | 4803942 | Grain settlement |
| GP-26-1112 | GP0043E45D91 | 1 | 2026-11-11 | 1310 | 411114 | ORDN-603532 | 10595.41 |   | 0x0043e45d91c713cc938241c7c9f9a06bef03d62e8c22e867a53c895e0d838b32 | 4803958 | Grain settlement |
| GP-26-1112 | GP0043E45D91 | 2 | 2026-11-11 | 2230 |   | ORDN-603532 |   | 52.98 | 0x0043e45d91c713cc938241c7c9f9a06bef03d62e8c22e867a53c895e0d838b32 | 4803958 | Grain settlement |
| GP-26-1112 | GP0043E45D91 | 3 | 2026-11-11 | 1050 | 410271 | ORDN-603532 |   | 10542.43 | 0x0043e45d91c713cc938241c7c9f9a06bef03d62e8c22e867a53c895e0d838b32 | 4803958 | Grain settlement |
| GP-26-1112 | GP2D8C519A42 | 1 | 2026-11-11 | 1310 | 411733 | MIND-603855 | 9222.79 |   | 0x2d8c519a42448509414c46a59ef08b874c4fd9d83afda96a1bee3ae78632d4c8 | 4803960 | Grain settlement |
| GP-26-1112 | GP2D8C519A42 | 2 | 2026-11-11 | 2230 |   | MIND-603855 |   | 46.11 | 0x2d8c519a42448509414c46a59ef08b874c4fd9d83afda96a1bee3ae78632d4c8 | 4803960 | Grain settlement |
| GP-26-1112 | GP2D8C519A42 | 3 | 2026-11-11 | 1050 | 411349 | MIND-603855 |   | 9176.68 | 0x2d8c519a42448509414c46a59ef08b874c4fd9d83afda96a1bee3ae78632d4c8 | 4803960 | Grain settlement |
| GP-26-1112 | GP66DDDFF594 | 1 | 2026-11-11 | 1310 | 411839 | IMPR-603539 | 8718.95 |   | 0x66dddff594798c3ea9607b9b952dac4e3c7cae3a5bc2b7ab112a6aff77d57abe | 4803961 | Grain settlement |
| GP-26-1112 | GP66DDDFF594 | 2 | 2026-11-11 | 2230 |   | IMPR-603539 |   | 10.83 | 0x66dddff594798c3ea9607b9b952dac4e3c7cae3a5bc2b7ab112a6aff77d57abe | 4803961 | Grain settlement |
| GP-26-1112 | GP66DDDFF594 | 3 | 2026-11-11 | 1050 | 410856 | IMPR-603539 |   | 8708.12 | 0x66dddff594798c3ea9607b9b952dac4e3c7cae3a5bc2b7ab112a6aff77d57abe | 4803961 | Grain settlement |
| GP-26-1112 | GPFBB386034E | 1 | 2026-11-11 | 1310 | 411600 | HOLD-603546 | 10943.16 |   | 0xfbb386034e48f9a2b1d708e64cd73261520c7526eff1221f4ad6617c07889498 | 4803973 | Grain settlement |
| GP-26-1112 | GPFBB386034E | 2 | 2026-11-11 | 2230 |   | HOLD-603546 |   | 13.38 | 0xfbb386034e48f9a2b1d708e64cd73261520c7526eff1221f4ad6617c07889498 | 4803973 | Grain settlement |
| GP-26-1112 | GPFBB386034E | 3 | 2026-11-11 | 1050 | 411600 | HOLD-603546 |   | 10929.78 | 0xfbb386034e48f9a2b1d708e64cd73261520c7526eff1221f4ad6617c07889498 | 4803973 | Grain settlement |
| GP-26-1112 | GP9C1F01B8EF | 1 | 2026-11-12 | 1310 | 410710 | ELMC-603824 | 20165.55 |   | 0x9c1f01b8ef8f818266e27b47ac98ce0b2aef623c93a9b271cfe4b335eacee4e9 | 4805037 | Grain settlement |
| GP-26-1112 | GP9C1F01B8EF | 2 | 2026-11-12 | 2230 |   | ELMC-603824 |   | 24.47 | 0x9c1f01b8ef8f818266e27b47ac98ce0b2aef623c93a9b271cfe4b335eacee4e9 | 4805037 | Grain settlement |
| GP-26-1112 | GP9C1F01B8EF | 3 | 2026-11-12 | 1050 | 410710 | ELMC-603824 |   | 20141.08 | 0x9c1f01b8ef8f818266e27b47ac98ce0b2aef623c93a9b271cfe4b335eacee4e9 | 4805037 | Grain settlement |
| GP-26-1112 | GP7E490A1DFB | 1 | 2026-11-12 | 1310 | 410371 | LOUP-603788 | 12323.06 |   | 0x7e490a1dfbcf2ade00502819d8d4186adbff0d861d74a056e83d77e42e45d109 | 4805051 | Grain settlement |
| GP-26-1112 | GP7E490A1DFB | 2 | 2026-11-12 | 2230 |   | LOUP-603788 |   | 15.38 | 0x7e490a1dfbcf2ade00502819d8d4186adbff0d861d74a056e83d77e42e45d109 | 4805051 | Grain settlement |
| GP-26-1112 | GP7E490A1DFB | 3 | 2026-11-12 | 1050 | 410371 | LOUP-603788 |   | 12307.68 | 0x7e490a1dfbcf2ade00502819d8d4186adbff0d861d74a056e83d77e42e45d109 | 4805051 | Grain settlement |
| GP-26-1112 | GPA6D01E6A06 | 1 | 2026-11-12 | 1310 | 411470 | CAIR-603636 | 43602.37 |   | 0xa6d01e6a06195fd999ee37f32a93371ee9889021a83bb3236338ea6b13579036 | 4805072 | Grain settlement |
| GP-26-1112 | GPA6D01E6A06 | 2 | 2026-11-12 | 2230 |   | CAIR-603636 |   | 218.01 | 0xa6d01e6a06195fd999ee37f32a93371ee9889021a83bb3236338ea6b13579036 | 4805072 | Grain settlement |
| GP-26-1112 | GPA6D01E6A06 | 3 | 2026-11-12 | 1050 | 410856 | CAIR-603636 |   | 43384.36 | 0xa6d01e6a06195fd999ee37f32a93371ee9889021a83bb3236338ea6b13579036 | 4805072 | Grain settlement |
| GP-26-1112 | GP5D999F2EB1 | 1 | 2026-11-12 | 1310 | 410297 | RAVN-604042 | 3527.17 |   | 0x5d999f2eb13f287f8fe50542bb2d36cafe193b30bf38f7d8579c51c5970406d7 | 4805139 | Grain settlement |
| GP-26-1112 | GP5D999F2EB1 | 2 | 2026-11-12 | 2230 |   | RAVN-604042 |   | 4.34 | 0x5d999f2eb13f287f8fe50542bb2d36cafe193b30bf38f7d8579c51c5970406d7 | 4805139 | Grain settlement |
| GP-26-1112 | GP5D999F2EB1 | 3 | 2026-11-12 | 1050 | 410297 | RAVN-604042 |   | 3522.83 | 0x5d999f2eb13f287f8fe50542bb2d36cafe193b30bf38f7d8579c51c5970406d7 | 4805139 | Grain settlement |
| GP-26-1112 | GP4C5CDBB20D | 1 | 2026-11-12 | 1310 | 410236 | ALDA-603970 | 20614.24 |   | 0x4c5cdbb20d76a6335ec8e23665f3ece192defb33a55031e6fcac734d6c0237e2 | 4805166 | Grain settlement |
| GP-26-1112 | GP4C5CDBB20D | 2 | 2026-11-12 | 2230 |   | ALDA-603970 |   | 24.41 | 0x4c5cdbb20d76a6335ec8e23665f3ece192defb33a55031e6fcac734d6c0237e2 | 4805166 | Grain settlement |

… (223 more rows in the original file)

## grainpay-2.8.3.zip

[Open the file](inputs/grainpay-2.8.3.zip) · ZIP archive, 22 KB

```
grainpay-2.8.3/CHANGELOG.md  (583 bytes)
grainpay-2.8.3/README.md  (768 bytes)
grainpay-2.8.3/contracts/GrainSettlementV1.sol  (4,116 bytes)
grainpay-2.8.3/docs/api.md  (1,252 bytes)
grainpay-2.8.3/etc/client.json  (257 bytes)
grainpay-2.8.3/etc/server.json  (2,177 bytes)
grainpay-2.8.3/gpclient/__init__.py  (0 bytes)
grainpay-2.8.3/gpclient/api.py  (1,364 bytes)
grainpay-2.8.3/gpclient/cli.py  (1,669 bytes)
grainpay-2.8.3/gpclient/orders.py  (901 bytes)
grainpay-2.8.3/gpclient/outbox.py  (943 bytes)
grainpay-2.8.3/gpclient/receipt.py  (345 bytes)
grainpay-2.8.3/gpclient/submit.py  (1,491 bytes)
grainpay-2.8.3/gpcommon/__init__.py  (0 bytes)
grainpay-2.8.3/gpcommon/eip712.py  (1,148 bytes)
grainpay-2.8.3/gpcommon/ids.py  (495 bytes)
grainpay-2.8.3/gpcommon/keccak.py  (1,942 bytes)
grainpay-2.8.3/gpcommon/secp256k1.py  (2,726 bytes)
grainpay-2.8.3/gpcommon/units.py  (439 bytes)
grainpay-2.8.3/gpserver/__init__.py  (0 bytes)
grainpay-2.8.3/gpserver/__main__.py  (654 bytes)
grainpay-2.8.3/gpserver/abi.py  (1,259 bytes)
grainpay-2.8.3/gpserver/api.py  (2,196 bytes)
grainpay-2.8.3/gpserver/config.py  (353 bytes)
grainpay-2.8.3/gpserver/indexer.py  (2,725 bytes)
grainpay-2.8.3/gpserver/parties.py  (402 bytes)
grainpay-2.8.3/gpserver/posting.py  (2,585 bytes)
grainpay-2.8.3/gpserver/relay.py  (1,738 bytes)
grainpay-2.8.3/gpserver/replay.py  (1,167 bytes)
grainpay-2.8.3/gpserver/store.py  (1,931 bytes)
grainpay-2.8.3/gpserver/tap.py  (1,284 bytes)
grainpay-2.8.3/tests/__init__.py  (0 bytes)
grainpay-2.8.3/tests/test_hashing.py  (766 bytes)
grainpay-2.8.3/tests/test_orders.py  (1,346 bytes)
```

## outbox\_export.json

[Open the file](inputs/outbox_export.json) · JSON data, 11 KB

```
[
 {
  "site": "CAIR",
  "ticket": "CAIR-604077",
  "state": "PARKED",
  "saved_at": "2026-11-14T00:31:40Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x434149522d363034303737000000000000000000000000000000000000000000",
   "grower": "0x7FdBD31E5A9ED05ECD6542ef31637211043460a1",
   "payee": "0x7FdBD31E5A9ED05ECD6542ef31637211043460a1",
   "gross": "9744773250000000000000",
   "checkoff": "12020000000000000000",
   "nonce": "1794616299839",
   "deadline": "1794875499"
  },
  "attempts": [
   {
    "nonce": "1794616299839",
    "result": "503 maintenance"
   }
  ]
 },
 {
  "site": "CAIR",
  "ticket": "CAIR-603940",
  "state": "PARKED",
  "saved_at": "2026-11-14T00:33:02Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x434149522d363033393430000000000000000000000000000000000000000000",
   "grower": "0x0C727209F6330f8C5F7a02dB8078979bcA41cA4a",
   "payee": "0x0C727209F6330f8C5F7a02dB8078979bcA41cA4a",
   "gross": "10629393600000000000000",
   "checkoff": "53150000000000000000",
   "nonce": "1794616382067",
   "deadline": "1794875582"
  },
  "attempts": [
   {
    "nonce": "1794616382067",
    "result": "503 maintenance"
   }
  ]
 },
 {
  "site": "CAIR",
  "ticket": "CAIR-603832",
  "state": "PARKED",
  "saved_at": "2026-11-14T13:05:50Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x434149522d363033383332000000000000000000000000000000000000000000",
   "grower": "0x440b733FE36C6b060523155B3D37144Ee8525F11",
   "payee": "0x440b733FE36C6b060523155B3D37144Ee8525F11",
   "gross": "9918060950000000000000",
   "checkoff": "49590000000000000000",
   "nonce": "1794661550519",
   "deadline": "1794920750"
  },
  "attempts": [
   {
    "nonce": "1794661550519",
    "result": "503 maintenance"
   }
  ]
 },
 {
  "site": "CAIR",
  "ticket": "CAIR-603968",
  "state": "TIMEOUT",
  "saved_at": "2026-11-14T14:14:02Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x434149522d363033393638000000000000000000000000000000000000000000",
   "grower": "0x8E91271Bdf641a8d2a194Cb747447A4fd590aB8f",
   "payee": "0xC499B017A727483A6FbDD0221b1c313a670ce062",
   "gross": "9422704700000000000000",
   "checkoff": "47110000000000000000",
   "nonce": "1794665614364",
   "deadline": "1794924814"
  },
  "attempts": [
   {
    "nonce": "1794665558195",
    "result": "timeout"
   },
   {
    "nonce": "1794665586763",
    "result": "timeout"
   },
   {
    "nonce": "1794665614364",
    "result": "timeout"
   }
  ]
 },
 {
  "site": "CAIR",
  "ticket": "CAIR-604060",
  "state": "TIMEOUT",
  "saved_at": "2026-11-14T23:59:20Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x434149522d363034303630000000000000000000000000000000000000000000",
   "grower": "0x1a21799ba9a3273601b02B3dBd3EEc3d2a428B25",
   "payee": "0x1a21799ba9a3273601b02B3dBd3EEc3d2a428B25",
   "gross": "19783658400000000000000",
   "checkoff": "23710000000000000000",
   "nonce": "1794700732746",
   "deadline": "1794959932"
  },
  "attempts": [
   {
    "nonce": "1794700676807",
    "result": "timeout"
   },
   {
    "nonce": "1794700704257",
    "result": "timeout"
   },
   {
    "nonce": "1794700732746",
    "result": "timeout"
   }
  ]
 },
 {
  "site": "DANN",
  "ticket": "DANN-604010",
  "state": "SUBMITTED",
  "saved_at": "2026-11-13T21:43:38Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x44414e4e2d363034303130000000000000000000000000000000000000000000",
   "grower": "0xce84b4d18Ee946A1a8978d23f0E760d9Cc9aF94A",
   "payee": "0xF5BE8348D5d4AdbDF198297d34FEb8AD903dfcE3",
   "gross": "10422877500000000000000",
   "checkoff": "12870000000000000000",
   "nonce": "1794606217573",
   "deadline": "1794865417"
  },
  "attempts": [
   {
    "nonce": "1794606217573",
    "result": "accepted"
   }
  ]
 },
 {
  "site": "DANN",
  "ticket": "DANN-604015",
  "state": "PARKED",
  "saved_at": "2026-11-14T14:22:30Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x44414e4e2d363034303135000000000000000000000000000000000000000000",
   "grower": "0xAce00cA14f7DB08B76b0a4A259Ce571D1676c3B8",
   "payee": "0xAce00cA14f7DB08B76b0a4A259Ce571D1676c3B8",
   "gross": "18317005875000000000000",
   "checkoff": "21540000000000000000",
   "nonce": "1794666149952",
   "deadline": "1794925349"
  },
  "attempts": [
   {
    "nonce": "1794666149952",
    "result": "503 maintenance"
   }
  ]
 },
 {
  "site": "DANN",
  "ticket": "DANN-604041",
  "state": "PARKED",
  "saved_at": "2026-11-14T15:31:55Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x44414e4e2d363034303431000000000000000000000000000000000000000000",
   "grower": "0x8EEB91563A2fbE70e8c8385c528052D2aE248a49",
   "payee": "0x8EEB91563A2fbE70e8c8385c528052D2aE248a49",
   "gross": "22605781275000000000000",
   "checkoff": "113030000000000000000",
   "nonce": "1794670315053",
   "deadline": "1794929515"
  },
  "attempts": [
   {
    "nonce": "1794670315053",
    "result": "503 maintenance"
   }
  ]
 },
 {
  "site": "DANN",
  "ticket": "DANN-603787",
  "state": "PARKED",
  "saved_at": "2026-11-14T16:15:03Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x44414e4e2d363033373837000000000000000000000000000000000000000000",
   "grower": "0xb5f99f80EE5A4C9B24fEC9Abdf804A566D549E2F",
   "payee": "0xb5f99f80EE5A4C9B24fEC9Abdf804A566D549E2F",
   "gross": "32428212300000000000000",
   "checkoff": "162140000000000000000",
   "nonce": "1794672903482",
   "deadline": "1794932103"
  },
  "attempts": [
   {
    "nonce": "1794672903482",
    "result": "503 maintenance"
   }
  ]
 },
 {
  "site": "ELMC",
  "ticket": "ELMC-603824",
  "state": "SUBMITTED",
  "saved_at": "2026-11-12T13:39:43Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x454c4d432d363033383234000000000000000000000000000000000000000000",
   "grower": "0x2c5099f85d3C0E4487eC02D337c2FB479bb9AFd8",
   "payee": "0x2c5099f85d3C0E4487eC02D337c2FB479bb9AFd8",
   "gross": "20165546000000000000000",
   "checkoff": "24470000000000000000",
   "nonce": "1794490782968",
   "deadline": "1794749982"
  },
  "attempts": [
   {
    "nonce": "1794490782968",
    "result": "accepted"
   }
  ]
 },
 {
  "site": "ELMC",
  "ticket": "ELMC-604111",
  "state": "PARKED",
  "saved_at": "2026-11-14T00:36:11Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x454c4d432d363034313131000000000000000000000000000000000000000000",
   "grower": "0x571cCabee5ca91e9813950353bd5F6C749351c19",
   "payee": "0x571cCabee5ca91e9813950353bd5F6C749351c19",
   "gross": "3395175000000000000000",
   "checkoff": "4180000000000000000",
   "nonce": "1794616571178",
   "deadline": "1794875771"
  },
  "attempts": [
   {
    "nonce": "1794616571178",
    "result": "503 maintenance"
   }
  ]
 },
 {
  "site": "ELMC",
  "ticket": "ELMC-603989",
  "state": "PARKED",
  "saved_at": "2026-11-14T00:40:27Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x454c4d432d363033393839000000000000000000000000000000000000000000",
   "grower": "0x17427dA703D15Dc5Dd3c78e51aED121E16C43531",
   "payee": "0xB682f666592f48De2bb011bd035aC10Db7688586",
   "gross": "3360749175000000000000",
   "checkoff": "4130000000000000000",
   "nonce": "1794616826913",
   "deadline": "1794876026"
  },
  "attempts": [
   {
    "nonce": "1794616826913",
    "result": "503 maintenance"
   }
  ]
 },
 {
  "site": "ELMC",
  "ticket": "ELMC-603904",
  "state": "PARKED",
  "saved_at": "2026-11-14T13:12:09Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x454c4d432d363033393034000000000000000000000000000000000000000000",
   "grower": "0xd8845274C53fc023aEdAeC5d99a8FaEeF6f1a254",
   "payee": "0xd8845274C53fc023aEdAeC5d99a8FaEeF6f1a254",
   "gross": "4382018325000000000000",
   "checkoff": "5160000000000000000",
   "nonce": "1794661928832",
   "deadline": "1794921128"
  },
  "attempts": [
   {
    "nonce": "1794661928832",
    "result": "503 maintenance"
   }
  ]
 },
 {
  "site": "ELMC",
  "ticket": "ELMC-603983",
  "state": "TIMEOUT",
  "saved_at": "2026-11-14T13:42:38Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x454c4d432d363033393833000000000000000000000000000000000000000000",
   "grower": "0x005D6cB90fDB506E82271daF4Cc204A4B388cAdA",
   "payee": "0xe70614B2e4f2c82a3EEfD27DA62a22c254A91cF0",
   "gross": "4182182550000000000000",
   "checkoff": "5110000000000000000",
   "nonce": "1794663730676",
   "deadline": "1794922930"
  },
  "attempts": [
   {
    "nonce": "1794663674095",
    "result": "timeout"
   },
   {
    "nonce": "1794663702872",
    "result": "timeout"
   },
   {
    "nonce": "1794663730676",
    "result": "timeout"
   }
  ]
 },
 {
  "site": "RAVN",
  "ticket": "RAVN-603937",
  "state": "SUBMITTED",
  "saved_at": "2026-11-13T03:29:12Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x5241564e2d363033393337000000000000000000000000000000000000000000",
   "grower": "0xE01f6ce98984CF0E3A3fa75C4D28A5d07FB66c08",
   "payee": "0xE01f6ce98984CF0E3A3fa75C4D28A5d07FB66c08",
   "gross": "3595404750000000000000",
   "checkoff": "4340000000000000000",
   "nonce": "1794540552407",
   "deadline": "1794799752"
  },
  "attempts": [
   {
    "nonce": "1794540552407",
    "result": "accepted"
   }
  ]
 },
 {
  "site": "RAVN",
  "ticket": "RAVN-604039",
  "state": "SUBMITTED",
  "saved_at": "2026-11-13T15:19:31Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x5241564e2d363034303339000000000000000000000000000000000000000000",
   "grower": "0x8Fd107942881953721b5b01F977B98Cd91cd64e2",
   "payee": "0x8Fd107942881953721b5b01F977B98Cd91cd64e2",
   "gross": "3240213600000000000000",
   "checkoff": "3970000000000000000",
   "nonce": "1794583170727",
   "deadline": "1794842370"
  },
  "attempts": [
   {
    "nonce": "1794583170727",
    "result": "accepted"
   }
  ]
 },
 {
  "site": "RAVN",
  "ticket": "RAVN-603985",
  "state": "PARKED",
  "saved_at": "2026-11-14T17:02:44Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x5241564e2d363033393835000000000000000000000000000000000000000000",
   "grower": "0x59485dAf65bC574318A27A11bEB26eA148E27Fe4",
   "payee": "0x59485dAf65bC574318A27A11bEB26eA148E27Fe4",
   "gross": "6809674450000000000000",
   "checkoff": "8320000000000000000",
   "nonce": "1794675764070",
   "deadline": "1794934964"
  },
  "attempts": [
   {
    "nonce": "1794675764070",
    "result": "503 maintenance"
   }
  ],
  "note": "bal on this one"
 },
 {
  "site": "RAVN",
  "ticket": "RAVN-604007",
  "state": "PARKED",
  "saved_at": "2026-11-14T18:50:16Z",
  "client": "2.8.3",
  "order": {
   "ticketId": "0x5241564e2d363034303037000000000000000000000000000000000000000000",
   "grower": "0x40fE6308a2cdC720ef456BA5BFcC23B957Ff088a",
   "payee": "0x40fE6308a2cdC720ef456BA5BFcC23B957Ff088a",
   "gross": "9657579600000000000000",
   "checkoff": "11950000000000000000",
   "nonce": "1794682216319",
   "deadline": "1794941416"
  },
  "attempts": [
   {
    "nonce": "1794682216319",
    "result": "503 maintenance"
   }
  ]
 }
]
```

## parties.csv

[Open the file](inputs/parties.csv) · CSV table, 6 KB

| party\_no | name | type | wallet |
|---|---|---|---|
| 410143 | Hansel Grain LLC | GROWER | 0x0C727209F6330f8C5F7a02dB8078979bcA41cA4a |
| 410152 | Dibbern Family Farm | GROWER | 0x29636D29C69DFb37c67093293B89b9446a97304d |
| 410188 | Thede Land &amp; Cattle | GROWER | 0x0b97e6dBC4aC4d2DD38c7E7F3FF9771b59949F39 |
| 410195 | Schmadeke Brothers | GROWER | 0xDc72290E8F467f02363F2707b0CE9E14537f52Ae |
| 410236 | Svoboda Land &amp; Cattle | GROWER | 0x57224f1c84789b9dA511d50A28EA3d3169101334 |
| 410264 | Hadenfeldt Farms LLC | GROWER | 0x440b733FE36C6b060523155B3D37144Ee8525F11 |
| 410271 | Hall County Production Credit | LENDER | 0xF5BE8348D5d4AdbDF198297d34FEb8AD903dfcE3 |
| 410297 | Nitsch Family Farm | GROWER | 0xE01f6ce98984CF0E3A3fa75C4D28A5d07FB66c08 |
| 410338 | Mahoney Land &amp; Cattle | GROWER | 0x8D31C26aBE1887020C4DE09064f7824Aa51d38Ea |
| 410371 | Harders Ag Partners | GROWER | 0x8Fd107942881953721b5b01F977B98Cd91cd64e2 |
| 410380 | Oak Creek Land LP | LANDLORD | 0x4da9496ee3008069Aed0b73B1019Ac37a3b11Dc7 |
| 410405 | Enevoldsen Grain LLC | GROWER | 0xB7ABB81D09f0a0F99b1638BF2a7246Cd1D00A6C6 |
| 410446 | Dethlefs &amp; Sons | GROWER | 0x2A5Fd86B7CFAAEc60F16ED407f65c198b4D829A9 |
| 410458 | Wagoner Farms LLC | GROWER | 0xFcD97471691fc06Fa02539e72Fde8D024055bA0E |
| 410488 | Votipka Farms LLC | GROWER | 0x54F67a852699F933E04983a58cB02652F34188a2 |
| 410526 | Gehring Farms Inc | GROWER | 0x17427dA703D15Dc5Dd3c78e51aED121E16C43531 |
| 410548 | Ziola Family Farm | GROWER | 0x3A84B73e9896661d83B22d8B336B24DffdCbEFfC |
| 410588 | Boersen Brothers | GROWER | 0x2cE6457f4342152096aB4E6161Ec347b21E414D8 |
| 410610 | Klanecky Ag Partners | GROWER | 0x7EC30477b37576d11aC754317c1801088dd25abD |
| 410648 | Sintek Land &amp; Cattle | GROWER | 0x68D404d794F21c1E62c44739eea99FF991898669 |
| 410655 | Wolsleger Family Farm | GROWER | 0xd8845274C53fc023aEdAeC5d99a8FaEeF6f1a254 |
| 410675 | Jarzynka Brothers | GROWER | 0x1a21799ba9a3273601b02B3dBd3EEc3d2a428B25 |
| 410686 | Moravec Farms LLC | GROWER | 0x06291DFF0c7720f7d372A4e26734f568f4eeCEc3 |
| 410710 | Rathman Grain LLC | GROWER | 0x2c5099f85d3C0E4487eC02D337c2FB479bb9AFd8 |
| 410735 | Vech Farms Inc | GROWER | 0x417265E787F0930c9caC806ec0B7318E91C14A4C |
| 410774 | Roeder Land &amp; Cattle | GROWER | 0x328db0665698E3dE696b5982F1C18A0A6727dF63 |
| 410804 | Meents Farms Inc | GROWER | 0x5408b5dD943618c0fE4346D3c9AeB9F30545e177 |
| 410828 | Holtz Farms Inc | GROWER | 0xB049460e3590678DA22Cb649cd1Ca8B92F5E109D |
| 410835 | Siemers Farms LLC | GROWER | 0x7FdBD31E5A9ED05ECD6542ef31637211043460a1 |
| 410848 | Kucera Ag Partners | GROWER | 0xBddEF38407ecB95A5a62BA0Ff61AA2f921804CA6 |
| 410856 | Overton Equity Finance | LENDER | 0xD069A614df826D6070ff838fC66c91fA53558900 |
| 410879 | Tri-County School Land Lease | LANDLORD | 0xC54A051ECf6B5158256C163e8F93b559dF3C0ed1 |
| 410919 | Wagner Family Trust | LANDLORD | 0xEC4CA3481C2B7Df43AE3c66b180eB0b1CbE97484 |
| 410937 | Zikmund Family Farm | GROWER | 0xb5f99f80EE5A4C9B24fEC9Abdf804A566D549E2F |
| 410977 | Miletta Ranch Holdings | LANDLORD | 0x5E8CDAc1B85CE7462e9E9FEed68650E1bb32ecC2 |
| 411014 | Gdowski &amp; Sons | GROWER | 0xC8576ab94E03ad243Da82fc34c90620697865E19 |
| 411050 | Niemoth Family Farm | GROWER | 0xF17A044B680CFa105128846f523bca982a8A0E5b |
| 411061 | Paulsen Grain LLC | GROWER | 0xEADdd2fB169cd26F7708d3aF9aDC48cD64ea6050 |
| 411078 | Sherman County Bank | LENDER | 0xcA901061aD4C728ea7fc69c608bdA007C1f554F1 |
| 411114 | Buettner Farms Inc | GROWER | 0xce84b4d18Ee946A1a8978d23f0E760d9Cc9aF94A |
| 411117 | Petska Farms LLC | GROWER | 0x83553A6592C2ea6108C05EfCE178aE835a8c5376 |
| 411145 | Wissing Farms Inc | GROWER | 0xD693D760A1fCF22D4cFE1Bb4B0105FceB1d4aE3E |
| 411184 | Sack Ag Partners | GROWER | 0x571cCabee5ca91e9813950353bd5F6C749351c19 |
| 411201 | Kosmicki Ag Partners | GROWER | 0xb1a6202DEB270AfBe7A05A337EAd440232105e69 |
| 411204 | Wiegert Farms Inc | GROWER | 0xAce00cA14f7DB08B76b0a4A259Ce571D1676c3B8 |
| 411232 | Goracke Land &amp; Cattle | GROWER | 0x756d703957cd5c1DF64D2701A3156Bf488cd0720 |
| 411263 | Kroeger Land &amp; Cattle | GROWER | 0x6030B2a6169e4f9406C5525847d673d6A01f4E7c |
| 411299 | Ostdiek &amp; Sons | GROWER | 0x5592834bcb8d10D1062F754448190046bB715cec |
| 411324 | Bosselman Ag Partners | GROWER | 0x6b20d1a87280cb268A6caDaeC81d0E11460926c3 |
| 411349 | Cedar Bluffs National Bank | LENDER | 0xe70614B2e4f2c82a3EEfD27DA62a22c254A91cF0 |
| 411376 | Psota Farms LLC | GROWER | 0x721153dB40092D4b84b4eC47859B6a0B90Ba7FD3 |
| 411402 | Northside Quarter LLC | LANDLORD | 0x3A08f88AEB5cA3dA00E91bd7C04b47607b20b157 |
| 411414 | Rasmussen Farms LLC | GROWER | 0xC6948Be0Ee9a47D13ba173cEe55943E5b3Bd32a6 |
| 411453 | Janulewicz Sisters LLC | LANDLORD | 0x615C5B12b2108a9A38F780e6b0B0589429848767 |
| 411466 | Reimers Farms LLC | GROWER | 0xEccEe1499Fd6D6c81148AfCbB0019e176CfE21D5 |
| 411470 | Dorszynski Family Farm | GROWER | 0x94d46fEDF3D8653A78CB73CfA449778E06507988 |
| 411492 | Stutzman Family Farm | GROWER | 0x6b6e35Dd6673AEB5397551B9Fa19C7a347792289 |
| 411529 | Estate of D. Kuzela | LANDLORD | 0x362F0722CA6EB9b54352E41cAE48212e251056F4 |
| 411569 | Baasch Brothers | GROWER | 0x59485dAf65bC574318A27A11bEB26eA148E27Fe4 |

… (21 more rows in the original file)

## payee\_assignments.csv

[Open the file](inputs/payee_assignments.csv) · CSV table, 4 KB

| grower\_no | payee\_no | payee\_name | pct | effective | released | filing |
|---|---|---|---|---|---|---|
| 410143 | 411402 | Northside Quarter LLC | 40.00 | 2025-03-15 |   | Lease 2021-130 |
| 410152 | 411349 | Cedar Bluffs National Bank | 50.00 | 2025-06-25 |   | UCC 9921109799-8 |
| 410264 | 411078 | Sherman County Bank | 55.00 | 2025-03-04 | 2026-11-06 | UCC 9822619752-6 |
| 410338 | 411635 | Loup Valley Bank &amp; Trust | 45.00 | 2025-08-25 |   | UCC 9824961309-7 |
| 410405 | 410856 | Overton Equity Finance | 50.00 | 2026-12-01 |   | UCC 9821256928-3 |
| 410446 | 410856 | Overton Equity Finance | 60.00 | 2024-06-29 |   | UCC 9821778481-6 |
| 410488 | 410271 | Hall County Production Credit | 70.00 | 2024-02-05 |   | UCC 9822425009-9 |
| 410526 | 411580 | Prairie Farm Credit, ACA | 100.00 | 2024-11-26 |   | UCC 9822378148-2 |
| 410588 | 410271 | Hall County Production Credit | 22.22 | 2024-01-27 |   | UCC 9923557864-6 |
| 410610 | 411078 | Sherman County Bank | 100.00 | 2023-07-19 | 2025-11-03 | UCC 9921204978-9 |
| 410648 | 410271 | Hall County Production Credit | 30.00 | 2024-01-14 |   | UCC 9821506130-7 |
| 410648 | 410380 | Oak Creek Land LP | 12.50 | 2026-05-10 |   | Lease 2020-384 |
| 410655 | 411580 | Prairie Farm Credit, ACA | 65.00 | 2026-11-12 |   | UCC 9822875697-3 |
| 410686 | 411349 | Cedar Bluffs National Bank | 100.00 | 2024-11-19 |   | UCC 9824912971-9 |
| 410735 | 411078 | Sherman County Bank | 100.00 | 2025-08-12 |   | UCC 9921930061-4 |
| 410774 | 410856 | Overton Equity Finance | 100.00 | 2024-10-11 |   | UCC 9923275238-1 |
| 410828 | 412034 | First Platte State Bank | 37.50 | 2024-08-05 |   | UCC 9922928645-1 |
| 411014 | 410856 | Overton Equity Finance | 100.00 | 2024-05-24 | 2025-09-13 | UCC 9822235580-6 |
| 411050 | 411078 | Sherman County Bank | 50.00 | 2024-05-02 |   | UCC 9921109742-6 |
| 411050 | 411529 | Estate of D. Kuzela | 25.00 | 2026-02-04 |   | Lease 2022-126 |
| 411061 | 411580 | Prairie Farm Credit, ACA | 33.33 | 2026-08-01 |   | UCC 9921236537-8 |
| 411114 | 410271 | Hall County Production Credit | 100.00 | 2024-05-25 |   | UCC 9824913166-7 |
| 411117 | 410856 | Overton Equity Finance | 100.00 | 2024-03-22 |   | UCC 9923735466-3 |
| 411145 | 410879 | Tri-County School Land Lease | 100.00 | 2025-01-28 |   | Lease 2019-315 |
| 411184 | 411453 | Janulewicz Sisters LLC | 33.33 | 2025-01-15 |   | Lease 2018-412 |
| 411184 | 410271 | Hall County Production Credit | 33.33 | 2026-05-31 |   | UCC 9824315406-6 |
| 411201 | 412034 | First Platte State Bank | 100.00 | 2025-09-24 |   | UCC 9921400088-2 |
| 411204 | 410856 | Overton Equity Finance | 20.00 | 2025-04-11 |   | UCC 9821319736-6 |
| 411204 | 411402 | Northside Quarter LLC | 12.50 | 2026-03-06 |   | Lease 2023-458 |
| 411204 | 410879 | Tri-County School Land Lease | 17.50 | 2026-07-17 |   | Lease 2019-288 |
| 411324 | 411349 | Cedar Bluffs National Bank | 50.00 | 2023-06-23 | 2026-04-22 | UCC 9921798288-4 |
| 411376 | 410856 | Overton Equity Finance | 100.00 | 2026-07-22 |   | UCC 9921560956-2 |
| 411466 | 411635 | Loup Valley Bank &amp; Trust | 100.00 | 2023-09-05 | 2026-01-10 | UCC 9822681576-8 |
| 411470 | 410856 | Overton Equity Finance | 100.00 | 2025-02-16 |   | UCC 9823911623-5 |
| 411569 | 412034 | First Platte State Bank | 25.00 | 2025-04-24 |   | UCC 9921199407-7 |
| 411583 | 411453 | Janulewicz Sisters LLC | 66.67 | 2025-03-16 |   | Lease 2018-414 |
| 411733 | 411349 | Cedar Bluffs National Bank | 100.00 | 2025-06-23 |   | UCC 9924464667-4 |
| 411801 | 410856 | Overton Equity Finance | 100.00 | 2025-11-05 |   | UCC 9923240050-1 |
| 411839 | 410856 | Overton Equity Finance | 100.00 | 2024-07-09 |   | UCC 9924924195-5 |
| 411863 | 410879 | Tri-County School Land Lease | 100.00 | 2025-05-30 |   | Lease 2019-448 |
| 411893 | 410271 | Hall County Production Credit | 100.00 | 2024-01-18 |   | UCC 9822282736-3 |
| 411959 | 410919 | Wagner Family Trust | 16.67 | 2026-01-20 |   | Lease 2025-430 |
| 411959 | 411349 | Cedar Bluffs National Bank | 16.67 | 2026-06-30 |   | UCC 9824540286-3 |
| 411986 | 412034 | First Platte State Bank | 100.00 | 2025-08-07 |   | UCC 9923170159-6 |
| 412019 | 411078 | Sherman County Bank | 100.00 | 2025-07-13 |   | UCC 9822979588-0 |
| 412074 | 411349 | Cedar Bluffs National Bank | 35.00 | 2024-07-22 |   | UCC 9923887711-6 |
| 412074 | 411402 | Northside Quarter LLC | 15.00 | 2026-05-10 |   | Lease 2024-442 |

## psn\_tap\_20261112-1114.jsonl

[Open the file](inputs/psn_tap_20261112-1114.jsonl) · JSON data, 3.3 MB

```
{"t":"2026-11-12T18:00:08.913Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953b3","hash":"0x945f91cb6ad502776bff35ce0678caa11e9cfd688db18d4f361947b499b5fd02","parentHash":"0x8925c8a8e0b85683ca6d931b85d70a54ad4cbfcd069602421465f0ca4b202b9b","timestamp":"0x6af5fea8","miner":"0x2437782fc355d653c6b4aa1c62d8877e0c015bbe"}}}}
{"t":"2026-11-12T18:00:38.716Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953b4","hash":"0x299dd64e3e666a89e1a1c895839e797275ad3ddbf1fca30335eb967621e7db09","parentHash":"0x945f91cb6ad502776bff35ce0678caa11e9cfd688db18d4f361947b499b5fd02","timestamp":"0x6af5fec6","miner":"0x045743ac059b3c4e5c773f242cfe6c233ba31e70"}}}}
{"t":"2026-11-12T18:01:08.503Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953b5","hash":"0x1e3ac01f48ca05256085b80214fc5751535ad717689c4ccb23ec981fa3e7202e","parentHash":"0x299dd64e3e666a89e1a1c895839e797275ad3ddbf1fca30335eb967621e7db09","timestamp":"0x6af5fee4","miner":"0xf920c72667e41813d447c1c1eb0dc2380f2f8493"}}}}
{"t":"2026-11-12T18:01:38.624Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953b6","hash":"0x443355eb4fe3d1bfc319a5d1af078a40ffbc35af7ac940f3b980075f0baa381c","parentHash":"0x1e3ac01f48ca05256085b80214fc5751535ad717689c4ccb23ec981fa3e7202e","timestamp":"0x6af5ff02","miner":"0x6cc823f26902f20ca0cfae6b4c1a428465400020"}}}}
{"t":"2026-11-12T18:02:08.460Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953b7","hash":"0xf0b6d6d4e72b28c497777522413e00a11c584464c9f5920a5cdbe40aacd080ff","parentHash":"0x443355eb4fe3d1bfc319a5d1af078a40ffbc35af7ac940f3b980075f0baa381c","timestamp":"0x6af5ff20","miner":"0x74683c29824182c51923f131915e12fcf646cfe0"}}}}
{"t":"2026-11-12T18:02:39.198Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953b8","hash":"0xf936773021788efb6805f80ebdd9457a22fda0420e0a8632a4c4f0626596172e","parentHash":"0xf0b6d6d4e72b28c497777522413e00a11c584464c9f5920a5cdbe40aacd080ff","timestamp":"0x6af5ff3e","miner":"0xfd15ab73b951176f9739435f3b235bb44ca3332b"}}}}
{"t":"2026-11-12T18:03:08.839Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953b9","hash":"0x242acccd1af2bfd6a4d92806bba6e26bc0a80a9aa237e452d6a85d1beeccf547","parentHash":"0xf936773021788efb6805f80ebdd9457a22fda0420e0a8632a4c4f0626596172e","timestamp":"0x6af5ff5c","miner":"0xc1793131189386e6ae3806a498c58c8fce5cbb9a"}}}}
{"t":"2026-11-12T18:03:38.757Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953ba","hash":"0xd77242122324387a8596dbb6a1fb2f5e7e69b145ac70ead67ed0947fac64982b","parentHash":"0x242acccd1af2bfd6a4d92806bba6e26bc0a80a9aa237e452d6a85d1beeccf547","timestamp":"0x6af5ff7a","miner":"0xc098253193c90f78fa292acfa06ed9ef238bf5b8"}}}}
{"t":"2026-11-12T18:04:09.236Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953bb","hash":"0x97a8df113af1648fb4a6d17e59e531ee0c0e037ef13bb10dd0b353e22f5b43b5","parentHash":"0xd77242122324387a8596dbb6a1fb2f5e7e69b145ac70ead67ed0947fac64982b","timestamp":"0x6af5ff98","miner":"0x0129b5d89d80f4695aa5ac1ced2b61e2dbe0e3ba"}}}}
{"t":"2026-11-12T18:04:38.861Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953bc","hash":"0x60dc30cde3ac2061f1980f3a802def777bb1345404e76f33afce344affb09400","parentHash":"0x97a8df113af1648fb4a6d17e59e531ee0c0e037ef13bb10dd0b353e22f5b43b5","timestamp":"0x6af5ffb6","miner":"0xee85919185158c922f655ebfd13e44c873c88bb4"}}}}
{"t":"2026-11-12T18:05:08.582Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953bd","hash":"0x2db0b2c1ee3bd99211efe47e260027adfe58bc96c2a7dc7ae188ace280ad6660","parentHash":"0x60dc30cde3ac2061f1980f3a802def777bb1345404e76f33afce344affb09400","timestamp":"0x6af5ffd4","miner":"0x9728cab9c2550792b5b33deaf74ca2a8d7c87ab5"}}}}
{"t":"2026-11-12T18:05:38.777Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953be","hash":"0x13e867d56eacb3c322b40e949415867324686599e7a4b40fb813aa5938f0aa89","parentHash":"0x2db0b2c1ee3bd99211efe47e260027adfe58bc96c2a7dc7ae188ace280ad6660","timestamp":"0x6af5fff2","miner":"0x2437782fc355d653c6b4aa1c62d8877e0c015bbe"}}}}
{"t":"2026-11-12T18:06:08.423Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953bf","hash":"0x86b56107289196444e6bc73b5448bbddb7e5bc7a879ae54c843449ee82f91c61","parentHash":"0x13e867d56eacb3c322b40e949415867324686599e7a4b40fb813aa5938f0aa89","timestamp":"0x6af60010","miner":"0x045743ac059b3c4e5c773f242cfe6c233ba31e70"}}}}
{"t":"2026-11-12T18:06:38.785Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c0","hash":"0x9d0108bee672c7baff76e182b52c549bd5e7220d7a699320ea4731852f3a2de6","parentHash":"0x86b56107289196444e6bc73b5448bbddb7e5bc7a879ae54c843449ee82f91c61","timestamp":"0x6af6002e","miner":"0xf920c72667e41813d447c1c1eb0dc2380f2f8493"}}}}
{"t":"2026-11-12T18:07:08.989Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c1","hash":"0x298d20dd664905c180d233c81e803e9749bca8a6385de25117f4b599ebaacc01","parentHash":"0x9d0108bee672c7baff76e182b52c549bd5e7220d7a699320ea4731852f3a2de6","timestamp":"0x6af6004c","miner":"0x6cc823f26902f20ca0cfae6b4c1a428465400020"}}}}
{"t":"2026-11-12T18:07:38.588Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c2","hash":"0x7d088e017c6a952f38e02c24a60b928731c467687aabf20a63f7c60377484f79","parentHash":"0x298d20dd664905c180d233c81e803e9749bca8a6385de25117f4b599ebaacc01","timestamp":"0x6af6006a","miner":"0x74683c29824182c51923f131915e12fcf646cfe0"}}}}
{"t":"2026-11-12T18:08:08.613Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c3","hash":"0x60fc9db227792dd33cfcbc466368407ce3b048e8fcc14ca69c4d7f32a82d0668","parentHash":"0x7d088e017c6a952f38e02c24a60b928731c467687aabf20a63f7c60377484f79","timestamp":"0x6af60088","miner":"0xfd15ab73b951176f9739435f3b235bb44ca3332b"}}}}
{"t":"2026-11-12T18:08:43.107Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c4","hash":"0xfa47e6de2dadda86303a0191d20041da3c7cb7af0e7ab0774f4eba648d43bae3","parentHash":"0x60fc9db227792dd33cfcbc466368407ce3b048e8fcc14ca69c4d7f32a82d0668","timestamp":"0x6af600aa","miner":"0xc1793131189386e6ae3806a498c58c8fce5cbb9a"}}}}
{"t":"2026-11-12T18:09:12.511Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c5","hash":"0x7b72e0da18404d864cb3bd351f14ad16a868e433a30d4c6be12bc4c38983003a","parentHash":"0xfa47e6de2dadda86303a0191d20041da3c7cb7af0e7ab0774f4eba648d43bae3","timestamp":"0x6af600c8","miner":"0xc098253193c90f78fa292acfa06ed9ef238bf5b8"}}}}
{"t":"2026-11-12T18:09:12.515Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0x5554c1730c77f30c3d252b1964bfda21","result":{"address":"0x5d3437a221709310d584232104abcdab2dbc1c77","topics":["0xb7ddd36802bd30a035ad11ad3372d47906060a5027007b38a5e701e3152eac68","0x46554c4c2d363033393230000000000000000000000000000000000000000000","0x000000000000000000000000e685b6da84d2b8107b7bed78a6a3c0fec5cdaa65"],"data":"0x000000000000000000000000ca901061ad4c728ea7fc69c608bda007c1f554f1000000000000000000000000000000000000000000000aa6e6c3f64edd46e00000000000000000000000000000000000000000000000000da2670471627f0000","blockNumber":"0x4953c5","blockHash":"0x7b72e0da18404d864cb3bd351f14ad16a868e433a30d4c6be12bc4c38983003a","transactionHash":"0x3f2822bff2e991d28b15ec8c95371b8aa166e7f3bec202ae23b8a15ca8bd319d","transactionIndex":"0x2","logIndex":"0x1","removed":false}}}}
{"t":"2026-11-12T18:09:12.519Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0x5554c1730c77f30c3d252b1964bfda21","result":{"address":"0x753b4fac0276969ae9686befa32f445eeb4995a6","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x00000000000000000000000099a4fa061c160b2a8d6e3ff40d57462f64374f03","0x000000000000000000000000ca901061ad4c728ea7fc69c608bda007c1f554f1"],"data":"0x000000000000000000000000000000000000000000000a99445cf1dd7ac7e000","blockNumber":"0x4953c5","blockHash":"0x7b72e0da18404d864cb3bd351f14ad16a868e433a30d4c6be12bc4c38983003a","transactionHash":"0x3f2822bff2e991d28b15ec8c95371b8aa166e7f3bec202ae23b8a15ca8bd319d","transactionIndex":"0x2","logIndex":"0x2","removed":false}}}}
{"t":"2026-11-12T18:09:42.487Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c6","hash":"0x208e3947dab9881e9caefd742254f272765b7b684abeeefbf3a6156521947db2","parentHash":"0x7b72e0da18404d864cb3bd351f14ad16a868e433a30d4c6be12bc4c38983003a","timestamp":"0x6af600e6","miner":"0x0129b5d89d80f4695aa5ac1ced2b61e2dbe0e3ba"}}}}
{"t":"2026-11-12T18:10:13.171Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c7","hash":"0xa46fe3c43a4a93bacc049d16eb6beb4a5aec34489cd5b4fa5cb3409ad7d458bb","parentHash":"0x208e3947dab9881e9caefd742254f272765b7b684abeeefbf3a6156521947db2","timestamp":"0x6af60104","miner":"0xee85919185158c922f655ebfd13e44c873c88bb4"}}}}
{"t":"2026-11-12T18:10:42.392Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c8","hash":"0xf5281034e25eaf8bbce57ebd7118860170698212fe11f82d72387e5d9b35b3ed","parentHash":"0xa46fe3c43a4a93bacc049d16eb6beb4a5aec34489cd5b4fa5cb3409ad7d458bb","timestamp":"0x6af60122","miner":"0x9728cab9c2550792b5b33deaf74ca2a8d7c87ab5"}}}}
{"t":"2026-11-12T18:11:16.689Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953c9","hash":"0x1b9e83d2cb26a9a6e3619b335bb2c8453aa793c70c0b86762bf4d0322f5802a7","parentHash":"0xf5281034e25eaf8bbce57ebd7118860170698212fe11f82d72387e5d9b35b3ed","timestamp":"0x6af60144","miner":"0x2437782fc355d653c6b4aa1c62d8877e0c015bbe"}}}}
{"t":"2026-11-12T18:11:46.641Z","dir":"in","msg":{"jsonrpc":"2.0","method":"eth_subscription","params":{"subscription":"0xdfd2f5ff51292af872e5319cc682340a","result":{"number":"0x4953ca","hash":"0xd31d920a8ab2c76e6f16aca59347a0be9bb45fdbd0451617503632e4b396ae56","parentHash":"0x1b9e83d2cb26a9a6e3619b335bb2c8453aa793c70c0b86762bf4d0322f5802a7","timestamp":"0x6af60162","miner":"0x045743ac059b3c4e5c773f242cfe6c233ba31e70"}}}}

… (the rest is in the original file)
```

## scale\_tickets.csv

[Open the file](inputs/scale_tickets.csv) · CSV table, 32 KB

| ticket | site | delivered | grower\_no | commodity | net\_bu | price | gross | checkoff | status |
|---|---|---|---|---|---|---|---|---|---|
| ALBN-603570 | ALBN | 2026-11-05 | 411675 | CORN | 799.61 | 4.2600 | 3406.338600 | 4.00 | ACTIVE |
| ALBN-603585 | ALBN | 2026-11-05 | 411414 | CORN | 3919.82 | 3.9900 | 15640.081800 | 19.60 | ACTIVE |
| ALBN-603738 | ALBN | 2026-11-08 | 411324 | CORN | 974.22 | 4.1325 | 4025.964150 | 4.87 | ACTIVE |
| ALBN-603758 | ALBN | 2026-11-08 | 410371 | CORN | 3219.69 | 4.0600 | 13071.941400 | 16.10 | ACTIVE |
| ALBN-603813 | ALBN | 2026-11-09 | 411117 | CORN | 858.92 | 4.2125 | 3618.200500 | 4.29 | ACTIVE |
| ALBN-603919 | ALBN | 2026-11-10 | 411839 | CORN | 2932.71 | 4.0625 | 11914.134375 | 14.66 | ACTIVE |
| ALBN-603964 | ALBN | 2026-11-10 | 411201 | SOYBEANS | 3444.34 | 10.0925 | 34762.001450 | 173.81 | ACTIVE |
| ALBN-604040 | ALBN | 2026-11-11 | 411414 | CORN | 2388.45 | 4.0025 | 9559.771125 | 11.94 | ACTIVE |
| ALBN-604127 | ALBN | 2026-11-13 | 410804 | CORN | 940.86 | 4.1550 | 3909.273300 | 4.70 | ACTIVE |
| ALBN-604150 | ALBN | 2026-11-13 | 411204 | SOYBEANS | 3840.84 | 10.5325 | 40453.647300 | 202.27 | ACTIVE |
| ALDA-603497 | ALDA | 2026-11-04 | 411801 | SOYBEANS | 2586.40 | 10.0225 | 25922.194000 | 129.61 | ACTIVE |
| ALDA-603526 | ALDA | 2026-11-05 | 411600 | CORN | 876.16 | 4.1275 | 3616.350400 | 4.38 | ACTIVE |
| ALDA-603557 | ALDA | 2026-11-05 | 410610 | SOYBEANS | 840.33 | 10.0800 | 8470.526400 | 42.35 | ACTIVE |
| ALDA-603592 | ALDA | 2026-11-06 | 411934 | CORN | 893.05 | 4.0250 | 3594.526250 | 4.47 | ACTIVE |
| ALDA-603646 | ALDA | 2026-11-07 | 410297 | CORN | 2994.97 | 4.1900 | 12548.924300 | 14.97 | ACTIVE |
| ALDA-603731 | ALDA | 2026-11-08 | 410405 | CORN | 3681.19 | 4.0825 | 15028.458175 | 18.41 | ACTIVE |
| ALDA-603815 | ALDA | 2026-11-08 | 410835 | SOYBEANS | 5179.94 | 10.4550 | 54156.272700 | 270.78 | ACTIVE |
| ALDA-603822 | ALDA | 2026-11-09 | 410297 | CORN | 5171.77 | 4.1550 | 21488.704350 | 25.86 | ACTIVE |
| ALDA-603896 | ALDA | 2026-11-09 | 411863 | CORN | 3367.53 | 4.0200 | 13537.470600 | 16.84 | ACTIVE |
| ALDA-603962 | ALDA | 2026-11-11 | 411727 | CORN | 829.22 | 4.0125 | 3327.245250 | 4.15 | ACTIVE |
| ALDA-603970 | ALDA | 2026-11-10 | 410236 | CORN | 4882.00 | 4.2225 | 20614.245000 | 24.41 | ACTIVE |
| ALDA-603971 | ALDA | 2026-11-11 | 412019 | CORN | 2942.17 | 4.1725 | 12276.204325 | 14.71 | ACTIVE |
| ALDA-604079 | ALDA | 2026-11-12 | 411050 | CORN | 813.14 | 4.1150 | 3346.071100 | 4.07 | ACTIVE |
| ALDA-604119 | ALDA | 2026-11-13 | 410371 | SOYBEANS | 2682.45 | 10.4350 | 27991.365750 | 139.96 | ACTIVE |
| ALLI-603450 | ALLI | 2026-11-04 | 410371 | CORN | 911.72 | 3.9700 | 3619.528400 | 4.56 | ACTIVE |
| ALLI-603579 | ALLI | 2026-11-05 | 411675 | SOYBEANS | 2564.89 | 10.4825 | 26886.459425 | 134.43 | ACTIVE |
| ALLI-603677 | ALLI | 2026-11-05 | 410297 | SOYBEANS | 1024.88 | 10.1300 | 10382.034400 | 51.91 | ACTIVE |
| ALLI-603757 | ALLI | 2026-11-08 | 410152 | SOYBEANS | 1008.46 | 10.3375 | 10424.955250 | 52.12 | ACTIVE |
| ALLI-603864 | ALLI | 2026-11-09 | 410458 | CORN | 805.54 | 4.1075 | 3308.755550 | 4.03 | ACTIVE |
| ALLI-603935 | ALLI | 2026-11-10 | 411117 | CORN | 781.85 | 4.1125 | 3215.358125 | 3.91 | ACTIVE |
| ALLI-603954 | ALLI | 2026-11-10 | 411232 | SOYBEANS | 4425.06 | 10.0975 | 44682.043350 | 223.41 | ACTIVE |
| ALLI-603965 | ALLI | 2026-11-10 | 411492 | CORN | 935.63 | 4.0400 | 3779.945200 | 4.68 | ACTIVE |
| ALLI-604030 | ALLI | 2026-11-11 | 410526 | CORN | 2880.31 | 4.0325 | 11614.850075 | 14.40 | ACTIVE |
| ALLI-604101 | ALLI | 2026-11-13 | 411117 | SOYBEANS | 3637.73 | 10.3275 | 37568.656575 | 187.84 | ACTIVE |
| ALLI-604139 | ALLI | 2026-11-13 | 411772 | SOYBEANS | 2588.57 | 10.0750 | 26079.842750 | 130.40 | ACTIVE |
| ANSL-603706 | ANSL | 2026-11-07 | 410610 | CORN | 898.79 | 4.0725 | 3660.322275 | 4.49 | ACTIVE |
| ANSL-603780 | ANSL | 2026-11-08 | 411801 | CORN | 3940.92 | 4.0775 | 16069.101300 | 19.70 | ACTIVE |
| ANSL-603823 | ANSL | 2026-11-10 | 411299 | CORN | 831.94 | 4.2050 | 3498.307700 | 4.16 | ACTIVE |
| ANSL-603841 | ANSL | 2026-11-08 | 410188 | CORN | 2228.32 | 4.1600 | 9269.811200 | 11.14 | ACTIVE |
| ANSL-603847 | ANSL | 2026-11-09 | 411299 | SOYBEANS | 3131.79 | 9.9000 | 31004.721000 | 155.02 | ACTIVE |
| ANSL-604067 | ANSL | 2026-11-13 | 410648 | CORN | 1989.09 | 4.1575 | 8269.641675 | 9.95 | ACTIVE |
| ANSL-604225 | ANSL | 2026-11-14 | 411959 | CORN | 3721.58 | 4.1550 | 15463.164900 | 18.61 | ACTIVE |
| BRDG-603565 | BRDG | 2026-11-05 | 411986 | CORN | 2363.26 | 4.1050 | 9701.182300 | 11.82 | ACTIVE |
| BRDG-603693 | BRDG | 2026-11-07 | 411772 | CORN | 2119.73 | 4.0150 | 8510.715950 | 10.60 | ACTIVE |
| BRDG-603704 | BRDG | 2026-11-08 | 410458 | CORN | 3586.30 | 4.0400 | 14488.652000 | 17.93 | ACTIVE |
| BRDG-603732 | BRDG | 2026-11-08 | 411893 | CORN | 3058.79 | 4.0750 | 12464.569250 | 15.29 | ACTIVE |
| BRDG-603783 | BRDG | 2026-11-09 | 410195 | CORN | 4078.01 | 4.1975 | 17117.446975 | 20.39 | ACTIVE |
| BRDG-603784 | BRDG | 2026-11-09 | 411839 | SOYBEANS | 2093.55 | 10.0825 | 21108.217875 | 105.54 | VOID |
| BRDG-603793 | BRDG | 2026-11-09 | 410774 | CORN | 984.89 | 4.2500 | 4185.782500 | 4.92 | ACTIVE |
| BRDG-603818 | BRDG | 2026-11-09 | 410735 | CORN | 4477.23 | 4.2025 | 18815.559075 | 22.39 | ACTIVE |
| BRDG-603861 | BRDG | 2026-11-10 | 411232 | CORN | 5175.23 | 4.0350 | 20882.053050 | 25.88 | ACTIVE |
| BRDG-603913 | BRDG | 2026-11-09 | 410188 | SOYBEANS | 918.27 | 10.0350 | 9214.839450 | 46.07 | ACTIVE |
| BRDG-603934 | BRDG | 2026-11-11 | 410710 | CORN | 4941.97 | 4.1225 | 20373.271325 | 24.71 | ACTIVE |
| BRDG-604103 | BRDG | 2026-11-13 | 410774 | SOYBEANS | 4681.13 | 9.9000 | 46343.187000 | 231.72 | ACTIVE |
| BROK-603594 | BROK | 2026-11-05 | 411801 | SOYBEANS | 804.31 | 10.1225 | 8141.627975 | 40.71 | ACTIVE |
| BROK-603707 | BROK | 2026-11-08 | 410236 | CORN | 4004.01 | 4.2325 | 16946.972325 | 20.02 | ACTIVE |
| BROK-603724 | BROK | 2026-11-07 | 411014 | SOYBEANS | 879.28 | 10.4175 | 9159.899400 | 45.80 | ACTIVE |
| BROK-603730 | BROK | 2026-11-07 | 411470 | CORN | 4456.81 | 4.1475 | 18484.619475 | 22.28 | ACTIVE |
| BROK-603867 | BROK | 2026-11-10 | 411263 | SOYBEANS | 871.84 | 10.1000 | 8805.584000 | 44.03 | ACTIVE |

… (335 more rows in the original file)
