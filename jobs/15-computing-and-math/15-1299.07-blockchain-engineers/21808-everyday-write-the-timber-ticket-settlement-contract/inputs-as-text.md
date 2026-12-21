# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## INetworkContracts.sol

[Open the file](inputs/INetworkContracts.sol) · SOL file, 2 KB

```
// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

// Interfaces to the two contracts already live on UAT. Addresses are in network_uat.json.

/// @title Member Registry (Schedule A)
interface IMemberRegistry {
    enum Kind {
        None,
        Mill,
        Landowner,
        Logger,
        Forester,
        Operator
    }

    /// @notice Member whose current main address is `account`, or 0 if there is none.
    /// @dev A retired main address returns 0. Scale keys also return 0.
    function memberOf(address account) external view returns (uint32 memberNo);

    /// @notice Current main address of a member, or address(0) if the number is unknown.
    function mainAddressOf(uint32 memberNo) external view returns (address);

    /// @notice Kind.None if the number is unknown.
    function kindOf(uint32 memberNo) external view returns (Kind);

    /// @notice False if the member is suspended or the number is unknown.
    function isActive(uint32 memberNo) external view returns (bool);

    /// @notice True if `key` is the current scale key of mill `millNo`.
    function isScaleKey(uint32 millNo, address key) external view returns (bool);
}

/// @title Settlement dollar (CTSD)
/// @dev Standard ERC-20. 6 decimals: one cent is 10_000 units. No transfer fee.
///      Reverts on failure and also returns true on success.
interface ISettlementDollar {
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function decimals() external view returns (uint8);
    function balanceOf(address account) external view returns (uint256);
    function allowance(address owner, address spender) external view returns (uint256);
    function approve(address spender, uint256 value) external returns (bool);
    function transfer(address to, uint256 value) external returns (bool);
    function transferFrom(address from, address to, uint256 value) external returns (bool);
}
```

## ITicketSettlement.sol

[Open the file](inputs/ITicketSettlement.sol) · SOL file, 3 KB

```
// SPDX-License-Identifier: UNLICENSED
pragma solidity 0.8.24;

/// @title What the scale-house gateway and the member portal already call and listen for
/// @notice Agreed with L. Davis, 2 October 2026. TicketSettlement must implement this as it
///         stands. Everything else on the contract (agreements, disputes, voids, deposits,
///         credits, reads) has no caller yet and is for the implementer to lay out.
/// @dev Amounts are in settlement dollar units (6 decimals). Weights are in pounds.
interface ITicketSettlement {
    enum TicketStatus {
        None, // never recorded
        Recorded, // in review, or past review and waiting to be settled
        Disputed, // at least one dispute standing
        Settled,
        Void
    }

    /// Product codes: 1 PPW, 2 PCNS, 3 PST, 4 HPW, 5 HST.
    struct TicketInput {
        bytes32 agreementNo; // ASCII, left-aligned, e.g. "26-0388"
        bytes32 ticketNo; // ASCII, left-aligned, exactly as printed, leading zeros kept
        uint8 product;
        uint32 grossLb;
        uint32 tareLb;
        uint32 deductLb;
        uint64 scaledAt; // Unix seconds
        bytes32 imageHash; // SHA-256 of the scanned ticket
        bytes32 replaces; // ticketNo of the void ticket this one replaces, else 0
    }

    event TicketRecorded(
        bytes32 indexed ticketKey,
        bytes32 indexed agreementNo,
        uint32 indexed millNo,
        bytes32 ticketNo,
        uint256 charge,
        uint64 reviewEndsAt,
        bytes32 imageHash,
        bytes32 replaces
    );
    event TicketDisputed(bytes32 indexed ticketKey, uint32 indexed memberNo, uint8 reason);
    event DisputeWithdrawn(bytes32 indexed ticketKey, uint32 indexed memberNo);
    event TicketVoided(bytes32 indexed ticketKey, uint8 reason);
    event TicketSettled(
        bytes32 indexed ticketKey,
        bytes32 indexed agreementNo,
        uint256 toLandowner,
        uint256 toLogger,
        uint256 toForester
    );

    /// @notice Called by the gateway with the mill's scale key. The mill is the agreement's mill.
    function recordTicket(TicketInput calldata ticket) external returns (bytes32 ticketKey);

    /// @notice Called by the portal's nightly job, up to 100 keys at a time.
    /// @return settledCount how many of the keys were settled by this call
    function settle(bytes32[] calldata ticketKeys) external returns (uint256 settledCount);

    /// @notice keccak256(abi.encode(millNo, ticketNo))
    function ticketKeyOf(uint32 millNo, bytes32 ticketNo) external pure returns (bytes32);

    function statusOf(bytes32 ticketKey) external view returns (TicketStatus);
}
```

## Schedule\_C\_scale\_ticket\_settlement.docx

[Open the file](inputs/Schedule_C_scale_ticket_settlement.docx) · Word document, 39 KB

**CAUSEWAY TIMBER SETTLEMENT, LLC**

#### Network Rules, Schedule C: Settlement of Scale Tickets

Version 1.0. Adopted by the Members’ Committee on 9 September 2026. Takes effect for each Mill on the day its first ticket is recorded on the ledger. Until then the paper procedure in Schedule B continues.

