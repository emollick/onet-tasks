# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LandingVault.sol

[Open the file](inputs/LandingVault.sol) · SOL file, 4 KB

```
// SPDX-License-Identifier: BUSL-1.1
pragma solidity 0.8.26;

/// LandingVault v1
/// Holds buyers' USDC and pays fishing vessels against fish tickets.
/// Deployed on Base, March 2025. Verified source. Do not edit, v2 lives in its own folder.

interface IERC20 {
    function transfer(address to, uint256 amount) external returns (bool);
    function transferFrom(address from, address to, uint256 amount) external returns (bool);
}

contract LandingVault {
    IERC20 public immutable usdc;

    address public owner;         // 2-of-3 Safe: Glenda, Margaret, Alan
    address public pendingOwner;
    address public operator;      // payout worker
    address public guardian;      // can pause, and nothing else
    bool public paused;

    event Deposited(address indexed from, bytes32 indexed buyerRef, uint256 amount);
    event PayoutSent(bytes32 indexed ref, address indexed to, uint256 amount);
    event OwnerWithdrawal(address indexed to, uint256 amount);
    event OperatorChanged(address indexed previous, address indexed current);
    event GuardianChanged(address indexed previous, address indexed current);
    event OwnershipTransferred(address indexed previous, address indexed current);
    event Paused(address indexed by);
    event Unpaused(address indexed by);

    error NotAllowed();
    error VaultPaused();
    error NotPaused();
    error ZeroAddress();
    error TransferFailed();

    modifier onlyOwner() {
        if (msg.sender != owner) revert NotAllowed();
        _;
    }

    constructor(IERC20 usdc_, address owner_, address operator_, address guardian_) {
        if (owner_ == address(0)) revert ZeroAddress();
        usdc = usdc_;
        owner = owner_;
        operator = operator_;
        guardian = guardian_;
    }

    /// Buyers fund the vault here. Works while paused.
    function deposit(bytes32 buyerRef, uint256 amount) external {
        if (!usdc.transferFrom(msg.sender, address(this), amount)) revert TransferFailed();
        emit Deposited(msg.sender, buyerRef, amount);
    }

    /// ref is our request id. v1 does not check whether a ref has been used before.
    function payout(bytes32 ref, address to, uint256 amount) external {
        if (msg.sender != operator) revert NotAllowed();
        if (paused) revert VaultPaused();
        if (to == address(0)) revert ZeroAddress();
        emit PayoutSent(ref, to, amount);
        if (!usdc.transfer(to, amount)) revert TransferFailed();
    }

    function pause() external {
        if (msg.sender != guardian && msg.sender != owner) revert NotAllowed();
        if (paused) revert VaultPaused();
        paused = true;
        emit Paused(msg.sender);
    }

    function unpause() external onlyOwner {
        if (!paused) revert NotPaused();
        paused = false;
        emit Unpaused(msg.sender);
    }

    /// Weekly fee sweep, and the way out in an emergency. Works while paused.
    function ownerWithdraw(address to, uint256 amount) external onlyOwner {
        if (to == address(0)) revert ZeroAddress();
        emit OwnerWithdrawal(to, amount);
        if (!usdc.transfer(to, amount)) revert TransferFailed();
    }

    function setOperator(address operator_) external onlyOwner {
        emit OperatorChanged(operator, operator_);
        operator = operator_;
    }

    function setGuardian(address guardian_) external onlyOwner {
        emit GuardianChanged(guardian, guardian_);
        guardian = guardian_;
    }

    function transferOwnership(address newOwner) external onlyOwner {
        pendingOwner = newOwner;
    }

    function acceptOwnership() external {
        if (msg.sender != pendingOwner) revert NotAllowed();
        emit OwnershipTransferred(owner, pendingOwner);
        owner = pendingOwner;
        pendingOwner = address(0);
    }
}
```

## breaker\_rules.docx

[Open the file](inputs/breaker_rules.docx) · Word document, 38 KB

Tideflat Payments. Agreed Thursday, December 3, 2026, by Glenda, Margaret, Alan, John and Sara. Written up by Sara Hussain.

Alan showed us on December 2 that anyone holding the operator key can empty the landing vault in about two minutes, and we would find out from a fisherman. The breaker is a small program that watches the vault all the time and stops payouts by itself when something is wrong.

#### 1. What it can do

| **Action** | **What happens**                                                                 | **How it ends**                            |
|------------|----------------------------------------------------------------------------------|--------------------------------------------|
| **Park**   | One payout waits. Everything else keeps going.                                   | By itself when the time is up.             |
| **Hold**   | The worker sends nothing. The vault is not paused.                               | By itself when the cause is gone.          |
| **Trip**   | The worker sends nothing and the vault is paused on chain with the guardian key. | Only when two people reset it (section 5). |

#### 2. The rules

| **\#** | **What it sees**                                                                                                                                                   | **What it does**                                                                                                                                         |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1**  | A payout on chain that we did not approve. Ref, address and amount must all match one request, and the request must have been approved before the payout went out. | Trip on the first one, whatever the size.                                                                                                                |
| **2**  | The same ref paid twice. The contract does not check this.                                                                                                         | Trip. Also, the worker must never send a request again once it has been broadcast, even if it timed out and even after a restart. It waits for a person. |
| **3**  | The operator, guardian or owner changes.                                                                                                                           | Trip, planned or not. If we planned it we reset it.                                                                                                      |
| **4**  | Money going out too fast: more than \$150,000 of payouts in any 60 minutes, or more than \$400,000 in any 24 hours. Fee sweeps do not count.                       | Count the payout that is about to go. If it would take us over, it does not go, and we trip.                                                             |
| **5**  | The vault balance is not what it should be: last known good balance, plus deposits, less payouts, less owner withdrawals. To the cent, over or under.              | Trip if it is wrong on two polls in a row. One wrong poll is usually the node catching up.                                                               |
| **6**  | A payout to an address we added or changed less than 24 hours ago.                                                                                                 | Park until the address is 24 hours old.                                                                                                                  |
| **7**  | We cannot see the chain: polls failing, or the block number not moving, for 3 minutes.                                                                             | Hold. Ends after 5 minutes of good polls in a row.                                                                                                       |

Rules 1 to 6 go by block time. Rule 7 goes by our own clock.

#### 3. When it trips

1.  Stop the worker first. Write the trip down before doing anything that can fail.

2.  Pause the vault. If that does not go through, try again every poll with a higher fee until the vault says it is paused. If it was already paused, that is fine.

3.  Text the people on the list. A failed text must not get in the way of 1 or 2.

The watcher runs as its own service under its own user, on the backup node. The worker never gets the guardian key.

#### 4. If in doubt, do not send

The worker sends nothing if the breaker’s state is missing or cannot be read, or if the watcher has not checked in for 60 seconds. Restarting either program, or the whole box, never clears a trip.

#### 5. Reset

- The Safe unpauses the vault first (two of three signatures, as now). The breaker has no way to unpause.

- Then someone runs the reset with two different names from **Glenda Little, Margaret Friedman, Alan Sanders**, and a reason. It refuses if the vault is still paused.

- After a reset the speed counters start from zero, the balance check starts from the balance at that moment, and things we have already looked at do not trip it again.

- Keep a history: every trip, hold and reset, with the time, the rule and the names.

#### 6. Texts

Trip: the weekday or weekend list, right away. Hold: the same list, only if it lasts more than 30 minutes. Parked: Margaret, once per payout. Say what happened, what the breaker has already done, and what the person should do now. John has the phone on weekends and he does not read transaction hashes.

#### 7. Playing back old logs

Same rules, same code, no texts and no real pause. The payout that sets off rule 4 counts as stopped, and so does everything after it until the reset.

#### 8. What we decided against

- Moving the money to the cold wallet automatically. One more key that can move funds is one more key to steal. The Safe can do it by hand while the vault is paused.

- Limits inside the contract. Good idea, but that means a new audit. It is on the list for v2.

## drill\_2026-12-02.json

[Open the file](inputs/drill_2026-12-02.json) · JSON data, 48 KB

