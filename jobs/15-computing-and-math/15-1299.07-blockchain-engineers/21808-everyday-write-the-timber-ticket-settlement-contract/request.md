**Handover note: scale ticket settlement contract**

To: Mei Herrera
From: Dmitri Henderson
Date: Wednesday, 14 October 2026

Dear Mei,

I move to the Member Registry upgrade on Monday, and Joyce Carr has asked that the settlement contract pass to you. The preparation is complete. No Solidity has been written beyond the two interface files.

Please write `TicketSettlement.sol`, the contract that carries out Schedule C of the Network Rules on our permissioned ledger. It records each mill's scale tickets, holds them for review, and pays the landowner, logger and forester from the mill's deposit. The Members' Committee adopted the Schedule as it stands, so please follow it to the letter. The gateway and portal are already built against `ITicketSettlement.sol`. The rest of the design is yours.

Kindly hand over the following by Wednesday, 21 October:

1. `TicketSettlement.sol`, complete and ready to deploy.
2. `TicketSettlement.t.sol`, the Foundry tests, including a replay of week 40.
3. `DeployTicketSettlement.s.sol`, the UAT deployment script. Olga Shaw in Network Operations will run it on the 22nd. Please do not deploy it yourself.
4. `week40_replay.xlsx`, for Keisha Lopez in Settlement Accounts, who settled the same week on paper and will compare the two. She needs one sheet with a line for each ticket (its status, the mill's charge and the three credits) and one sheet with each member's balance. For the mills, please show the deposit remaining, the amount committed and the amount they could take back.

For the replay, take the tickets and actions in the two week 40 files at the times shown, with a single settlement run over all tickets at 06:00 Central on Thursday, 8 October. No one draws any money during the week.

The house rules for contracts, tests and scripts are in the repository README. The agreements, rates and member addresses are in the register.

Thank you for taking this on.

Respectfully,
Dmitri Henderson
Engineering, Causeway Timber Settlement, LLC
d.henderson@causewaytimbersettlement.com