##### C1. Parties

C1.1 Members are known by their member number in the Member Registry. The Registry, under Schedule A, holds each Member’s current main address and the scale key of each Mill. A Member that changes its main address keeps its number, its agreements and its money.

C1.2 Suspension in the Registry stops a Member from being named in or accepting a new agreement and, if it is a Mill, from recording tickets. It has no other effect. A suspended Member may still dispute, void, withdraw a dispute and take out its money, and tickets already recorded settle in the usual way.

##### C2. Tract agreements

C2.1 The Operator opens an agreement on the ledger. It names one Mill, one Landowner, one Logger and, if there is one, a consulting Forester, and it sets the Forester’s fee as a percentage of stumpage (no more than 15%, and nil where there is no Forester). For each product covered it sets a stumpage rate and a cut-and-haul rate in dollars and cents per short ton.

C2.2 No ticket may be recorded until the Mill, the Landowner and the Logger have each accepted the agreement from their own main address.

C2.3 The terms of an agreement cannot be changed once it is opened. A change of price or party is made by closing the agreement and opening another under a new number. Agreement numbers are never reused.

C2.4 The Operator may close an agreement at any time. A closed agreement takes no further tickets, other than a replacement under C4.4 for a ticket voided on that same agreement. Tickets already recorded run their course.

##### C3. Recording

C3.1 The Mill records each load with its scale key, giving the ticket number printed by the scale house, the agreement, the product, the gross, tare and deduction weights in pounds, the time scaled and the SHA-256 digest of the scanned ticket. The scale key has no other power.

C3.2 Net weight is gross less tare less deduction and must be more than zero. The product must be one the agreement covers.

C3.3 A Mill may use a ticket number once only, across all of its agreements.

C3.4 Recording does not depend on the Mill’s deposit. The charge for the load is committed against the deposit from the moment of recording until the ticket is settled or voided.

##### C4. Review, dispute and correction

C4.1 Each ticket is open to review for 72 hours from the time it is recorded on the ledger. Until the 72 hours have passed the Landowner, the Logger or the Forester on the agreement may dispute it, giving a reason code: 1 weight, 2 product or grade, 3 wrong agreement, 4 duplicate, 5 other.

C4.2 A disputed ticket does not settle. More than one party may dispute the same ticket, and it is held until each has withdrawn. Withdrawal does not restart the 72 hours.

C4.3 The Mill may void a ticket from its main address at any time before it is settled, disputed or not, giving a reason code from the same list. The void ticket stays on the ledger with its original particulars.

C4.4 A void ticket may be replaced once, by a new ticket on the same agreement with its own number that cites the one it replaces. The replacement has its own 72 hours.

C4.5 A settled ticket is final. Any later difference is dealt with between the parties under Schedule F.

##### C5. Deposits and settlement

C5.1 A Mill pays in settlement dollars from its main address to its deposit, and may take back whatever part of the deposit exceeds its committed charges.

C5.2 Once its 72 hours have passed, a ticket that is neither disputed nor void may be settled at the request of anyone. Settlement may be requested for many tickets at once. A ticket that cannot be settled, for whatever reason, is passed over and does not hold up the rest.

C5.3 A ticket is settled in full from the Mill’s deposit or not at all. If the deposit is short, the ticket waits.

C5.4 On settlement the Landowner, Logger and Forester are each credited with the amounts in C6. Each Member draws its credit, in whole or in part, from its own main address and to that address, when it chooses.

##### C6. Amounts

C6.1 Stumpage is net pounds times the stumpage rate, divided by 2,000. Cut-and-haul is net pounds times the cut-and-haul rate, divided by 2,000. Each is worked out ticket by ticket and rounded to the nearest cent, half a cent going up. The Mill’s charge is the sum of the two rounded amounts.

C6.2 The Forester’s fee is the stated percentage of the rounded stumpage, rounded in the same way. It comes out of the stumpage: the Landowner receives stumpage less the fee. The Logger receives the cut-and-haul. The three credits therefore always equal the Mill’s charge.

Example. Net 52,340 lb of pine chip-n-saw at \$16.40 stumpage and \$22.75 cut-and-haul, Forester at 8%:

| Mill’s charge | Stumpage | Forester | Landowner | Logger   |
|---------------|----------|----------|-----------|----------|
| \$1,024.56    | \$429.19 | \$34.34  | \$394.85  | \$595.37 |

##### C7. Permanence

C7.1 Nothing recorded on the ledger under this Schedule may be altered or removed by anyone, the Operator included.

C7.2 The Operator’s powers are to open and to close agreements. It cannot record, void or settle out of turn, cannot move or hold back a Member’s money, and cannot change how this Schedule is carried out on a ledger already in use. A revised Schedule is carried out by a new contract, and the old one runs until its last ticket is settled or void and its last credit drawn.

C7.3 Any Member, with nothing more than read access to the network, must be able to follow each agreement, ticket, dispute, deposit and payment from start to finish.

For the Members’ Committee: Wanda Arnold, Chair  
For the Operator: Joyce Carr, President

## agreement\_register.xlsx

[Open the file](inputs/agreement_register.xlsx) · Excel workbook, 9 KB

**Sheet: Members**

