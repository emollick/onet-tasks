# Review escrow contract threats before release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21806

> **O\*NET task:** Assess blockchain threats, such as untested code and unprotected keys.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a grain-payment smart contract release, its tests and its keys for ways money could be lost, and say whether it can ship Thursday. |
|:---|:---|
| Employer (invented) | Sheyenne Grain Settlement, Fargo, ND |
| To hand over | Threat review report (Word document) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **4 minutes**, so 99.5% of a person's time is saved (three judges: nothing, 4 minutes, 6 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#escrow-release**, Monday, February 16, 2026
>
> **Anna Cooper** 8:41 AM  
> Need the threat review on DeliveryEscrow 2.3.0-rc2. Deploy is booked for Thursday 2/19, 10 AM. Vikram's on leave until March so this one's yours.
>
> **Anna Cooper** 8:42 AM  
> What I need to know: what in this release, or in how we hold the keys, can lose a grower's or buyer's money. Code nobody has tested, keys that aren't locked down, all of it. And do we ship Thursday or not.
>
> **Kwame Hudson** 8:47 AM  
> Folder has the contract, the tests, CI run 1187 with its lcov file, and release.yml. rc2 is frozen, what you see is what would go out. New since 2.2: batch settle, deferred payment, the service fee. Fee starts at 25 bps.
>
> **Ashley Ryan** 8:50 AM  
> Role dump is from Thursday the 12th, straight off Base. Nobody has touched roles since. Latoya's key register is current as of Friday.
>
> **Anna Cooper** 8:53 AM  
> Word doc, same layout and severity scale as Vikram's October review (also in the folder). Number them TR-2026-02-01 and up. Close out or carry forward every October item.
>
> **Anna Cooper** 8:54 AM  
> It goes to Aaron and Angela, so decision on page one in plain words. Angela isn't reading Solidity. Kwame, Jason and Ashley work from the findings, so give them line numbers, the actual fix, an owner and a date.
>
> **Kwame Hudson** 8:55 AM  
> Don't patch the contract, just tell me what to change and what tests you want. I'll cut rc3.
>
> **Anna Cooper** 8:56 AM  
> Noon Wednesday please. If anything can't wait for Thursday, put it at the very top.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DeliveryEscrow-2.2.0-threat-review.docx](inputs/DeliveryEscrow-2.2.0-threat-review.docx) · Word document, 41 KB
- [DeliveryEscrow.sol](inputs/DeliveryEscrow.sol) · SOL file, 11 KB
- [DeliveryEscrow.t.sol](inputs/DeliveryEscrow.t.sol) · SOL file, 7 KB
- [ci-run-1187.log](inputs/ci-run-1187.log) · log, 5 KB
- [key-register.xlsx](inputs/key-register.xlsx) · Excel workbook, 10 KB
- [lcov.info](inputs/lcov.info) · INFO file, 2 KB
- [onchain-roles-2026-02-12.json](inputs/onchain-roles-2026-02-12.json) · JSON data, 10 KB
- [release.yml](inputs/release.yml) · YAML, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DeliveryEscrow-2.3.0-threat-review.docx](output/DeliveryEscrow-2.3.0-threat-review.docx) · Word document, 53 KB

DeliveryEscrow-2.3.0-threat-review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DeliveryEscrow-2.3.0-threat-review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DeliveryEscrow-2.3.0-threat-review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Anna, the threat review is done. **Don't ship Thursday.**
>
> **These can't wait for Thursday:**
> 1. **Today: cancel the old pilot signing key.** It was retired in 2024, but the live contract still accepts it. It's in the repo's git history, where 31 people can read it. You and Aaron sign the change on the Safe, and Ashley prepares it. The exact call is in TR-2026-02-03. If it isn't done tonight, have on-call pause the contract.
> 2. **By Tuesday: replace the live signing key.** Since 1/14 the same key has been on staging, where 23 people can log in. This one is Jason's.
> 3. **Today: turn off the release workflow and delete its key from GitHub.** Any push to a `release/` branch goes live with no approval. This one is Ashley's.
>
> Either signing key could draw up to \$1,846,220.37, the escrow held on 2/12.
>
> **Why rc2 is a no-go:** two Critical faults in the new code, neither live yet.
> - **Batch settle:** it never checks whether a ticket was already paid, so the same load can be paid again.
> - **Deferred payment:** the money isn't set aside. A buyer can close and take it back, and the grower is then paid from other buyers' escrow.
>
> **New date:** Thursday 2/26 at the earliest, if rc3 is cut by Friday 2/20 and passes the checks in section 7. Aaron would also need to sign a new exception on the signing key. The old one expired 1/31 with the work not done.
>
> **October items:** two are closed and four carried forward.
>
> **What I need from you:**
> - Who should be listed as reviewer? I left that line blank.
> - Who will review Kwame's rc3 changes?
> - Is five days right for the grace period before a buyer can close an expired contract? That number is my suggestion.
> - Can you or Aaron open the Platform-Shared 1Password vault? Jorge's Safe key is in it, so if either of you can, one person could sign twice and TR-2026-02-08 goes from Medium to High.
> - Can Angela say by Wednesday whether the 41 contracts already open should pay the new fee? As built, they will.
>
> **Limits:** I had no Solidity compiler, so the fixes and the 15 tests I ask for haven't been run. I checked the two Critical faults and their fixes in a small model of the payment math, and rc3 CI has to confirm them. The due dates are my proposals, and the owners haven't agreed to them.
>
> Files are in /work/output:
> - DeliveryEscrow-2.3.0-threat-review.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 3 | 2 |
| Without it | 5 minutes | 1 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The no-ship decision, the main faults and the fixes hold up against the files. But page one goes to executives with a blank name, and it doesn't tell Aaron he must sign again on Tuesday.
  - On page one, show that Anna and Aaron must also sign Tuesday's replacement of the live signing key, and add that signing to Aaron's to-do list. (4 minutes)
  - Replace the "[name to be filled in]" placeholder on page one with the reviewer's name. (1 minute)