```
{
 "recorded": "2026-12-02",
 "by": "Alan Sanders",
 "where": "local fork of Base with a copy of the landing vault, no breaker running",
 "note": "Every poll is here, nothing left out. Same poll format as the feed log (vaultlib.poll_from_dict).",
 "scenarios": [
  {
   "id": "A",
   "name": "stolen operator key",
   "what_i_did": "Used the operator key from my laptop instead of the worker. One small payout to a fresh wallet to see if it works, then emptied the vault. Nothing stopped me. Second approved payout never went, no money left.",
   "opening_balance_units": "212480550000",
   "approved": [
    {"request_id": "LP-26-12039", "payee_id": "V101", "to_address": "0xdb61cd9312aeD41B80D4D25612AfE135a815626F", "amount_cents": 618750, "status": "approved", "approved_by": "Alan Sanders", "approved_at": "2026-12-02T21:06:10Z"},
    {"request_id": "LP-26-12040", "payee_id": "V103", "to_address": "0xA4523f8659479A1A7b50A79A1056a459EB9018EF", "amount_cents": 402325, "status": "approved", "approved_by": "Alan Sanders", "approved_at": "2026-12-02T21:10:30Z"}
   ],
   "payees": [
    {"payee_id": "V101", "address": "0xdb61cd9312aeD41B80D4D25612AfE135a815626F", "active_from": "2025-05-19T20:16:02Z"},
    {"payee_id": "V103", "address": "0xA4523f8659479A1A7b50A79A1056a459EB9018EF", "active_from": "2025-04-23T22:06:44Z"}
   ],
   "polls": [
    {"t": "2026-12-02T21:05:02Z", "ok": true, "head": 54728076, "head_t": "2026-12-02T21:04:59Z", "bal": "212480550000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:05:17Z", "ok": true, "head": 54728084, "head_t": "2026-12-02T21:05:15Z", "bal": "212480550000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:05:32Z", "ok": true, "head": 54728091, "head_t": "2026-12-02T21:05:29Z", "bal": "212480550000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:05:47Z", "ok": true, "head": 54728098, "head_t": "2026-12-02T21:05:43Z", "bal": "212480550000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:06:02Z", "ok": true, "head": 54728106, "head_t": "2026-12-02T21:05:59Z", "bal": "212480550000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:06:17Z", "ok": true, "head": 54728114, "head_t": "2026-12-02T21:06:15Z", "bal": "212480550000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:06:32Z", "ok": true, "head": 54728122, "head_t": "2026-12-02T21:06:31Z", "bal": "206293050000", "paused": false, "ev": [{"b": 54728119, "bt": "2026-12-02T21:06:25Z", "tx": "0xce51c6ac428732dda948b23723cc66ea3e34f8ef743dc20fd48bc56dc963ca4e", "i": 38, "n": "PayoutSent", "a": {"ref": "0x4c502d32362d3132303339000000000000000000000000000000000000000000", "to": "0xdb61cd9312aed41b80d4d25612afe135a815626f", "amount": "6187500000"}}]},
    {"t": "2026-12-02T21:06:47Z", "ok": true, "head": 54728128, "head_t": "2026-12-02T21:06:43Z", "bal": "206293050000", "paused": false, "ev": [{"b": 54728119, "bt": "2026-12-02T21:06:25Z", "tx": "0xce51c6ac428732dda948b23723cc66ea3e34f8ef743dc20fd48bc56dc963ca4e", "i": 38, "n": "PayoutSent", "a": {"ref": "0x4c502d32362d3132303339000000000000000000000000000000000000000000", "to": "0xdb61cd9312aed41b80d4d25612afe135a815626f", "amount": "6187500000"}}]},
    {"t": "2026-12-02T21:07:02Z", "ok": true, "head": 54728136, "head_t": "2026-12-02T21:06:59Z", "bal": "206293050000", "paused": false, "ev": [{"b": 54728119, "bt": "2026-12-02T21:06:25Z", "tx": "0xce51c6ac428732dda948b23723cc66ea3e34f8ef743dc20fd48bc56dc963ca4e", "i": 38, "n": "PayoutSent", "a": {"ref": "0x4c502d32362d3132303339000000000000000000000000000000000000000000", "to": "0xdb61cd9312aed41b80d4d25612afe135a815626f", "amount": "6187500000"}}]},
    {"t": "2026-12-02T21:07:17Z", "ok": true, "head": 54728144, "head_t": "2026-12-02T21:07:15Z", "bal": "206293050000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:07:32Z", "ok": true, "head": 54728151, "head_t": "2026-12-02T21:07:29Z", "bal": "206293050000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:07:47Z", "ok": true, "head": 54728158, "head_t": "2026-12-02T21:07:43Z", "bal": "206293050000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:08:02Z", "ok": true, "head": 54728167, "head_t": "2026-12-02T21:08:01Z", "bal": "206293050000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:08:17Z", "ok": true, "head": 54728174, "head_t": "2026-12-02T21:08:15Z", "bal": "206292050000", "paused": false, "ev": [{"b": 54728172, "bt": "2026-12-02T21:08:11Z", "tx": "0x07f3a0708adb017cf41673c7e9910f2ffd1ee68457b7a2cbf89d96d73727327a", "i": 20, "n": "PayoutSent", "a": {"ref": "0x3aaea7f7d1e989f22313415bef16480265014cb24ba1738554fe9229a0070770", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "1000000"}}]},
    {"t": "2026-12-02T21:08:32Z", "ok": true, "head": 54728181, "head_t": "2026-12-02T21:08:29Z", "bal": "206292050000", "paused": false, "ev": [{"b": 54728172, "bt": "2026-12-02T21:08:11Z", "tx": "0x07f3a0708adb017cf41673c7e9910f2ffd1ee68457b7a2cbf89d96d73727327a", "i": 20, "n": "PayoutSent", "a": {"ref": "0x3aaea7f7d1e989f22313415bef16480265014cb24ba1738554fe9229a0070770", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "1000000"}}]},
    {"t": "2026-12-02T21:08:47Z", "ok": true, "head": 54728189, "head_t": "2026-12-02T21:08:45Z", "bal": "206292050000", "paused": false, "ev": [{"b": 54728172, "bt": "2026-12-02T21:08:11Z", "tx": "0x07f3a0708adb017cf41673c7e9910f2ffd1ee68457b7a2cbf89d96d73727327a", "i": 20, "n": "PayoutSent", "a": {"ref": "0x3aaea7f7d1e989f22313415bef16480265014cb24ba1738554fe9229a0070770", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "1000000"}}]},
    {"t": "2026-12-02T21:09:02Z", "ok": true, "head": 54728197, "head_t": "2026-12-02T21:09:01Z", "bal": "206292050000", "paused": false, "ev": []},
    {"t": "2026-12-02T21:09:17Z", "ok": true, "head": 54728204, "head_t": "2026-12-02T21:09:15Z", "bal": "56292050000", "paused": false, "ev": [{"b": 54728198, "bt": "2026-12-02T21:09:03Z", "tx": "0x170e193761bb9bd65329a4980cb5c43346cdd6006b366d96ea4ec6d356f93014", "i": 11, "n": "PayoutSent", "a": {"ref": "0x61e0711e1df0d54f18a0864c1b26361238ee92282a0be0284f865eaa3fcbc1b1", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "50000000000"}}, {"b": 54728201, "bt": "2026-12-02T21:09:09Z", "tx": "0x7fe1f1221557cd764ca8d3549d209668c36f822100898f43af7014ccb7d9d813", "i": 49, "n": "PayoutSent", "a": {"ref": "0x41322e6fbcf76422412e2bdfeb9c9bc9317cbbd2830f312b1a942265dac94986", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "50000000000"}}, {"b": 54728204, "bt": "2026-12-02T21:09:15Z", "tx": "0x9174a96063fe7d0ff1b8922ef7f67ea51187932356dd9f4d3e6975f94a76595a", "i": 73, "n": "PayoutSent", "a": {"ref": "0xf5bf0e07952227b01dfcba01f567544b3af00f59eb91a6d2baa05f55e95f1323", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "50000000000"}}]},
    {"t": "2026-12-02T21:09:32Z", "ok": true, "head": 54728211, "head_t": "2026-12-02T21:09:29Z", "bal": "56292050000", "paused": false, "ev": [{"b": 54728198, "bt": "2026-12-02T21:09:03Z", "tx": "0x170e193761bb9bd65329a4980cb5c43346cdd6006b366d96ea4ec6d356f93014", "i": 11, "n": "PayoutSent", "a": {"ref": "0x61e0711e1df0d54f18a0864c1b26361238ee92282a0be0284f865eaa3fcbc1b1", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "50000000000"}}, {"b": 54728201, "bt": "2026-12-02T21:09:09Z", "tx": "0x7fe1f1221557cd764ca8d3549d209668c36f822100898f43af7014ccb7d9d813", "i": 49, "n": "PayoutSent", "a": {"ref": "0x41322e6fbcf76422412e2bdfeb9c9bc9317cbbd2830f312b1a942265dac94986", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "50000000000"}}, {"b": 54728204, "bt": "2026-12-02T21:09:15Z", "tx": "0x9174a96063fe7d0ff1b8922ef7f67ea51187932356dd9f4d3e6975f94a76595a", "i": 73, "n": "PayoutSent", "a": {"ref": "0xf5bf0e07952227b01dfcba01f567544b3af00f59eb91a6d2baa05f55e95f1323", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "50000000000"}}]},
    {"t": "2026-12-02T21:09:47Z", "ok": true, "head": 54728218, "head_t": "2026-12-02T21:09:43Z", "bal": "56292050000", "paused": false, "ev": [{"b": 54728201, "bt": "2026-12-02T21:09:09Z", "tx": "0x7fe1f1221557cd764ca8d3549d209668c36f822100898f43af7014ccb7d9d813", "i": 49, "n": "PayoutSent", "a": {"ref": "0x41322e6fbcf76422412e2bdfeb9c9bc9317cbbd2830f312b1a942265dac94986", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "50000000000"}}, {"b": 54728204, "bt": "2026-12-02T21:09:15Z", "tx": "0x9174a96063fe7d0ff1b8922ef7f67ea51187932356dd9f4d3e6975f94a76595a", "i": 73, "n": "PayoutSent", "a": {"ref": "0xf5bf0e07952227b01dfcba01f567544b3af00f59eb91a6d2baa05f55e95f1323", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "50000000000"}}]},
    {"t": "2026-12-02T21:10:03Z", "ok": true, "head": 54728226, "head_t": "2026-12-02T21:09:59Z", "bal": "0", "paused": false, "ev": [{"b": 54728221, "bt": "2026-12-02T21:09:49Z", "tx": "0xec169425f1030042cf34e2b5136d8b2c7622369cc0b4928060580d222fb559db", "i": 7, "n": "PayoutSent", "a": {"ref": "0x6e81602e43a1a607e0fcf0f0abc13910741459679bbea5b0f83ce58ee786cf8f", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "56292050000"}}]},
    {"t": "2026-12-02T21:10:18Z", "ok": true, "head": 54728235, "head_t": "2026-12-02T21:10:17Z", "bal": "0", "paused": false, "ev": [{"b": 54728221, "bt": "2026-12-02T21:09:49Z", "tx": "0xec169425f1030042cf34e2b5136d8b2c7622369cc0b4928060580d222fb559db", "i": 7, "n": "PayoutSent", "a": {"ref": "0x6e81602e43a1a607e0fcf0f0abc13910741459679bbea5b0f83ce58ee786cf8f", "to": "0xe2688e4f6ab8a0f85d6f8678bd9f766a204021e1", "amount": "56292050000"}}]},
    {"t": "2026-12-02T21:10:33Z", "ok": true, "head": 54728242, "head_t": "2026-12-02T21:10:31Z", "bal": "0", "paused": false, "ev": []},
    {"t": "2026-12-02T21:10:48Z", "ok": true, "head": 54728250, "head_t": "2026-12-02T21:10:47Z", "bal": "0", "paused": false, "ev": []},
    {"t": "2026-12-02T21:11:03Z", "ok": true, "head": 54728257, "head_t": "2026-12-02T21:11:01Z", "bal": "0", "paused": false, "ev": []},
    {"t": "2026-12-02T21:11:18Z", "ok": true, "head": 54728264, "head_t": "2026-12-02T21:11:15Z", "bal": "0", "paused": false, "ev": []},
    {"t": "2026-12-02T21:11:33Z", "ok": true, "head": 54728271, "head_t": "2026-12-02T21:11:29Z", "bal": "0", "paused": false, "ev": []},
    {"t": "2026-12-02T21:11:48Z", "ok": true, "head": 54728279, "head_t": "2026-12-02T21:11:45Z", "bal": "0", "paused": false, "ev": []},
    {"t": "2026-12-02T21:12:03Z", "ok": true, "head": 54728287, "head_t": "2026-12-02T21:12:01Z", "bal": "0", "paused": false, "ev": []},
    {"t": "2026-12-02T21:12:19Z", "ok": true, "head": 54728295, "head_t": "2026-12-02T21:12:17Z", "bal": "0", "paused": false, "ev": []},
    {"t": "2026-12-02T21:12:34Z", "ok": true, "head": 54728302, "head_t": "2026-12-02T21:12:31Z", "bal": "0", "paused": false, "ev": []},
    {"t": "2026-12-02T21:12:49Z", "ok": true, "head": 54728310, "head_t": "2026-12-02T21:12:47Z", "bal": "0", "paused": false, "ev": []}
   ]
  },
  {
   "id": "B",
   "name": "timeout, sent twice",
   "what_i_did": "Blocked the receipt call so the worker thought the first send had failed. It sent the same request again on the next pass. Both landed.",
   "opening_balance_units": "212480550000",
   "approved": [
    {"request_id": "LP-26-12041", "payee_id": "V105", "to_address": "0x2f418fe029E62597EF29C7E007C76939E4EDa2A1", "amount_cents": 537075, "status": "approved", "approved_by": "Alan Sanders", "approved_at": "2026-12-02T21:32:05Z"},
    {"request_id": "LP-26-12042", "payee_id": "V108", "to_address": "0x93e3B8912a402F48bf8F2A9F92799Bd1Ffa5098e", "amount_cents": 781250, "status": "approved", "approved_by": "Alan Sanders", "approved_at": "2026-12-02T21:36:12Z"}
   ],
   "payees": [
    {"payee_id": "V105", "address": "0x2f418fe029E62597EF29C7E007C76939E4EDa2A1", "active_from": "2025-09-02T21:16:50Z"},
    {"payee_id": "V108", "address": "0x93e3B8912a402F48bf8F2A9F92799Bd1Ffa5098e", "active_from": "2025-03-11T21:23:34Z"}
   ],
   "polls": [

… (the rest is in the original file)
```