| Network members, UAT registry, as of 12 October 2026 |   |   |   |   |
|---|---|---|---|---|
| Member no. | Member | Kind | Main address | Scale key |
| 1000 | Causeway Timber Settlement, LLC | Operator | 0x6798B1DbC8EfDa847DE46b30B25c14A7989807cd |   |
| 1104 | Bayou Canot Fiber, LLC | Mill | 0x390fb890679C9c18A5c3cDa1712687afE3dBC991 | 0xD0cB1A4d13C92F870E9efB485Fd7F1810C87E149 |
| 1109 | Escatawpa Lumber Company | Mill | 0xae2BB0BE5A418175f13ec6D87310fA35EB929b70 | 0xbBf589a34FFf536bfDfEB1F3Ae8d52f41581F0Fa |
| 2031 | Chastang Bluff Timberlands, LLC | Landowner | 0xfF1C9B865D6B08c6f37F359d96EdE831b4fAf778 |   |
| 2044 | St. Elmo Tree Farm, LP | Landowner | 0x2faEC77AE6a9413Acd100689840b7f98326f5Dfc |   |
| 2052 | Perdido Ridge Land Holdings, LLC | Landowner | 0x17CD0E6693bcfFF2D04B4cdC81243C77900d4896 |   |
| 3007 | Halls Fork Logging, Inc. | Logger | 0x35BEfa9CA4523Df8AbDE1F96dFAE13e433105464 |   |
| 3015 | Three Rivers Timber Harvesting, LLC | Logger | 0x9f09DE7997B075f5E4CA77f1A6F1ababfe7C9744 |   |
| 4002 | Stockton Forestry Consultants | Forester | 0x0a6Fa33a27E249dE51e4Eda5283F21098480C65D |   |
| 4006 | Longleaf Resource Management, Inc. | Forester | 0xd807bBfa62df1E7Dcc68CDDAf41a225DE0392F60 |   |

**Sheet: Agreements**

| Tract agreements (times are Central) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Agreement no. | Mill | Landowner | Logger | Forester | Forester fee % | Opened | Accepted by mill | Accepted by landowner | Accepted by logger | Closed | Remarks |
| 26-0351 | 1104 | 2052 | 3007 |   |   | 2026-06-22 09:14 | 2026-06-22 10:02 | 2026-06-23 16:40 | 2026-06-22 18:25 | 2026-08-28 17:00 | Tract cut out |
| 26-0388 | 1104 | 2031 | 3007 | 4002 | 8 | 2026-08-31 08:50 | 2026-08-31 09:31 | 2026-09-01 11:17 | 2026-08-31 17:48 |   |   |
| 26-0389 | 1109 | 2031 | 3007 | 4002 | 8 | 2026-08-31 08:54 | 2026-08-31 14:20 | 2026-09-01 11:19 | 2026-08-31 17:50 |   |   |
| 26-0417 | 1109 | 2044 | 3015 | 4006 | 10 | 2026-09-14 13:05 | 2026-09-14 15:22 | 2026-09-15 08:36 | 2026-09-14 19:11 | 2026-09-30 18:30 | Closed for price change; see 26-0417B |
| 26-0417B | 1109 | 2044 | 3015 | 4006 | 10 | 2026-09-30 13:40 | 2026-09-30 14:55 | 2026-09-30 16:08 | 2026-09-30 18:02 |   | Replaces 26-0417 from 1 Oct |
| 26-0421 | 1104 | 2052 | 3015 |   |   | 2026-09-21 10:30 | 2026-09-21 11:12 | 2026-09-21 20:45 | 2026-09-22 06:15 |   | No consulting forester |

**Sheet: Rates**

| Rates by agreement and product, per short ton |   |   |   |   |   |
|---|---|---|---|---|---|
| Agreement no. | Product | Code | Description | Stumpage \$/ton | Cut-and-haul \$/ton |
| 26-0351 | PPW | 1 | Pine pulpwood | 5.6 | 22.4 |
| 26-0388 | PPW | 1 | Pine pulpwood | 6.25 | 21.5 |
| 26-0388 | HPW | 4 | Hardwood pulpwood | 8.1 | 22.25 |
| 26-0389 | PCNS | 2 | Pine chip-n-saw | 16.4 | 22.75 |
| 26-0389 | PST | 3 | Pine sawtimber | 25.85 | 22.75 |
| 26-0417 | PCNS | 2 | Pine chip-n-saw | 15.75 | 24.1 |
| 26-0417 | PST | 3 | Pine sawtimber | 24.6 | 24.1 |
| 26-0417B | PCNS | 2 | Pine chip-n-saw | 16.25 | 24.1 |
| 26-0417B | PST | 3 | Pine sawtimber | 24.95 | 24.1 |
| 26-0421 | PPW | 1 | Pine pulpwood | 5.8 | 23.15 |
| 26-0421 | HPW | 4 | Hardwood pulpwood | 7.45 | 23.15 |

## contracts\_repo\_README.md

[Open the file](inputs/contracts_repo_README.md) · text, 3 KB

# cts-contracts

Solidity contracts for the Causeway settlement network. Maintained by Engineering.
Last edited by D. Henderson, 12 October 2026.

## Layout

