# Build the royalty split payout contract

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21809

> **O\*NET task:** Design and develop blockchain technologies for industries such as finance and music.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write and test a smart contract that pays music royalties by split sheet in USDC, then run the August statement through it and report each payee's figures. |
|:---|:---|
| Employer (invented) | Crosstimber Media Services, Inc., Dallas, TX |
| To hand over | Solidity contract, Foundry test file and Excel results workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **55 minutes**, so 97.5% of a person's time is saved (three judges: nothing, 55 minutes, 55 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Oscar Richards  
> **To:** Willie Novak  
> **Date:** Tuesday, September 15, 2026, 8:12 AM  
> **Subject:** FW: August parallel run through SplitPayout
>
> Willie,
>
> This is yours. By noon Monday, September 21, I want three files:
>
> 1. **SplitPayout.sol**: the complete contract, built to CTD-REQ-031 v1.2. It goes to the outside auditors on the 28th, so no stubs and no TODOs.
> 2. **SplitPayout.t.sol**: the Foundry tests. They must cover every numbered requirement, reproduce the four worked examples to the base unit, and run Kathleen's August set end to end. If the tests read a fixture file, include it.
> 3. **SplitPayout_August_results.xlsx**: what Kathleen asks for below.
>
> PayeeRegistry is live and is not changing. Build to it as it stands. The house rules apply as written. Where the requirements leave a design choice open, make it and record it in the NatSpec. I don't want a separate memo.
>
> Oscar
>
> ---
>
> **From:** Kathleen Gray  
> **To:** Oscar Richards  
> **Cc:** Peter Brown, Alexis George  
> **Date:** Monday, September 14, 2026, 4:47 PM  
> **Subject:** August parallel run through SplitPayout
>
> Oscar,
>
> The August set is attached: 32 lines, 18 payees, gross 13,701.325623 USDC. Use the split sheets, registry records, advances and holds exactly as they stand in the workbook.
>
> I need an Excel workbook with two sheets:
>
> - **By payee.** All 18, one row each: gross share, recouped, withheld, payable, and advance balance after the statement. Show parked money on its own row, and tie the total to the control gross.
> - **By line.** The same breakdown for each payee on each statement line, so that Peter can trace any difference from the ACH run himself.
>
> Six decimals throughout. Nothing rounded to cents.
>
> Kathleen Gray  
> Director, Royalty Operations  
> Crosstimber Media Services, Inc., Dallas, TX  
> kathleen.gray@crosstimbermedia.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Aug2026\_parallel\_run\_set.xlsx](inputs/Aug2026_parallel_run_set.xlsx) · Excel workbook, 23 KB
- [CTD-REQ-031\_SplitPayout\_requirements\_v1.2.docx](inputs/CTD-REQ-031_SplitPayout_requirements_v1.2.docx) · Word document, 42 KB
- [MockUSDC.sol](inputs/MockUSDC.sol) · SOL file, 1 KB
- [PayeeRegistry.sol](inputs/PayeeRegistry.sol) · SOL file, 2 KB
- [SOLIDITY\_RULES.md](inputs/SOLIDITY_RULES.md) · text, 2 KB
- [foundry.toml](inputs/foundry.toml) · TOML file, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SplitPayout.sol](output/SplitPayout.sol) · SOL file, 52 KB
- [SplitPayout.t.sol](output/SplitPayout.t.sol) · SOL file, 82 KB
- [SplitPayout\_August.json](output/SplitPayout_August.json) · JSON data, 10 KB
- [SplitPayout\_August\_results.xlsx](output/SplitPayout_August_results.xlsx) · Excel workbook, 19 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Oscar,
>
> All three files are done, plus the fixture the tests read. **I had no Solidity compiler or Foundry here, so nothing has been compiled with solc or run under `forge`.** Please do both before the 28th.
>
> In their place I ran the source through a Solidity interpreter I wrote for this job, with stand-ins for OpenZeppelin and forge-std. All 89 tests passed, including the four worked examples to the base unit and the August set end to end. The fuzz tests ran 1,000 times each.
>
> **Confirm in the `forge` run**
> - **Compile and size:** it compiles cleanly, and the bytecode is under 24,576 bytes. I couldn't measure the size.
> - **Gas:** the figures below are calculated, not measured. The gas tests fail if any of them passes 10 million. The contract enforces these batch sizes, and the NatSpec states them.
>
> | Transaction | Estimated gas |
> |---|---|
> | 60 lines of three payees | 7.3 million |
> | 20 lines of ten payees | 7.6 million |
> | Both batch limits reached at once | 8.0 million |
> | Hold release, 20 usage periods | 7.6 million |
>
> **August result (USDC)**
>
> | | Amount |
> |---|---|
> | Payable | 8,948.445245 |
> | Recouped | 4,008.335782 |
> | Withheld | 300.916518 |
> | Parked | 443.628078 |
> | **Total, equal to control gross** | **13,701.325623** |
>
> **Points for Kathleen and Peter**
> - **Parked:** lines 7, 8 and 30 are on hold.
> - **Northside Choir Project:** it is owed 204.798240 but is inactive in the registry, so it can't withdraw yet.
> - **Paper Lantern Motel:** nothing is payable, because its whole share went to its advance.
> - **Marfa Lights Quartet:** the 24% backup withholding also applies to its June usage under R-13. That may differ from the ACH run.
>
> **Question for you and Alexis**
> - Should there be a way to cancel a statement opened with the wrong control totals? R-05 and R-08 give none. Such a statement may never close, and no other can open while it is open. I built it as written and recorded the limit in the NatSpec. Any change should come before the auditors get the contract.
>
> A long hold can take several release calls. The recording stays on hold until the last one, so new lines keep parking and a sheet can still be corrected.
>
> In the repo, the fixture goes in `test/fixtures/`.
>
> Willie
>
> Files are in output/:
> - SplitPayout.sol
> - SplitPayout.t.sol
> - SplitPayout_August.json
> - SplitPayout_August_results.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 1 | 1 |
| Without it | 40 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The payment figures tie to the control total and the contract covers the requirements. But one permitted mix of lines breaks the firm limit on transaction size, which the contract says cannot happen. Fix that before the auditors see it.
  - Make lines on hold count toward the contract's batch size cap, so no permitted batch passes the 10 million gas limit, then add a test for that mix and rerun all tests. (40 minutes)
