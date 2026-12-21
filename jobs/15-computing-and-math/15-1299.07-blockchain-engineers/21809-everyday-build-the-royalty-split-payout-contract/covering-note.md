Oscar,

All three files are done, plus the fixture the tests read. **I had no Solidity compiler or Foundry here, so nothing has been compiled with solc or run under `forge`.** Please do both before the 28th.

In their place I ran the source through a Solidity interpreter I wrote for this job, with stand-ins for OpenZeppelin and forge-std. All 89 tests passed, including the four worked examples to the base unit and the August set end to end. The fuzz tests ran 1,000 times each.

**Confirm in the `forge` run**
- **Compile and size:** it compiles cleanly, and the bytecode is under 24,576 bytes. I couldn't measure the size.
- **Gas:** the figures below are calculated, not measured. The gas tests fail if any of them passes 10 million. The contract enforces these batch sizes, and the NatSpec states them.

| Transaction | Estimated gas |
|---|---|
| 60 lines of three payees | 7.3 million |
| 20 lines of ten payees | 7.6 million |
| Both batch limits reached at once | 8.0 million |
| Hold release, 20 usage periods | 7.6 million |

**August result (USDC)**

| | Amount |
|---|---|
| Payable | 8,948.445245 |
| Recouped | 4,008.335782 |
| Withheld | 300.916518 |
| Parked | 443.628078 |
| **Total, equal to control gross** | **13,701.325623** |

**Points for Kathleen and Peter**
- **Parked:** lines 7, 8 and 30 are on hold.
- **Northside Choir Project:** it is owed 204.798240 but is inactive in the registry, so it can't withdraw yet.
- **Paper Lantern Motel:** nothing is payable, because its whole share went to its advance.
- **Marfa Lights Quartet:** the 24% backup withholding also applies to its June usage under R-13. That may differ from the ACH run.

**Question for you and Alexis**
- Should there be a way to cancel a statement opened with the wrong control totals? R-05 and R-08 give none. Such a statement may never close, and no other can open while it is open. I built it as written and recorded the limit in the NatSpec. Any change should come before the auditors get the contract.

A long hold can take several release calls. The recording stays on hold until the last one, so new lines keep parking and a sheet can still be corrected.

In the repo, the fixture goes in `test/fixtures/`.

Willie

Files are in output/:
- SplitPayout.sol
- SplitPayout.t.sol
- SplitPayout_August.json
- SplitPayout_August_results.xlsx