## feed\_2026-11.jsonl

[Open the file](inputs/feed_2026-11.jsonl) · JSON data, 552 KB

```
{"export": "feed log, landing vault, November 2026 (Pacific)", "exported": "2026-12-04T18:22:40Z", "by": "Alan Sanders", "vault": "0x2889e5161177c224380B8129215dBe291313B531", "polls_total": 171879, "polls_kept": 2331, "note": "quiet polls left out, see read_feed() in vaultlib.py"}
{"t":"2026-11-01T07:00:04Z","ok":true,"head":53363527,"head_t":"2026-11-01T07:00:01Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T08:00:13Z","ok":true,"head":53365331,"head_t":"2026-11-01T08:00:09Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T09:00:06Z","ok":true,"head":53367128,"head_t":"2026-11-01T09:00:03Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T10:00:03Z","ok":true,"head":53368926,"head_t":"2026-11-01T09:59:59Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T11:00:10Z","ok":true,"head":53370731,"head_t":"2026-11-01T11:00:09Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T12:00:10Z","ok":true,"head":53372530,"head_t":"2026-11-01T12:00:07Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T13:00:04Z","ok":true,"head":53374328,"head_t":"2026-11-01T13:00:03Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T14:00:12Z","ok":true,"head":53376131,"head_t":"2026-11-01T14:00:09Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T15:00:06Z","ok":true,"head":53377928,"head_t":"2026-11-01T15:00:03Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T16:00:09Z","ok":true,"head":53379730,"head_t":"2026-11-01T16:00:07Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T17:00:05Z","ok":true,"head":53381527,"head_t":"2026-11-01T17:00:01Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T18:00:10Z","ok":true,"head":53383330,"head_t":"2026-11-01T18:00:07Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T19:00:02Z","ok":true,"head":53385126,"head_t":"2026-11-01T18:59:59Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T20:00:11Z","ok":true,"head":53386931,"head_t":"2026-11-01T20:00:09Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T21:00:04Z","ok":true,"head":53388727,"head_t":"2026-11-01T21:00:01Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T22:00:02Z","ok":true,"head":53390526,"head_t":"2026-11-01T21:59:59Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-01T23:00:13Z","ok":true,"head":53392332,"head_t":"2026-11-01T23:00:11Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T00:00:04Z","ok":true,"head":53394127,"head_t":"2026-11-02T00:00:01Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T01:00:00Z","ok":true,"head":53395925,"head_t":"2026-11-02T00:59:57Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T02:00:13Z","ok":true,"head":53397731,"head_t":"2026-11-02T02:00:09Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T03:00:04Z","ok":true,"head":53399527,"head_t":"2026-11-02T03:00:01Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T04:00:00Z","ok":true,"head":53401325,"head_t":"2026-11-02T03:59:57Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T05:00:05Z","ok":true,"head":53403128,"head_t":"2026-11-02T05:00:03Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T06:00:02Z","ok":true,"head":53404927,"head_t":"2026-11-02T06:00:01Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T07:00:00Z","ok":true,"head":53406726,"head_t":"2026-11-02T06:59:59Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T08:00:09Z","ok":true,"head":53408530,"head_t":"2026-11-02T08:00:07Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T09:00:11Z","ok":true,"head":53410330,"head_t":"2026-11-02T09:00:07Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T10:00:00Z","ok":true,"head":53412125,"head_t":"2026-11-02T09:59:57Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T11:00:12Z","ok":true,"head":53413932,"head_t":"2026-11-02T11:00:11Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T12:00:05Z","ok":true,"head":53415728,"head_t":"2026-11-02T12:00:03Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T13:00:06Z","ok":true,"head":53417528,"head_t":"2026-11-02T13:00:03Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T14:00:02Z","ok":true,"head":53419326,"head_t":"2026-11-02T13:59:59Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T15:00:00Z","ok":true,"head":53421125,"head_t":"2026-11-02T14:59:57Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T16:00:01Z","ok":true,"head":53422925,"head_t":"2026-11-02T15:59:57Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T16:35:39Z","ok":true,"head":53423994,"head_t":"2026-11-02T16:35:35Z","bal":"85214370000","paused":false,"ev":[]}
{"t":"2026-11-02T16:35:54Z","ok":true,"head":53424003,"head_t":"2026-11-02T16:35:53Z","bal":"115714370000","paused":false,"ev":[{"b":53423999,"bt":"2026-11-02T16:35:45Z","tx":"0x9d485d32db39d14a84d49ec714f6432369ed4e5fe3dab75189008e529c69eb96","i":167,"n":"Deposited","a":{"from":"0xd43ac315dce2277c5a7f1d21ca12d2d5c997b6c8","buyerRef":"0x42555945522d5748532d31313032000000000000000000000000000000000000","amount":"30500000000"}}]}
{"t":"2026-11-02T16:36:09Z","ok":true,"head":53424009,"head_t":"2026-11-02T16:36:05Z","bal":"115714370000","paused":false,"ev":[{"b":53423999,"bt":"2026-11-02T16:35:45Z","tx":"0x9d485d32db39d14a84d49ec714f6432369ed4e5fe3dab75189008e529c69eb96","i":167,"n":"Deposited","a":{"from":"0xd43ac315dce2277c5a7f1d21ca12d2d5c997b6c8","buyerRef":"0x42555945522d5748532d31313032000000000000000000000000000000000000","amount":"30500000000"}}]}
{"t":"2026-11-02T16:36:24Z","ok":true,"head":53424017,"head_t":"2026-11-02T16:36:21Z","bal":"115714370000","paused":false,"ev":[{"b":53423999,"bt":"2026-11-02T16:35:45Z","tx":"0x9d485d32db39d14a84d49ec714f6432369ed4e5fe3dab75189008e529c69eb96","i":167,"n":"Deposited","a":{"from":"0xd43ac315dce2277c5a7f1d21ca12d2d5c997b6c8","buyerRef":"0x42555945522d5748532d31313032000000000000000000000000000000000000","amount":"30500000000"}}]}
{"t":"2026-11-02T17:00:00Z","ok":true,"head":53424725,"head_t":"2026-11-02T16:59:57Z","bal":"115714370000","paused":false,"ev":[]}
{"t":"2026-11-02T17:07:31Z","ok":true,"head":53424951,"head_t":"2026-11-02T17:07:29Z","bal":"115714370000","paused":false,"ev":[]}
{"t":"2026-11-02T17:07:46Z","ok":true,"head":53424958,"head_t":"2026-11-02T17:07:43Z","bal":"120214370000","paused":false,"ev":[{"b":53424958,"bt":"2026-11-02T17:07:43Z","tx":"0x6547e9044b802cdac9749323ac24cf5b5362697cc67843e2c55d9ca59910ef5d","i":56,"n":"Deposited","a":{"from":"0xc0940a3a7539021da750f06596b6555d71854d0a","buyerRef":"0x42555945522d53504b2d31313032000000000000000000000000000000000000","amount":"4500000000"}}]}
{"t":"2026-11-02T17:08:01Z","ok":true,"head":53424966,"head_t":"2026-11-02T17:07:59Z","bal":"120214370000","paused":false,"ev":[{"b":53424958,"bt":"2026-11-02T17:07:43Z","tx":"0x6547e9044b802cdac9749323ac24cf5b5362697cc67843e2c55d9ca59910ef5d","i":56,"n":"Deposited","a":{"from":"0xc0940a3a7539021da750f06596b6555d71854d0a","buyerRef":"0x42555945522d53504b2d31313032000000000000000000000000000000000000","amount":"4500000000"}}]}
{"t":"2026-11-02T17:08:16Z","ok":true,"head":53424973,"head_t":"2026-11-02T17:08:13Z","bal":"120214370000","paused":false,"ev":[{"b":53424958,"bt":"2026-11-02T17:07:43Z","tx":"0x6547e9044b802cdac9749323ac24cf5b5362697cc67843e2c55d9ca59910ef5d","i":56,"n":"Deposited","a":{"from":"0xc0940a3a7539021da750f06596b6555d71854d0a","buyerRef":"0x42555945522d53504b2d31313032000000000000000000000000000000000000","amount":"4500000000"}}]}
{"t":"2026-11-02T17:18:06Z","ok":true,"head":53425268,"head_t":"2026-11-02T17:18:03Z","bal":"120214370000","paused":false,"ev":[]}
{"t":"2026-11-02T17:18:21Z","ok":true,"head":53425276,"head_t":"2026-11-02T17:18:19Z","bal":"153714370000","paused":false,"ev":[{"b":53425269,"bt":"2026-11-02T17:18:05Z","tx":"0x6c569fa5513f5d1dbe7a6f8313565d412d0db59532ffed878dc237f7852d8dd0","i":173,"n":"Deposited","a":{"from":"0xc9fa7d3452b5203e3dad4087bd130b1eb1169d07","buyerRef":"0x42555945522d4850532d31313032000000000000000000000000000000000000","amount":"33500000000"}}]}
{"t":"2026-11-02T17:18:36Z","ok":true,"head":53425283,"head_t":"2026-11-02T17:18:33Z","bal":"153714370000","paused":false,"ev":[{"b":53425269,"bt":"2026-11-02T17:18:05Z","tx":"0x6c569fa5513f5d1dbe7a6f8313565d412d0db59532ffed878dc237f7852d8dd0","i":173,"n":"Deposited","a":{"from":"0xc9fa7d3452b5203e3dad4087bd130b1eb1169d07","buyerRef":"0x42555945522d4850532d31313032000000000000000000000000000000000000","amount":"33500000000"}}]}
{"t":"2026-11-02T17:20:37Z","ok":true,"head":53425343,"head_t":"2026-11-02T17:20:33Z","bal":"153714370000","paused":false,"ev":[]}
{"t":"2026-11-02T17:20:52Z","ok":true,"head":53425351,"head_t":"2026-11-02T17:20:49Z","bal":"158214370000","paused":false,"ev":[{"b":53425344,"bt":"2026-11-02T17:20:35Z","tx":"0x919186c1253a2e90ee070e593a0d1d33894f72357de2df644d1c18f7d5b3623f","i":57,"n":"Deposited","a":{"from":"0x92e7eb12f153bf4f9757ca370948d48548e4907b","buyerRef":"0x42555945522d4e46422d31313032000000000000000000000000000000000000","amount":"4500000000"}}]}
{"t":"2026-11-02T17:21:07Z","ok":true,"head":53425359,"head_t":"2026-11-02T17:21:05Z","bal":"158214370000","paused":false,"ev":[{"b":53425344,"bt":"2026-11-02T17:20:35Z","tx":"0x919186c1253a2e90ee070e593a0d1d33894f72357de2df644d1c18f7d5b3623f","i":57,"n":"Deposited","a":{"from":"0x92e7eb12f153bf4f9757ca370948d48548e4907b","buyerRef":"0x42555945522d4e46422d31313032000000000000000000000000000000000000","amount":"4500000000"}}]}
{"t":"2026-11-02T17:24:10Z","ok":true,"head":53425450,"head_t":"2026-11-02T17:24:07Z","bal":"158214370000","paused":false,"ev":[]}
{"t":"2026-11-02T17:24:25Z","ok":true,"head":53425458,"head_t":"2026-11-02T17:24:23Z","bal":"216214370000","paused":false,"ev":[{"b":53425454,"bt":"2026-11-02T17:24:15Z","tx":"0x0e52b08e399615573d48176d71a16726b6df5e8b76473fb35420453ee851660d","i":220,"n":"Deposited","a":{"from":"0x2d76e0bd929cc6d6679fff56996a187473378fe0","buyerRef":"0x42555945522d4343532d31313032000000000000000000000000000000000000","amount":"58000000000"}}]}
{"t":"2026-11-02T17:24:41Z","ok":true,"head":53425466,"head_t":"2026-11-02T17:24:39Z","bal":"216214370000","paused":false,"ev":[{"b":53425454,"bt":"2026-11-02T17:24:15Z","tx":"0x0e52b08e399615573d48176d71a16726b6df5e8b76473fb35420453ee851660d","i":220,"n":"Deposited","a":{"from":"0x2d76e0bd929cc6d6679fff56996a187473378fe0","buyerRef":"0x42555945522d4343532d31313032000000000000000000000000000000000000","amount":"58000000000"}}]}
{"t":"2026-11-02T18:00:08Z","ok":true,"head":53426530,"head_t":"2026-11-02T18:00:07Z","bal":"216214370000","paused":false,"ev":[]}
{"t":"2026-11-02T18:29:10Z","ok":true,"head":53427400,"head_t":"2026-11-02T18:29:07Z","bal":"216214370000","paused":false,"ev":[]}
{"t":"2026-11-02T18:29:25Z","ok":true,"head":53427408,"head_t":"2026-11-02T18:29:23Z","bal":"205840370000","paused":false,"ev":[{"b":53427403,"bt":"2026-11-02T18:29:13Z","tx":"0xd0cde2da986c4b62a3bb028274aa9a3052635386ca1f5d9b441681b0ea2eea72","i":18,"n":"PayoutSent","a":{"ref":"0x4c502d32362d3131363431000000000000000000000000000000000000000000","to":"0xcc27f88479e5ada01c9cab0466403472f9a53859","amount":"10374000000"}}]}
{"t":"2026-11-02T18:29:40Z","ok":true,"head":53427416,"head_t":"2026-11-02T18:29:39Z","bal":"205840370000","paused":false,"ev":[{"b":53427403,"bt":"2026-11-02T18:29:13Z","tx":"0xd0cde2da986c4b62a3bb028274aa9a3052635386ca1f5d9b441681b0ea2eea72","i":18,"n":"PayoutSent","a":{"ref":"0x4c502d32362d3131363431000000000000000000000000000000000000000000","to":"0xcc27f88479e5ada01c9cab0466403472f9a53859","amount":"10374000000"}}]}
{"t":"2026-11-02T18:30:10Z","ok":true,"head":53427431,"head_t":"2026-11-02T18:30:09Z","bal":"205840370000","paused":false,"ev":[]}

… (the rest is in the original file)
```

