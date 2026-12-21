# Solidity house rules

Royalty Systems, repo `royalty-contracts`. Owner: Oscar Richards. Last changed 2026-06-30.

These apply to everything under `src/`. A pull request that breaks one is sent back.

## Layout

    src/PayeeRegistry.sol
    src/SplitPayout.sol          <- new
    test/SplitPayout.t.sol       <- new
    test/mocks/MockUSDC.sol
    test/fixtures/

## Contracts

1. `pragma solidity 0.8.28;` exactly. No floating pragma.
2. Use OpenZeppelin 5.1.0 for access control, pausing, reentrancy and token transfers. Do not write your own.
3. Named imports only.
4. Custom errors, with the offending value as an argument. No revert strings.
5. No upgradeable proxies, no `delegatecall`, no `tx.origin`. No inline assembly without a comment saying what it saves.
6. Checks, effects, interactions. `nonReentrant` on every external function that moves a token.
7. No loop without a fixed upper bound or a caller-supplied limit.
8. Addresses that never change are `immutable`. Constructor arguments are checked for the zero address.
9. `unchecked` only with a comment proving it is safe.
10. Runtime bytecode under 24,576 bytes.

## Names and comments

11. Roles are `SOMETHING_ROLE`. Constants are in capitals. Private and internal names start with an underscore.
12. Basis-point values end in `Bps`. Usage periods are `uint32` in the form YYYYMM.
13. Full NatSpec on the contract and on every external and public function, event and error.
14. Where code meets a numbered requirement, cite it: `@dev R-11`.
15. A design choice the requirements leave open is recorded in `@dev` at the place it is made, with the reason in one or two sentences.

## Tests

16. One test file per contract. Test names: `test_`, `testFuzz_`, `invariant_`, and `test_RevertWhen_`.
17. Every requirement has at least one test, and the test cites its number.
18. Every custom error has a test that triggers it.
19. Money is compared with `assertEq`. `assertApproxEqAbs` is not allowed on token amounts.
20. A contract that holds funds needs at least one solvency invariant and one fuzz test of its arithmetic.
