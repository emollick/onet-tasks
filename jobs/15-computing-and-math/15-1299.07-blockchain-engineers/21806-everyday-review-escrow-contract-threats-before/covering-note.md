Anna, the threat review is done. **Don't ship Thursday.**

**These can't wait for Thursday:**
1. **Today: cancel the old pilot signing key.** It was retired in 2024, but the live contract still accepts it. It's in the repo's git history, where 31 people can read it. You and Aaron sign the change on the Safe, and Ashley prepares it. The exact call is in TR-2026-02-03. If it isn't done tonight, have on-call pause the contract.
2. **By Tuesday: replace the live signing key.** Since 1/14 the same key has been on staging, where 23 people can log in. This one is Jason's.
3. **Today: turn off the release workflow and delete its key from GitHub.** Any push to a `release/` branch goes live with no approval. This one is Ashley's.

Either signing key could draw up to $1,846,220.37, the escrow held on 2/12.

**Why rc2 is a no-go:** two Critical faults in the new code, neither live yet.
- **Batch settle:** it never checks whether a ticket was already paid, so the same load can be paid again.
- **Deferred payment:** the money isn't set aside. A buyer can close and take it back, and the grower is then paid from other buyers' escrow.

**New date:** Thursday 2/26 at the earliest, if rc3 is cut by Friday 2/20 and passes the checks in section 7. Aaron would also need to sign a new exception on the signing key. The old one expired 1/31 with the work not done.

**October items:** two are closed and four carried forward.

**What I need from you:**
- Who should be listed as reviewer? I left that line blank.
- Who will review Kwame's rc3 changes?
- Is five days right for the grace period before a buyer can close an expired contract? That number is my suggestion.
- Can you or Aaron open the Platform-Shared 1Password vault? Jorge's Safe key is in it, so if either of you can, one person could sign twice and TR-2026-02-08 goes from Medium to High.
- Can Angela say by Wednesday whether the 41 contracts already open should pay the new fee? As built, they will.

**Limits:** I had no Solidity compiler, so the fixes and the 15 tests I ask for haven't been run. I checked the two Critical faults and their fixes in a small model of the payment math, and rc3 CI has to confirm them. The due dates are my proposals, and the owners haven't agreed to them.

Files are in /work/output:
- DeliveryEscrow-2.3.0-threat-review.docx