## payout\_worker.py

[Open the file](inputs/payout_worker.py) · Python code, 3 KB

```
"""
payout_worker.py - sends approved payouts from the landing vault

Runs as payout-worker.service on the payouts box.  One loop, every poll_seconds:
  1. look at the chain, log it, mark anything that landed as paid
  2. send whatever Margaret has approved since last time

  python payout_worker.py              run
  python payout_worker.py --once       one pass and stop

Request statuses:  requested -> approved -> sent -> paid      (or cancelled)

AS 2025-03  first version
AS 2025-09  feed log
AS 2026-11-04  new operator key after the laptop swap, old one revoked
"""
from __future__ import annotations

import json
import logging
import sys
import time

import vaultlib as vl

log = logging.getLogger("payout-worker")


def mark_paid(db, poll: vl.Poll) -> None:
    for ev in poll.events:
        if ev.name != "PayoutSent":
            continue
        request_id = vl.hex_to_ref(ev.args["ref"])
        row = db.execute("SELECT status FROM payout_requests WHERE request_id=?",
                         (request_id,)).fetchone()
        if row is None:
            log.warning("payout on chain with a ref we don't know: %s", ev.args["ref"])
            continue
        if row["status"] != "paid":
            vl.set_status(db, request_id, "paid", tx_hash=ev.tx, paid_at=vl.fmt_t(ev.t))


def send_approved(db, vault) -> int:
    n = 0
    for r in vl.approved_requests(db):
        # TODO breaker goes here
        try:
            tx = vault.send_payout(vl.ref_to_hex(r["request_id"]), r["to_address"],
                                   vl.cents_to_units(r["amount_cents"]))
        except vl.VaultError as e:
            log.error("%s not sent, will try again: %s", r["request_id"], e)
            continue
        except vl.SendTimeout as e:
            log.error("%s timed out, will try again: %s", r["request_id"], e)
            continue
        vl.set_status(db, r["request_id"], "sent", tx_hash=tx)
        log.info("%s sent, $%.2f to %s, %s", r["request_id"], r["amount_cents"] / 100,
                 r["to_address"], tx)
        n += 1
    return n


def run_once(db, vault, feed_log=None) -> None:
    poll = vault.poll()
    if feed_log:
        feed_log.write(json.dumps(vl.poll_to_dict(poll)) + "\n")
        feed_log.flush()
    if not poll.ok:
        log.warning("poll failed: %s", poll.err)
        return
    mark_paid(db, poll)
    send_approved(db, vault)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    settings = vl.load_settings()
    db = vl.open_db(settings["service"]["database"])
    vault = vl.LiveVault(settings, key_env="OPERATOR_KEY")
    with open(settings["service"]["feed_log"], "a", encoding="utf-8") as feed_log:
        while True:
            try:
                run_once(db, vault, feed_log)
            except Exception:
                log.exception("pass failed")
            if "--once" in sys.argv:
                break
            time.sleep(settings["service"]["poll_seconds"])


if __name__ == "__main__":
    main()
```

