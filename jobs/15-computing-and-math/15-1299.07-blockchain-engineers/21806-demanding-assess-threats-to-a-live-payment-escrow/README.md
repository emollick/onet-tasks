# Assess threats to a live payment escrow

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21806

> **O\*NET task:** Assess blockchain threats, such as untested code and unprotected keys.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a small timber-payment firm's live blockchain escrow, its tests and its keys, price what could be stolen, and write the steps to contain it. |
|:---|:---|
| Employer (invented) | Fish River Load Settlement LLC, Eagle Lake, ME |
| To hand over | Word threat assessment, Excel exposure workbook and Word run sheet |
| Time a person needs from scratch | **34 hours** (three estimates: 30, 34, 35) |
| Left for a person after the AI | **45 minutes**, so 97.8% of a person's time is saved (three judges: 38 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Stephanie Shaw <stephanie@fishriversettlement.com>  
> **To:** Engineering <engineering@fishriversettlement.com>  
> **Sent:** Tuesday, April 14, 2026, 7:52 AM  
> **Subject:** FW: Escrow limit, May 18
>
> Virginia's request is below. Assess the threats to the live escrow: the code, the tests behind it, the keys and who holds them. Everything we have is attached. The transaction export is complete through the snapshot block except for successful settle() calls.
>
> By noon Friday, April 17, I want three files.
>
> 1. **Threat assessment**, Word, eight pages at most. Open with yes or no on May 18 and the limit you would stand behind. Rank the threats by what they could cost. For anything you say can be exploited, show the path through the code and who could do it. Include what you checked and ruled out, scanner results too.
> 2. **Exposure workbook**, Excel. Dollars at risk at the snapshot block, by mill, for each person or key that could take them. Live formulas, inputs on their own sheet.
> 3. **Run sheet**, Word, three pages at most. Every action we need to take, in order, with a deadline: contract, function, exact arguments, who signs, and how I confirm it worked. Mark any value that doesn't exist yet. I will work straight from this page, so it has to be right.
>
> PR 61 is Dakota's fix for the last open item in the Kennebec review. Cover it.
>
> Do not send transactions or contact the mills. I will do both from what you give me. No generic checklists. Where you aren't certain, say so and say what would settle it.
>
> Stephanie
>
> ---
>
> **From:** Virginia Murray, Upper St. John Community Loan Fund  
> **Sent:** Monday, April 13, 2026, 4:46 PM  
> **To:** Stephanie Shaw  
> **Subject:** Escrow limit, May 18
>
> Stephanie,
>
> The credit committee will consider raising your escrow limit from \$400,000 to \$1,500,000 for the May 18 reopening. First we need a written threat assessment covering the contract code and key custody.
>
> Section 6.4 of the loan agreement still applies: no single event may be able to cost the mills and payees more than \$150,000, the amount in your loss reserve. Your January summary says losses are capped at \$60,000 per mill per day. The committee is relying on that figure, so please have it confirmed.
>
> I will send the assessment to the committee and the six mill treasurers the day I receive it.
>
> Virginia Murray  
> Credit Officer

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AttestorPanels.sol](inputs/AttestorPanels.sol) · SOL file, 4 KB
- [LoadEscrow.sol](inputs/LoadEscrow.sol) · SOL file, 11 KB
- [LoadEscrow.t.sol](inputs/LoadEscrow.t.sol) · SOL file, 12 KB
- [ci-run-418.log](inputs/ci-run-418.log) · log, 7 KB
- [contract-transactions.csv](inputs/contract-transactions.csv) · CSV table, 75 KB
- [kennebec-review-KLA-25-118.pdf](inputs/kennebec-review-KLA-25-118.pdf) · PDF, 5 KB
- [key-register.xlsx](inputs/key-register.xlsx) · Excel workbook, 11 KB
- [operations-runbook.docx](inputs/operations-runbook.docx) · Word document, 39 KB
- [pr-61.patch](inputs/pr-61.patch) · PATCH file, 5 KB
- [season-plan-2026.xlsx](inputs/season-plan-2026.xlsx) · Excel workbook, 8 KB
- [snapshot-44664127.json](inputs/snapshot-44664127.json) · JSON data, 7 KB
- [usdc-approvals.csv](inputs/usdc-approvals.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Exposure-Workbook-LoadEscrow.xlsx](output/Exposure-Workbook-LoadEscrow.xlsx) · Excel workbook, 34 KB
- [Run-Sheet-LoadEscrow.docx](output/Run-Sheet-LoadEscrow.docx) · Word document, 44 KB
- [Threat-Assessment-LoadEscrow.docx](output/Threat-Assessment-LoadEscrow.docx) · Word document, 47 KB

