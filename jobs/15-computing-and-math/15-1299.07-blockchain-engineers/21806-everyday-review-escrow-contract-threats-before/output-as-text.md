# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DeliveryEscrow-2.3.0-threat-review.docx

[Open the file](output/DeliveryEscrow-2.3.0-threat-review.docx) · Word document, 53 KB

**Threat review: DeliveryEscrow 2.3.0**

| **Release**  | 2.3.0 (tag v2.3.0-rc2, commit 8f41c2e), planned for Thursday 2/19/2026, 10 AM  |
|--------------|--------------------------------------------------------------------------------|
| **Reviewer** | \[name to be filled in\]                                                       |
| **Date**     | 2/16/2026                                                                      |
| **For**      | Aaron Rogers, Angela Patterson. Fixes: Kwame Hudson, Jason Hansen, Ashley Ryan |
| **Network**  | Base mainnet, USDC                                                             |

#### 1. Decision

**No-go for Thursday 2/19. Three things also cannot wait until Thursday.**

**Do these first.** The first two threaten the contract that is running now, whether or not we ship.

| **What**                                                                                                                                                                                                                                                                          | **Who**                                 | **By**      |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|-------------|
| **Cancel the old pilot signing key.** We retired it in November 2024 but the live contract still accepts it. It sits in our code history, where 31 people can read it, 6 of them contractors. Any one of them can sign a made-up scale ticket and pay themselves. (TR-2026-02-03) | Aaron and Anna sign; Ashley prepares it | Today, 2/16 |
| **Replace the live signing key.** Since 1/14 a copy has been on the staging server, which 23 people can log in to, 8 of them contractors. Same risk. (TR-2026-02-04)                                                                                                              | Jason                                   | Tue 2/17    |
| **Turn off the release workflow and take its key out of GitHub.** Today, pushing any branch named release/… puts whatever is on it live, with nobody approving it. (TR-2026-02-07)                                                                                                | Ashley                                  | Today, 2/16 |

**How much is at risk:** \$1,846,220.37, the escrow held on 2/12/2026 across 41 open contracts. Either signing key could draw up to all of it. If the pilot key is not cancelled tonight, have on-call pause the contract until it is.

**Why we should not ship.** Two faults in the new code lose money in everyday use. All 12 tests passed because none of them tries either case.

- **The same load can be paid twice, or twenty times.** The new batch payment never checks whether a ticket was already paid. One \$9,315 ticket could draw \$204,930 out of a \$207,000 contract. The buyer loses. (TR-2026-02-01)

- **Deferred money is promised but not set aside.** A buyer can close the contract and take it all back. The grower’s January payment then comes out of other buyers’ escrow, and whoever is last in line goes short. (TR-2026-02-02)

**When we can ship.** The code fixes are small. If Kwame cuts rc3 by Friday 2/20 and it passes the checks in section 7, the earliest date I would support is Thursday 2/26, 10 AM. That date needs one new exception from Aaron, for the signing key.

**What we need from you.**

- **Aaron:** sign the pilot-key change today. By Wednesday 2/18, name a replacement for Jorge Phillips on the Safe (TR-2026-02-08). Decide on the exception in TR-2026-02-04: the last one ran out on 1/31 with the work not done.

- **Angela:** by Wednesday 2/18, tell Kwame whether the 41 contracts already open should pay the new 0.25% fee. As built, they will. (TR-2026-02-14)

**All findings**

| **ID**        | **Severity** | **Finding**                                     | **Status**                             |
|---------------|--------------|-------------------------------------------------|----------------------------------------|
| TR-2026-02-01 | Critical     | Batch payment pays the same ticket again        | Open, blocks release                   |
| TR-2026-02-02 | Critical     | Deferred money is not set aside                 | Open, blocks release                   |
| TR-2026-02-03 | High         | Retired pilot key can still sign tickets        | Open, live now, due 2/16               |
| TR-2026-02-04 | High         | Live ticket-signing key is also on staging      | Open, live now, exception expired 1/31 |
| TR-2026-02-05 | High         | Anyone can set the fee during the upgrade       | Open, blocks release                   |
| TR-2026-02-06 | High         | Deployer key still has full control             | Open, blocks release                   |
| TR-2026-02-07 | High         | Any release branch deploys with no approval     | Open, switch off 2/16                  |
| TR-2026-02-08 | Medium       | One Safe signer is in a shared password vault   | Open, due 2/20                         |
| TR-2026-02-09 | Medium       | Emergency withdrawal can move growers’ money    | Accepted to 3/31/2026                  |
| TR-2026-02-10 | Medium       | Upgrade itself has no automated test            | Open, overdue, due 2/20                |
| TR-2026-02-11 | Medium       | Deferred payout and fee have never been tested  | Open, due 2/20                         |
| TR-2026-02-12 | Medium       | Buyer can close before the last loads are paid  | Open, due 2/20                         |
| TR-2026-02-13 | Medium       | A bad date on a ticket locks the grower’s money | Open, due 2/20                         |
| TR-2026-02-14 | Medium       | New fee applies to contracts already signed     | Open, decision due 2/18                |
| TR-2026-02-15 | Low          | Payment records do not show the fee             | Backlog                                |
| TR-2026-02-16 | Low          | One bad ticket stops the whole batch            | Backlog                                |

