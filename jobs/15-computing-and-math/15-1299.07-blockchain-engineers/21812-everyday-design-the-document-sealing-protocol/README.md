# Design the document sealing protocol

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21812

> **O\*NET task:** Design and verify cryptographic protocols to protect private information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a protocol for encrypting and sharing private shareholder estate documents, and supply the written specification, working Python reference code and test vectors. |
|:---|:---|
| Employer (invented) | Turnagain Shareholder Services, Inc., Anchorage, AK |
| To hand over | Protocol specification (Word), Python reference code and JSON test vectors |
| Time a person needs from scratch | **42 hours** (three estimates: 36, 42, 45) |
| Left for a person after the AI | **2 hours 30 minutes**, so 94% of a person's time is saved (three judges: 2 hours 30 minutes, 2 hours 30 minutes, 3 hours 45 minutes) |
| Mistakes that matter | **7** |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Barbara Graham, Operations, Turnagain Shareholder Services (bgraham@turnagainshares.com)  
> **Date:** Friday, December 11, 2026, 3:47 PM  
> **Subject:** Fwd: sealing protocol for the estate pilot
>
> Hi! Sorry for the Friday afternoon email, I meant to send this before the potluck and then there was the potluck. Teresa's note is below and it says it better than I would. This is the "how do we lock the documents" piece we talked about. Sanjay starts building on Monday the 21st, so end of day Friday the 18th would be wonderful.
>
> Danielle has signed off on the rules, so those are settled. Everything's attached. Oh, and the keys and papers in there are all made up, so no need to be careful with them. Thank you!!
>
> Barbara
>
> ---------- Forwarded message ----------  
> **From:** Teresa Dixon (tdixon@turnagainshares.com)  
> **To:** Barbara Graham  
> **Subject:** sealing protocol for the estate pilot
>
> Barbara, could you get this to our blockchain engineer? We need the protocol for sealing and sharing estate and custodian documents. It has to meet every rule in my sharing rules and fit the cards, stores and contract Sanjay already has. His notes cover that side.
>
> What we need back:
>
> 1. The protocol spec, as a Word document. Sanjay will build from it, and the outside reviewers get it in January along with his contract. So it needs the exact formats and steps for sealing, opening, adding someone, taking someone off, lost cards and destroying. It also needs the reasoning for why each of my rules holds, and anything it can't protect against.
> 2. Working reference code in Python that runs my six-step walkthrough from start to finish and checks, after each step, who can open what and who can't.
> 3. The test vectors file, in JSON, the way Sanjay describes in his notes.
>
> The walkthrough is in the pilot register. James and I went over the access list twice, so it's good to go.
>
> Thanks,  
> Teresa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RecordRegisterV2.sol](inputs/RecordRegisterV2.sol) · SOL file, 2 KB
- [pilot\_register.xlsx](inputs/pilot_register.xlsx) · Excel workbook, 11 KB
- [sample\_documents.zip](inputs/sample_documents.zip) · ZIP archive, 14 KB
- [sharing\_rules\_rev2.docx](inputs/sharing_rules_rev2.docx) · Word document, 39 KB
- [system\_notes.md](inputs/system_notes.md) · text, 3 KB
- [test\_cards.json](inputs/test_cards.json) · JSON data, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [reference\_code/check\_vectors.py](output/reference_code/check_vectors.py) · Python code, 17 KB
- [reference\_code/fakes.py](output/reference_code/fakes.py) · Python code, 7 KB
- [reference\_code/make\_vectors.py](output/reference_code/make_vectors.py) · Python code, 9 KB
- [reference\_code/pilot\_data/pilot\_register.xlsx](output/reference_code/pilot_data/pilot_register.xlsx) · Excel workbook, 11 KB
- [reference\_code/pilot\_data/sample\_documents.zip](output/reference_code/pilot_data/sample_documents.zip) · ZIP archive, 14 KB
- [reference\_code/pilot\_data/test\_cards.json](output/reference_code/pilot_data/test_cards.json) · JSON data, 12 KB
- [reference\_code/README.md](output/reference_code/README.md) · text, 1 KB
- [reference\_code/refusals.py](output/reference_code/refusals.py) · Python code, 13 KB
- [reference\_code/tests.py](output/reference_code/tests.py) · Python code, 4 KB
- [reference\_code/tss\_seal.py](output/reference_code/tss_seal.py) · Python code, 24 KB
- [reference\_code/walkthrough.py](output/reference_code/walkthrough.py) · Python code, 18 KB
- [Sealing\_Protocol\_Spec.docx](output/Sealing_Protocol_Spec.docx) · Word document, 172 KB
- [test\_vectors.json](output/test_vectors.json) · JSON data, 214 KB