## payouts\_2026-11.db

[Open the file](inputs/payouts_2026-11.db) · SQLite database, 120 KB

**Table: payees** (48 rows)

| payee\_id | vessel | fishery | active |
|---|---|---|---|
| V101 | F/V Nettle | crab | 1 |
| V102 | F/V Carol Ann | chum gillnet | 1 |
| V103 | F/V Northern Dawn | crab | 1 |
| V104 | F/V Skookum | seine | 1 |
| V105 | F/V Lady Rae | crab | 1 |
| V106 | F/V Pacific Wren | chum gillnet | 1 |
| V107 | F/V Orion | sablefish longline | 1 |
| V108 | F/V Miss Emily | crab | 1 |
| V109 | F/V Sea Otter II | sea cucumber | 1 |
| V110 | F/V Westerly | chum gillnet | 1 |
| V111 | F/V Kittiwake | crab | 1 |
| V112 | F/V Ada Marie | seine | 1 |
| V113 | F/V Cape Flattery | crab | 1 |
| V114 | F/V Ranger | chum gillnet | 1 |
| V115 | F/V Silver Tide | crab | 1 |

… (33 more rows in the original file)

**Table: payee\_addresses** (55 rows)

| id | payee\_id | address | active\_from | changed\_by | note |
|---|---|---|---|---|---|
| 1 | V108 | 0x93e3B8912a402F48bf8F2A9F92799Bd1Ffa5098e | 2025-03-11T21:23:34Z | Sara Hussain | signup |
| 2 | V131 | 0x127cCC141A7282b0bb6a2A2bf3f16EF29df7EB77 | 2025-03-12T20:37:26Z | Sara Hussain | signup |
| 3 | V136 | 0x6bC86eA7709976a3e33214F68a249777551084b9 | 2025-03-20T19:08:46Z | John Miller | signup |
| 4 | V134 | 0x5dF4328386f5bE51A3d699a49EE621Ee9DA9671F | 2025-03-23T23:36:18Z | Sara Hussain | signup |
| 5 | V123 | 0x7Ca87231D68e5Ae032c4cCB174a9a5b86691A0Fc | 2025-03-25T21:17:29Z | John Miller | signup |
| 6 | V117 | 0x13643990446BC7C5F4EA1d2eBF42d5E3e6E7dDAa | 2025-04-01T16:34:29Z | Sara Hussain | signup |
| 7 | V135 | 0x1d9fC2fF8Aa0D2591c20F577152df2f1d9EE0B95 | 2025-04-04T19:23:34Z | John Miller | signup |
| 8 | V104 | 0xE0A4eED259B5900E5e623937436e3d2dB88Ea6eE | 2025-04-06T21:56:03Z | John Miller | signup |
| 9 | V116 | 0x6834C56C1AB533d45CC15AE1A537358a38910D0f | 2025-04-08T23:18:19Z | John Miller | signup |
| 10 | V129 | 0xc5184E7d4F6045f79D5f3cA96A8080d3d24f5003 | 2025-04-10T22:02:52Z | Sara Hussain | signup |
| 11 | V127 | 0x5aCdAeE306043A628A48C473372499B682F754Cc | 2025-04-13T19:53:51Z | John Miller | signup |
| 12 | V124 | 0xFdb4fb8FD1C497b6Bd6488b0E61F2886b4868Be3 | 2025-04-19T17:40:49Z | Sara Hussain | signup |
| 13 | V140 | 0x053Cc9f04e4F0F67fc7Bc03f51BFA05FDaAA7EeF | 2025-04-22T19:11:47Z | Sara Hussain | signup |
| 14 | V103 | 0xA4523f8659479A1A7b50A79A1056a459EB9018EF | 2025-04-23T22:06:44Z | John Miller | signup |
| 15 | V138 | 0x7F72BBb91D282E75ECce99b42AE2Dee847DDeb5B | 2025-04-25T19:40:52Z | Sara Hussain | signup |