#### 2. What I looked at

- DeliveryEscrow.sol at v2.3.0-rc2, read line by line

- Test file, coverage report (lcov.info) and Slither output from CI run \#1187

- release.yml, the deploy workflow

- Role dump read from Base on 2/12/2026, block 42070452, compared address by address with the key register dated 2/13/2026

- The 2.2.0 review of 10/17/2025

On 2/12 the contract’s USDC balance matched its books to the cent (\$4,912,350.00 funded less \$3,066,129.63 paid). That does not rule out a forged ticket, because a forged ticket is booked like a real one. TR-2026-02-03 includes the check that would show it.

Not covered: the scale API and scale-head firmware, the buyer web app, USDC itself, and the purchase contracts with growers. The 2.2.0 source was not in the folder, so I rely on the change list and the October review for what is new. I had no Solidity compiler, so I have not run the tests or the fixes below. I checked the dollar examples and the two Critical fixes in a small model of the payment arithmetic. rc3 CI has to confirm them.

#### 3. Findings

The two Critical faults are in new code and are not live. Findings 03, 04, 06, 07, 08 and 09 apply to the system running today. Line numbers are rc2. Due dates are my proposals; the owners have not confirmed them.

##### TR-2026-02-01 Batch payment pays the same ticket again

[TABLE]

##### TR-2026-02-02 Deferred money is not set aside

[TABLE]

##### TR-2026-02-03 Retired pilot key can still sign tickets

[TABLE]

##### TR-2026-02-04 Live ticket-signing key is also on staging

[TABLE]

##### TR-2026-02-05 Anyone can set the fee during the upgrade

[TABLE]

##### TR-2026-02-06 Deployer key still has full control

[TABLE]

##### TR-2026-02-07 Any release branch deploys with no approval

[TABLE]

##### TR-2026-02-08 One Safe signer is in a shared password vault

[TABLE]

##### TR-2026-02-09 Emergency withdrawal can move growers’ money

| **Severity**        | Medium                                                                                                                                                                               |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**           | emergencyWithdraw(), lines 264-266                                                                                                                                                   |
| **What can happen** | An admin can send escrowed USDC anywhere, with no delay and no event. Same as October apart from the line numbers. No test covers it.                                                |
| **Who could do it** | Two Safe signers acting together, and see TR-2026-02-08 for how weak the second one is. The deployer key alone, until TR-2026-02-06 is done.                                         |
| **Fix**             | Put admin behind a 48-hour timelock and emit an event. Add the event in rc3, since the file is open anyway: EmergencyWithdrawal(token, to, amount). Pausing stays instant. Test T12. |
| **Owner, due**      | Aaron Rogers, 3/31/2026 (timelock). Kwame Hudson, 2/20/2026 (event)                                                                                                                  |
| **Status**          | Accepted to 3/31/2026. Replaces TR-2025-10-03. Six weeks left and no sign the timelock has been started.                                                                             |

##### TR-2026-02-10 Upgrade itself has no automated test

| **Severity**        | Medium                                                                                                                                                                                                                                                        |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**           | \_authorizeUpgrade(), line 268; no upgrade test in DeliveryEscrow.t.sol                                                                                                                                                                                       |
| **What can happen** | A bad upgrade could leave balances unreadable or the contract locked. The storage check in CI step 4 passed, which is good, but nothing runs the upgrade. In October Vikram rehearsed it by hand on Base Sepolia. I found no record of a rehearsal for 2.3.0. |
| **Who could do it** | Not applicable                                                                                                                                                                                                                                                |
| **Fix**             | Test T11: fork Base, upgrade the live proxy from the Safe with setup in the same transaction, and compare all 41 open contracts before and after. Then rehearse the same transaction on Base Sepolia.                                                         |
| **Owner, due**      | Kwame Hudson, 2/20/2026 (test). Ashley Ryan, 2/24/2026 (rehearsal)                                                                                                                                                                                            |
| **Status**          | Open, overdue. Replaces TR-2025-10-05, which was due with 2.3.0.                                                                                                                                                                                              |