- **5 minutes** (counts). The decision, main dangers and fixes are sound and specific enough to act on. Page one needs two quick edits first, because executives may read only that page and Aaron would miss a signature needed Tuesday.
  - On page one, say that Tuesday's signing-key replacement also needs Anna and Aaron to sign, and add that signing to Aaron's list. (4 minutes)
  - Put the reviewer's name in the blank on page one. (1 minute)
- **5 minutes**. The no-ship decision, the main faults and the fixes are sound and well evidenced. Page one only needs a reviewer's name and a clear note that Aaron and Anna must sign again on Tuesday.
  - On page one, say that Anna and Aaron must also sign Tuesday's replacement of the live signing key, and add that signing to Aaron's to-do list. (4 minutes)
  - Replace the '[name to be filled in]' placeholder on page one with the reviewer's name before it goes to the executives. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. Page one gives Tuesday's replacement of the live signing key to Jason alone. He cannot finish it without Anna and Aaron signing from the shared admin wallet, and Aaron's to-do list never mentions this second signing. *(missing)*

Slips that would do no harm:

1. Page one says only the first two urgent items threaten the contract running now. The third, the release workflow and its key, does too: anyone with write access can replace the live code today. The row itself does say to act today. *(fact or figure)*
2. The list of findings that affect today's live system leaves out number 12, a buyer closing before the last loads are paid. That finding's own text says the problem is not new. *(fact or figure)*
3. Finding 13 says only the emergency withdrawal could release money from a deferred ticket with a bad date or blank payee. In the code reviewed, that money is never set aside, so the buyer gets it back by closing the contract. *(fact or figure)*
4. The reviewer line on page one still reads '[name to be filled in]'. A name has to be added before the document goes to the executives. *(layout or craft)*

The verdict: A strong, accurate review: it rightly says not to ship, finds both money-losing code faults and the exposed keys, and gives workable fixes and tests. Its main flaw is that page one does not tell Aaron he must also sign Tuesday's key replacement.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds both money-losing code faults and the supposedly retired signing key that still works, then gives exact, workable fixes with owners, dates and tests. | It finds both money-losing code faults and the still-active retired key, then gives exact fixes, tests, owners and dates. | It catches the retired and shared signing keys that threaten live money now, and gives exact, workable fixes, tests, owners and dates. |
| What holds it back | Page one gives Tuesday's signing-key replacement to Jason alone, without telling Aaron and Anna they must sign for it again. | Page one gives Tuesday's live-key replacement to Jason alone, without telling Aaron and Anna they must sign again. | Page one assigns the live key replacement to Jason alone, though Anna and Aaron must sign, so Tuesday's deadline could slip. |
| Why this grade | It gives a clear no-go, puts today's emergencies first, and catches dangers many reviewers would miss by comparing live records with the key list. The missed second signing is stated in the detailed finding and easily corrected. | It gives executives a clear no-go, puts urgent live dangers first and gives engineers fixes they can use. The missed second signing on page one is covered in the detailed finding, and the other slips are small. | It gives a clear no-go, puts the urgent live dangers first and finds both money-losing faults. Engineers get fixes they can use. The missing co-signers on page one appear in the detailed finding, so harm is limited. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The no-go decision, urgent actions and main fixes are right and clear. The small slips on page one change nobody's actions, because the detailed findings name the signers and the urgent dates already stand.
- **4 minutes** (counts). The no-ship decision, the serious faults and their fixes are sound and well evidenced. Page one only needs a quick touch-up, so an urgent key change doesn't wait on signers nobody asked.
  - On page one, say that Anna and Aaron must both sign Tuesday's replacement of the live signing key, and add it to Aaron's list of actions. (3 minutes)
  - Fill in the reviewer's name, which is still a bracketed blank at the top of page one. (1 minute)