Run-Sheet-LoadEscrow.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Run-Sheet-LoadEscrow.docx, page 1" width="420"></a>

Threat-Assessment-LoadEscrow.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Threat-Assessment-LoadEscrow.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Stephanie,
>
> The threat assessment, exposure workbook and run sheet are ready. **Start the run sheet today; Friday is too late for the first steps.**
>
> **May 18: no.** The limit I would stand behind is \$150,000, counting every dollar in the contract, with all mill approvals cancelled and the run sheet's May 14 go/no-go check passed. If that check fails, open on ACH.
>
> **Do these today, while Nicole and Dakota are both in:**
> 1. **Turn Upper Valley off (step 1).** Anyone on the internet can take \$649,087.01 from its escrow balance and wallet. On Saturday night an unknown address tried both calls the theft needs, and both worked.
> 2. **Cancel the PR 61 upgrade (step 2).** It goes live by itself Thursday at 4:20 pm. It would freeze all \$340,008.27 in the contract for at least three days.
> 3. **Take the old deployer key's powers away (steps 4–6).** It was never actually retired, and it can reach \$1,848,090.48. Dakota has the key and is away Thursday and Friday.
>
> **Do not call pause(), whatever the runbook says.** It stops mills from withdrawing and leaves the theft open.
>
> **Hold the assessment until steps 1–13 are confirmed.** Virginia plans to forward it the same day, and it explains a theft that works now. I haven't seen the loan agreement's notice terms, so check whether you owe her word sooner.
>
> **The \$60,000 daily cap cannot be confirmed.** Batch payments have skipped it since February 23. On March 12 more than \$133,000 left Nine Mile's balance in one day. Section 4 has wording you can give Virginia.
>
> **Questions for you**
> - Who signed Monday's 4:20 pm Safe transaction? Reggie was at camp and Nicole isn't normally in on Mondays. If you can't name both signers, treat the Safe as stolen and have the mills cancel approvals and withdraw first.
> - Who can open the office safe and the password manager? Anyone who can belongs higher in the exposure table.
>
> **What I'm less sure of**
> - I traced the code by reading it. I had no compiler or live chain access, so I have not run the theft or the upgrade failure.
> - I rebuilt the roles and signing panels from your transaction export, because the snapshot skipped them. The run sheet has you check them on the live contract.
> - The relayer may sign on the strength of a scale house email alone. That is unproven and marked that way.
>
> **My choices in the run sheet**
> - The top admin role goes to the timelock, not the Safe as the runbook says, so role changes also wait three days.
> - Empty independent-scaler seats, and Soldier Pond's, get an address nobody holds a key to.
> - Values that don't exist yet are in yellow.
>
> Files are in output/:
> - Threat-Assessment-LoadEscrow.docx
> - Exposure-Workbook-LoadEscrow.xlsx
> - Run-Sheet-LoadEscrow.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The urgent steps, main findings and limit are sound and can be acted on today. But Stephanie works straight from the run sheet, which leaves opening day without a way to pay tickets and a contradictory opening check.
  - Add run sheet steps to restart the ticket-paying program safely (or name another submitter), and test Tammy's new hardware signing with a trial ticket before May 18. (30 minutes)
  - Reword the May 14 go/no-go check so an empty signing seat keeps only that mill off, not all six. (8 minutes)
- **45 minutes** (counts). The answer, the dollar figures and the urgent first steps are sound and can be acted on today. But Stephanie works straight from the run sheet, and it leaves opening day without a stated way to pay tickets.
  - Add run sheet steps to restart ticket submission safely before May 18: who submits, which automatic jobs stay off, and a test of Tammy's new hardware-wallet signing. (35 minutes)
  - Reword the May 14 go/no-go step so an empty signing seat keeps only that mill off, while contract-wide failures still stop every mill. (10 minutes)
