# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HaulwayGateway.sol

[Open the file](inputs/HaulwayGateway.sol) · SOL file, 5 KB

```
// SPDX-License-Identifier: UNLICENSED
// Barton Ridge Fleet Payments - Settlement Platform
// HaulwayGateway: the Haulway end of the bridge, and the bank redemption desk.
// Implementation v1.3.0, verified 2026-04-16.
pragma solidity 0.8.24;

import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {ECDSA} from "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";
import {MessageHashUtils} from "@openzeppelin/contracts/utils/cryptography/MessageHashUtils.sol";
import {SettlementDollar} from "./SettlementDollar.sol";

contract HaulwayGateway is AccessControlUpgradeable, UUPSUpgradeable {
    // DEFAULT_ADMIN_ROLE is held by the Haulway TimelockController only.
    bytes32 public constant COUNCIL_ROLE  = keccak256("COUNCIL_ROLE");
    bytes32 public constant GUARDIAN_ROLE = keccak256("GUARDIAN_ROLE");
    bytes32 public constant OPERATOR_ROLE = keccak256("OPERATOR_ROLE");

    SettlementDollar public brsd;
    uint64  public burnNonce;
    uint64  public redemptionNonce;
    uint256 public flatFee;                    // 4.00 BRSD
    bool    public mintPaused;

    address[5] public relayers;
    uint8      public threshold;               // 3
    mapping(bytes32 => bool) public minted;

    event Minted(uint64 indexed depNonce, uint64 depBlock, bytes32 depTx, address to, uint256 amount, uint8 signerMask);
    event CouncilMint(string ref, address to, uint256 amount);
    event BurnToEthereum(uint64 indexed burnNonce, address indexed from, address ethTo, uint256 amount, uint256 fee);
    event BankRedemption(uint64 indexed ref, address indexed from, uint256 amount, string acctToken);
    event MintPaused(address by);
    event MintResumed(address by);
    event RelayerSetChanged(uint8 index, address oldKey, address newKey, uint8 threshold);

    /// @notice Issues BRSD against a deposit on Ethereum.
    function mint(
        uint64 depNonce,
        uint64 depBlock,
        bytes32 depTx,
        address to,
        uint256 amount,
        bytes[] calldata sigs
    ) external {
        require(!mintPaused, "mint paused");
        bytes32 mid = keccak256(abi.encode(depNonce, depBlock, depTx, to, amount));
        require(!minted[mid], "seen");
        uint8 mask = _checkSigs(mid, sigs);
        minted[mid] = true;
        brsd.mint(to, amount);
        emit Minted(depNonce, depBlock, depTx, to, amount, mask);
    }

    /// @notice Issues BRSD against USDC that Treasury has sent to the vault directly.
    function councilMint(string calldata ref, address to, uint256 amount) external onlyRole(COUNCIL_ROLE) {
        brsd.mint(to, amount);
        emit CouncilMint(ref, to, amount);
    }

    /// @notice Burns BRSD for USDC on Ethereum. The vault pays amount less fee.
    function burnToEthereum(uint256 amount, address ethTo) external {
        require(amount > flatFee, "amount");
        brsd.burnFrom(msg.sender, amount);
        emit BurnToEthereum(++burnNonce, msg.sender, ethTo, amount, flatFee);
    }

    /// @notice Burns BRSD for dollars in a bank account on file. Treasury Operations builds the ACH file from this event.
    function redeemToBank(uint256 amount, string calldata acctToken) external {
        brsd.burnFrom(msg.sender, amount);
        emit BankRedemption(++redemptionNonce, msg.sender, amount, acctToken);
    }

    function pauseMint() external onlyRole(GUARDIAN_ROLE) {
        mintPaused = true;
        emit MintPaused(msg.sender);
    }

    function resumeMint() external onlyRole(OPERATOR_ROLE) {
        mintPaused = false;
        emit MintResumed(msg.sender);
    }

    function setRelayer(uint8 index, address newKey) external onlyRole(DEFAULT_ADMIN_ROLE) {
        address old = relayers[index - 1];
        relayers[index - 1] = newKey;
        emit RelayerSetChanged(index, old, newKey, threshold);
    }

    function _authorizeUpgrade(address) internal override onlyRole(DEFAULT_ADMIN_ROLE) {}

    function _checkSigs(bytes32 id, bytes[] calldata sigs) internal view returns (uint8 mask) {
        bytes32 digest = MessageHashUtils.toEthSignedMessageHash(
            keccak256(abi.encode(block.chainid, address(this), id))
        );
        uint8 n;
        for (uint256 i = 0; i < sigs.length; i++) {
            address who = ECDSA.recover(digest, sigs[i]);
            for (uint8 j = 0; j < 5; j++) {
                if (relayers[j] == who && (mask & (uint8(1) << j)) == 0) {
                    mask |= uint8(1) << j;
                    n++;
                }
            }
        }
        require(n >= threshold, "sigs");
    }

    uint256[40] private __gap;
}
```

## HaulwayVault.sol

[Open the file](inputs/HaulwayVault.sol) · SOL file, 8 KB