```
src/                  contracts
src/interfaces/       INetworkContracts.sol, ITicketSettlement.sol
test/                 Foundry tests, one file per contract, <Contract>.t.sol
test/fixtures/        data read by tests
script/               Foundry scripts
config/               network_<env>.json
deployments/<env>/    one JSON file per deployed contract, written by the script
lib/forge-std/        v1.9.3
```

## Toolchain (foundry.toml)

```toml
[profile.default]
src = "src"
test = "test"
script = "script"
libs = ["lib"]
solc_version = "0.8.24"
evm_version = "london"
optimizer = true
optimizer_runs = 200
via_ir = true
fs_permissions = [
  { access = "read", path = "./config" },
  { access = "read", path = "./test/fixtures" },
  { access = "read-write", path = "./deployments" }
]
```

## House rules

1. Contracts in `src/` import only from `src/interfaces/`. Member mills have their own people
   read and compile what we deploy, and they do it with bare solc and no package manager. If you
   need a small guard or helper, write it in the file. `forge-std` is for tests and scripts only.
2. Pin the pragma to 0.8.24. The network runs London rules, so no PUSH0 and no transient storage.
3. Custom errors, not revert strings. NatSpec on every external function, event and error, citing
   the rule it carries out where there is one (`C4.2`).
4. Every change of state emits an event.
5. Money is held in settlement dollar units (`uint256`). Do not store cents and units side by side.
6. `forge fmt` and `forge build` must be clean, with no compiler warnings.
7. Tests cover each rule both ways: what it allows and what it refuses. Where money is held there is
   also an invariant or fuzz test that the contract's token balance covers everything it owes.

## Deployment scripts

- Read addresses from `config/network_<env>.json`. Nothing is typed into the script.
- Stop if `block.chainid` is not the one in the config, or if a configured contract has no code.
- No private keys in scripts, arguments or environment files. Network Operations signs from the
  keystore account named in the config (`--account uat-deployer`).
- After deploying, read the wiring back from the contract and stop if it differs from the config.
- Write `deployments/<env>/<Contract>.json`: address, chain ID, block number, constructor
  arguments, and the keccak256 of the runtime code so that members can check it against their own
  build.
- Put the command to run in a comment at the top. The network is free of gas, so it needs
  `--legacy --with-gas-price 0`.

## network\_uat.json

[Open the file](inputs/network_uat.json) · JSON data, 1 KB

```
{
  "network": "cts-uat",
  "chainId": 36640,
  "client": "Hyperledger Besu 24.9.1",
  "consensus": "QBFT",
  "validators": 5,
  "blockPeriodSeconds": 2,
  "evmVersion": "london",
  "gasPriceWei": 0,
  "blockGasLimit": 30000000,
  "rpcUrl": "https://rpc.uat.causewaytimbersettlement.com",
  "contracts": {
    "MemberRegistry": "0x2EdD06498dc6aBa8f46955fD4B3Ab3B72d7b60E8",
    "SettlementDollar": "0x1405347cDF6B3dF9642a14Addf8447ED9c33129d"
  },
  "operator": {
    "memberNo": 1000,
    "mainAddress": "0x6798B1DbC8EfDa847DE46b30B25c14A7989807cd",
    "type": "2-of-3 multisig contract"
  },
  "deployer": {
    "address": "0xb36792a9a7fabb5bA069441D1865bE9dF68a26E1",
    "keystoreAccount": "uat-deployer",
    "note": "No member number and no role on the network. Pays for nothing and owns nothing after deployment."
  }
}
```

## week40\_actions.csv

[Open the file](inputs/week40_actions.csv) · CSV table, 1 KB

| at | member\_no | action | mill\_no | ticket\_no | reason\_code | amount\_usd | remarks |
|---|---|---|---|---|---|---|---|
| 2026-09-28T05:40:00-05:00 | 1104 | DEPOSIT |   |   |   | 20000.00 | Opening deposit |
| 2026-09-28T05:52:00-05:00 | 1109 | DEPOSIT |   |   |   | 30000.00 | Opening deposit |
| 2026-09-30T06:52:40-05:00 | 3015 | DISPUTE | 1104 | BCF-118230 | 1 |   | Tare keyed 2,000 lb heavy |
| 2026-10-01T09:15:08-05:00 | 1104 | VOID | 1104 | BCF-118230 | 1 |   | Agreed with logger |
| 2026-10-01T13:10:00-05:00 | 1104 | DEPOSIT |   |   |   | 7500.00 | Top-up |
| 2026-10-01T14:20:05-05:00 | 4002 | DISPUTE | 1109 | 0094181 | 1 |   | Deduction queried |
| 2026-10-01T17:05:26-05:00 | 1109 | VOID | 1109 | 0094198 | 4 |   | Same load as 0094189 |
| 2026-10-02T08:25:00-05:00 | 1109 | DEPOSIT |   |   |   | 7500.00 | Top-up |
| 2026-10-02T10:04:51-05:00 | 2044 | DISPUTE | 1109 | 0094173 | 2 |   | Load was sawtimber |
| 2026-10-03T08:11:30-05:00 | 2031 | DISPUTE | 1109 | 0094214 | 2 |   | Grade |
| 2026-10-03T09:47:02-05:00 | 4002 | DISPUTE | 1109 | 0094214 | 2 |   | Grade |
| 2026-10-04T17:36:00-05:00 | 3007 | DISPUTE | 1104 | BCF-118287 | 3 |   | Says load came off 26-0421 |
| 2026-10-05T09:02:47-05:00 | 4002 | WITHDRAW\_DISPUTE | 1109 | 0094181 |   |   | Mill supplied cull photo |
| 2026-10-05T11:32:20-05:00 | 1109 | VOID | 1109 | 0094173 | 2 |   | Regraded at yard |
| 2026-10-06T15:30:18-05:00 | 2031 | WITHDRAW\_DISPUTE | 1109 | 0094214 |   |   |   |