Sealing\_Protocol\_Spec.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Sealing_Protocol_Spec.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Sealing_Protocol_Spec.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Barbara, the protocol spec, the working Python code and the test vectors file are ready for Sanjay to start on the 21st. The design uses the cards, stores and contract as they are, with a few additions on Sanjay's side.
>
> The code runs Teresa's six steps. After each one it checks all ten cards against all seven documents, and the right people get in and nobody else does. That includes someone holding a full copy of every store. Another 35 attempts that should be refused are refused. This all ran against stand-ins for the cards, ledger and stores, not the real ones.
>
> **For Teresa and Danielle**
> 1. **Papers already on the old ledger can't fully meet rules 3.2 and 3.8.** Those entries show the shareholder number, document type, file name and a fingerprint of the PDF, permanently. Anyone holding a copy can confirm a match even after we destroy ours. New papers should stop getting old-style entries now.
> 2. **"Destroyed" is final 30 days after the keys are deleted,** once our own nightly backups expire. It also can't undo a copy or key that someone saved while they were cleared.
> 3. **Is it all right that a replaced paper is gone for good?** I read rule 3.3 that way, so in step 4 the first custodian form can't be recovered. If you need to keep old versions, file each one under its own document number.
> 4. **Could James and Teresa each have a card on the other's documents?** Right now only one of them is on each document. If that card is lost, every one of their documents needs the recovery card from the safe deposit box.
>
> **For Sanjay**
> 1. **Desk software must also read the ledger from a partner's node,** not only through our API. Otherwise IT could hide a newer version from a reader. This needs a partner's agreement, so please ask early. Until it's in place, rule 3.3 depends on trusting IT.
> 2. **The other additions are in section 2.1 of the spec.** The main ones are hourly ledger writes in shuffled order and a card register signed with your card, Barbara.
> 3. **A destroyed document's ledger entry sometimes stays open for a while.** Closing it exactly on its keep-until date would reveal what type of document it was. Section 5.8 explains when to close it.
>
> Section 7 of the spec lists everything the protocol can't protect against, for the January reviewers.
>
> Everything is in `output/`:
> - Sealing_Protocol_Spec.docx
> - test_vectors.json
> - reference_code/ (start with README.md)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 30 minutes | 7 | 0 |
| Without it | 2 hours 55 minutes | 6 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 25 minutes**. The design is sound, and the code and test file run cleanly. But the developer builds from these written steps, and a few could permanently lock or delete a live will. Outside reviewers would also be given two overstated protections.
  - Rewrite the retry instruction so the software first checks whether its own ledger entry already went through, before deleting anything, because deleting then could destroy the live document. (25 minutes)
  - Set out what happens to entries still queued when a card is reported lost: pull or refile them, and confirm the new version opens before deleting the old one. (60 minutes)
  - Correct the claim about swapped documents: a second record under the same document number can pass as the real one. Add a check or list it as a limit. (30 minutes)
  - Block adding people to a document while a re-sealing is waiting, or recheck the list before release, so nobody newly added silently loses access. (15 minutes)
  - Add to the limits section that a reader given an outdated card list would still accept a lost card's later filings, and say how to reduce that risk. (15 minutes)