… (40 more rows in the original file)

**Table: payout\_requests** (258 rows)

| request\_id | fish\_ticket | landed\_on | buyer | payee\_id | species | pounds | amount\_cents | to\_address | status | requested\_at | approved\_by | approved\_at | tx\_hash | paid\_at | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LP-26-11641 | E7381491 | 2026-11-02 | Chuckanut Cold Storage | V119 | Dungeness crab | 1976 | 1037400 | 0xcC27F88479e5aDa01c9CAb0466403472f9a53859 | paid | 2026-11-02T17:55:38Z | Margaret Friedman | 2026-11-02T18:29:04Z | 0xd0cde2da986c4b62a3bb028274aa9a3052635386ca1f5d9b441681b0ea2eea72 | 2026-11-02T18:29:13Z |   |
| LP-26-11642 | E7381499 | 2026-11-01 | Hale Passage Seafood | V136 | chum salmon | 22968 | 1791504 | 0x6bC86eA7709976a3e33214F68a249777551084b9 | paid | 2026-11-02T17:07:45Z | Margaret Friedman | 2026-11-02T18:30:01Z | 0xa6d7cffba8b2ff037a60d12d6ad6148d08265171cc80f1d67a7b01122867d393 | 2026-11-02T18:30:15Z |   |
| LP-26-11643 | E7381503 | 2026-11-02 | Chuckanut Cold Storage | V139 | Dungeness crab | 1667 | 791825 | 0x8C6A84eea9F91986C6c266DE504D0472Af08845C | paid | 2026-11-02T16:53:53Z | Margaret Friedman | 2026-11-02T18:30:38Z | 0x9b3cb1b4a273869a55b931c14785e2baca3b44152f1a785e70a7e847b3bba031 | 2026-11-02T18:31:01Z |   |
| LP-26-11644 | E7381511 | 2026-11-02 | Whitehorn Shellfish | V145 | Dungeness crab | 980 | 465500 | 0x00c8Ac812037636CCeAd2aB7b7651b37A11c2c1A | paid | 2026-11-02T20:25:04Z | Margaret Friedman | 2026-11-02T21:21:22Z | 0x9df4e7d75282d4348039a4a35670c7c6ecb6b5a1e07334a5dc08109b49b9ea84 | 2026-11-02T21:21:37Z |   |
| LP-26-11645 | E7381516 | 2026-11-01 | Chuckanut Cold Storage | V107 | sablefish | 4635 | 1599075 | 0x2ff904485F03b0c912aF8D0629Fa4ae0a3cD34a7 | paid | 2026-11-02T21:03:23Z | Margaret Friedman | 2026-11-02T21:21:58Z | 0x38116d1da3301203ba9f13bb588c9aaaac85b3e18059cb083b9dabb8df2f5cff | 2026-11-02T21:22:09Z |   |
| LP-26-11647 | E7381532 | 2026-11-01 | Chuckanut Cold Storage | V144 | chum salmon | 29329 | 2287662 | 0x30c3950c4898B6C232E7d18DcaD958B856c4ED95 | paid | 2026-11-02T20:56:07Z | Margaret Friedman | 2026-11-02T21:23:23Z | 0x47269c1b53b1ad979be9f44dd7b556a928f5ac941a07e0e92e43d100bf5304d5 | 2026-11-02T21:23:47Z |   |
| LP-26-11648 | E7381537 | 2026-11-01 | Samish Packing | V118 | chum salmon | 5079 | 431715 | 0x73243E90f2B07355dd7Ebb125C0dD616005ed6fd | paid | 2026-11-02T20:18:51Z | Margaret Friedman | 2026-11-02T21:24:30Z | 0x7245ad74f7213a75e1d0ed24dac4b42cd1a270625ac0346f089137b532065e56 | 2026-11-02T21:24:51Z |   |
| LP-26-11649 | E7381543 | 2026-11-01 | Hale Passage Seafood | V121 | Dungeness crab | 1751 | 875500 | 0x54A4551566b7E77eF42844ea8a859C530e83aB29 | paid | 2026-11-02T19:59:25Z | Margaret Friedman | 2026-11-02T21:25:28Z | 0x7eb765c9427e190dd12de93708fb85c1825a8e740b57c223d45848633327a6b5 | 2026-11-02T21:25:53Z |   |
| LP-26-11650 | E7381555 | 2026-11-01 | Nooksack Fish Buyers | V117 | Dungeness crab | 931 | 442225 | 0x13643990446BC7C5F4EA1d2eBF42d5E3e6E7dDAa | paid | 2026-11-02T21:32:57Z | Margaret Friedman | 2026-11-03T00:02:50Z | 0x7bc8fe129a51e926672d370c49563ab8222fe4bff82b53913091c7976ab9ef81 | 2026-11-03T00:03:01Z |   |
| LP-26-11651 | E7381563 | 2026-11-02 | Whitehorn Shellfish | V128 | chum salmon | 24115 | 1977430 | 0xC5F380A32b57734BE91Fe6A26791Bf7aF119683C | paid | 2026-11-02T22:49:18Z | Margaret Friedman | 2026-11-03T00:03:51Z | 0xcc469f6c9f120fa561e013dd150cee80f998ae098203c06e88f111a8a9e41646 | 2026-11-03T00:04:15Z |   |
| LP-26-11652 | E7381565 | 2026-11-02 | Whitehorn Shellfish | V109 | sea cucumber | 962 | 553150 | 0x399D5922473D0Df9bC600100c2C07e59706A90B0 | paid | 2026-11-02T22:09:24Z | Margaret Friedman | 2026-11-03T00:04:48Z | 0xcfa4ac1445d3981e9fddd14533732097e22902f2ac1e1edeced1c807622b0a7e | 2026-11-03T00:05:01Z |   |
| LP-26-11653 | E7381574 | 2026-11-02 | Hale Passage Seafood | V110 | chum salmon | 7436 | 632060 | 0x42202a46734904aCF528372c1A627FA25A6034D2 | paid | 2026-11-02T23:29:42Z | Margaret Friedman | 2026-11-03T00:06:15Z | 0x2619268a4ede70546ce0eef71fdeb33714472bbd29e782c32b6f00a10dc62fe2 | 2026-11-03T00:06:37Z |   |
| LP-26-11654 | E7381578 | 2026-11-03 | Hale Passage Seafood | V117 | Dungeness crab | 1266 | 569700 | 0x13643990446BC7C5F4EA1d2eBF42d5E3e6E7dDAa | paid | 2026-11-03T18:04:22Z | Margaret Friedman | 2026-11-03T18:21:29Z | 0x97650f5e62f05ad3696c70d447a79793385ec415dc91b0b1ec295331156054b2 | 2026-11-03T18:21:45Z |   |
| LP-26-11655 | E7381585 | 2026-11-03 | Samish Packing | V105 | Dungeness crab | 1193 | 656150 | 0x2f418fe029E62597EF29C7E007C76939E4EDa2A1 | paid | 2026-11-03T18:01:55Z | Margaret Friedman | 2026-11-03T18:22:37Z | 0xf7afb99fa723e6d81f0682678ac62b042c06c0a0cebbc58df4238bbfe50df569 | 2026-11-03T18:22:57Z |   |
| LP-26-11656 | E7381598 | 2026-11-02 | Whitehorn Shellfish | V115 | Dungeness crab | 915 | 503250 | 0x918085677f2e917C2a33d57adfCA8482ef6D940F | paid | 2026-11-03T20:11:24Z | Margaret Friedman | 2026-11-03T21:29:21Z | 0xa1b686b1a446a794c0b8f655730d3df98b89dc84c000a8c83f435a99db79cebd | 2026-11-03T21:29:35Z |   |

