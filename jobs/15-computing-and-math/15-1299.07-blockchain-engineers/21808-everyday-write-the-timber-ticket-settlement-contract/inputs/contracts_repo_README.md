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