- **2 hours 55 minutes** (counts). The design is sound, and the code and test values all check out. But the written steps, which the builder will follow, can permanently lose a live document in some situations, and two security gaps are not disclosed to reviewers.
  - Correct the retry instruction so that, after a version error, the software first compares the ledger entry with its own and never deletes a version that actually went through. (25 minutes)
  - Require a check that the new version is validly recorded and opens before the old one is deleted, so a desk card lost mid-queue cannot leave a document unopenable. (45 minutes)
  - Set a workable procedure for papers still queued when the filer's card is reported lost, since the present instruction to file again is refused for corporation staff. (45 minutes)
  - Block adding people while a re-sealing is waiting, or recheck the list before release, so nobody newly added silently loses access. (25 minutes)
  - Correct the swap-protection claim and add to the limits section that a duplicate record under the same document number, or an outdated card list, can mislead a reader. (35 minutes)
- **2 hours 55 minutes**. The design is sound, and the code and test values run cleanly. But the developer builds from these steps, and some could permanently destroy a live will or reject a valid filing. Outside reviewers also need the missing limits.
  - Rewrite the retry and clean-up steps so nothing is deleted until the ledger values are compared and the new version is shown to open. (40 minutes)
  - Add a lost-card procedure for filings and re-sealings still waiting to be recorded, so earlier filings count as the rules require and no document becomes unopenable. (75 minutes)
  - Correct the swap-protection claim and list two missing limits: a second record under the same document number, and a reader given an outdated card list. (40 minutes)
  - Block adding people while a re-sealing is waiting, or recheck the access list before release, so nobody newly added silently loses access. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The retry instruction can destroy a live document. If a ledger write succeeded but its reply was lost, repeating it gives a version error, and the spec then says to delete the staged copy, which is now the current one. It should compare ledger values first. *(reasoning or advice)*
2. If a records-desk member's re-sealing is still queued when their card is reported lost, it is recorded too late to count and the previous good version is deleted. Nobody can then open the document, not even with the recovery card. The spec gives no safeguard. *(reasoning or advice)*
3. A paper filed before a card is reported lost, but still queued, is rejected, although the rules say it counts. The spec says to file it again, but once the queued entry is recorded, corporation staff cannot: both ways of refiling are refused. *(reasoning or advice)*
4. The spec says a lost card's later filings never count. A reader given an outdated but validly signed card list still sees such a filing as genuine. Nothing reveals that a newer list exists, and the limits section does not mention it. *(reasoning or advice)*
5. The swap protection is overstated. A second record filed under the same document number by any corporation's staff can be served in place of the real will and opens without error. The software should detect this, or the spec should disclose it. *(reasoning or advice)*
6. Someone added to a document while a re-sealing is waiting for the hourly release silently loses access when it goes through, because the new version uses the earlier list. The spec should block such additions or recheck the list. *(reasoning or advice)*

The verdict: The encryption design is sound, and the code runs all six walkthrough steps with the right people getting access. But the written procedures mishandle lost replies, queued entries and outdated card lists, which can lock or lose documents, and some security claims are overstated.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Exact formats, working code and independently rebuilt test vectors all agree, and the design catches subtle leaks such as ledger closing dates and old plain entries. | A complete, byte-exact protocol that meets the hard rules, with code that runs all six steps and independently checked test vectors. | A compact, exact, buildable spec backed by code that runs all six steps and by test vectors that a separate checker rebuilds without error. |
| What holds it back | Failure handling around the hourly ledger queue is unsafe: a lost reply or lost desk card mid-re-sealing can leave a document unreadable. | Failure and queue handling is unsafe in places: a lost ledger reply or badly timed lost card could leave a document permanently unreadable. | Failure handling around queued or repeated ledger writes is unsafe; following the retry instruction literally could delete a live document. |
| Why this grade | All three items arrived, and the code and test file ran cleanly. Sanjay can build from it. The confirmed faults are serious but sit in rare timing cases, fixable by short amendments; most professionals would leave larger gaps. | All three deliverables are complete, and I ran the code without a failure. It handles subtle traps most engineers would miss. The confirmed faults are serious but sit in rare timing cases, fixable with short spec changes. | All three items arrived and work: every check passed when I ran them. The design is sound and candid about most limits. The retry and queue gaps need fixing before live use, but most professionals would leave more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 30 minutes**. The design is sound, complete and runs as promised. But Sanjay would copy a faulty permission check and a step that can lock everyone out of a document, and outside reviewers would read security claims that are too strong.
  - Correct the code so a records-desk permission only works for the exact document and version being opened, then add refused test cases for borrowed and outdated permissions. (45 minutes)
  - Change the re-sealing steps so the new version is proven to open before the old one is deleted, and say what to do if a desk card is lost meanwhile. (45 minutes)
  - Correct the claim that swapped papers always fail: explain that IT and a corporation employee together could reuse a document number, and add a safeguard or list the limit. (30 minutes)
  - Tell Teresa and Danielle that papers still waiting for the hourly ledger write when a card is lost must be refiled, and correct the claim that rule 3.7 fully holds. (15 minutes)
  - Add a check for a waiting new version to the steps for adding a person, so the newcomer does not lose access when it goes live. (15 minutes)