## week40\_tickets.csv

[Open the file](inputs/week40_tickets.csv) · CSV table, 11 KB

| recorded\_at | scaled\_at | mill\_no | ticket\_no | agreement\_no | product | truck | gross\_lb | tare\_lb | deduct\_lb | image\_sha256 | replaces\_ticket\_no | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-28T07:44:51-05:00 | 2026-09-28T07:38:00-05:00 | 1104 | BCF-118204 | 26-0421 | PPW | TR-11 | 81620 | 27560 | 0 | 0x67177c03d4ffd828e00cb7c9bb646c0dad4202b60472baeecf8c1d5ab8d9a1ca |   |   |
| 2026-09-28T10:03:32-05:00 | 2026-09-28T09:58:00-05:00 | 1109 | 0094130 | 26-0417 | PCNS | TR-15 | 81840 | 27320 | 0 | 0x68ca7e638f12834f11c8dfe7f79a0f47a60fc131d454a6b78be762e40f6104d7 |   |   |
| 2026-09-28T10:17:08-05:00 | 2026-09-28T10:15:00-05:00 | 1104 | BCF-118208 | 26-0421 | PPW | TR-21 | 84460 | 27800 | 200 | 0x1b792e31e14d03ee633f738cdb6dcb8ffcbc8ef18bafcb5269793d85e742127e |   |   |
| 2026-09-28T11:02:48-05:00 | 2026-09-28T10:58:00-05:00 | 1109 | 0094134 | 26-0389 | PCNS | HF-01 | 81360 | 27220 | 0 | 0xa5e85b354f8e48e94a54d893274321bc9f30248869fcd468460d9894945181fb |   |   |
| 2026-09-28T11:08:48-05:00 | 2026-09-28T11:02:00-05:00 | 1109 | 0094137 | 26-0417 | PCNS | TR-12 | 82320 | 30220 | 300 | 0xd77d819f6afacaa7f6b0ae5e52dffbb583f172481e991e526b227a8edde35f76 |   |   |
| 2026-09-28T11:16:58-05:00 | 2026-09-28T11:14:00-05:00 | 1104 | BCF-118211 | 26-0388 | HPW | HF-08 | 85640 | 30960 | 200 | 0x1c0b875d88ee5751cc8055fc8301b7b89dbd1914becb14db00f13dc0de17ab3a |   |   |
| 2026-09-28T11:43:46-05:00 | 2026-09-28T11:41:00-05:00 | 1109 | 0094143 | 26-0389 | PCNS | HF-10 | 81140 | 30420 | 500 | 0x51ce3ca6abba5ccd1d2b8fc7a8049a233e8f6e548e198c4e20648a959e07bb2b |   |   |
| 2026-09-28T13:06:54-05:00 | 2026-09-28T13:04:00-05:00 | 1109 | 0094144 | 26-0389 | PST | HF-05 | 81600 | 28600 | 500 | 0xdf99ddbeb08348e2912cdaea3ddac1be0272e3cb0a82100af4fb8e938928e7cb |   |   |
| 2026-09-28T13:29:18-05:00 | 2026-09-28T13:23:00-05:00 | 1104 | BCF-118216 | 26-0388 | HPW | HF-04 | 82520 | 30440 | 760 | 0x762895612af2be3dac881e640ba774038acef23ba09be0e1911d2c3dd3ffff18 |   |   |
| 2026-09-28T15:23:32-05:00 | 2026-09-28T15:17:00-05:00 | 1109 | 0094146 | 26-0417 | PCNS | TR-12 | 86480 | 30600 | 0 | 0x01aa3ba03afa12785e58f82888f06f5a44340b31552792b8b89c88d04a0f72c5 |   |   |
| 2026-09-28T15:46:08-05:00 | 2026-09-28T15:40:00-05:00 | 1104 | BCF-118219 | 26-0421 | PPW | TR-14 | 83240 | 27560 | 0 | 0x4df6442cad3b55857dae39f7752654dbe8a8a11a82e1c756cf9a8fb8aa8316f2 |   |   |
| 2026-09-28T15:54:47-05:00 | 2026-09-28T15:52:00-05:00 | 1104 | BCF-118222 | 26-0388 | HPW | HF-05 | 86680 | 28520 | 0 | 0xdc38171c148d67fbf8c4c90f3a5ff4a24d75195562a8da0fc2ed1464f6a48f48 |   |   |
| 2026-09-29T06:28:07-05:00 | 2026-09-29T06:22:00-05:00 | 1109 | 0094150 | 26-0389 | PST | HF-07 | 85900 | 28340 | 300 | 0xe6a35e43e51575aa100d14da3919eb0ebfd49416a553041f43bb8287e5bd1530 |   |   |
| 2026-09-29T08:51:05-05:00 | 2026-09-29T08:48:00-05:00 | 1104 | BCF-118227 | 26-0388 | HPW | HF-02 | 83920 | 31460 | 0 | 0x68acee37a15cd1356b55498920f42d4c2535e6452e428a4375b486031f36816a |   |   |
| 2026-09-29T09:57:36-05:00 | 2026-09-29T09:54:00-05:00 | 1104 | BCF-118230 | 26-0421 | PPW | TR-11 | 86760 | 29620 | 0 | 0xa6f04fd05e40536d0ee54f386a822da83adc1fe863ccd4acfff2849bcfbf8563 |   |   |
| 2026-09-29T10:48:18-05:00 | 2026-09-29T10:43:00-05:00 | 1104 | BCF-118236 | 26-0388 | HPW | HF-07 | 83140 | 28380 | 760 | 0x611b1df7d0fe8749b7aa7e0ce4934b39bada9b3bfd7ecaab09b8048b5c3ccf44 |   |   |
| 2026-09-29T11:21:58-05:00 | 2026-09-29T11:19:00-05:00 | 1109 | 0094156 | 26-0417 | PST | TR-21 | 84400 | 27660 | 0 | 0x3cb426a6326b9f3420fc4c7ac66f373bedd188ca3ace1080813f23241cd61bda |   |   |
| 2026-09-29T11:47:00-05:00 | 2026-09-29T11:41:00-05:00 | 1109 | 0094157 | 26-0389 | PCNS | HF-05 | 81820 | 28860 | 0 | 0x8deccf7fc01fe14fa4240b2f3ab58cce6a61bcd73cdcc345ef6297dab8ed8d67 |   |   |
| 2026-09-29T11:52:38-05:00 | 2026-09-29T11:49:00-05:00 | 1109 | 0094160 | 26-0417 | PCNS | TR-14 | 82340 | 27920 | 300 | 0x0e026647e680663ac9e734700af19c64dc1b20d75b9c7d6223ee325afcce462d |   |   |
| 2026-09-29T12:42:28-05:00 | 2026-09-29T12:36:00-05:00 | 1104 | BCF-118241 | 26-0421 | PPW | TR-18 | 84500 | 28480 | 500 | 0x8b97fac53bf29f025919cb9af41a08412b05604348c03b281fe6cf55f44cc74a |   |   |
| 2026-09-29T13:07:31-05:00 | 2026-09-29T13:03:00-05:00 | 1109 | 0094164 | 26-0389 | PST | HF-08 | 82800 | 31040 | 0 | 0x876a4351ab317c230da28dd425cc74625f82a176e952ef0a72a50a534723c8f9 |   |   |
| 2026-09-29T13:45:43-05:00 | 2026-09-29T13:43:00-05:00 | 1109 | 0094168 | 26-0417 | PCNS | TR-21 | 84120 | 27700 | 0 | 0x8e6683b86ee9e706592f5c571c919bff5b50f081081504b45b379f2eba74c230 |   |   |
| 2026-09-29T14:25:19-05:00 | 2026-09-29T14:22:00-05:00 | 1104 | BCF-118242 | 26-0421 | PPW | TR-14 | 83760 | 27540 | 0 | 0xa4f314a227046488c909bfbe0f4eaa864a0cf544001e8ea8d915f0270fa3a18e |   |   |
| 2026-09-29T15:59:53-05:00 | 2026-09-29T15:55:00-05:00 | 1104 | BCF-118243 | 26-0388 | PPW | HF-07 | 83880 | 28480 | 0 | 0x2034c058134824bfc61d39812b88eeb5f12337a7725fcd0287a1b9c29d46fb65 |   |   |
| 2026-09-30T07:04:48-05:00 | 2026-09-30T06:58:00-05:00 | 1109 | 0094173 | 26-0417 | PCNS | TR-15 | 79940 | 27060 | 300 | 0xe9b25b3e26a60fe55d712ec5c425aa78d6ce85b8ff4ff44bab0d2fc5e93d10e9 |   |   |
| 2026-09-30T07:55:09-05:00 | 2026-09-30T07:51:00-05:00 | 1109 | 0094175 | 26-0417 | PCNS | TR-11 | 81560 | 27560 | 760 | 0x33dba004a587af6b3c0a582a10f604961846c81a2f2d63c9f66ffe19e6161320 |   |   |
| 2026-09-30T08:35:41-05:00 | 2026-09-30T08:30:00-05:00 | 1104 | BCF-118247 | 26-0421 | PPW | TR-14 | 81460 | 27580 | 0 | 0xcfa955ff1c0ea8680d6b8cff99362a514c8488eb3a1ff9add379eedb68ed89b8 |   |   |
| 2026-09-30T08:39:11-05:00 | 2026-09-30T08:35:00-05:00 | 1104 | BCF-118251 | 26-0388 | HPW | HF-05 | 83140 | 28620 | 200 | 0x9f8dd201e112632636ba4fffea3943330f3bc97fd4d04d0e016248db1d212195 |   |   |
| 2026-09-30T10:27:09-05:00 | 2026-09-30T10:25:00-05:00 | 1109 | 0094178 | 26-0417 | PST | TR-18 | 83280 | 28380 | 0 | 0xfbb94a64eeb89c5dee552e052820a729c78ed55a673797e232d59407a990636d |   |   |
| 2026-09-30T10:57:05-05:00 | 2026-09-30T10:52:00-05:00 | 1109 | 0094181 | 26-0389 | PCNS | HF-08 | 83080 | 30880 | 300 | 0xf3828b6252ac2d6296f79c26e11898de63e11183075b60aa825ca576c8db665d |   |   |
| 2026-09-30T11:46:18-05:00 | 2026-09-30T11:41:00-05:00 | 1109 | 0094183 | 26-0389 | PST | HF-07 | 86020 | 28620 | 400 | 0x0412448acbc7702cb19db358f757e2faf5c4a5080b97c94794ebc0e195b10215 |   |   |
| 2026-09-30T12:18:52-05:00 | 2026-09-30T12:16:00-05:00 | 1104 | BCF-118256 | 26-0388 | HPW | HF-10 | 81520 | 30780 | 400 | 0xf46b519863a0ce17f89ce86ad15de94e8dc7406990da92609f83eb044dc99f6c |   |   |
| 2026-09-30T13:50:15-05:00 | 2026-09-30T13:44:00-05:00 | 1104 | BCF-118257 | 26-0388 | PPW | HF-05 | 83400 | 28800 | 200 | 0x480f1d66a2b965e444eb52222490526ac17f20368d97cf87e8be9510cd149377 |   |   |
| 2026-09-30T14:09:39-05:00 | 2026-09-30T14:06:00-05:00 | 1104 | BCF-118263 | 26-0421 | PPW | TR-15 | 83340 | 27460 | 0 | 0x7646c772f79192b9b7c821524684c8e10c667d0a1e61a981b463144ef3e3cfa5 |   |   |
| 2026-10-01T07:35:11-05:00 | 2026-10-01T07:31:00-05:00 | 1109 | 0094189 | 26-0417B | PST | TR-15 | 82460 | 27480 | 0 | 0x225d92edf2e4dbba8554ca59d8a246589c1890dc7ccdb90a5e3131bb7e5e2b35 |   |   |
| 2026-10-01T07:38:30-05:00 | 2026-10-01T07:31:00-05:00 | 1109 | 0094198 | 26-0417B | PST | TR-15 | 82460 | 27480 | 0 | 0xf1d7aa3e50b6d159b2898290d000fd613f697b7a4c6ae2831c6e8bf8f28389ef |   |   |
| 2026-10-01T08:36:16-05:00 | 2026-10-01T08:34:00-05:00 | 1104 | BCF-118264 | 26-0388 | PPW | HF-10 | 83400 | 30360 | 0 | 0x4c5fe7b3264c96869001279f4f25ef9c18181a25426520b9711865a8e72dd241 |   |   |
| 2026-10-01T09:21:33-05:00 | 2026-09-29T09:54:00-05:00 | 1104 | BCF-118230-R1 | 26-0421 | PPW | TR-11 | 86760 | 27620 | 0 | 0x196286ff334f0f7fb8d9a09b6b42ece80606a1c88234036b1059b2b6d0b471d8 | BCF-118230 | Tare corrected |
| 2026-10-01T09:44:14-05:00 | 2026-10-01T09:38:00-05:00 | 1104 | BCF-118267 | 26-0388 | PPW | HF-04 | 79920 | 30380 | 0 | 0x02ac555182f4712382789b5e391537e54e06c6145bddd804846c61e93d73118e |   |   |
| 2026-10-01T10:06:06-05:00 | 2026-10-01T10:03:00-05:00 | 1109 | 0094192 | 26-0389 | PCNS | HF-05 | 80260 | 28820 | 760 | 0xc886c308897cb03e75e7b35c47f609decbfa96a442a8336c1ab7a0f09e0eeea4 |   |   |
| 2026-10-01T10:34:00-05:00 | 2026-10-01T10:28:00-05:00 | 1109 | 0094193 | 26-0417B | PST | TR-22 | 84960 | 29020 | 0 | 0x920cf8a07821aa7fa48450514f3cb83b97b30b4be83e78535226141998fbe734 |   |   |
| 2026-10-01T11:02:10-05:00 | 2026-10-01T10:58:00-05:00 | 1109 | 0094197 | 26-0417B | PST | TR-12 | 81020 | 30340 | 0 | 0x36072152ecf3f14388e6169f7a9c7a95caf93cc7b181bfd04f5cba5315e10ecb |   |   |
| 2026-10-01T11:18:31-05:00 | 2026-10-01T11:12:00-05:00 | 1104 | BCF-118271 | 26-0421 | PPW | TR-21 | 83480 | 28000 | 400 | 0xa6d3e678941bf36194e09277fd94c6c083f556a61e5fc2f1a86cf5ac718c73aa |   |   |
| 2026-10-01T11:51:06-05:00 | 2026-10-01T11:49:00-05:00 | 1104 | BCF-118273 | 26-0421 | HPW | TR-18 | 86100 | 28460 | 0 | 0x0ad3c2eeb2eeb57ac0579f0abf57f924a1f255ddd9ec4a37f3459f1ec7e3b2b2 |   |   |
| 2026-10-01T13:24:57-05:00 | 2026-10-01T13:18:00-05:00 | 1109 | 0094201 | 26-0389 | PCNS | HF-05 | 86260 | 28580 | 0 | 0x8dec72f590ce9e91e5c715403a83dc90539fb4105024fdc47718bae17cc8da8c |   |   |
| 2026-10-01T14:07:26-05:00 | 2026-10-01T14:04:00-05:00 | 1104 | BCF-118278 | 26-0388 | PPW | HF-01 | 85520 | 27040 | 0 | 0x3069a25b2272eb5797765cf83701c9d22c542aab1ede5c46266c4ef25ef3cef9 |   |   |
| 2026-10-01T14:30:59-05:00 | 2026-10-01T14:25:00-05:00 | 1109 | 0094202 | 26-0389 | PST | HF-10 | 80700 | 30760 | 0 | 0x004458d44fbbeaa75a6e150bc2150a4b5740835113a7577d2207247ef782b494 |   |   |
| 2026-10-01T14:53:52-05:00 | 2026-10-01T14:48:00-05:00 | 1104 | BCF-118280 | 26-0421 | PPW | TR-11 | 82040 | 27540 | 0 | 0x0f91076a0c3f4bde655d2f3fb9df6cb2e094e8994c921e76a93b56112af3fb60 |   |   |
| 2026-10-02T07:54:13-05:00 | 2026-10-02T07:49:00-05:00 | 1104 | BCF-118282 | 26-0421 | PPW | TR-21 | 86840 | 28000 | 200 | 0x3ff7dfaac6a4523d14529b3432a25b0b10ee512785f88c4b244d39f85c89f05f |   |   |
| 2026-10-02T08:40:37-05:00 | 2026-10-02T08:36:00-05:00 | 1104 | BCF-118287 | 26-0388 | PPW | HF-04 | 86100 | 30320 | 760 | 0xb217b8aa2a6b614af2e2eb26512df1a1534db9cd71d6a818e62aea9fa3d96c64 |   |   |
| 2026-10-02T08:57:33-05:00 | 2026-10-02T08:51:00-05:00 | 1109 | 0094208 | 26-0417B | PST | TR-14 | 86720 | 27860 | 0 | 0x4bb480a6df5b380215ccfb9cd18e9f7a32c2f16accb88f1c64c75f9e22a75b7e |   |   |
| 2026-10-02T10:15:30-05:00 | 2026-10-02T10:12:00-05:00 | 1104 | BCF-118290 | 26-0388 | PPW | HF-02 | 84680 | 31380 | 0 | 0x6e63216365ee87251ef57355f8861f94572d5fa7fd4d20a328571d27d27298d6 |   |   |
| 2026-10-02T10:37:02-05:00 | 2026-10-02T10:33:00-05:00 | 1109 | 0094214 | 26-0389 | PCNS | HF-07 | 83740 | 28240 | 0 | 0xdeb975dcda65122fefba1d8ad71281775d7fea42ca459d40830af6d0d7552948 |   |   |
| 2026-10-02T12:34:47-05:00 | 2026-10-02T12:29:00-05:00 | 1109 | 0094216 | 26-0417B | PCNS | TR-12 | 82740 | 30180 | 0 | 0x54e81ca9cdcd2d9307a1ff7e9e8f2ea8765e243f1c338f0bab88074725cba74f |   |   |
| 2026-10-02T13:54:45-05:00 | 2026-10-02T13:49:00-05:00 | 1104 | BCF-118294 | 26-0421 | HPW | TR-14 | 86240 | 27900 | 0 | 0x8767428240a55c27981c43c65b257ace96659fa7199e6ac4c0d33e42874f74fc |   |   |
| 2026-10-02T14:42:59-05:00 | 2026-10-02T14:38:00-05:00 | 1104 | BCF-118298 | 26-0388 | HPW | HF-02 | 80960 | 31380 | 0 | 0x4a5472ba0df9bccb01de7dbdc84194cc07866b10daf340ed95ee2dc4a5cacc72 |   |   |
| 2026-10-02T15:33:01-05:00 | 2026-10-02T15:31:00-05:00 | 1104 | BCF-118302 | 26-0421 | PPW | TR-12 | 85520 | 30460 | 400 | 0x3ed2bfe02da74b0b55b48ce05bb04a6c8a5aaf47593a0b968c12b39bd3d9ac7f |   |   |
| 2026-10-02T15:37:58-05:00 | 2026-10-02T15:33:00-05:00 | 1109 | 0094220 | 26-0389 | PST | HF-08 | 80180 | 30840 | 0 | 0x2573653e4ce401e2acb655efd3ff9c2e55726bde336e2e4cac7f145adedd1045 |   |   |
| 2026-10-02T15:42:36-05:00 | 2026-10-02T15:37:00-05:00 | 1109 | 0094224 | 26-0417B | PCNS | TR-18 | 83280 | 28420 | 0 | 0x665266f2e655aa5d91dfa9e20dc2de448cbcdf5fdf32db2d0c14d9077f8b21ba |   |   |

… (7 more rows in the original file)