… (243 more rows in the original file)

## settings.toml

[Open the file](inputs/settings.toml) · TOML file, 1 KB

```
# payout service, production. Keys are NOT in here, they come from the systemd unit:
#   payout-worker.service   OPERATOR_KEY, SMS_TOKEN
#   (breaker service)       GUARDIAN_KEY, SMS_TOKEN      runs as its own user, can read this folder
#                                                        and write in state_dir

[service]
database = "/srv/payouts/payouts.db"
feed_log = "/srv/payouts/log/feed.jsonl"
state_dir = "/srv/payouts/state"       # both users can write here
poll_seconds = 15
timezone = "America/Los_Angeles"

[vault]
chain_id = 8453                        # Base
address  = "0x2889e5161177c224380B8129215dBe291313B531"
usdc     = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
safe     = "0xa93caa9e2CcF35FD16d68A9D867bE6d032533322"   # owner, 2 of 3
operator = "0xdF6F4DaeEA11F0b3822f21826fEf4B1d052Ba62d"   # since 2026-11-04
guardian = "0xB970eA736cB5A5c26f8f74305fa23053F624C7A4"
treasury = "0x35C64580023ADF2DE79F035003F0245295B47274"   # Friday fee sweep goes here

[rpc]
primary = "https://base-mainnet.rpc.example/v2/payouts"
backup  = "https://base.backup-node.example"

[alerts]
gateway = "https://sms.example/v1/send"
weekday = ["Alan Sanders", "Glenda Little"]
weekend = ["John Miller", "Glenda Little"]      # Sat and Sun
parked  = ["Margaret Friedman"]

[alerts.phones]
"Alan Sanders"      = "+13605550142"
"Glenda Little"     = "+13605550117"
"John Miller"       = "+13605550168"
"Margaret Friedman" = "+13605550125"

[breaker]
# limits and reset names from the Dec 3 rules go here
```

## vaultlib.py

[Open the file](inputs/vaultlib.py) · Python code, 15 KB

