# Build notes for Aaron: DogRiverRoyalties

Written for your setup: Foundry, solc 0.8.28, cancun, OpenZeppelin 5.1.

## Read this first

- **The contract has not been through solc.** I had no compiler here. I checked the source with a parser,
  type checker and interpreter I wrote for this job. The 15 tests in `DogRiverRoyalties.t.sol` pass in it, and
  so does a full run of the real data file (20 lines collected, $52,689.26 out, zero left). It is not a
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