- **2 hours 30 minutes** (counts). The design is sound, complete and runs as claimed. But the developer would copy a faulty permission check that its tests miss, one procedure can lose a document, and outside reviewers would read a few untrue assurances.
  - Make the code and spec check a desk permission slip against the document and version actually being opened, then add refused test cases for borrowed slips and regenerate the test file. (45 minutes)
  - Change the re-sealing steps so the old version is deleted only after the new one is shown to open, and say what to do if it doesn't. (30 minutes)
  - State that IT, with a corporation employee's card, could pass off a different paper under an existing number; correct the no-swaps claim and add a duplicate-number check or listed limit. (30 minutes)
  - Fix the rule for closing ledger entries on older papers moved into the pilot, since a quick close hints at the document type, and correct the matching claim. (20 minutes)
  - Tell Teresa and Danielle that papers still queued when a card is reported lost must be refiled, get their agreement, and correct the lost-card reasoning. (15 minutes)
  - Add a step so a person added while a new version is waiting to go live is also put on that new version. (10 minutes)
- **3 hours 45 minutes**. The design is sound, and the code runs all six steps correctly. But a barred person can get in with another document's permission, some steps can lose a document, and the spec claims protections that do not fully hold.
  - Make the code check each records-desk permission slip against the document and version actually being opened, and state that check explicitly in the spec. (20 minutes)
  - Add must-be-refused test cases using genuine permissions from another document and an older version, then regenerate and recheck the test file and the quoted counts. (40 minutes)
  - Change the re-sealing and lost-card steps so the old version is deleted only after the new one opens, with a way to recover if a desk card is lost meanwhile. (45 minutes)
  - Deal with one document number having two ledger records: add a check that catches it, or list the swap risk and correct the claim that swaps fail. (40 minutes)
  - Correct the closing rule for older papers moved into the pilot, so early closing does not hint at their type, and update the 2019 example, code and test file. (40 minutes)
  - Fix or openly flag that papers still waiting for the hourly ledger write when a card is reported lost are rejected, and ask Teresa and Danielle to decide. (25 minutes)
  - Add a step when adding a person: check for a waiting re-sealed version and give them access to that one too. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The code checks a records-desk permission slip only against the untrusted row it arrives in, not the document being opened. A lawyer's genuine slip for the will also opened the death certificate he is barred from. It should be refused. *(does not work)*
2. Papers filed before a card is reported lost, but still waiting for the hourly ledger write, are rejected. Rule 3.7 says they still count as that person's filings. The spec claims the rule holds and never flags the exception to the rule's owners. *(reasoning or advice)*
3. If a records-desk card is reported lost while its re-sealing waits for the hourly write, the new version is refused for everyone, recovery card included, and the good older version is deleted. The steps should confirm the new version opens first. *(reasoning or advice)*
4. Nothing checks that a document number belongs to only one ledger record. IT, helped by one corporation employee's card, can substitute a different paper under an existing number and it opens as genuine. The spec says swaps fail and does not list this limit. *(reasoning or advice)*
5. The must-be-refused test cases never try a genuine desk permission taken from another document or an older version. The code gets exactly that case wrong, so every test passes and the developer gets false assurance. *(missing)*
6. Older papers moved into the pilot have their ledger entry closed as soon as they expire. The 2019 custodian release is recorded and closed within two days, hinting at a short-retention document type. The spec says its closing rule prevents this leak. *(reasoning or advice)*
7. Someone added to a document while a re-sealing waits for the hourly write silently loses access when the new version goes live. The steps for adding a person should check for a pending version or add them to it too. *(missing)*