- **40 minutes** (counts). The payout figures tie out and all 89 tests pass. But the contract accepts some mixed batches that break the firm 10 million gas limit, while its notes tell the auditors this cannot happen.
  - Make lines on hold count toward the batch size cap, so no accepted batch can pass 10 million gas, then correct the notes and add a test for mixed batches. (40 minutes)
- **40 minutes**. The August figures tie out and the contract and tests are thorough. But one permitted batch mix breaks the firm processing limit the notes say cannot be passed, and this unchangeable contract goes to outside auditors next.
  - Make payments on hold count toward the contract's batch size cap, correct the note describing the cap, and add a test proving mixed batches stay under the 10 million processing limit. (40 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The contract's notes say any batch that could pass the 10 million gas limit is refused. A permitted batch of 20 ten-payee lines plus 40 lines on hold used about 10.3 million. Held lines need to count toward the cap. *(does not work)*

Slips that would do no harm:

1. A comment says money arriving between the steps of a long hold release stays in period order. A late line for an already released month is paid after newer months, as a second amount. The comment should state this exception. *(wording)*

The verdict: The contract passes all its tests, reproduces the four worked examples, and every August figure ties to the control total. One permitted mix of ordinary and held lines exceeds the required gas limit, though the notes say that cannot happen.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete contract with thorough tests tied to each requirement, and August payee figures that recompute exactly to the base unit and match the control gross. | A complete, carefully documented contract whose tests cover every requirement, backed by an August workbook that ties exactly to the control gross. | The contract, the tests and the August workbook all agree, and all 18 payee figures match an independent recalculation to the base unit. |
| What holds it back | The gas cap ignores lines on hold, so one permitted mixed batch can exceed 10 million gas although the notes say it would be refused. | Held lines are left out of the batch cap, so one permitted mix slightly exceeds the 10 million gas limit the notes say is enforced. | Held lines do not count toward the batch cap, so one unusual full batch can pass the 10 million gas limit the notes say is enforced. |
| Why this grade | Everything requested is there, the money sums are exactly right and design choices are explained. The one real fault needs an unusual batch, loses no money and is a small fix before the audit. | Payments, holds and tax rules are built correctly and tested thoroughly, and Kathleen's figures reconcile to the last unit. The gas-limit gap needs an unusual batch, loses no money and is a small fix before audit. | Every requirement is built and has a test, and the August money ties exactly to the control total. The one real fault is a rare batch mix slightly over the gas limit, which is a small fix before audit. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The contract compiles within its size limit, all 89 tests pass on the real tools, and the August figures tie to the control total. The gas overrun is about 2%, in a batch that would practically never occur.
- **55 minutes** (counts). The contract compiles, all 89 tests pass and the August figures tie out. But it can accept a batch over the required gas limit while claiming otherwise, which should be fixed before auditors see code that cannot be changed later.
  - Make lines on hold count toward the contract's batch cap, so no accepted batch can pass the 10 million gas limit, and add a test of a mixed batch. (35 minutes)
  - Compile the contract and run all the tests with the real tools in the company's repository, since the author could not, and check the size and gas figures. (15 minutes)
  - Correct the comment on releasing long holds to say that a late line for an already released month is paid separately and out of order. (5 minutes)