##### TR-2026-02-11 Deferred payout and fee have never been tested

| **Severity**        | Medium                                                                                                                                                                  |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**           | claimDeferred() lines 195-200; \_disburse() line 240; setFee() lines 247-252. The test setUp() sets the fee to 0 (DeliveryEscrow.t.sol line 35), but we deploy with 25. |
| **What can happen** | No test has ever paid out a deferred amount or taken a fee. I read both and the arithmetic is right. Nothing would tell us if rc3 broke it, and rc3 changes this code.  |
| **Who could do it** | Not applicable                                                                                                                                                          |
| **Fix**             | Set the fee to 25 in setUp() and update the expected amounts, or add a second suite at 25. Tests T4, T6, T8 and T9.                                                     |
| **Owner, due**      | Kwame Hudson, 2/20/2026 (rc3)                                                                                                                                           |
| **Status**          | Open                                                                                                                                                                    |

##### TR-2026-02-12 Buyer can close before the last loads are paid

[TABLE]

##### TR-2026-02-13 A bad date on a ticket locks the grower’s money

[TABLE]

##### TR-2026-02-14 New fee applies to contracts already signed

| **Severity**        | Medium (a safeguard is missing: nobody has confirmed the terms allow it)                                                                                                                                                                                                                                            |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**           | \_disburse(), lines 237-243; release.yml line 20 (25 bps = 0.25%)                                                                                                                                                                                                                                                   |
| **What can happen** | From the moment of the upgrade the fee comes out of every payout, including the 41 contracts signed before it existed. On the \$1,846,220.37 held, that is up to \$4,615.55 less for growers and lienholders. Deferred money is charged at whatever rate applies on the day it is claimed, not the day of delivery. |
| **Who could do it** | Not an attack. It is how the release is built.                                                                                                                                                                                                                                                                      |
| **Fix**             | Angela confirms that the open contracts allow the fee and that growers and lienholders have been told. If not, Kwame stores the rate on each contract when it is opened and charges that. Contracts opened before 2.3.0 then pay nothing.                                                                           |
| **Owner, due**      | Angela Patterson, 2/18/2026 (decision). Kwame Hudson, 2/20/2026 (if a change is needed)                                                                                                                                                                                                                             |
| **Status**          | Open. I have not seen the purchase contracts. If they already allow this, close it.                                                                                                                                                                                                                                 |

##### TR-2026-02-15 Payment records do not show the fee

| **Severity**        | Low                                                                                                                                                                   |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**           | TicketPaid and DeferredClaimed, lines 89 and 91, 200 and 234                                                                                                          |
| **What can happen** | Both events record the amount before the fee. A grower’s statement built from them will show more than arrived. DeferredClaimed does not say which tickets it covers. |
| **Who could do it** | Not applicable                                                                                                                                                        |
| **Fix**             | Add the fee to both events. Build statements from the net amount. This is easiest in rc3, before anyone relies on the new events.                                     |
| **Owner, due**      | Kwame Hudson, 2.3.1 at the latest                                                                                                                                     |
| **Status**          | Backlog                                                                                                                                                               |

##### TR-2026-02-16 One bad ticket stops the whole batch

| **Severity**        | Low                                                                                                                                                                                                                             |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**           | settleBatch(), lines 182-190; \_disburse(), line 242                                                                                                                                                                            |
| **What can happen** | One refused ticket, or one payee whose wallet Circle has blocked, cancels the run. No money is lost but a day’s growers are paid late. After TR-2026-02-01 is fixed, a ticket already paid on its own will also stop the batch. |
| **Who could do it** | Anyone holding one signed ticket from the batch, by submitting it first                                                                                                                                                         |
| **Fix**             | Keep the all-or-nothing rule. The scale API should drop tickets already paid, find the one that failed, and send the rest.                                                                                                      |
| **Owner, due**      | Jason Hansen, 3/31/2026                                                                                                                                                                                                         |
| **Status**          | Backlog                                                                                                                                                                                                                         |

#### 4. Untested code

Coverage in run \#1187 was 81.82% of lines (81 of 99), down from 88% in October, and 40% of branches (8 of 20). All 18 missed lines are in the first six rows.