- **6 minutes**. The no-ship decision, main faults and fixes are right and match the files. Page one only needs to tell the two signers about Tuesday's urgent key change, and carry a reviewer's name, before it goes to executives.
  - On page one, say that Anna and Aaron must also sign the replacement of the live signing key by Tuesday, and add it to Aaron's list of requests. (5 minutes)
  - Fill in the reviewer's name, which is still a bracketed placeholder at the top of the document going to the executives. (1 minute)

### Confirmed mistakes

Mistakes that matter:

1. Page one gives replacing the live signing key by Tuesday to Jason alone. He cannot finish it: the contract change needs Anna and Aaron to sign, as the detailed finding says. Neither is asked to on page one or in the message, so the urgent fix could stall. *(missing)*
2. Page one says only the first two urgent items threaten the contract running now. The third, the release workflow, does too: anyone with write access can replace the live contract's code today and take all the escrow. Section 3 of the review says it is live. *(fact or figure)*
3. The list of problems affecting today's system leaves out finding 12, where a buyer closes an expired contract before delivered loads are paid. The finding itself says this is not new, so readers are not clearly told that growers face it now. *(fact or figure)*

Slips that would do no harm:

1. Test T11 expects the shared Safe wallet to upgrade a copy of the live contract, but today only the deployer key has that right. The test fails unless the role change is made first, and the review does not say so. *(does not work)*
2. Finding 13 says only an emergency withdrawal could recover money from a ticket with a bad date. In the version reviewed that money is never set aside, so closing the contract would refund it to the buyer. The recommended fix is still right. *(fact or figure)*

The verdict: A strong review: it rightly says not to ship, finds both serious payment faults and the exposed keys, and gives workable fixes. Page one, though, understates the live danger from the release workflow and omits who must sign for Tuesday's key replacement.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds both money-losing code faults and the live key exposures, and gives each a precise line reference, workable fix, owner, date and test. | It finds both money-losing code faults and the retired signing key that still works, and gives exact, workable fixes for each. | It finds both money-losing code faults and the retired signing key that still works, each with an exact fix, owner and date. |
| What holds it back | Page one assigns the live key replacement to Jason alone and wrongly implies the release workflow does not threaten today's contract. | Page one gives the live key replacement to Jason alone and understates that the release workflow threatens today's contract. | Page one gives the live key replacement to Jason alone and understates that the release workflow threatens today's contract. |
| Why this grade | The no-go decision is right and plainly put, urgent actions come first, and engineers get fixes they can use. The page-one slips matter, but the detailed findings correct them. Most professionals would miss more. | It makes the right no-ship call, puts the urgent key problems first, and gives engineers precise fixes, tests, owners and dates. The page-one slips are real, but the detailed findings correct most of them. | The no-ship decision is right and plain, the serious dangers are all found, and engineers can act on the fixes. The page-one slips on who signs and what is live are corrected in the detailed findings. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the findings from the contract, tests, CI log, lcov, release.yml, role dump and key register first. The review catches the main ones: batch replay, unreserved deferred money, live pilot key, shared staging key, open initializer, deployer rights and ungated release branch.
- Recalculated the dollar figures: 22 x \$9,315 = \$204,930; \$207,000 - \$9,315 = \$197,685; 25 bps fee \$23.2875 / \$9,291.7125; \$4,912,350.00 - \$3,066,129.63 = \$1,846,220.37; fee on that \$4,615.55. All correct.
- Parsed lcov.info: 81 of 99 lines and 8 of 20 branches. The 18 missed lines match the first six rows of section 4.
- Checked addresses, role hash, group sizes, contractor counts and dates against the role dump and key register. All match.
- Read through the proposed fixes for 01, 02, 05, 12 and 13 against the source. The logic is sound (not compiled, no Solidity compiler here).
- Checked the Slither tally (10 results) and cited line numbers. Correct.
- Checked the six October items: two closed and four carried is right.
- Looked at all 12 page images. Nothing is clipped or overlapping.
- Compared page one with the detailed findings. It understates which threats are live and what Aaron must sign.

Inspector 2:

- Traced settleBatch, settle, \_pay, claimDeferred and closeContract by hand: both Critical faults are real, and the proposed fixes close them on reading (no Solidity compiler available)
- Recalculated the dollar figures: 22 x \$9,315 = \$204,930; refund \$197,685; fee \$23.2875; \$4,615.55 on escrow held; \$1,846,220.37 balance. All correct
- Checked the cited contract, test and release.yml line numbers against the source: correct
- Checked lcov: 81 of 99 lines, 8 of 20 branches, and all 18 missed lines fall in the first six rows as claimed. Correct
- Counted the Slither results: ten, split as the review says
- Matched role dump to key register: pilot key still an attestor, K-02 and K-12 are the same address, deployer is admin and upgrader, Safe has no upgrader role, 17 buyers. Correct
- Checked group sizes, contractor counts, review dates and weekdays: correct
- Checked all six October items are closed or carried: two closed, four carried, with correct reasons
- Compared page one and the message with the detailed findings: two inconsistencies on page one
- Viewed all 12 page images: no overlapping or cut-off text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision: do not deploy on Thursday 2/19/2026. Two findings are Critical on the October scale (no exceptions allowed), several are High, and both October exceptions have ended (TR-2025-10-01 ends when 2.3.0 ships, TR-2025-10-02 ended 1/31/2026).
   - The work **agrees**
2. Critical, deferred payments are not reserved. \_pay() (lines 227-231) books deferredOwed but does not add to c.paid, so closeContract() line 167 refunds the buyer the growers' deferred money in normal use after expiry or full delivery. claimDeferred() (193-201) then pays from other buyers' pooled USDC or reverts when the pool is short. Line 225 also lets the same funds be committed twice. Fix: move c.paid += gross above the deferral branch and delete line 198 (or track a reserved total used at lines 167 and 225). Modelled: \$204,930 owed, buyer refunded in full \$207,000.
   - The work **agrees**
3. Critical, ticket replay through settleBatch(). Lines 183-190 set usedTickets but never check it, and anyone may call it with a public signature. A ticket already paid by settle(), or repeated in one batch, pays again until contract bushels or funding run out. Modelled: one 900 bu load (\$9,315) paid 22 times (\$204,930) on a 20,000 bu contract. Fix: check and set usedTickets before paying, best inside the shared internal function. The batch test is a happy path only, so 100% line coverage there hides it.
   - The work **agrees**
4. High, initializer can be front-run. initializeV2\_3() (line 124) has no access control or fee cap, and release.yml upgrades with empty calldata (0x), waits for Basescan verification, then initializes in a separate transaction. An outsider can set their own feeRecipient and 10,000 bps and take whole payouts until noticed. Fix: pass the initializer calldata in upgradeToAndCall, and enforce MAX\_FEE\_BPS (50) and a nonzero recipient.
   - The work **agrees**
5. High or Critical, and live today on 2.2.0: the attestor-pilot key (K-03) is marked Retired in the register but still holds ATTESTOR\_ROLE on chain. Its private key is in the contracts repo history (scripts/pilot/seed.ts), readable by 31 people including 6 contractors. The holder can sign tickets to any payee. Exposure is up to the \$1,846,220.37 in escrow (41 open contracts; 4,912,350.00 funded less 3,066,129.63 paid). Revoke the role now through an admin, without waiting for the release.
   - The work **agrees**
6. High, deployer key (K-01) still has DEFAULT\_ADMIN\_ROLE and is the only UPGRADER\_ROLE holder, so TR-2025-10-01 is not done. Any of 14 people with GitHub write can trigger release.yml by pushing to unprotected release/\*\*. The key is exposed to every step through workflow-level env, including slackapi action pinned to @main, with no approval and no test gate. Fix: move upgrade rights to the Safe, revoke both roles from the deployer, protect the branch and environment, pin actions to commit hashes, scope the secret to its step.
   - The work **agrees**
7. High, production attestor key (K-02) is still in plain .env files and overdue. Since 1/14/2026 staging uses the same key (K-12, same address), so 23 staging SSH users including 8 contractors and the firmware vendor can reach it, up from 9. Fix: new non-exportable KMS key for production, separate staging key, grant the new address, revoke the old. Also Medium: departed signer Jorge Phillips' Safe key (K-06) is still an owner of the 2-of-3 Safe with PIN and seed in a vault read by 19 people; swap the owner.
   - The work **agrees**
8. Untested code: coverage is 81.82% lines, 40% branches. Never executed: claimDeferred() past its date check (195-200), the nonzero fee transfer (240; tests initialize at 0 bps while production uses 25), setFee() (247-252), unpause() (259-260), emergencyWithdraw() (264-265), \_authorizeUpgrade() (268). Also no test of a repeated batch ticket or of close with deferrals outstanding. October items: 01 open, 02 open and overdue, 03 still accepted to 3/31/2026 (though the deployer alone can use it), 04 closed for settle() only, 05 open, 06 closed (line 169).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