- **55 minutes**. The contract compiles, all 89 tests pass and the August figures tie out. But one mix of lines breaks the firm transaction limit it claims to enforce, and it cannot be changed once deployed.
  - Make the batch size cap count lines on hold too, so no accepted batch can pass the 10 million gas limit, and add a test of that mixed batch. (40 minutes)
  - Put the files in the project and run the real compiler and full test suite, which the author could not do, then check contract size and measured gas. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The contract says any batch that could pass the 10 million gas limit is refused. Lines on hold are left out of its cap, so a batch of 20 ten-payee lines and 40 held lines is accepted at about 10.2 million. No test covers this. *(does not work)*

Slips that would do no harm:

1. A contract comment says periods stay in order when a long hold is released over several calls. A late line for an already released month is paid afterwards, as a second amount and out of order. The comment should state this exception. *(fact or figure)*

The verdict: The contract compiles, all 89 tests pass, and the August figures tie to the control gross to six decimals. One fault needs fixing before audit: batches mixing ten-payee lines with held lines can exceed the 10 million gas limit the contract claims to enforce.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | A complete, well-documented contract that compiles cleanly, passes all 89 of its tests, and reproduces the August statement to the last unit. | A complete contract that compiles cleanly, with all 89 tests passing under the real tools, including the worked examples and the August set. | A complete contract that compiles as delivered and passes all 89 of its Foundry tests, with August figures that tie to the control gross. |
| What holds it back | Held lines are left out of the batch cap, so an extreme mixed batch can slightly exceed the gas limit the contract claims to enforce. | The batch cap ignores lines on hold, so one unusual mix slightly exceeds the 10 million gas limit the contract says it enforces. | Held lines are left out of the batch cap, so a rare mixed batch can exceed the 10 million gas limit the contract claims to enforce. |
| Why this grade | I compiled it and ran the tests: everything passed, and the August figures tie out exactly. The gas-limit gap needs an unusual batch and a small fix. Most professionals would leave more gaps in rules, tests or documentation. | I compiled it and ran its tests; everything passed and the size is well under the limit. The workbook ties exactly to the control total. The gas gap is rare, small and loses no money. | I compiled it and ran its tests; everything passed and the size is well under the limit. The payout figures reconcile exactly. One unusual batch mix breaks the gas limit, which is a small fix before audit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the August set from the input workbook with separate integer code: all 69 By line rows, all 18 payee rows, the parked 443.628078 and the 13,701.325623 total match the submitted workbook exactly.
- Compared the JSON fixture with the input workbook: lines, split sheets, withholding rates, active flags, wallets, opening advances and open holds all match.
- Compiled with real solc 0.8.28, OpenZeppelin 5.1.0, forge-std 1.9.4 and the supplied foundry.toml: clean build, SplitPayout runtime size 17,824 bytes (under 24,576).
- Ran the submitted suite under Foundry 1.0.0: 89 passed, 0 failed, including the four worked examples, the August set, 1,000-run fuzz tests and 256x64 invariants.
- Ran forge coverage on SplitPayout.sol: 100% of lines, statements, branches and functions.
- Checked that every requirement R-01 to R-26 is cited in the tests and every custom error is triggered by a test.
- Measured gas for the stated batch shapes: 60 lines of three payees about 7.74M, 20 lines of ten about 7.93M, 60 lines with 200 allocations about 8.48M. All are under 10M, though above the message's estimates.
- Measured gas for a mixed batch the contract accepts, 20 ten-payee lines plus 40 held lines: 10.27M to 10.29M, over the 10M limit.
- Tested a staged release of 22 parked periods with a late line posted between the two calls: the new 202401 line was allocated after 202402 to 202508.
- Looked at the By payee page image in full and the first By line page: readable, with six decimals throughout.

