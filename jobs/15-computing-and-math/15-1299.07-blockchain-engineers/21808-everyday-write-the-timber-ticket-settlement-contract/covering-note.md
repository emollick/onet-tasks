**The contract, tests, UAT script and week 40 workbook are written, but nothing has been compiled yet.** My machine has no Foundry or solc and no way to download them. Before Olga Shaw runs anything on the 22nd, someone needs to run `forge fmt --check`, `forge build` and `forge test` in the repository, and all three must be clean.

In their place I wrote a type checker and simulator for the Solidity used here.
- **Tests:** all 58 pass in it, including the invariants and the week 40 replay. They also caught every fault I planted in the contract.
- **Script:** I ran it against stand-in contracts only.
- **Not checked:** real compiler output, gas use and formatting.

**Week 40 result** (the contract matches a separate calculation from the Schedule to the cent)

| | Tickets | Mills' charges |
|---|---|---|
| Settled | 56 | $55,422.45 |
| Recorded, still in review | 5 | $4,237.80 |
| Disputed | 2 | $1,849.82 |
| Void | 3 | released |

| Mill | Deposit remaining | Committed | Could take back |
|---|---|---|---|
| 1104 Bayou Canot | $5,089.35 | $3,720.89 | $1,368.46 |
| 1109 Escatawpa | $4,488.20 | $2,366.73 | $2,121.47 |

**For Keisha Lopez:** her paper figures may differ on five tickets that were still in review at the 06:00 run.
- BCF-118307, -118310, -118316 and -118322 were scaled on Saturday but reached the ledger on Monday, after the gateway outage. Their 72 hours ended at about 08:40 on the 8th.
- 0094173-R1 was recorded on Monday at 11:40, so its review ended at 11:40 on the 8th.

**For Olga Shaw:** the script has three steps, with the commands at the top of the file: rehearse, deploy, record. The record step is separate because Foundry simulates a script before sending it, so a record written during the deploy would show the wrong block number.

**Where the Schedule left room, I chose:**
- The 72 hours have passed at exactly 72:00:00. From that second a ticket can be settled and no longer disputed.
- A party that withdraws a dispute may dispute again within the 72 hours.
- The forester's fee can be set to a hundredth of a percent.
- A ticket with no number, scale time or image digest is refused.
- Settlement dollars sent by plain transfer, not through `payDeposit`, cannot be recovered, because C7.2 leaves no one the power to move them.
- The registry and token addresses are fixed at deployment but not marked `immutable`. Marking them would stop members matching our published code hash to their own build.

The `src`, `test` and `script` folders match the repository layout, so they can be copied in at the root. The replay test also needs the seven files in `test/fixtures`.

Files are in output/:
- src/TicketSettlement.sol
- test/TicketSettlement.t.sol
- test/fixtures/
- script/DeployTicketSettlement.s.sol
- week40_replay.xlsx