| **Code**                                                                                                                      | **Moves money?**            | **Test needed** |
|-------------------------------------------------------------------------------------------------------------------------------|-----------------------------|-----------------|
| claimDeferred() payout, lines 195-200                                                                                         | Yes                         | T4, T6, T8      |
| Fee transfer, line 240                                                                                                        | Yes                         | T8              |
| setFee(), lines 247-252                                                                                                       | Sets our cut                | T9              |
| emergencyWithdraw(), lines 264-265                                                                                            | Yes                         | T12             |
| \_authorizeUpgrade(), line 268                                                                                                | Controls all of it          | T11, T12        |
| unpause(), lines 259-260                                                                                                      | No                          | T12             |
| settleBatch() with a repeated or forged ticket, or uneven lists. The lines are covered, the cases are not (184 never refused) | Yes                         | T1, T2, T3      |
| closeContract() with deferred money outstanding, or on full delivery                                                          | Yes                         | T4, T13         |
| initializeV2_3() called by an outsider or with a high fee                                                                     | Yes                         | T10             |
| Refusals never triggered: lines 138, 139, 153, 154, 163, 220, 225                                                             | 220 and 225 protect payouts | T5, T15         |

**Tests I want in rc3.** Amounts use the existing test contract: 20,000 bu at \$10.35, funded \$207,000, 900 bu tickets, fee 0 unless stated.

| **No.** | **Case**                                                                                                                                            | **Must happen**                                                                                                  |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| T1      | Batch holding the same ticket twice                                                                                                                 | Reverts TicketAlreadySettled; grower balance 0                                                                   |
| T2      | settle() a ticket, then batch it. Also the same batch sent twice                                                                                    | Reverts TicketAlreadySettled; grower has \$9,315 only (settle case)                                              |
| T3      | Batch of two good tickets and one forged. Also three tickets with two signatures                                                                    | BadAttestation; LengthMismatch. Nothing paid                                                                     |
| T4      | Defer 900 bu, buyer closes after expiry and grace, grower claims on the date                                                                        | Buyer refunded \$197,685; ContractClosed shows the same; grower gets \$9,315; contract ends at 0                 |
| T5      | Contract funded with \$9,315 only, two deferred 900 bu tickets                                                                                      | Second reverts Underfunded                                                                                       |
| T6      | Claim at exactly the release date, then claim again                                                                                                 | Pays once; then NothingOwed                                                                                      |
| T7      | Invariant test over random open, fund, settle, batch, defer, claim, close                                                                           | USDC balance is never below (funded − paid on open contracts) + all deferredOwed                                 |
| T8      | Fee at 25 bps through settle(), settleBatch() and claimDeferred()                                                                                   | Fee wallet \$23.2875, grower \$9,291.7125 per ticket                                                             |
| T9      | setFee() at 50, at 51, with a blank recipient, and by a non-admin                                                                                   | 50 works; the others revert                                                                                      |
| T10     | initializeV2_3() by an outsider, at 51 bps, and a second time                                                                                       | All revert                                                                                                       |
| T11     | Fork Base at a recent block. Safe upgrades the live proxy with setup in the same call                                                               | All open contracts unchanged; fee is 25 to K-10; a used ticket stays used; version is 3; deployer cannot upgrade |
| T12     | emergencyWithdraw, unpause and upgrade, each by the right role and a wrong one                                                                      | Right role works; wrong role reverts                                                                             |
| T13     | Close one second after expiry; after the grace period; on full delivery before expiry                                                               | Reverts; works; works                                                                                            |
| T14     | Ticket with a date in milliseconds; ticket with a blank payee                                                                                       | Both revert BadTerms                                                                                             |
| T15     | Bad terms on openContract; fund() by a non-buyer and on a closed contract; close twice; settle on a closed contract; pay-now ticket above the funds | Each reverts with its own error                                                                                  |

Slither reported ten results. One is real: the missing blank-address check on line 124, covered in TR-2026-02-05. Two are payments inside the batch loop, see TR-2026-02-16. Four are block-timestamp comparisons, and dates here are in days, so a few seconds does not matter. Three are naming and unused-variable notes on initializeV2_3 and the storage gap. Slither did not find either Critical fault, so a clean Slither run is not evidence that the money logic is right.

#### 5. Keys and roles

Read from Base on 2/12/2026. Ashley reports no role changes since.