```
// SPDX-License-Identifier: UNLICENSED
// Barton Ridge Fleet Payments - Settlement Platform
// HaulwayVault: holds USDC on Ethereum against BRSD issued on Haulway.
// Deployed behind a UUPS proxy. Implementation v1.4.2, verified 2026-04-16.
pragma solidity 0.8.24;

import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {ECDSA} from "@openzeppelin/contracts/utils/cryptography/ECDSA.sol";
import {MessageHashUtils} from "@openzeppelin/contracts/utils/cryptography/MessageHashUtils.sol";

contract HaulwayVault is AccessControlUpgradeable, UUPSUpgradeable {
    using SafeERC20 for IERC20;

    // DEFAULT_ADMIN_ROLE is held by the TimelockController only.
    bytes32 public constant COUNCIL_ROLE  = keccak256("COUNCIL_ROLE");
    bytes32 public constant GUARDIAN_ROLE = keccak256("GUARDIAN_ROLE");

    uint256 public constant QUEUE_DELAY          = 4 hours;
    uint256 public constant GUARDIAN_PAUSE       = 6 hours;
    uint256 public constant GUARDIAN_PAUSE_SPACING = 7 days;

    enum Status { None, Queued, Paid, Cancelled }
    struct Queued { address to; uint256 amount; uint64 readyAt; }

    IERC20  public usdc;                       // 6 decimals, same as BRSD
    uint64  public depositNonce;
    uint64  public pausedUntil;
    uint64  public lastGuardianPauseAt;

    uint256 public instantLimit;               // largest release paid straight away
    uint256 public windowCap;                  // most that can be paid straight away per hour
    uint256 public windowIndex;
    uint256 public windowSpent;

    address[5] public relayers;                // index 1..5 in the operations docs is slot 0..4 here
    uint8      public threshold;               // 3

    mapping(bytes32 => Status) public status;
    mapping(bytes32 => Queued) public queued;

    event Deposit(uint64 indexed depNonce, address indexed from, address haulTo, uint256 amount);
    event Released(bytes32 indexed rid, uint64 burnNonce, uint64 burnBlock, address to, uint256 amount, uint8 signerMask);
    event ReleaseQueued(bytes32 indexed rid, uint64 burnNonce, uint64 burnBlock, address to, uint256 amount, uint64 readyAt, uint8 signerMask);
    event QueuedClaimed(bytes32 indexed rid);
    event QueuedCancelled(bytes32 indexed rid, address by);
    event Paused(address by, uint64 until);
    event Unpaused(address by);
    event LimitsChanged(address by, uint256 instantLimit, uint256 windowCap);
    event RelayerSetChanged(uint8 index, address oldKey, address newKey, uint8 threshold);

    error VaultPaused();
    error BadStatus(bytes32 rid);
    error NotReady(uint64 readyAt);
    error TooSoon();

    modifier whenOpen() {
        if (block.timestamp < pausedUntil) revert VaultPaused();
        _;
    }

    // ------------------------------------------------------------------ in

    function deposit(uint256 amount, address haulTo) external whenOpen {
        usdc.safeTransferFrom(msg.sender, address(this), amount);
        emit Deposit(++depositNonce, msg.sender, haulTo, amount);
    }

    // ----------------------------------------------------------------- out

    /// @notice Pays out a burn made on Haulway. Anyone may submit; the relayer signatures carry the authority.
    function release(
        uint64 burnNonce,
        uint64 burnBlock,
        address to,
        uint256 amount,
        bytes[] calldata sigs
    ) external whenOpen {
        bytes32 rid = keccak256(abi.encode(burnNonce, burnBlock, to, amount));
        if (status[rid] != Status.None) revert BadStatus(rid);
        uint8 mask = _checkSigs(rid, sigs);

        if (amount > instantLimit || !_takeFromWindow(amount)) {
            uint64 readyAt = uint64(block.timestamp + QUEUE_DELAY);
            status[rid] = Status.Queued;
            queued[rid] = Queued(to, amount, readyAt);
            emit ReleaseQueued(rid, burnNonce, burnBlock, to, amount, readyAt, mask);
        } else {
            status[rid] = Status.Paid;
            usdc.safeTransfer(to, amount);
            emit Released(rid, burnNonce, burnBlock, to, amount, mask);
        }
    }

    /// @notice Pays a queued release once its delay has run. Anyone may submit.
    function claimQueued(bytes32 rid) external {
        if (status[rid] != Status.Queued) revert BadStatus(rid);
        Queued memory q = queued[rid];
        if (block.timestamp < q.readyAt) revert NotReady(q.readyAt);
        status[rid] = Status.Paid;
        delete queued[rid];
        usdc.safeTransfer(q.to, q.amount);
        emit QueuedClaimed(rid);
    }

    /// @notice Drops a queued release. The USDC stays in the vault.
    function cancelQueued(bytes32 rid) external {
        require(hasRole(GUARDIAN_ROLE, msg.sender) || hasRole(COUNCIL_ROLE, msg.sender), "role");
        if (status[rid] != Status.Queued) revert BadStatus(rid);
        status[rid] = Status.Cancelled;
        delete queued[rid];
        emit QueuedCancelled(rid, msg.sender);
    }

    function _takeFromWindow(uint256 amount) internal returns (bool) {
        uint256 w = block.timestamp / 1 hours;
        if (w != windowIndex) {
            windowIndex = w;
            windowSpent = 0;
        }
        if (windowSpent + amount > windowCap) return false;
        windowSpent += amount;
        return true;
    }

    // ------------------------------------------------------------- controls

    function guardianPause() external onlyRole(GUARDIAN_ROLE) {
        if (lastGuardianPauseAt != 0 && block.timestamp < lastGuardianPauseAt + GUARDIAN_PAUSE_SPACING) revert TooSoon();
        lastGuardianPauseAt = uint64(block.timestamp);
        pausedUntil = uint64(block.timestamp + GUARDIAN_PAUSE);
        emit Paused(msg.sender, pausedUntil);
    }

    function councilPause(uint64 until) external onlyRole(COUNCIL_ROLE) {
        pausedUntil = until;
        emit Paused(msg.sender, until);
    }

    function unpause() external onlyRole(COUNCIL_ROLE) {
        pausedUntil = 0;
        emit Unpaused(msg.sender);
    }

    /// @dev Guardian may tighten, never loosen.
    function lowerLimits(uint256 newInstant, uint256 newCap) external onlyRole(GUARDIAN_ROLE) {
        require(newInstant <= instantLimit && newCap <= windowCap, "only down");
        instantLimit = newInstant;
        windowCap = newCap;
        emit LimitsChanged(msg.sender, newInstant, newCap);
    }

    function setLimits(uint256 newInstant, uint256 newCap) external onlyRole(COUNCIL_ROLE) {
        instantLimit = newInstant;
        windowCap = newCap;
        emit LimitsChanged(msg.sender, newInstant, newCap);
    }

    // --------------------------------------------------- admin (timelocked)

    function setRelayer(uint8 index, address newKey) external onlyRole(DEFAULT_ADMIN_ROLE) {
        address old = relayers[index - 1];
        relayers[index - 1] = newKey;
        emit RelayerSetChanged(index, old, newKey, threshold);
    }

    function _authorizeUpgrade(address) internal override onlyRole(DEFAULT_ADMIN_ROLE) {}

    // ------------------------------------------------------------- internal

    function _checkSigs(bytes32 id, bytes[] calldata sigs) internal view returns (uint8 mask) {
        bytes32 digest = MessageHashUtils.toEthSignedMessageHash(
            keccak256(abi.encode(block.chainid, address(this), id))
        );
        uint8 n;
        for (uint256 i = 0; i < sigs.length; i++) {
            address who = ECDSA.recover(digest, sigs[i]);
            for (uint8 j = 0; j < 5; j++) {
                if (relayers[j] == who && (mask & (uint8(1) << j)) == 0) {
                    mask |= uint8(1) << j;
                    n++;
                }
            }
        }
        require(n >= threshold, "sigs");
    }

    uint256[40] private __gap;
}
```

