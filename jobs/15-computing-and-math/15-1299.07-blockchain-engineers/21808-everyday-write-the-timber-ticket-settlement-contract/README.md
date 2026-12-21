# Write the timber ticket settlement contract

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21808

> **O\*NET task:** Design and deploy blockchain design patterns to make transactions secure, transparent, and immutable.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write, test and prepare to deploy a Solidity contract that records timber scale tickets, holds them for review and pays landowners, loggers and foresters from mill deposits. |
|:---|:---|
| Employer (invented) | Causeway Timber Settlement, LLC, Mobile, AL |
| To hand over | Solidity contract, Foundry tests, UAT deployment script and Excel replay of one week's tickets |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **10 minutes**, so 99.4% of a person's time is saved (three judges: nothing, 10 minutes, 10 minutes) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Handover note: scale ticket settlement contract**
>
> To: Mei Herrera  
> From: Dmitri Henderson  
> Date: Wednesday, 14 October 2026
>
> Dear Mei,
>
> I move to the Member Registry upgrade on Monday, and Joyce Carr has asked that the settlement contract pass to you. The preparation is complete. No Solidity has been written beyond the two interface files.
>
> Please write `TicketSettlement.sol`, the contract that carries out Schedule C of the Network Rules on our permissioned ledger. It records each mill's scale tickets, holds them for review, and pays the landowner, logger and forester from the mill's deposit. The Members' Committee adopted the Schedule as it stands, so please follow it to the letter. The gateway and portal are already built against `ITicketSettlement.sol`. The rest of the design is yours.
>
> Kindly hand over the following by Wednesday, 21 October:
>
> 1. `TicketSettlement.sol`, complete and ready to deploy.
> 2. `TicketSettlement.t.sol`, the Foundry tests, including a replay of week 40.
> 3. `DeployTicketSettlement.s.sol`, the UAT deployment script. Olga Shaw in Network Operations will run it on the 22nd. Please do not deploy it yourself.
> 4. `week40_replay.xlsx`, for Keisha Lopez in Settlement Accounts, who settled the same week on paper and will compare the two. She needs one sheet with a line for each ticket (its status, the mill's charge and the three credits) and one sheet with each member's balance. For the mills, please show the deposit remaining, the amount committed and the amount they could take back.
>
> For the replay, take the tickets and actions in the two week 40 files at the times shown, with a single settlement run over all tickets at 06:00 Central on Thursday, 8 October. No one draws any money during the week.
>
> The house rules for contracts, tests and scripts are in the repository README. The agreements, rates and member addresses are in the register.
>
> Thank you for taking this on.
>
> Respectfully,  
> Dmitri Henderson  
> Engineering, Causeway Timber Settlement, LLC  
> d.henderson@causewaytimbersettlement.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [INetworkContracts.sol](inputs/INetworkContracts.sol) · SOL file, 2 KB
- [ITicketSettlement.sol](inputs/ITicketSettlement.sol) · SOL file, 3 KB
- [Schedule\_C\_scale\_ticket\_settlement.docx](inputs/Schedule_C_scale_ticket_settlement.docx) · Word document, 39 KB
- [agreement\_register.xlsx](inputs/agreement_register.xlsx) · Excel workbook, 9 KB
- [contracts\_repo\_README.md](inputs/contracts_repo_README.md) · text, 3 KB
- [network\_uat.json](inputs/network_uat.json) · JSON data, 1 KB
- [week40\_actions.csv](inputs/week40_actions.csv) · CSV table, 1 KB
- [week40\_tickets.csv](inputs/week40_tickets.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [script/DeployTicketSettlement.s.sol](output/script/DeployTicketSettlement.s.sol) · SOL file, 8 KB
- [src/TicketSettlement.sol](output/src/TicketSettlement.sol) · SOL file, 34 KB
- [test/fixtures/register\_agreements.csv](output/test/fixtures/register_agreements.csv) · CSV table, 1 KB
- [test/fixtures/register\_members.csv](output/test/fixtures/register_members.csv) · CSV table, 1 KB
- [test/fixtures/register\_rates.csv](output/test/fixtures/register_rates.csv) · CSV table, 1 KB
- [test/fixtures/week40\_actions.csv](output/test/fixtures/week40_actions.csv) · CSV table, 1 KB
- [test/fixtures/week40\_expected\_balances.csv](output/test/fixtures/week40_expected_balances.csv) · CSV table, 1 KB
- [test/fixtures/week40\_expected\_tickets.csv](output/test/fixtures/week40_expected_tickets.csv) · CSV table, 3 KB
- [test/fixtures/week40\_tickets.csv](output/test/fixtures/week40_tickets.csv) · CSV table, 11 KB
- [test/TicketSettlement.t.sol](output/test/TicketSettlement.t.sol) · SOL file, 71 KB
- [week40\_replay.xlsx](output/week40_replay.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **The contract, tests, UAT script and week 40 workbook are written, but nothing has been compiled yet.** My machine has no Foundry or solc and no way to download them. Before Olga Shaw runs anything on the 22nd, someone needs to run `forge fmt --check`, `forge build` and `forge test` in the repository, and all three must be clean.
>
> In their place I wrote a type checker and simulator for the Solidity used here.
> - **Tests:** all 58 pass in it, including the invariants and the week 40 replay. They also caught every fault I planted in the contract.
> - **Script:** I ran it against stand-in contracts only.
> - **Not checked:** real compiler output, gas use and formatting.
>
> **Week 40 result** (the contract matches a separate calculation from the Schedule to the cent)
>
> | | Tickets | Mills' charges |
> |---|---|---|
> | Settled | 56 | \$55,422.45 |
> | Recorded, still in review | 5 | \$4,237.80 |
> | Disputed | 2 | \$1,849.82 |
> | Void | 3 | released |
>
> | Mill | Deposit remaining | Committed | Could take back |
> |---|---|---|---|
> | 1104 Bayou Canot | \$5,089.35 | \$3,720.89 | \$1,368.46 |
> | 1109 Escatawpa | \$4,488.20 | \$2,366.73 | \$2,121.47 |
>
> **For Keisha Lopez:** her paper figures may differ on five tickets that were still in review at the 06:00 run.
> - BCF-118307, -118310, -118316 and -118322 were scaled on Saturday but reached the ledger on Monday, after the gateway outage. Their 72 hours ended at about 08:40 on the 8th.
> - 0094173-R1 was recorded on Monday at 11:40, so its review ended at 11:40 on the 8th.
>
> **For Olga Shaw:** the script has three steps, with the commands at the top of the file: rehearse, deploy, record. The record step is separate because Foundry simulates a script before sending it, so a record written during the deploy would show the wrong block number.
>
> **Where the Schedule left room, I chose:**
> - The 72 hours have passed at exactly 72:00:00. From that second a ticket can be settled and no longer disputed.
> - A party that withdraws a dispute may dispute again within the 72 hours.
> - The forester's fee can be set to a hundredth of a percent.
> - A ticket with no number, scale time or image digest is refused.
> - Settlement dollars sent by plain transfer, not through `payDeposit`, cannot be recovered, because C7.2 leaves no one the power to move them.
> - The registry and token addresses are fixed at deployment but not marked `immutable`. Marking them would stop members matching our published code hash to their own build.
>
> The `src`, `test` and `script` folders match the repository layout, so they can be copied in at the root. The replay test also needs the seven files in `test/fixtures`.
>
> Files are in output/:
> - src/TicketSettlement.sol
> - test/TicketSettlement.t.sol
> - test/fixtures/
> - script/DeployTicketSettlement.s.sol
> - week40_replay.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The contract follows the adopted rules, the deployment script meets the house rules, and an independent recalculation matched every ticket and balance. The only known fault is cosmetic code layout in the test file, which changes no result.
- **Nothing** (counts). The contract follows the adopted rules, the week 40 amounts for each ticket match my own recalculation, and the deployment script is ready to run. The only confirmed fault is code layout in the test file, which changes no result.
- **Nothing**. The contract follows the adopted rules, the tests cover them, the deployment script meets house requirements and the week 40 figures balance. The only confirmed fault is code layout in the test file, which changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The test file was not run through the standard code formatter, though the repository's house rules say that check must be clean. One run of the formatter fixes it, and nothing about how the tests or the contract behave changes. *(layout or craft)*

The verdict: The contract follows Schedule C, all 58 tests pass, the deployment script worked on a local test network, and the week 40 figures match an independent recalculation to the cent. The only fault is that the test file fails the required formatting check.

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
| What it does best | The contract follows every paragraph of the Schedule exactly, and tests for each rule plus a reconciled week 40 replay back it up. | The contract follows every paragraph of the Schedule, including awkward cases such as a replacement ticket on a closed agreement, and tests each rule both ways. | The contract follows every clause of Schedule C, including awkward cases like replacements on closed agreements, and the tests check each rule both ways. |
| What holds it back | The test file was not run through the code formatter, so one house-rule check fails until someone runs it. | The test file was not run through the code formatter the house rules require, a small fix before it can be merged. | The test file was not run through the code formatter, so it fails one house-rule check until someone runs a single command. |
| Why this grade | All four items are usable as delivered. The payment rules match the Schedule, the replay balances to the cent, and the deployment script avoids recording rehearsal data as real. The only fault is a trivial formatting lapse. | All four items are complete and usable. The contract matches the rules, the week 40 figures reconcile to the cent, and the deployment script handles a recording pitfall many engineers miss. The only confirmed fault is cosmetic. | All four items are ready to use. The contract matches the rules, the week 40 figures reconcile to the cent, and the deployment script records what is really on the chain. Only a trivial formatting slip remains. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I built it with the real tools: no warnings, all 58 tests pass, week 40 matches, and the deployment script worked on a local test network. Only the test file's layout is off, which changes nothing.
- **10 minutes** (counts). The contract follows the rules, and when I compiled it all 58 tests passed and the deployment script worked on a test network. Only a required formatting check fails, and the author never ran the real tools.
  - Run the standard formatting command on the test file, then run the build and tests once in the real repository, because the author never could. (10 minutes)
- **10 minutes**. The contract follows the rules, and when I compiled it all 58 tests passed and the deployment script worked on a trial network. Only the test file's layout fails a required check, and the author never ran the real tools.
  - Run the standard formatting command on the test file, then run the real build and tests, which the author could not do, and confirm everything is clean before deployment. (10 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The test file fails the team's required automatic formatting check, which the house rules say must be clean. Only its layout is wrong, the message says formatting was not checked, and one standard command fixes it. *(layout or craft)*

The verdict: The contract follows the Schedule, compiles, passes all 58 tests and deploys correctly on a local test chain, and the week 40 figures are right to the cent. The only fault is that the test file needs one run of the standard formatting tool.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The contract follows every Schedule C rule closely, including suspension, address changes, replacements and short deposits, and the tests cover each rule both ways. | The contract follows every Schedule C rule, compiles without errors, and all 58 tests pass, including the week 40 replay. | The contract follows every paragraph of the Schedule, with no hidden operator powers, and the week 40 figures reconcile to the cent. |
| What holds it back | It was handed over without being compiled or run in Foundry, so the team must do that, and the test file fails the formatting check. | It was handed over without ever being compiled or formatted, so the recipient must run those checks, and the test file fails the formatting one. | The author never ran it through the real compiler or formatter, so a colleague must do that, and the test file needs reformatting. |
| Why this grade | All four pieces are complete and the money rules are right. The deployment script avoids a common block-number trap, and the accounts workbook reconciles. It admits it was never compiled, and close testing found only a formatting slip. | Contract, tests, deployment script and workbook are all there, and the tests pass when run. The message openly says nothing was compiled and explains likely differences for accounts. The only fault found is one file's layout. | All four items are complete and correct, including traps such as late-recorded tickets and code that members can verify. The message openly says what was not checked. The only confirmed fault is layout, fixed by one command. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compiled everything with real Forge 1.7.1, solc 0.8.24 and the README foundry.toml (London, via\_ir): 'Compiler run successful', no solc warnings. Runtime code is 10,770 bytes, well under the size limit.
- Ran the full Foundry suite with forge-std v1.9.3: 58 of 58 pass, including both invariants and the week 40 replay. This matches the message's count.
- Planted six faults in the contract (review boundary, short deposit, void release, rounding, single replacement): the suite caught every one.
- Recalculated week 40 from the register, the two CSVs and Schedule C: all 66 statuses, charges and credits match the workbook and fixtures, as do all mill and member balances.
- Read the contract against C1 to C7 (scale key powers, suspension, replacement on a closed agreement, 72-hour edge, second-time disputes, absent forester, Operator limits): found no departure.
- Ran the deployment script on a local London chain with ID 36640 and stand-in contracts: rehearse, deploy and record all worked. It wrote the correct JSON, stopped when a configured contract had no code, and refused a second deployment.
- Compiled the contract with bare solc-js: the full code hash differs but the code without metadata is identical, as the script's comment says.
- Settled 100 tickets in one call: the test's limit of half the block gas limit holds.
- Viewed the workbook pages and traced the formulas: totals and check columns are correct and nothing is cut off.
- Ran forge fmt --check: src and script are clean, the test file is not.

Inspector 2:

- Recalculated all 66 week 40 tickets from inputs/ against Schedule C: status, net weight, charge, credits, parties and recorded time all match the workbook.
- Recalculated every mill deposit, committed amount, take-back amount and member credit: all match the Balances sheet and the message.
- Compiled contract, tests and script with real Foundry 1.5.1 and solc 0.8.24 (london, via\_ir, optimizer 200): compiler run successful, with no solc warnings; only Foundry's own linter printed notes.
- Ran forge test with forge-std v1.9.3: 58 of 58 pass, including the fuzz test, both invariants and the week 40 replay.
- Read TicketSettlement.sol clause by clause against C1 to C7 and the interface: found no departure from the Schedule.
- Planted faults in the contract and reran the tests (invariants left out): all 15 runs that had finished when I last looked were caught.
- Ran the UAT script through rehearse, deploy and record on a local chain 36640 with stand-in registry, token and multisig: all three steps worked and the JSON record held every field the README asks for.
- Built the contract with bare solc: the code hash without metadata equals the one the script records.
- Ran forge fmt --check with Foundry 1.0.0, 1.2.3, 1.4.0 and 1.5.1: the script is clean in all four, the contract in all but 1.4.0, and the test file fails in all four.
- Looked at all three workbook page images: readable, with no cut-off or overlapping text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ticket states after the 06:00 run on 8 October 2026: 66 tickets in all; 56 settled, 5 recorded and still in review, 2 disputed, 3 void. The 72 hours run from recorded\_at, not scaled\_at.
   - The work **agrees**
2. Still in review at the run: BCF-118307, BCF-118310, BCF-118316, BCF-118322 (recorded 5 Oct 08:40 to 08:42 after the gateway outage, reviews end 8 Oct 08:40 to 08:42) and 0094173-R1 (recorded 5 Oct 11:40). Disputed: BCF-118287 (logger's dispute stands) and 0094214 (landowner withdrew, forester has not). Void: BCF-118230, 0094173, 0094198.
   - The work **agrees**
3. Credits: 2031 Chastang Bluff \$8,689.04; 2044 St. Elmo \$7,635.18; 2052 Perdido Ridge \$2,374.21; 3007 Halls Fork \$15,436.53; 3015 Three Rivers \$19,683.54; 4002 Stockton \$755.57; 4006 Longleaf \$848.38. Total \$55,422.45. Each ticket is rounded half up to the cent before summing; 17 of the stumpage and haul amounts fall exactly on half a cent.
   - The work **agrees**
4. Bayou Canot Fiber (1104): \$27,500.00 deposited, \$22,410.65 settled, \$5,089.35 remaining, \$3,720.89 committed (4 in review, 1 disputed), \$1,368.46 it could take back.
   - The work **agrees**
5. Escatawpa Lumber (1109): \$37,500.00 deposited, \$33,011.80 settled, \$4,488.20 remaining, \$2,366.73 committed (0094173-R1 and 0094214), \$2,121.47 it could take back. Deposits remaining plus credits equal the \$65,000.00 paid in.
   - The work **agrees**
6. Replacement 0094173-R1 must be accepted on 26-0417 although that agreement closed on 30 September, because C2.4 and C4.4 allow one replacement on the same agreement for a void ticket; any other new ticket on it must be refused. It is charged \$1,280.32 as sawtimber at 24.60 and 24.10.
   - The work **agrees**
7. Contract powers: no proxy, owner override or pause of payouts; the operator only opens and closes agreements; the scale key only records; voids, disputes, acceptances and money movements need the member's current main address looked up in the registry; balances and parties are held by member number so a changed address keeps its money. Suspension blocks only being named in or accepting an agreement and a mill's recording.
   - The work **agrees**
8. settle() passes over keys that are unknown, early, disputed, void, already settled, repeated or short of deposit, without reverting the batch. Payees draw their own credit, state changes come before token transfers, and the token balance always covers deposits plus unpaid credits. One cent is 10,000 token units.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
