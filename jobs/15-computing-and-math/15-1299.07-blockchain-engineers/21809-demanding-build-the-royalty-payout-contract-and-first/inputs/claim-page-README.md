# claim-page

Client page for collecting royalties. Static site, plain TypeScript, ethers v6, hosted on our web bucket.
Last updated April 10, 2026 (Aaron Kelly).

## What it does now (pilot version)

1. Client opens pay.dogrivermusicadmin.com and connects a wallet.
2. Page fetches `/data/claims.json`. The bucket is public, so there is no login to look after.
3. Page finds the connected wallet in the file and shows name, quarter and amount.
4. "Collect" calls `claim()` from the client's wallet.

During the pilot I sent each client 50 cents of ETH by hand to cover network fees. I would rather not do that for everybody.
There is a company hot wallet with about $40 of ETH on Base that can send transactions if the contract allows it.

## What I need for the new version

- The contract, so I can compile it and take the ABI from it. I build with Foundry, solc 0.8.28,
  evm_version cancun, OpenZeppelin Contracts 5.1 under `@openzeppelin/contracts/`. One .sol file plus OpenZeppelin imports is ideal.
- The data file for the first statement, ready to load. `@openzeppelin/merkle-tree` is already in the
  project, so if you go with a Merkle tree please use the `StandardMerkleTree` dump layout
  (`format`, `leafEncoding`, `tree`, `values`), or tell me how yours is hashed.
- Amounts in raw token units, as strings.

The page is easy to change. If the contract needs it to work another way, say how and I will rebuild it.

## Network

| | |
|---|---|
| Chain | Base mainnet, chain id 8453 |
| USDC | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| Pilot owner key | MetaMask on my work laptop |