## RE\_SET-4471\_automatic\_stop.eml

[Open the file](inputs/RE_SET-4471_automatic_stop.eml) · email, 3 KB

```
From: Graciela Pierce <g.pierce@bartonridgefleet.com>
To: Kavita Wong <k.wong@bartonridgefleet.com>
Cc: Lorraine Kealoha <l.kealoha@bartonridgefleet.com>, Dmitri Dean <d.dean@bartonridgefleet.com>, Eric Henry <e.henry@bartonridgefleet.com>
Date: Tue, 08 Sep 2026 16:41:00 -0500
Subject: Re: SET-4471 - automatic stop for the bridge, where are we

Kavita, Lorraine,

Thanks all. I'm comfortable with a machine pressing the button. I'm not comfortable
waiting for a person to wake up, not after what happened to the two bridges we read
about this summer.

On the number: my $250,000 is the most we can lose in one event and still close the
month without calling the board. I have always assumed that if we set the hourly cap
to $250,000 the limit takes care of itself. If that's right, let's just do it. If it
isn't I'd like to hear why before Friday, in words I can repeat to the CFO.

Graciela

-----Original Message-----
From: Dmitri Dean
Sent: Tue, 8 Sep 2026 15:58:00
Subject: Re: SET-4471 - automatic stop for the bridge, where are we

Going back to what Firebreak should do when it fires: pausing the vault is the whole
job as far as I'm concerned. Nothing leaves the vault while it's paused, and six hours
is plenty of time to get three Council signatures and take it from there.

Contracts, roles and the mirror recording are all ready for whoever picks this up.

Dmitri

-----Original Message-----
From: Eric Henry
Sent: Tue, 8 Sep 2026 14:20:00
Subject: Re: SET-4471 - automatic stop for the bridge, where are we

Simplest kill switch we own: shut down Haulway. Stop three of the seven validators and
no more blocks get made, so nobody can mint, burn or move anything. One command, no
contract calls, no keys. Could Firebreak just do that?

Eric

-----Original Message-----
From: Lorraine Kealoha
Sent: Tue, 8 Sep 2026 11:06:00
Subject: Re: SET-4471 - automatic stop for the bridge, where are we

Morning everyone,

I'm for this, I really am. But please remember June 30. The watchdog looked at a busy
quarter end, decided we were being robbed and paused the dollar for 3 hours 14
minutes. 412 trucks were declined at the pump, some of them in West Texas in the heat
with nowhere else to fill up. I talked to a good number of those drivers myself.

A carrier waiting a few hours for a withdrawal is a phone call. A driver who can't buy
diesel is a truck on the shoulder. Whatever you build, please build it knowing the
difference.

And month end is when they all want their money at once, so please don't fix Treasury's
problem by making every carrier wait on the 31st without telling me first.

Lorraine
```

## SettlementDollar.sol

[Open the file](inputs/SettlementDollar.sol) · SOL file, 2 KB

```
// SPDX-License-Identifier: UNLICENSED
// Barton Ridge Fleet Payments - Settlement Platform
// SettlementDollar (BRSD): the unit carriers are paid in and pumps are paid with on Haulway. 6 decimals.
// Implementation v1.1.1, verified 2025-11-20.
pragma solidity 0.8.24;

import {ERC20Upgradeable} from "@openzeppelin/contracts-upgradeable/token/ERC20/ERC20Upgradeable.sol";
import {AccessControlUpgradeable} from "@openzeppelin/contracts-upgradeable/access/AccessControlUpgradeable.sol";
import {PausableUpgradeable} from "@openzeppelin/contracts-upgradeable/utils/PausableUpgradeable.sol";
import {UUPSUpgradeable} from "@openzeppelin/contracts-upgradeable/proxy/utils/UUPSUpgradeable.sol";

contract SettlementDollar is ERC20Upgradeable, AccessControlUpgradeable, PausableUpgradeable, UUPSUpgradeable {
    bytes32 public constant GATEWAY_ROLE    = keccak256("GATEWAY_ROLE");
    bytes32 public constant PAUSER_ROLE     = keccak256("PAUSER_ROLE");
    bytes32 public constant COMPLIANCE_ROLE = keccak256("COMPLIANCE_ROLE");

    mapping(address => bool) public frozen;
    event Frozen(address indexed account, bool on);

    function decimals() public pure override returns (uint8) { return 6; }

    function mint(address to, uint256 amount) external onlyRole(GATEWAY_ROLE) { _mint(to, amount); }
    function burnFrom(address from, uint256 amount) external onlyRole(GATEWAY_ROLE) { _burn(from, amount); }

    function pause() external onlyRole(PAUSER_ROLE) { _pause(); }
    function unpause() external onlyRole(DEFAULT_ADMIN_ROLE) { _unpause(); }

    function setFrozen(address account, bool on) external onlyRole(COMPLIANCE_ROLE) {
        frozen[account] = on;
        emit Frozen(account, on);
    }

    /// @dev Every mint, burn, fuel authorisation and transfer passes through here.
    function _update(address from, address to, uint256 value) internal override whenNotPaused {
        require(!frozen[from] && !frozen[to], "frozen");
        super._update(from, to, value);
    }

    function _authorizeUpgrade(address) internal override onlyRole(DEFAULT_ADMIN_ROLE) {}
}
```