```
"""
vaultlib.py - shared bits for the payout service

  settings     load_settings()
  database     open_db() and a few queries
  texts        text_people()
  vault        LiveVault (Base mainnet, needs web3) and FakeVault (recordings, no network)

Money: the database keeps US cents, the chain keeps USDC base units (6 decimals).
$1.00 = 100 cents = 1_000_000 units.  Use cents_to_units / units_to_cents.

Times: everything stored is UTC.  The office is America/Los_Angeles.
"""
from __future__ import annotations

import json
import os
import sqlite3
import tomllib
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

OVERLAP_BLOCKS = 10     # each poll re-reads this many blocks, see LiveVault.poll
PAYOUT_EVENTS = ("PayoutSent",)
ROLE_EVENTS = ("OperatorChanged", "GuardianChanged", "OwnershipTransferred")


class VaultError(Exception):
    """The node or the contract said no, and nothing was broadcast."""


class SendTimeout(Exception):
    """We broadcast it and never heard back.  It may or may not have landed."""

    def __init__(self, tx_hash: str):
        super().__init__(f"no receipt for {tx_hash}")
        self.tx_hash = tx_hash


# ---------------------------------------------------------------- small things

def load_settings(path: str | Path = "settings.toml") -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


def parse_t(s: str | None) -> datetime | None:
    return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def fmt_t(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def cents_to_units(cents: int) -> int:
    return cents * 10_000


def units_to_cents(units: int) -> int:
    return units // 10_000


def ref_to_hex(request_id: str) -> str:
    """Request id -> the bytes32 we pass as ref.  Plain ASCII, zero padded on the right."""
    raw = request_id.encode("ascii")
    if len(raw) > 32:
        raise ValueError(f"request id too long: {request_id}")
    return "0x" + raw.ljust(32, b"\0").hex()


def hex_to_ref(h: str) -> str | None:
    """bytes32 -> request id, or None if it isn't readable ASCII (so it isn't one of ours)."""
    try:
        s = bytes.fromhex(h.removeprefix("0x")).rstrip(b"\0").decode("ascii")
    except (ValueError, UnicodeDecodeError):
        return None
    return s if s and s.isprintable() else None


# ---------------------------------------------------------------- database

def open_db(path: str | Path) -> sqlite3.Connection:
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    return db


def approved_requests(db: sqlite3.Connection) -> list[sqlite3.Row]:
    """Approved and not sent yet, oldest approval first."""
    return db.execute(
        "SELECT * FROM payout_requests WHERE status='approved' ORDER BY approved_at, request_id"
    ).fetchall()


def set_status(db: sqlite3.Connection, request_id: str, status: str, **cols) -> None:
    names = ["status", *cols]
    db.execute(
        f"UPDATE payout_requests SET {', '.join(n + '=?' for n in names)} WHERE request_id=?",
        [status, *cols.values(), request_id],
    )
    db.commit()


# ---------------------------------------------------------------- texts

def text_people(settings: dict, names: list[str], message: str) -> None:
    """Send one SMS to each name.  Raises on failure, so wrap it if you can't afford that.
    The gateway cuts messages off at 320 characters."""
    a = settings["alerts"]
    for name in names:
        body = json.dumps({"to": a["phones"][name], "text": message[:320]}).encode()
        req = urllib.request.Request(
            a["gateway"], data=body,
            headers={"Content-Type": "application/json",
                     "Authorization": "Bearer " + os.environ["SMS_TOKEN"]})
        urllib.request.urlopen(req, timeout=10).read()


# ---------------------------------------------------------------- what a poll looks like

@dataclass(frozen=True)
class Event:
    block: int
    t: datetime             # block time
    tx: str
    log_index: int
    name: str               # PayoutSent, Deposited, OwnerWithdrawal, OperatorChanged, ...
    args: dict              # addresses lower case, amounts int (USDC units), ref as 0x hex


@dataclass(frozen=True)
class Poll:
    t: datetime             # our clock
    ok: bool
    head: int | None = None
    head_t: datetime | None = None
    bal: int | None = None  # USDC.balanceOf(vault), units
    paused: bool | None = None
    events: list[Event] = field(default_factory=list)
    err: str | None = None


def poll_to_dict(p: Poll) -> dict:
    if not p.ok:
        return {"t": fmt_t(p.t), "ok": False, "err": p.err}
    return {
        "t": fmt_t(p.t), "ok": True, "head": p.head, "head_t": fmt_t(p.head_t),
        "bal": str(p.bal), "paused": p.paused,
        "ev": [{"b": e.block, "bt": fmt_t(e.t), "tx": e.tx, "i": e.log_index, "n": e.name,
                "a": {k: str(v) for k, v in e.args.items()}} for e in p.events],
    }


def poll_from_dict(d: dict) -> Poll:
    if not d["ok"]:
        return Poll(t=parse_t(d["t"]), ok=False, err=d.get("err"))
    evs = []
    for e in d["ev"]:
        args = dict(e["a"])
        if "amount" in args:
            args["amount"] = int(args["amount"])
        evs.append(Event(e["b"], parse_t(e["bt"]), e["tx"], e["i"], e["n"], args))
    return Poll(parse_t(d["t"]), True, d["head"], parse_t(d["head_t"]), int(d["bal"]), d["paused"], evs)


def read_feed(path: str | Path):
    """Yield Polls from an exported feed log.

    The service polls every 15 s.  The export leaves out quiet polls (good, nothing in them)
    because a month is 170,000 lines.  It keeps every failed poll, every poll with events in it,
    every poll where the balance looked off, the poll just before any of those, the 10 minutes
    after a failed or off one, and the first poll of each hour.  So a gap between two good lines
    means all was quiet, not that the feed was down.

    The first line is a header and is skipped.
    """
    with open(path, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            if "export" in d:
                continue
            yield poll_from_dict(d)


# ---------------------------------------------------------------- the live vault

ABI = json.loads("""[
 {"type":"function","name":"payout","stateMutability":"nonpayable","outputs":[],
  "inputs":[{"name":"ref","type":"bytes32"},{"name":"to","type":"address"},{"name":"amount","type":"uint256"}]},
 {"type":"function","name":"pause","stateMutability":"nonpayable","inputs":[],"outputs":[]},
 {"type":"function","name":"paused","stateMutability":"view","inputs":[],"outputs":[{"name":"","type":"bool"}]},
 {"type":"event","name":"PayoutSent","anonymous":false,"inputs":[{"name":"ref","type":"bytes32","indexed":true},{"name":"to","type":"address","indexed":true},{"name":"amount","type":"uint256","indexed":false}]},
 {"type":"event","name":"Deposited","anonymous":false,"inputs":[{"name":"from","type":"address","indexed":true},{"name":"buyerRef","type":"bytes32","indexed":true},{"name":"amount","type":"uint256","indexed":false}]},
 {"type":"event","name":"OwnerWithdrawal","anonymous":false,"inputs":[{"name":"to","type":"address","indexed":true},{"name":"amount","type":"uint256","indexed":false}]},
 {"type":"event","name":"OperatorChanged","anonymous":false,"inputs":[{"name":"previous","type":"address","indexed":true},{"name":"current","type":"address","indexed":true}]},
 {"type":"event","name":"GuardianChanged","anonymous":false,"inputs":[{"name":"previous","type":"address","indexed":true},{"name":"current","type":"address","indexed":true}]},
 {"type":"event","name":"OwnershipTransferred","anonymous":false,"inputs":[{"name":"previous","type":"address","indexed":true},{"name":"current","type":"address","indexed":true}]},
 {"type":"event","name":"Paused","anonymous":false,"inputs":[{"name":"by","type":"address","indexed":true}]},
 {"type":"event","name":"Unpaused","anonymous":false,"inputs":[{"name":"by","type":"address","indexed":true}]}
]""")
ERC20_ABI = json.loads("""[{"type":"function","name":"balanceOf","stateMutability":"view",
 "inputs":[{"name":"a","type":"address"}],"outputs":[{"name":"","type":"uint256"}]}]""")


class LiveVault:
    """key_env names the environment variable that holds the private key:
    OPERATOR_KEY for the payout worker, GUARDIAN_KEY for anything that needs pause()."""

    def __init__(self, settings: dict, key_env: str | None = None, rpc: str = "primary"):
        from web3 import Web3
        v = settings["vault"]
        self.w3 = Web3(Web3.HTTPProvider(settings["rpc"][rpc], request_kwargs={"timeout": 8}))
        self.address = Web3.to_checksum_address(v["address"])
        self.vault = self.w3.eth.contract(address=self.address, abi=ABI)
        self.usdc = self.w3.eth.contract(address=Web3.to_checksum_address(v["usdc"]), abi=ERC20_ABI)
        self.chain_id = v["chain_id"]
        self.acct = self.w3.eth.account.from_key(os.environ[key_env]) if key_env else None
        self.last_head: int | None = None

    def poll(self) -> Poll:
        """One look at the chain.  Never raises: a failure comes back as Poll(ok=False).

        Starts OVERLAP_BLOCKS back from the last head in case the node was a little behind,
        so the same event normally turns up in two polls running.  (tx, log_index) is unique.
        Balance and logs are separate calls and our provider spreads them over several nodes,
        so once in a while the balance is one poll behind the events.
        """
        now = datetime.now(timezone.utc)
        try:
            head = self.w3.eth.get_block("latest")
            start = (self.last_head or head.number) - OVERLAP_BLOCKS
            events, times = [], {}
            for log in self.w3.eth.get_logs(
                    {"address": self.address, "fromBlock": start, "toBlock": head.number}):
                for ev in self.vault.events:
                    try:
                        d = ev().process_log(log)
                    except Exception:
                        continue
                    n = d["blockNumber"]
                    if n not in times:
                        times[n] = datetime.fromtimestamp(
                            self.w3.eth.get_block(n).timestamp, timezone.utc)
                    events.append(Event(n, times[n], "0x" + d["transactionHash"].hex().removeprefix("0x"),
                                        d["logIndex"], d["event"], _plain(d["args"])))
                    break
            p = Poll(now, True, head.number, datetime.fromtimestamp(head.timestamp, timezone.utc),
                     self.usdc.functions.balanceOf(self.address).call(block_identifier=head.number),
                     self.vault.functions.paused().call(), events)
            self.last_head = head.number
            return p
        except Exception as e:
            return Poll(now, False, err=f"{type(e).__name__}: {e}"[:200])

    def paused(self) -> bool:
        return self.vault.functions.paused().call()

    def send_payout(self, ref: str, to: str, amount: int) -> str:
        from web3 import Web3
        return self._send(self.vault.functions.payout(ref, Web3.to_checksum_address(to), amount))

    def pause(self, fee_multiplier: float = 1.0) -> str:
        """Needs the guardian key.  Reverts (VaultError) if the vault is already paused."""
        return self._send(self.vault.functions.pause(), fee_multiplier)

    def _send(self, call, fee_multiplier: float = 1.0) -> str:
        from web3.exceptions import TimeExhausted
        try:
            tip = int(self.w3.eth.max_priority_fee * fee_multiplier)
            base = self.w3.eth.get_block("latest").baseFeePerGas
            tx = call.build_transaction({
                "from": self.acct.address, "chainId": self.chain_id,
                "nonce": self.w3.eth.get_transaction_count(self.acct.address),
                "maxPriorityFeePerGas": tip,
                "maxFeePerGas": int(2 * base * fee_multiplier) + tip})
            h = self.w3.eth.send_raw_transaction(self.acct.sign_transaction(tx).raw_transaction)
        except Exception as e:
            raise VaultError(f"{type(e).__name__}: {e}") from e
        tx_hash = "0x" + h.hex().removeprefix("0x")
        try:
            r = self.w3.eth.wait_for_transaction_receipt(h, timeout=20)
        except TimeExhausted as e:
            raise SendTimeout(tx_hash) from e
        except Exception as e:
            raise SendTimeout(tx_hash) from e
        if r.status != 1:
            raise VaultError(f"reverted: {tx_hash}")
        return tx_hash


def _plain(args) -> dict:
    out = {}
    for k, v in dict(args).items():
        if isinstance(v, (bytes, bytearray)):
            v = "0x" + bytes(v).hex()
        elif isinstance(v, str):
            v = v.lower()
        out[k] = v
    return out


# ---------------------------------------------------------------- the fake one

class FakeVault:
    """Plays back recorded polls.  Same methods as LiveVault, no network.

    pause_failures=n   the first n pause() calls raise VaultError
    send_timeouts=n    the first n send_payout() calls go out but raise SendTimeout

    Look at .sent, .pause_calls and .is_paused afterwards.
    """

    def __init__(self, polls: list[Poll], pause_failures: int = 0, send_timeouts: int = 0):
        self._polls = list(polls)
        self._i = 0
        self._pause_failures = pause_failures
        self._send_timeouts = send_timeouts
        self.is_paused = False
        self.pause_calls: list[float] = []              # fee multipliers, in order
        self.sent: list[tuple[str, str, int]] = []      # (ref, to, amount)

    @property
    def done(self) -> bool:
        return self._i >= len(self._polls)

    def poll(self) -> Poll:
        p = self._polls[self._i]        # IndexError past the end, check .done
        self._i += 1
        if p.ok and self.is_paused and not p.paused:
            p = Poll(p.t, p.ok, p.head, p.head_t, p.bal, True, p.events, p.err)
        return p

    def paused(self) -> bool:
        return self.is_paused

    def send_payout(self, ref: str, to: str, amount: int) -> str:
        if self.is_paused:
            raise VaultError("reverted: VaultPaused")
        self.sent.append((ref, to, amount))
        tx = "0x" + f"{len(self.sent):064x}"
        if self._send_timeouts > 0:
            self._send_timeouts -= 1
            raise SendTimeout(tx)
        return tx

    def pause(self, fee_multiplier: float = 1.0) -> str:
        self.pause_calls.append(fee_multiplier)
        if self._pause_failures > 0:
            self._pause_failures -= 1
            raise VaultError("replacement transaction underpriced")
        if self.is_paused:
            raise VaultError("reverted: VaultPaused")
        self.is_paused = True
        return "0x" + "fa" * 32
```