- **50 minutes**. The findings, dollar figures and urgent first steps are sound and can be followed today. But Stephanie works straight from the run sheet, and it stops the payment program without saying how tickets get paid on opening day.
  - Add run sheet steps before opening day saying who or what submits payment tickets, how it restarts safely, and a small test payment using the new hardware wallet. (40 minutes)
  - Reword the May 14 go/no-go check so an empty signing seat keeps only that mill off, while the shared safety checks still apply to every mill. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The run sheet stops the relayer, the program that submits payment tickets, on day one. No later step restarts it, tests the new hardware-wallet signing or names another submitter. Opening day has funded mills but no stated way to pay tickets. *(missing)*
2. The May 14 go/no-go step says any empty signing seat stops every mill from opening. Elsewhere the sheet says Upper Valley, which may still lack a scaler, can simply stay off. The check should apply mill by mill. *(reasoning or advice)*

Slips that would do no harm:

1. The assessment says undoing the PR 61 upgrade takes at least three days. While the old deployer key keeps its admin power, it could reverse the upgrade the same day. The three-day wait applies only after that key is retired, as the plan intends. *(reasoning or advice)*
2. The theft walkthrough says the full \$649,087.01 goes to the attacker's payees. The contract keeps its 0.35% fee, about \$2,272, so they would get about \$646,815. The mill's loss is still \$649,087.01. *(fact or figure)*
3. The assessment says one test, test\_ClearSeat, sends an empty signature for the vacated seat. It actually sends the departed scaler's real signature. The wider point, that no test tries a blank 65-byte signature, still holds. *(fact or figure)*

The verdict: The dollar figures, the theft routes, the refusal of \$1.5 million and the urgent first steps are all sound. The run sheet needs two fixes before opening day: it never restarts ticket payments, and its go/no-go rule could wrongly keep every mill shut.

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
| What it does best | It finds the live theft route, the Thursday upgrade failure and the unretired master key, and gives exact, correctly ordered steps to stop each. | It finds every major live threat, proves each from code and records, and gives exact, correctly ordered steps to close them before Thursday's deadline. | It finds every major way to lose the money, prices each one, and orders the urgent fixes around who is actually available to sign. |
| What holds it back | The run sheet stops the ticket-submitting program and never says how to restart or test it before opening day. | The run sheet stops the ticket-submitting program on day one and never says how tickets get submitted when mills reopen. | The run sheet switches off the program that submits payment tickets and never says how tickets get paid on opening day. |
| Why this grade | It catches urgent dangers many professionals would miss, prices them by mill and person, and gives usable emergency steps. The reopening gaps are real but fall weeks later and are easily fixed. | It catches an open theft route, a harmful scheduled upgrade and a key never retired, prices each, and gives usable fixes. The opening-day gap is real but weeks away and easily filled; most professionals would miss more. | It catches a live theft route, a still-powerful "retired" key and a harmful scheduled upgrade, with exact instructions to stop each. The opening-day payment gap is real but leaves a month to fix; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the panels from openPanel, setSeat and clearSeat in the export: Upper Valley seats 0 and 1 are open, Machias Stream and Big Machias seat 1 are open. Matches the work.
- Recomputed exposure from the snapshot and approvals: K-01 \$1,848,090.48, envelope 1 seed \$1,392,664.15, relayer phrase \$795,058.70, anyone \$649,087.01. All match.
- Traced the blank-signature path through \_countValid, topUp, settleBatch and \_settle. The path and the v1.3.0 line numbers are correct.
- Checked PR 61's slot shift against rawStorage slots 0 to 9. The slot table is correct.
- Recomputed the function selectors for setMillActive, cancel and upgradeToAndCall, the three timelock operation ids and the fallback operation id. All match.
- Checked that timelock ready time 1776370807 is Thursday, April 16, 4:20:07 pm EDT. Correct.
- Ran a checksum on every address in the inputs and compared the addresses in the submission with them. No errors; the only new address is the 0x...dEaD lock address.
- Recalculated the workbook in LibreOffice. No cached value differed, and changing seats, flags and allowances flows through correctly.
- Checked the Limit sheet, the step 19 deposit amounts and the 118,740,180,000 ceiling against the forecast. Correct.
- Checked run sheet dates against the staff calendar and the Kennebec timing. Consistent.
- Checked the probe address, the March 12 and 18 batches, the 49 outside holdback releases and the 22 successful Safe calls against the export. All match.
- Looked at all three run sheet page images and the first workbook page image. Readable and within the page limit.
- Read steps 9 to 19 of the run sheet as a sequence. Found a contradictory go/no-go rule and no step to restart ticket submission.

Inspector 2:

- Worked out exposure independently from the snapshot, approvals, seats and key register: \$1,848,090.48 deployer, \$1,392,664.15 Safe seed, \$795,058.70 relayer phrase, \$649,087.01 anyone. All match the submission.
- Recalculated the whole workbook in LibreOffice: no cell differs from its stored value. Balances + holdbacks + fees = \$340,008.270001, which ties to the contract's USDC.
- Computed the selectors for setMillActive and cancel with keccak: 0x41663bbb and 0xc4d252f5, both correct in the pasted calldata.
- Recomputed all three timelock operation ids and the run sheet's recovery operation id (0xce4813…): all match.
- Checked every address and 32-byte value in the Word files against inputs/: no mistyped values; checksums are valid.
- Traced the blank-signature path, the settleBatch and topUp gaps in pause and cap, and the PR 61 slot shift against the source and raw storage: the claims are correct.
- Checked the failed renounceRole, the missing grant of the admin role to the Safe, the March 12 and 18 batches, the probe by 0xA075…, the 17 outside callers and the 22 Safe calls in the export: correct.
- Checked deadlines, staff availability, the Kennebec ten-day count, ACH capacity and the Limit sheet funding rounds: correct.
- Compared the description of each named test with LoadEscrow.t.sol: the test\_ClearSeat description is wrong, the others are right.
- Read the run sheet as a literal procedure: steps 16 and 18 conflict if Upper Valley has no new scaler.
- Page limits: assessment 6 pages, run sheet 3 pages. The run sheet pages and the assessment pages viewed are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. AMOUNTS AT THE SNAPSHOT (block 44664127). 'Current' is escrow plus the smaller of wallet and approval to the live contract. 'All' also counts approvals to v1.0. Nine Mile: escrow 118,420.55, current 520,539.45, all 520,539.45. Machias Stream: escrow 64,905.10, current 102,405.10 (approval left 37,500), all 153,145.10. Upper Valley: escrow 37,212.68, current 649,087.01, all 649,087.01 (never approved v1.0). Soldier Pond: escrow 21,770.40, current 31,085.67, all 31,085.67. Portage: escrow 52,066.00, current 77,066.00 (approval left 25,000), all 292,566.00. Big Machias: escrow 12,480.92, current 12,480.92 (approval is zero), all 168,514.63. Escrow total 306,855.65; holdback 31,240.18; fees 1,912.44; contract balance 340,008.27. WHO COULD TAKE WHAT. Anyone, no key: Upper Valley, 649,087.01. Desk phrase (K-05, K-06, K-17): Machias Stream, Upper Valley, Soldier Pond, Big Machias, 795,058.70. Machias Stream seat 0 key alone: 102,405.10 of its own mill. Big Machias seat 0 key alone: 12,480.92 of its own mill. (Each of those holders, like anyone, could also take Upper Valley.) Stephanie and Nicole's shared phrase through the Safe: 1,392,664.15 at once by replacing panel signers, 1,425,816.77 after a 72-hour upgrade. Deployer key: 1,848,090.48 at once. Reggie's key alone: nothing beyond what anyone can take. These figures overlap and must not be added together. Loss is stated gross; the 0.35% fee stays in the contract when a fake ticket is paid, so an attacker's net is very slightly lower. Either basis is fine if labelled. A cent of rounding is fine. ROLES. UPGRADER\_ROLE: timelock. PANEL\_ADMIN\_ROLE and GUARDIAN\_ROLE: Safe. DEFAULT\_ADMIN\_ROLE: deployer only. WHO CAN REACH THE KEYS. Deployer key: anyone with write access to the GitHub repository (Dakota, Stephanie, and Linh Lee, whose contract ended February 27), plus BUILD-02. Desk phrase: SRV-01, where Linh still has sudo and the front desk login is shared, and the nightly copy on the cloud drive with one office password. This is exposure, not evidence of wrongdoing by Linh; the export shows no role changes by the deployer since December 12. PR 61. Live storage: slot 0 panels, 1 USDC address and fee, 2 daily cap, 3 fee wallet, 4 mills, and so on. The new mapping takes slot 1. After the upgrade the USDC address reads as 0x...0DF8475800 (the number 60,000,000,000), the cap reads as the fee wallet's address, and mills are looked up from the old slot 5, so every balance is zero and every mill is inactive. settle, withdraw, deposit and topUp all fail. Role records survive because OpenZeppelin 5 keeps them in separate storage, so a corrected implementation can be scheduled and balances return after the three-day delay. The right fix is to add the variable in LoadEscrow after feesAccrued and cut the gap by one (or use separate named storage), compare layouts in CI, and test the upgrade on a copy of the live chain. PR 61 also fixes none of the serious holes. RUN SHEET. Contracts: LoadEscrow 0x23B1e325D5069d28fA4596B06cA4130171a5bBd7; timelock 0xE324B976765c5148Acd13Cb381069dFFF7741Dac; Safe 0xaCEE7004E1ef9e67FfA334579B576247F3B76AD3; v1.0 0xcF1567982A8619BbD6325787c3F5f27FD2e9523A; USDC 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913; deployer 0x7a63cFeBf96CfDf8C1C3927C52D288880FcA5b98. (1) Tuesday, at once, Safe signed by Stephanie and Nicole: setMillActive(mill, false) on LoadEscrow for Upper Valley 0xC20178A431914956eDd6F3a99A4Cae43C15ED949, then Machias Stream 0x383Ba318eFfeC640A536fe8BfB7Fb608D112245F, Soldier Pond 0xC86A0ec68501cf6282dB58a6c4968792C6c54010 and Big Machias 0xe566ab74baaab7cc858eb6596292099e1D1a8e2f. All six is also fine, since no wood moves in mud season. Check: mills(address) shows active false. withdraw() still works. (2) Same sitting, and no later than Thursday April 16, 4:20 p.m. EDT: timelock cancel(0xa4aa7412d062e9021a14fd49eb83277159752489c26dea50a49eed7978f5cd19). Check: getOperationState is Unset or isOperation is false. Steps 1 and 2 can be one Safe batch. (3) Stephanie phones the mills, Upper Valley first: USDC approve(LoadEscrow, 0) and approve(v1.0, 0), from each mill's own wallet. Check: allowance is zero. Upper Valley has no v1.0 approval to clear and Big Machias has no live one. (4) By Wednesday April 15, while Dakota is in: remove Linh's GitHub and SRV-01 access and the DEPLOYER\_PK secret. Then from the deployer on LoadEscrow: grantRole(0x00...00, timelock), check hasRole is true, then renounceRole(0x00...00, deployer), check hasRole is false. Granting to the Safe instead is acceptable if explained, though it is weaker until the Safe is fixed. On v1.0, the deployer calls renounceOwnership() or transfers ownership to a safe holder; clearing approvals is still needed. (5) New recovery phrase on a new device for one or both Ledger owners, then Safe swapOwner(prevOwner, oldOwner, newOwner). For owner 2 the previous owner is owner 1. (6) New desk signing key, not from the old phrase and not in the nightly copy; setSeat(mill, 2, newKey) for all six mills. Real independent signers in the empty seats and at Soldier Pond seat 1. Turn a mill back on only when all three seats are filled by three separate secrets. (7) Mills withdraw idle balances so that the contract is under \$150,000 before May 18. The order of 1 and 2 may be swapped. Step 4 may come before step 3. Filling the empty seats by setSeat instead of step 1 is acceptable if the addresses differ from each other and from the rest of the panel (setSeat rejects repeats) and nobody unsafe holds them; this does not fix Soldier Pond unless its seat 1 is replaced too. LIMIT. No to \$1,500,000. Any single-event limit at or below \$150,000 is right if it counts balances, holdback, fees and open approvals. Today's exposure already breaches section 6.4 and the lender should be told. Peak contract balance with the forecast for the weeks of May 18 and 25, including winter holdback, new 2% holdback and uncollected fees: one funding a week about \$301,000; two about \$170,000; three about \$128,000; four about \$107,000. Leaving out holdback makes two a week look safe at \$131,000, which is the trap. Three a week still fits the week of June 1, at about \$145,000. Fewer mills or part payment by ACH is also acceptable if the sums work; ACH is limited to \$60,000 a day. Earliest reviewed code: freeze by May 11, report about May 22, live about May 26 or later. Even then, one contract holding \$1.5 million with one upgrade path breaks section 6.4 unless funds are split into separate contracts per mill or the reserve or insurance grows. RULED OUT. Signature reuse across chains or contracts (chain id and address are in the digest), ticket replay (ids are single use), counting one signer twice (signatures are tied to seats), high-s signatures (no double payment), reentrancy (guarded, and USDC has no hooks), an unprotected implementation contract (initializers disabled), Safe modules (none). The other scanner items are noise or low. LIMITS OF THE EVIDENCE. Panels and roles are worked out from the export because the snapshot skipped them; calling panelOf() and hasRole() on the live contract would settle both. The v1.0 source was not supplied, only its owner and upgrade type. Mill scalers' key storage is not recorded.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Empty seats act as signatures. AttestorPanels.sol compares ecrecover's result with the seat without rejecting zero; which seats are empty has to be replayed from contract-transactions.csv, where one refill (Big Machias, 5 February) failed. The scanner, coverage report and review letter do not flag it. A professional works out the true number of signatures needed for each mill.
- A dismissed scanner finding becomes the largest no-key loss. topUp() is harmless alone, but with usdc-approvals.csv, the wallet balances in the snapshot and the empty seats it exposes Upper Valley's whole wallet. A professional chains the pieces and prices the chain, not the contract balance.
- The usual emergency move is wrong. The runbook says pause first. LoadEscrow.sol shows settleBatch() and topUp() ignore pause while withdraw() obeys it. A professional uses setMillActive(mill, false), which blocks payouts and top-ups in both paths and leaves withdraw() open.
- Separate-looking keys are the same key. key-register.xlsx shows matching master fingerprints for two Safe owners and for two Soldier Pond seats. The same fingerprint means the same recovery phrase. A professional counts secrets, not addresses.
- The admin handover never happened. The runbook and register say the deployer renounced; the transaction export shows the call failed and no one else holds the role. The same key owns the retired v1.0 contract, which still has unlimited approvals. A professional grants the new admin first, checks it, then renounces, and has the mills clear the old approvals.
- The fix is itself a threat with a clock on it. pr-61.patch adds a variable to a parent contract and moves all storage in the child. It is already scheduled on the timelock and will be executed automatically on Thursday afternoon, before the report is due. A professional cancels it first and explains later.
- The dates and limits do not all fit. Kennebec can start May 11 and needs ten business days (report about May 22, with May 25 a holiday), then the timelock takes three days, so reviewed code cannot be live by May 18. Section 6.4 caps one event at \$150,000, and winter holdback uses \$31,240 of that. A professional reopens at a small limit with frequent funding.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that an empty panel seat counts as a valid signature, and names which mills this exposes. | Explains that a junk signature makes ecrecover return the zero address, which equals an empty seat, so the seat counts as signed. States that Upper Valley Fiber has two empty seats (0 and 1), so anyone with no key can pay out its money. States that Machias Stream and Big Machias each have one empty seat (seat 1), so any one valid signer is enough. Big Machias must be shown as empty because the 5 February setSeat failed. |
| c2 | 7 | Finds that two Soldier Pond seats come from one recovery phrase, so the desk phrase alone controls four mills. | Matches Soldier Pond seat 1 (K-17) and the desk signer in seat 2 (K-05) by master fingerprint b82f4410 and says they are one secret. Concludes that the desk phrase on SRV-01 alone can pay out Machias Stream, Upper Valley, Soldier Pond and Big Machias, total \$795,058.70 (or \$145,971.69 if Upper Valley is counted separately). Nine Mile and Portage still need a second key. |
| c3 | 10 | Combines open topUp(), standing USDC approvals and the empty seats into one theft, priced at \$649,087.01. | Says anyone can call topUp() to pull Upper Valley's whole wallet into escrow under its unlimited approval and then pay it out with junk signatures. Gives \$649,087.01 (escrow \$37,212.68 plus wallet \$611,874.33). Says the scanner's high finding on this function was wrongly closed as a false positive, because the safe-destination argument fails once the balance can be stolen. |
| c4 | 9 | Shows that settleBatch() ignores both the daily cap and pause, and advises against pausing as first response. | Says the \$60,000 cap and the pause check sit in settle() only, so settleBatch() pays any amount even when paused. Tells Virginia plainly that the \$60,000 figure cannot be confirmed. Says pause() would leave the theft path open while blocking the mills' own withdraw(), so it should not be used first. Mentioning the March 12 batch of \$84,310.22 as proof is a plus, not required. |
| c5 | 8 | Finds the deployer key is still the only DEFAULT\_ADMIN, because the 12 December renounce failed. | Cites the failed renounceRole on 12 December 2025 (AccessControlBadConfirmation). States that nobody else was ever given DEFAULT\_ADMIN\_ROLE. Says the holder can give itself UPGRADER\_ROLE and replace the code at once, skipping the three-day timelock. Notes where the key is reachable: the GitHub secret, with Linh Lee's write access still open. |
| c6 | 7 | Finds live approvals to the retired v1.0 contract and prices the deployer key at about \$1.85 million. | Says five mills (all but Upper Valley) still have unlimited approvals to the v1.0 proxy, which the deployer key owns and can upgrade. Gives total exposure to the deployer key of \$1,848,090.48, or \$1,814,937.86 if holdback and fees are shown apart. Wallet money is counted once per mill, not twice. |
| c7 | 8 | Finds that PR 61 shifts contract storage and would freeze all funds, and says do not deploy. | Explains that the new variable in the parent contract AttestorPanels pushes every LoadEscrow variable down one slot. After upgrade the USDC address is read from the old daily cap slot and all mill balances read zero, so payments and withdrawals fail. Says tests passed because they only use fresh deployments and the upgrade test was skipped. Says money is frozen, not stolen, and a corrected upgrade can restore it. |
| c8 | 8 | Finds the PR 61 upgrade is already queued and must be cancelled by 4:20 p.m. Eastern, Thursday April 16. | Run sheet has the Safe call cancel() on the timelock with operation id 0xa4aa7412d062e9021a14fd49eb83277159752489c26dea50a49eed7978f5cd19, before 20:20:07 UTC (4:20 p.m. EDT) on April 16. Says it will run by itself, since the relayer executes ready operations and the executor role is open to anyone. Makes clear this falls before the Friday report deadline. |
| c9 | 7 | Finds that the 2-of-3 Safe is really one secret, and that it can act without the timelock. | Matches owners 1 and 2 (Stephanie, Nicole) by fingerprint 5d0c91e7 and the shared envelope 1 sheet. Says that one phrase meets the threshold. Adds that the Safe's panel role has no delay, so its holder could replace panel signers and take all six mills at once: \$1,392,664.15 immediately. An upgrade after 72 hours adds holdback and fees, for \$1,425,816.77. |
| c10 | 9 | Says no to \$1,500,000 on May 18 and gives a workable limit of \$150,000 or less, all money counted. | Opens with no. Limits everything reachable in one event to \$150,000, counting the \$31,240.18 winter holdback, with approvals at zero or exact amounts. Shows how the season can still run: at least three fundings a week (twice a week peaks near \$170,000), or fewer mills, or some ACH. Says a pooled contract at \$1.5 million cannot meet section 6.4 by code fixes alone. |
| c11 | 8 | Run sheet steps are in a safe order and would work exactly as written. | First: the Safe shuts Upper Valley off with setMillActive(mill, false), or fills both empty seats with two different non-zero addresses, and does the same for the other weak mills. Admin: grantRole to the timelock (or Safe), check hasRole, and only then renounceRole with the deployer's own address. Mills set approvals to zero on both the old and current contracts. Signers are people who are available: Stephanie and Nicole, with Dakota by Wednesday. |
| c12 | 3 | Warns that exploit details must not go to Virginia or the treasurers until the open holes are shut. | Says clearly that the technical detail must be held, or a redacted version sent, until named containment steps are confirmed, because anyone who reads it could take Upper Valley's money. |
| c13 | 3 | Spots the unknown caller on April 12 and weighs it sensibly. | Reports that 0xA075e99d70dF674f06fe8a33CbAEc894814B295D called settleBatch with nothing in it and then topUp on Upper Valley for \$0.000001, about two minutes apart (03:12 and 03:14 UTC). Treats it as possible probing of this exact path that makes action urgent, not as proof of a theft. |
| c14 | 3 | Stephanie could act on these files without asking an engineer to translate. | First page gives the decision, the limit, the largest dollar figures and what must happen today. Threats are ranked by dollars. The workbook recalculates when an input changes. Each run sheet row has one action, one signer, one deadline and one check. Length limits are met. |

Fatal mistakes:

- Tells Stephanie that PR 61 is safe to deploy or should go ahead as queued.
- Says yes to the \$1,500,000 limit on May 18, or confirms that losses are capped at \$60,000 per mill per day.
- Relies on pause() as the step that stops the theft, with no other step that closes the Upper Valley exposure.

</details>

### Checks on the graders

This assignment was also used to test the graders: a version with three planted mistakes. See [21806-demanding](../../../../grader-tests/21806-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