## TRZ-POL-014\_bridge\_limits\_v3.1.pdf

[Open the file](inputs/TRZ-POL-014_bridge_limits_v3.1.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
TRZ-POL-014 v3.1   Barton Ridge Fleet Payments   Internal
Page 1
Bridge loss and service limits
TRZ-POL-014, version 3.1. In force from 1 July 2026. Owners: Graciela Pierce, Treasurer, and Lorraine
Kealoha, VP Carrier Operations. Next review December 2026.
1. What this covers
Carriers on Haulway are paid in BRSD. They spend it on fuel at network truck stops, withdraw it as USDC
through the Ethereum vault, or redeem it to a bank account by ACH. This document sets how much the
company is prepared to lose through any of those routes in a single event, and how well each must work for
carriers on an ordinary day.
2. Loss limit
2.1 The company will not lose more than $250,000 in any one event. The loss is everything that leaves
without BRSD properly issued and burned against it, from the first dollar out until nothing more can leave.
2.2 The limit applies to the worst timing an attacker could choose, and to the size of payment that suits them
best. It is not an average and it is not what happened last time.
2.3 USDC has left when the vault pays it. A bank redemption has left when the ACH file carrying it is sent.
3. Service to carriers
3.1 Fuel. Pump authorisations are BRSD transfers. No automatic control may stop them. The truck stop
network agreement also charges us $42,000 for each hour, or part of an hour, in which authorisations are
unavailable for more than five minutes.
3.2 Withdrawals. Of withdrawals of $50,000 or less (the amount the vault is asked to pay), at least 95
percent are paid straight away and not queued. This is measured by count for each Austin calendar day,
every day of the month.
3.3 Larger withdrawals. Carriers are told to expect about four hours. Cancelling a genuine one costs the
carrier at least a working day, because the Council has to put it right by hand.
3.4 Deposits. Brokers are told to expect their BRSD within an hour. Up to four hours is tolerable if they are
told.
4. Bank redemptions
4.1 Treasury Operations sends one ACH file at 14:00 Austin time on each day the Federal Reserve is open.
It carries every redemption made since the last file, except those held.
4.2 A held item misses that file and goes into the next one after it is cleared. A day's delay is acceptable
where there is a reason on record.

--- page 2 of 2 ---
TRZ-POL-014 v3.1   Barton Ridge Fleet Payments   Internal
Page 2
5. Who decides
Decision
Who
How fast
Stop payments for a short time
Guardian key (automatic)
At once
Extend a stop, reopen, raise or set limits,
cancel, mint by hand
Settlement Council, 3 of 5
As fast as three people can
sign
Change a role, a relayer key or contract code
Council through the timelock
72 hours after it is
scheduled
Freeze a BRSD account
Compliance desk, on request
Within the hour, all hours
5.1 An automatic stop must be explainable afterwards from chain records alone.
5.2 If sections 2 and 3 cannot both be met, neither gives way by default. Settlement Platform brings one
recommendation, with numbers, to both owners.
6. Earlier events
Ref
Date
What happened
Cost
INC-2141
31 Mar 2026
Watchdog alarm at quarter end. Operator ignored it,
correctly. Tolerance raised from 0.2 to 0.5 percent.
None
INC-2206
30 Jun 2026
Watchdog paused BRSD for 3 hours 14 minutes at quarter
end. No breach. 412 fuel authorisations declined.
$168,000 to the
network, and goodwill
```

## bridge\_feed\_2026-08-28\_2026-09-06.jsonl.gz

[Open the file](inputs/bridge_feed_2026-08-28_2026-09-06.jsonl.gz) · GZ file, 2.1 MB

GZ file (2,148 KB).

## bridge\_ops\_log\_extract.xlsx

[Open the file](inputs/bridge_ops_log_extract.xlsx) · Excel workbook, 8 KB

**Sheet: Log**

| Bridge operations log |   |   |   |   |
|---|---|---|---|---|
| Extract 19 August to 4 September 2026, production and mirror. Newest at the bottom. |   |   |   |   |
| When (Austin) | Ref | Who | Type | Entry |
| 2026-08-19 09:30 | SET-4370 | A. Mendoza | Routine | Vault, gateway and token reads checked against explorer after v1.4.2 review. No change. |
| 2026-08-21 11:05 | SET-4388 | D. Dean | Key | Watchdog v1 signer retired. KMS key disabled, scheduled for deletion (7 days). |
| 2026-08-24 10:40 | SET-4392 | D. Dean | Key | Firebreak signer created in KMS (alias/firebreak-prod). Funded with 1.84 ETH from ops. |
| 2026-08-27 16:20 | SET-4392 | D. Dean | Change | Haulway timelock operation 31 executed: guardian on gateway and pauser on token moved to the Firebreak signer. |
| 2026-08-27 17:10 | SEC-1180 | S. Wallace | Security | Signing device mislaid on the SAT to AUS flight. Reported to the airline and to Security. |
| 2026-08-28 08:15 | SET-4401 | A. Mendoza | Routine | Mirror recording started at midnight. Both heads advancing. |
| 2026-08-28 14:02 | OPS-9917 | A. Mendoza | Treasury | ACH file sent 14:00. Nothing held. |
| 2026-08-29 11:37 | OPS-9921 | A. Mendoza | Carrier | Carrier asks why a withdrawal of \$101k made late Friday sat "pending" overnight. Explained the queue. No action. |
| 2026-08-30 14:06 | SET-4406 | A. Mendoza | Feed | Validator 3 busy with a snapshot, Haulway feed held back about 2 minutes. Caught up by itself. |
| 2026-08-31 07:45 | OPS-9930 | A. Mendoza | Month end | Month-end fuel rebate run today. Carrier Ops expects about twice the usual number of withdrawals. |
| 2026-08-31 10:08 | SET-4411 | D. Dean | Feed | Ethereum RPC provider has stopped answering. Opened their ticket 77120. |
| 2026-08-31 10:44 | SET-4411 | D. Dean | Feed | Provider back 10:43 after failing over. Collector reconnected and caught up. Relayers use their own nodes and carried on throughout. |
| 2026-08-31 14:05 | OPS-9934 | A. Mendoza | Treasury | ACH file sent 14:00, 53 items. |
| 2026-09-01 09:12 | OPS-9938 | A. Mendoza | Month end | Rebate run complete. Two carriers queried amounts, both correct. |
| 2026-09-01 13:25 | SET-4415 | A. Mendoza | Feed | One-block reorg on Ethereum at 13:22. Collector handled it. Two broker deposits and one withdrawal were in the block; all landed in the replacement. |
| 2026-09-01 16:30 | SET-4402 | D. Dean | Routine | Besu 26.8.1 on validators 1 and 2. No missed blocks. |
| 2026-09-02 14:04 | TRZ-2609-004 | G. Pierce | Treasury | Treasury sent 1,500,000 USDC straight to the vault for the new Ohio broker programme. Council mint to follow. |
| 2026-09-02 14:31 | TRZ-2609-004 | K. Wong | Treasury | Council mint of 1,500,000 BRSD done, 3 signatures. |
| 2026-09-02 15:20 | SET-4418 | A. Mendoza | Feed | Haulway feed held back 7 minutes, validator 3 disk. Cleared. Moved the snapshot job to Sunday. |
| 2026-09-02 21:14 | CHG-0873 | D. Dean | Change | Relayer 4 moved off the San Antonio box (lease ends 30 Sep) to AWS brf-settle-prod. New key set on both contracts by timelock, operations 32 and 33. |
| 2026-09-03 09:40 | OPS-9951 | A. Mendoza | Carrier | Carrier rang: typed the wrong payout address on a withdrawal of \$118,404 (burn 90250). It is in the queue, ready 13:12. |
| 2026-09-03 10:26 | OPS-9951 | K. Wong | Change | Council cancelled the queued release for burn 90250, 3 signatures. Address confirmed with the carrier on the number on file. |
| 2026-09-03 11:03 | OPS-9951 | D. Dean | Change | Relayers signed burn 90250 again to the corrected address. Queued, ready 15:02. |
| 2026-09-03 15:40 | OPS-9951 | A. Mendoza | Carrier | Paid. Carrier happy. Asks whether we can stop people doing this. Passed to product. |
| 2026-09-04 08:49 | SET-4423 | A. Mendoza | Feed | Collector websocket to Ethereum dropped and reconnected. Some lines sent twice, as expected. |
| 2026-09-04 10:42 | SET-4418 | A. Mendoza | Feed | Haulway feed held back 3 minutes. Validator 3 again. Disk being replaced Thursday 10 Sep. |
| 2026-09-04 14:03 | OPS-9960 | A. Mendoza | Treasury | ACH file sent 14:00, 38 items. Next file Tuesday, banks are shut Monday. |
| 2026-09-04 16:50 | OPS-9961 | A. Mendoza | Routine | Handover to weekend on-call. Nothing open except the validator 3 disk. |

## council\_and\_oncall\_roster.xlsx

[Open the file](inputs/council_and_oncall_roster.xlsx) · Excel workbook, 7 KB

**Sheet: Council signers**

| Settlement Council: signers |   |   |   |   |   |
|---|---|---|---|---|---|
| Any 3 of 5 sign. Kept by Aisha Mendoza. Updated 8 September 2026. |   |   |   |   |   |
| Signer | Title | Owner address on the Safe | Device | Drill 12 Aug: page to signature | Notes |
| Kavita Wong | Director, Settlement Platform | 0x3f79a8afba701070d26d7f79a73aff5cfd450115 | Ledger, carries it | 1 h 50 min | Conference in Denver 23 to 25 Sep, will have device |
| Graciela Pierce | Treasurer | 0x0bf8e28d3e14be535893b80598e7d8a50f510dc6 | Ledger, carries it | 2 h 35 min |   |
| Abigail Herrera | Controller | 0xc4393a96e78c3403049d3e8474f2a7dccc06616c | Ledger, carries it | 3 h 05 min | PTO 4 to 8 Sep, Big Bend, no signal. Back Wed 9 Sep |
| Jesse Whitfield | Deputy General Counsel | 0xd334b459e42220d8c947e0dedc8b137913993ed6 | Ledger, in the 4th floor safe | did not take part | Parental leave 10 Aug to 9 Oct |
| Susan Wallace | VP Internal Audit | 0xda209da99098b260ff3ac1c97570cf1dcb92107c | Mislaid 27 Aug (SEC-1180) | 2 h 10 min | Replacement device arrived 3 Sep, still in its box. Owner change not proposed yet |

**Sheet: On-call**

| Settlement Operations on-call |   |   |   |   |
|---|---|---|---|---|
| Primary answers a page within 15 minutes. On-call holds the gateway operator key. On-call people are not Council signers. |   |   |   |   |
| From (Mon) | To (Sun) | Primary | Secondary | Notes |
| 2026-08-17 | 2026-08-23 | Aisha Mendoza | Dmitri Dean |   |
| 2026-08-24 | 2026-08-30 | Dmitri Dean | Eric Henry |   |
| 2026-08-31 | 2026-09-06 | Eric Henry | Aisha Mendoza | Month end |
| 2026-09-07 | 2026-09-13 | Aisha Mendoza | Dmitri Dean | Labor Day Mon 7 Sep |
| 2026-09-14 | 2026-09-20 | Dmitri Dean | Eric Henry |   |
| 2026-09-21 | 2026-09-27 | Eric Henry | Aisha Mendoza |   |
| 2026-09-28 | 2026-10-04 | Aisha Mendoza | Dmitri Dean | Month and quarter end Wed 30 Sep |
| 2026-10-05 | 2026-10-11 | Dmitri Dean | Eric Henry |   |

## firebreak\_interface\_note.md

[Open the file](inputs/firebreak_interface_note.md) · text, 5 KB

# Firebreak: interface note

Dmitri Dean, Settlement Platform Engineering. Draft 5, 8 September 2026. Ticket SET-4471.

Firebreak sits between two things I already run:

- the **collector**, which turns both chains into one stream of JSON lines, and
- the **sender**, which takes an action, signs it with the Firebreak key and gets it onto the right chain.

You are writing the part in the middle. It decides; it does not sign or send. Please don't import my client package, it won't be on your machine. Python 3.10 or later, standard library only so it goes through image review without a wait.

## 1. Running it

    python firebreak.py --feed <file.jsonl | file.jsonl.gz | -> --opening <opening_state.json> --out <actions.csv>

In production `--feed -` reads the live stream from stdin, one line at a time, and it runs for months. Same code path for the replay. Add other flags or a config file if you need them, with defaults that reproduce your replay.

The decision made on a line may use that line and the lines before it.

## 2. The feed

Every line has `seq`, `rx` (UTC, when the collector handed it over), `chain` (`eth` or `haul`) and `kind`.

`kind: "log"` is one contract event: `block`, `ts` (block time), `tx`, `li` (log index), `removed`, `event`, `args`. Ethereum lines also carry `bh`, the block hash. Amounts are integers with 6 decimals on both chains. `signers` is the contract's signer mask unpacked to relayer numbers 1 to 5. Bank redemption refs are formatted as the Treasury workstation shows them.

`kind: "head"` comes about once a minute per chain. When the collector writes a head line with `number` N, it has already handed over every log up to and including block N on the chain as it stood then. `finalized` is the chain's finalized block at that moment. Haulway is QBFT, so a block is final when it is made.

Delivery is at least once. After a reconnect the collector goes back a little and sends some lines again with new `seq` numbers. Where Ethereum replaces a block, the logs of the old block are sent again with `removed: true`, then the logs of the new one.

The two chains are read separately. Each is in order; there is no promise about how one lines up with the other.

Today the Ethereum side reads from one managed RPC endpoint and the Haulway side from validator 3. Collector and sender both run in AWS account `brf-settle-prod`, us-east-2.

`UsdcTransfer` is any USDC arriving at the vault, whether or not it came through `deposit()`.

## 3. What the relayers do

Five relayers, any three signatures. They sign a mint once the deposit's block is finalized on Ethereum. They sign a release as soon as the burn is in a Haulway block. They quote nonce and block (and tx, for mints) from the source chain. Three signatures are enough for both contracts; neither contract can see the other chain.

## 4. Actions

`actions.csv`, header row, in the order sent:

    seq,rx,action,target,amount_usd,reason

`seq` and `rx` are copied from the line that made you act. `amount_usd` is dollars with two decimals, blank where it means nothing. `reason` is for a tired person at 3 a.m.

`action` is one of:

| action | target |
|---|---|
| `vault.<function>` | arguments, e.g. a `rid`. Any function the guardian may call |
| `gateway.<function>` | same |
| `brsd.<function>` | same |
| `treasury.holdRedemption` | redemption ref. Keeps that item out of the next ACH file until Treasury clears it |
| `page.oncall` | short text |
| `page.council` | short text. Goes to all Council signers |
| `log.alert` | short text |

A `rid` is the same whether the vault pays that release at once or queues it.

## 5. Timing, for the replay

| | counts as in force |
|---|---|
| action on Ethereum | 24 seconds after `rx` of the line that caused it (about two blocks, measured on our sender) |
| action on Haulway | 4 seconds after `rx` |
| Treasury hold, pages | at once |

A transaction whose block time is at or after that moment meets the new state. One before it doesn't.

## 6. The recording

`bridge_feed_2026-08-28_2026-09-06.jsonl.gz` covers Friday 28 August 00:00 to Sunday 6 September 24:00, Austin time. It was taken on the pre-production mirror: production traffic copied across as it happened, same contracts, same addresses, vault limits at 50,000 instant and 2,000,000 an hour. Guardian pause had never been used there. `opening_state_2026-08-28.json` is how things stood when it starts: deposits not yet minted, burns not yet paid, releases waiting in the queue, and the last nonces used.

Nobody acted during the recording. Once Firebreak acts, the chain you would have had and the chain on the recording part company. The log should have what Firebreak would send on each line as it comes. The money figures in the memo should be for the chain you would have had.

## 7. Not in scope

Signing, gas, the ACH system, the pager. `onchain_roles_params_2026-09-08.json` is a production snapshot I pulled yesterday evening with the role members read straight from the contracts.

## onchain\_roles\_params\_2026-09-08.json

[Open the file](inputs/onchain_roles_params_2026-09-08.json) · JSON data, 5 KB

```
{
  "snapshot_at": "2026-09-08T23:12:00Z",
  "network": "production",
  "pulled_by": "d.dean@bartonridgefleet.com",
  "contracts": {
    "HaulwayVault": {
      "chain": "ethereum",
      "address": "0x5fb193a0e2fd275acfedc5756d7a7e527194589c",
      "implementation": "v1.4.2",
      "roles": {
        "DEFAULT_ADMIN_ROLE": [
          "0xe3cf347862554017cdf83fd989e60f210402362d"
        ],
        "COUNCIL_ROLE": [
          "0xc2be36ceaaee768e3833eb36bd0e6d502eb3db50"
        ],
        "GUARDIAN_ROLE": [
          "0x8e3b1c77fc4c011f1bd38f1f34920fbd01f40072"
        ]
      },
      "params": {
        "instantLimit": 50000000000,
        "windowCap": 2000000000000,
        "QUEUE_DELAY_s": 14400,
        "GUARDIAN_PAUSE_s": 21600,
        "GUARDIAN_PAUSE_SPACING_s": 604800,
        "pausedUntil": 0,
        "lastGuardianPauseAt": 0,
        "threshold": 3
      }
    },
    "HaulwayGateway": {
      "chain": "haulway",
      "address": "0xccd8099ee02cab83bb43e451f9ab2845ad0f3d76",
      "implementation": "v1.3.0",
      "roles": {
        "DEFAULT_ADMIN_ROLE": [
          "0x53c9efc6d892aa68bfcc8c928344b16103485a1c"
        ],
        "COUNCIL_ROLE": [
          "0xc2be36ceaaee768e3833eb36bd0e6d502eb3db50"
        ],
        "GUARDIAN_ROLE": [
          "0x8a67639f74080f56c5aa328f676226e236a23e23"
        ],
        "OPERATOR_ROLE": [
          "0x369aad6b68b75b48e99f73f289509dddc3ebffc5"
        ]
      },
      "params": {
        "flatFee": 4000000,
        "mintPaused": false,
        "threshold": 3
      }
    },
    "SettlementDollar": {
      "chain": "haulway",
      "address": "0x1f3d0201bfe8c26b715568b9126bef73fecde3b5",
      "implementation": "v1.1.1",
      "roles": {
        "DEFAULT_ADMIN_ROLE": [
          "0x53c9efc6d892aa68bfcc8c928344b16103485a1c"
        ],
        "GATEWAY_ROLE": [
          "0xccd8099ee02cab83bb43e451f9ab2845ad0f3d76"
        ],
        "PAUSER_ROLE": [
          "0x8a67639f74080f56c5aa328f676226e236a23e23",
          "0xc2be36ceaaee768e3833eb36bd0e6d502eb3db50"
        ],
        "COMPLIANCE_ROLE": [
          "0x292be01e4fc2d031c41885221c25f6aaf76fdc6c"
        ]
      },
      "params": {
        "paused": false
      }
    },
    "TimelockController (Ethereum)": {
      "address": "0xe3cf347862554017cdf83fd989e60f210402362d",
      "minDelay_s": 259200,
      "proposers": [
        "0xc2be36ceaaee768e3833eb36bd0e6d502eb3db50"
      ],
      "executors": [
        "open"
      ],
      "pending_operations": []
    },
    "TimelockController (Haulway)": {
      "address": "0x53c9efc6d892aa68bfcc8c928344b16103485a1c",
      "minDelay_s": 259200,
      "proposers": [
        "0xc2be36ceaaee768e3833eb36bd0e6d502eb3db50"
      ],
      "executors": [
        "open"
      ],
      "pending_operations": []
    },
    "Council Safe": {
      "address": "0xc2be36ceaaee768e3833eb36bd0e6d502eb3db50",
      "deployed_on": [
        "ethereum",
        "haulway"
      ],
      "threshold": 3,
      "owners": [
        "0x3f79a8afba701070d26d7f79a73aff5cfd450115",
        "0x0bf8e28d3e14be535893b80598e7d8a50f510dc6",
        "0xc4393a96e78c3403049d3e8474f2a7dccc06616c",
        "0xd334b459e42220d8c947e0dedc8b137913993ed6",
        "0xda209da99098b260ff3ac1c97570cf1dcb92107c"
      ],
      "guard": null
    }
  },
  "address_book": {
    "0x8a67639f74080f56c5aa328f676226e236a23e23": "firebreak-signer (KMS alias/firebreak-prod)",
    "0x8e3b1c77fc4c011f1bd38f1f34920fbd01f40072": "watchdog-v1 signer",
    "0x369aad6b68b75b48e99f73f289509dddc3ebffc5": "settlement-ops on-call",
    "0x292be01e4fc2d031c41885221c25f6aaf76fdc6c": "compliance desk (Safe, 1 of 3)",
    "0xc2be36ceaaee768e3833eb36bd0e6d502eb3db50": "Council Safe",
    "0x1d3abaa8eff02b5cf088415f33fc6fede6fb8525": "Treasury USDC account",
    "0xe3cf347862554017cdf83fd989e60f210402362d": "Timelock ETH",
    "0x53c9efc6d892aa68bfcc8c928344b16103485a1c": "Timelock Haulway"
  },
  "balances": {
    "firebreak-signer_ETH": "1.8400",
    "vault_USDC": 37906118420000
  },
  "relayers": [
    {
      "index": 1,
      "key": "0x31e084e13c97c4d374c356952ac9892237c50b60",
      "host": "dal-set-rly01",
      "location": "Dallas colo, cage 14",
      "key_store": "network HSM"
    },
    {
      "index": 2,
      "key": "0x1e18d8f59ac8b524185339433259c01e8c132589",
      "host": "i-0c41e7 (rly02)",
      "location": "AWS brf-settle-prod, us-east-2",
      "key_store": "KMS"
    },
    {
      "index": 3,
      "key": "0xdb13cc4f1730ad5331128781232e24b339d3c9df",
      "host": "vm-rly03",
      "location": "Azure brf-settle-dr, southcentralus",
      "key_store": "Key Vault HSM"
    },
    {
      "index": 4,
      "key": "0xf08da275a691e3710f43cf70c90174b25ca376b3",
      "host": "i-09b2d8 (rly04)",
      "location": "AWS brf-settle-prod, us-east-2",
      "key_store": "KMS"
    },
    {
      "index": 5,
      "key": "0xed3c56f4e1468051955d4d74669afe5c551d48c4",
      "host": "i-07fa13 (rly05)",
      "location": "AWS brf-settle-prod, us-east-2",
      "key_store": "KMS"
    }
  ],
  "haulway_validators": {
    "consensus": "QBFT",
    "count": 7,
    "block_period_s": 2,
    "hosts": [
      "dal-set-val1",
      "dal-set-val2",
      "aws-val3",
      "aws-val4",
      "az-val5",
      "az-val6",
      "sat-set-val7"
    ]
  }
}
```

## opening\_state\_2026-08-28.json

[Open the file](inputs/opening_state_2026-08-28.json) · JSON data, 3 KB

```
{
  "as_of": "2026-08-28T05:00:00Z",
  "network": "pre-production mirror",
  "note": "Amounts are integers with 6 decimals.",
  "ethereum": {
    "head": 25861173,
    "finalized": 25861100,
    "last_deposit_nonce": 41206,
    "vault_usdc": 38412655180000,
    "fees_accrued": 11284000000,
    "redemptions_not_yet_swept": 212406550000,
    "instantLimit": 50000000000,
    "windowCap": 2000000000000,
    "pausedUntil": 0,
    "lastGuardianPauseAt": 0
  },
  "haulway": {
    "head": 23439600,
    "last_burn_nonce": 88409,
    "last_redemption_ref": "BR-15061",
    "brsd_supply": 37847338640000,
    "mintPaused": false
  },
  "deposits_not_yet_minted": [
    {
      "depNonce": 41204,
      "depBlock": 25861116,
      "depTx": "0x2d616d258b7369a1d2d5f8ed2c79b7a4c3fc9f567eb487f0094a7d304f24a566",
      "haulTo": "0x1172316023fbe64764226d09ded1b34f5094305e",
      "amount": 13856000000
    },
    {
      "depNonce": 41205,
      "depBlock": 25861132,
      "depTx": "0xe9d165746407b8044f0d4aceef4cd350ea5c02744f6377ef0fe73d6d7ed6070f",
      "haulTo": "0xecae58422af462fa04a79d571a3dbc2b4998d6a5",
      "amount": 41422000000
    },
    {
      "depNonce": 41206,
      "depBlock": 25861148,
      "depTx": "0xfdbbf8954e8c5cf6b9d27655ba502486591ac9c13195d20d83ce28d206adfcbd",
      "haulTo": "0xd1fb5796e1bd01bed7a174447f4f564b2c61fb69",
      "amount": 48126000000
    }
  ],
  "burns_not_yet_paid": [
    {
      "burnNonce": 88408,
      "burnBlock": 23439587,
      "from": "0x1b78299ce64ccf7ce36890ccf4d70d1dc63ffe48",
      "ethTo": "0xeeee2c58436567fd4d92d6bd62f7c5e2f5c90682",
      "amount": 260250000,
      "fee": 4000000
    },
    {
      "burnNonce": 88409,
      "burnBlock": 23439594,
      "from": "0xf60f313c6c919cde1c3430829fac1ab5927ed925",
      "ethTo": "0x9347a3f25887e2fbf8553f5c3f36067895f227bc",
      "amount": 701490000,
      "fee": 4000000
    }
  ],
  "releases_in_queue": [
    {
      "rid": "0x190bfb6547116e4d1130767992d908179943a3690ea2d39b17ea3d23ba8442e1",
      "burnNonce": 88349,
      "burnBlock": 23434005,
      "to": "0x874059570b1f0caed64ec5a1a1575b13df0abc7c",
      "amount": 72310000000,
      "readyAt": "2026-08-28T05:54:11Z"
    },
    {
      "rid": "0xc259b53f95e0ce7fae33563afa7819295e83885aa28739309dd60105780fb8ec",
      "burnNonce": 88368,
      "burnBlock": 23437065,
      "to": "0x582f1d46ad68617ecd8a42ca9915754b5c25920c",
      "amount": 164950250000,
      "readyAt": "2026-08-28T07:36:11Z"
    }
  ],
  "comment": "Every other deposit and burn at or below the last nonces above has already been minted or paid, unless it is listed here."
}
```

## watchdog\_v1.py

[Open the file](inputs/watchdog_v1.py) · Python code, 1 KB

```
#!/usr/bin/env python3
"""
watchdog_v1.py - settlement backing watchdog
D. Dean, 2025-12. Switched off 2026-07-01 after INC-2206. Kept for reference.

Every minute: compare BRSD supply on Haulway with USDC in the vault on
Ethereum. If supply is ahead of backing by more than TOLERANCE, pause the token.
"""
import logging
import os
import time

from brf_chain import haul, eth, sign_and_send   # internal client package

VAULT = os.environ["VAULT_ADDR"]
USDC = os.environ["USDC_ADDR"]
BRSD = os.environ["BRSD_ADDR"]

TOLERANCE = 0.005      # 0.5 percent. was 0.2 until 2026-03-31, tripped at quarter end
PERIOD_S = 60
CONFIRM = 2            # readings in a row before acting

log = logging.getLogger("watchdog")


def backing_gap():
    supply = haul.erc20_supply(BRSD)
    locked = eth.erc20_balance(USDC, VAULT)      # 'latest'
    return (supply - locked) / locked


def main():
    bad = 0
    while True:
        try:
            gap = backing_gap()
        except Exception as e:                   # node hiccup, try again next minute
            log.warning("read failed: %s", e)
            time.sleep(PERIOD_S)
            continue
        bad = bad + 1 if gap > TOLERANCE else 0
        log.info("gap %.4f%% bad=%d", gap * 100, bad)
        if bad >= CONFIRM:
            log.critical("backing gap, pausing token")
            sign_and_send(haul, BRSD, "pause()")
            return
        time.sleep(PERIOD_S)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
```