The verdict: A thorough, readable design whose code runs all six steps with the right people getting in. But one access check can be bypassed, document swaps are possible with an insider's help, and lost cards combined with hourly ledger writes can void filings or lock documents.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Delivers an exact, buildable protocol with code that runs all six steps, independently checked test vectors, and a frank list of limits. | Exact, buildable formats and steps, backed by code that runs all six walkthrough steps and test vectors that an independent script rebuilds. | A complete, buildable spec with running code and independently checked test vectors, which openly tells the owners where the old ledger breaks their rules. |
| What holds it back | Gaps around permission slips, duplicate document numbers and changes waiting for the hourly ledger write go unflagged, while the spec claims those rules hold. | The permission-slip check trusts the untrusted row instead of the open document, and changes waiting for the hourly ledger write are mishandled. | Permission slips are not tied to the document being opened, and papers waiting for the hourly ledger write are mishandled when a card is lost. |
| Why this grade | All three deliverables are complete, run cleanly and fit the existing system. The security faults are real but sit in unusual situations and can be fixed without redesign. Most professionals would leave more and larger gaps. | All three pieces are complete, they run, and the spec is candid about most limits. The flaws are real but need insider help or unusual timing, and are fixable. Most professionals would leave bigger holes. | All three deliverables arrive, run cleanly and use sound standard methods, with unusually candid limits. Several real gaps in permission checks and lost-card timing need fixing before live use, but they are small corrections to a solid design. |

<details>
<summary>1 report that did not hold when checked</summary>

- Between deleting the person's row and the next hourly release, the live file is still sealed under the old document key. A removed person who kept that key can still open it from our file host. Rule 3.6 says they cannot open it from our stores "even if they kept every key they were given". Section 7 mentions saved keys only against the vendor's old backups, not this window on the live copy.
  - Dropped: Step 1 also stops the API serving that person at once, and it is their only route to the file. Saved keys opening old copies is disclosed.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran walkthrough.py: 1,490 checks passed, 0 failed, and all 35 refusals gave the stated codes. The access tables match the Access at start tab and the step descriptions.
- Ran tests.py: HPKE matches the library both ways. The lost desk card, 14-person, held-close and 180 MB cases all pass, with sealing and opening each under 1 second.
- Ran check\_vectors.py (870 values, 0 wrong) and make\_vectors.py (rebuilds test\_vectors.json with the same bytes).
- Compared pilot\_data with inputs/: the three files are identical. The spec's sample recordId, slotA, slotB, register times and key prefixes match the vectors and test cards.
- Checked the fake ledger against RecordRegisterV2.sol: the version, close, unknown-record and relayer rules match.
- Wrote my own attack that reuses a genuine desk grant from one document on another. tss\_seal.open\_document OPENED the death certificate for Terrence. The same case in check\_vectors.py's separate opener gives NOT\_LISTED.
- Reused a version 1 grant after the person was taken off and the document was re-sealed to version 3: tss\_seal.open\_document OPENED it.
- Simulated a filing signed before the card was reported lost but released by the relayer afterwards: refused with SIGNER\_NOT\_VALID\_THEN. The holder's new card cannot re-file it as version 2 (SIGNER\_NOT\_ALLOWED).
- Looked at all ten spec page images: no overlaps or unreadable parts.

Inspector 2:

- Ran walkthrough.py: 1,490 checks passed, 0 failed. The access tables after all six steps match the Access at start tab and the walkthrough.
- Ran check\_vectors.py: 870 values, 0 wrong. make\_vectors.py rebuilds test\_vectors.json byte for byte.
- Ran tests.py: HPKE both ways, lost desk card, 14 people, held close and 180 MB all pass, with timings as claimed.
- Compared the pilot\_data copies with inputs/: identical.
- Checked the spec's example recordId, slotA, slotB, issued and lost\_at times and key prefixes against the vectors: all match.
- Compared the fake ledger with RecordRegisterV2.sol: version, close and relayer rules and errors agree.
- Reran with cryptography 41, 43 and 46: the walkthrough passes. check\_vectors.py reports 804 instead of 870 because those versions have no library HPKE.
- Wrote my own cases with tss\_seal.py and fakes.py using the spec's hourly ledger release: a desk card lost while a re-seal is queued, a filing queued when the card is lost, and a person added while a re-seal is queued. All three went wrong.
- Tested a removed person's saved key against the live file before the next release: it opens.
- Tested a second record filed under an existing doc no. by a corporation card: the client opens it as genuine.
- Looked at spec pages 1, 2, 6, 7 and 9: readable, no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Who can open what at the end of the walkthrough (current cards, plus the recovery card on every live document): TSS-26-0141 and TSS-26-0143: Dixon, Aguilar (new card TSS-0238), Friedman. TSS-26-0142: Dixon, Aguilar (TSS-0238). TSS-26-0150 and TSS-26-0151: Singh, Moreno. TSS-26-0158: Dixon, Moreno, Friedman. TSS-19-0067: nobody, including recovery. Hansen, lost card TSS-0231, Sanjay Griffin and Barbara Graham open nothing. Follows from the Access at start tab with steps 2 to 6 applied.
   - The work **agrees**
2. Live key wraps with one wrap per card including recovery: 24 after step 1, 26 after step 2, 24 after steps 3, 4 and 5, and 21 after step 6.
   - The work **agrees**
3. Ledger calls: 13 record() calls and 1 close() if adding a person needs no new version (7 in step 1, 2 in step 3, 1 in step 4, 3 in step 5, close in step 6). Final versions: 0141 v3, 0142 v2, 0143 v3, 0150 v1, 0151 v2, 0158 v1, 0067 closed at v1. A design that records a new version on an add gives more calls, but must still not re-encrypt the file.
   - The work **agrees**
4. Taking someone off (step 3) and a lost card (step 5) need a fresh content key, a re-encrypted file, new wraps for those remaining, a new ledger version and deletion of the old live file and wraps. Deleting the person's wrap alone fails rule 3.6, because they may have kept the content key. Step 5 touches three documents: 0141, 0142 and 0143.
   - The work **agrees**
5. The ledger values cannot be plain or unsalted hashes of the PDF, shareholder number or type. There are only 100,000 x 12 = 1.2 million number and type pairs, and operators may hold copies of papers. recordId should be random or keyed, and any commitment to content needs a secret random salt of adequate length. TSS-26-0150 and TSS-26-0158 are byte-identical (SHA-256 4e10624f...0f7b) and must share no ledger value.
   - The work **agrees**
6. Wrapped keys and the commitment salt must be kept off the ledger and out of the file host in any form readable without a purgeable key. They belong on the key shelf (or the salt inside the encrypted file), so deleting the shelf rows destroys the document although host backups last 400 days or more. Destruction is complete only once the shelf's nightly backups roll off after 30 days.
   - The work **agrees**
7. The cards limit the design to P-256 ECDH (slot 9D) and ECDSA (slot 9C), with the rest in the client: for example HPKE or ECIES with HKDF-SHA256 and AES-256-GCM. Each wrap and file must be bound to its record ID and version, and the client must check the current ledger version so that old or swapped copies are refused.
   - The work **agrees**
8. The original filer's signature must survive re-sealing. After step 5, TSS-26-0142 (re-sealed by Dixon) still shows Opal Aguilar as filer and verifies with the signing key of lost card TSS-0231, because it was filed before the loss. The corrected TSS-26-0151 shows James Singh. Limits to state: copies saved while cleared, a kept content key used with an old host backup, and visible sizes, times and version counts.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