Inspector 2:

- Recomputed all 32 August lines from the source workbook in integer base units. All 66 payee rows, 3 parked rows, 18 payee totals, advance balances and the 13,701.325623 control tie match the submitted workbook exactly.
- Checked the workbook formulas (SUMIFS ranges, totals, control differences). All are correct and both differences are zero. Sheet in force, bps and registry rates match the inputs.
- Built the project with solc 0.8.28, OpenZeppelin 5.1.0, forge-std 1.9.4 and the supplied foundry.toml. It compiles cleanly, and SplitPayout runtime size is 17,824 bytes, under the 24,576 limit.
- Ran the Foundry suite: 89 of 89 pass, including the four worked examples, the August set end to end, fuzz and invariants. Coverage of SplitPayout.sol is 100% of lines and branches.
- Measured gas in isolated transactions. The largest batch used 8.41 million and the largest release step 7.80 million, both under 10 million and close to the message's estimates.
- Stressed the 60-line, 200-allocation batch with recordings amended 12, 60 and 300 times: 8.79, 9.11 and 9.58 million gas, still under the limit.
- Read the contract against R-01 to R-26 and the house rules. Roles, pause, hold, sheet replacement, sweep, withdrawal and events behave as required, and every custom error has a test.
- Checked the figures and named payees in message.md against my own results. All are correct.
- Posted a late line between two release calls on a 21-period hold. The older period came back to the front of the queue, contrary to the NatSpec (see the mistake below).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tie-out: gross 13,701.325623 USDC over 32 lines = payable 8,948.445245 + recouped 4,008.335782 + withheld 300.916518 + parked 443.628078. Allocated gross shares total 13,257.697545.
   - The work **agrees**
2. Parked 443.628078: lines 7 and 8 (QZX4T2400033: 28.478268 and 404.374698) and line 30 (QZR8H2500041: 10.775112), the two open holds. Line 15 (QZK7M2300081) is allocated because its hold was released on 12/04/2025.
   - The work **agrees**
3. Late lines use the sheet in force for the usage period: line 2 (Second Cup, 202606) uses version 1 at 50/50, and line 11 (Frontage Road, 202607) uses version 1 at 50/30/20. Line 24 (Switchyard Two-Step, 202608) uses version 1 because version 2 starts in 202610.
   - The work **agrees**
4. 20031 Low Water Crossing: gross share 1,267.152795, recouped 1,012.750000, payable 254.402795, closing advance 0. The advance runs out on line 4, where 63.865598 is recouped.
   - The work **agrees**
5. 20118 Selo Ipê Amarelo: gross share 763.978457, recouped 588.904215, withheld 52.522272, payable 122.551970, closing advance 0. The 30% is taken only on the 175.074242 left after recoupment on line 21.
   - The work **agrees**
6. Half-rate advances: 20066 Caliche recouped 722.562153, payable 722.562154, closing 6,481.624367. 20083 Nopalera recouped 663.133195, withheld 66.313317, payable 596.819879, closing 1,455.266805. 20141 Deep Ellum recouped 214.337900, payable 315.810826, closing 0.
   - The work **agrees**
7. 20125 Paper Lantern Motel: 806.648319 all recouped, payable 0, closing advance 3,153.576681. 20189 Northside Choir Project: payable 204.798240 accrues but cannot be withdrawn because the payee is inactive. 20162 Marfa Lights: withheld 133.352766 (24%, including the June usage line), payable 422.283770. 20133 Wattlebird: withheld 48.728163 (5%), payable 925.835115.
   - The work **agrees**
8. The contract must reproduce the worked examples. Ex. 1: 33.340001 / 33.330000 / 33.330000. Ex. 2: recouped 300.25, withheld 153.675, payable 358.575. Ex. 3: F recouped 60.025, closing advance 939.975. Ex. 4: parked amounts are combined before the split, giving G 90.000002 and H 60.000000 less 14.40 withheld = 45.60.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