| **Role**      | **Held by**                                        | **OK?**                                                                                                               |
|---------------|----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| Admin         | Safe (K-04); deployer (K-01)                       | No. Remove deployer (06)                                                                                              |
| Upgrader      | Deployer (K-01)                                    | No. Move to Safe (06)                                                                                                 |
| Pauser        | Safe; ops-pager (K-08)                             | Yes. Pager can only pause. Rotated 12/22/2025 and the old address was revoked                                         |
| Attestor      | attestor-prod-1 (K-02), same key as staging (K-12) | No. Replace now, then KMS (04)                                                                                        |
| Attestor      | attestor-pilot (K-03), “retired”                   | No. Revoke today (03)                                                                                                 |
| Buyer         | 17 addresses                                       | Not checked. Buyers can only open, fund and close their own contracts. The register does not list them; Latoya to add |
| Safe signers  | K-05 Anna; K-06 shared vault; K-07 Aaron           | K-06 no. Replace (08)                                                                                                 |
| Fee recipient | treasury-fees (K-10)                               | Yes. Dual approval. Address matches release.yml                                                                       |
| No role       | Relayer (K-09)                                     | Yes. Pays gas only                                                                                                    |

Access lists are stale: Platform-Shared and staging SSH were last reviewed 6/12/2025, GitHub on 9/30/2025. Latoya to review all three by 2/27/2026, and to compare the register with roles-dump.ts output every month.

#### 6. Carried forward

| **October item** | **Result**               | **Why**                                                                                                                                                                                                                |
|------------------|--------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TR-2025-10-01    | Carried to TR-2026-02-06 | Not done. Deployer still has both roles. Exception ends when 2.3.0 ships.                                                                                                                                              |
| TR-2025-10-02    | Carried to TR-2026-02-04 | Not done, overdue since 1/31/2026, and worse: the key is now on staging too. The October statement that staging has its own key is no longer true.                                                                     |
| TR-2025-10-03    | Carried to TR-2026-02-09 | Accepted to 3/31/2026, unchanged.                                                                                                                                                                                      |
| TR-2025-10-04    | Closed                   | Both tests exist for settle() and passed in run \#1187: test_Settle_replay_reverts (lines 87-94) and test_Settle_wrongSigner_reverts (lines 96-103). settleBatch() is new and has the fault itself, see TR-2026-02-01. |
| TR-2025-10-05    | Carried to TR-2026-02-10 | Not done. Was due with 2.3.0.                                                                                                                                                                                          |
| TR-2025-10-06    | Closed                   | ContractClosed(id, refund) is emitted, lines 88 and 169. T4 will test it.                                                                                                                                              |

Correction to October: section 5 listed one attestor. The pilot key also held the role at that time.

#### 7. Before deployment

1.  Today and Tuesday: the three actions on page one. Aaron decides on a new exception for TR-2026-02-04.

2.  Angela’s fee decision and Aaron’s new Safe signer, by Wednesday 2/18.

3.  Friday 2/20: Kwame cuts rc3 with TR-2026-02-01, 02, 05, 12 and 13, the new event from 09, the fee change from 14 if Angela wants it, and tests T1 to T15 passing. The Safe signer is replaced, then the deployer loses its roles. release.yml is rewritten.

4.  Tuesday 2/24: someone other than Kwame reviews the rc2 to rc3 changes. Anna to name them. Ashley rehearses the upgrade on Base Sepolia from a Safe.

5.  Wednesday 2/25: Ashley reruns roles-dump.ts. It must show only the Safe as admin and upgrader, and one attestor, the new key. Ashley confirms the rotated ops-pager can pause, using a simulated call. Go or no-go at noon.

6.  Thursday 2/26, before the upgrade: Jason settles every ticket already signed. The ticket format changes, so tickets signed for 2.2 are refused by 2.3. He must not re-sign a ticket that has already been paid.

7.  Thursday 2/26, 10 AM: the Safe sends the upgrade and setup in one transaction. Kwame then checks all 41 open contracts (or the count that day) against the database, and that the fee is 25 bps to K-10.

8.  Way back: the Safe can return the proxy to 0xF8964fad24C1FF9F1ee1eeeFdE9c27eeb4F11400 (2.2.0), but only until the first deferred ticket is accepted. 2.2.0 cannot pay deferred money.

#### Severity scale

| **Level** | **Meaning**                                                                            | **Rule**                                              |
|-----------|----------------------------------------------------------------------------------------|-------------------------------------------------------|
| Critical  | Escrowed money can be lost to someone with no special access, or lost in normal use    | Do not deploy. No exceptions.                         |
| High      | Escrowed money can be lost through one key, one insider, or a short window of exposure | Do not deploy unless the CTO signs a dated exception. |
| Medium    | Loss needs two or more things to go wrong, or a safeguard is missing or untested       | Can deploy with an owner and a due date.              |
| Low       | No path to loss. Hygiene, monitoring, clarity                                          | Backlog.                                              |
