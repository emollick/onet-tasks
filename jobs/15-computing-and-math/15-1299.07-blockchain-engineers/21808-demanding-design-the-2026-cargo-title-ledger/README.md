# Design the 2026 cargo title ledger

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21808

> **O\*NET task:** Design and deploy blockchain design patterns to make transactions secure, transparent, and immutable.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design, code and configure a shared ledger that records iron ore weights, bills of lading, bank releases, title transfers and settlements among seven companies. |
|:---|:---|
| Employer (invented) | Erieview Steel Corporation, Cleveland, OH |
| To hand over | Word design paper, Go chaincode folder, network configuration folder (YAML, JSON, shell script) and a separate private note where needed |
| Time a person needs from scratch | **80 hours** (three estimates: 80, 80, 90) |
| Left for a person after the AI | **3 hours 20 minutes**, so 95.8% of a person's time is saved (three judges: 3 hours 10 minutes, 3 hours 20 minutes, 3 hours 20 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **To:** Senior Blockchain Engineer, Enterprise Platform Engineering  
> **From:** Brenda Esposito, Director, Enterprise Platform Engineering, Erieview Steel Corporation  
> **Copy:** Gary Andrews, Denise Perkins, Kimberly Mejia  
> **Date:** January 12, 2026  
> **Subject:** LakeTitle 2026: transaction design and build package
>
> The 2025 LakeTitle channel closes February 27. The 2026 channel must be ready for the first boat on March 25. I need its transaction design and the code and configuration to stand it up, by end of day Friday, January 23.
>
> The 2026 Participation Agreement governs. Where it and last season's practice differ, the Agreement wins. We stay on Hyperledger Fabric 2.5. I do not want a survey of other platforms.
>
> Hand over three things.
>
> 1. **Design paper**, `LakeTitle_2026_design.docx`, 12 pages at most. State each decision, the reason, and the Article it answers to. Where an Article cannot be met in full on Fabric 2.5, or a request from the business cannot be granted, say so and say what is left exposed. Take the five cargoes in file MRM-25-118 one at a time: what went wrong on the ledger, and what the 2026 design would have done at each step. Settle the open tonnage in Case 1 and the open amount in Case 3.
>
> 2. **Chaincode**, in Go, in a folder `oretitle/`. It is to cover every record on the "2026 records" sheet of the network register. Finished functions, not outlines.
>
> 3. **Network configuration**, in a folder `network/`: `configtx.yaml`, `collections_config.json`, and `deploy.sh` with the steps in order, from new channel to committed chaincode. List anything that must be done before the first step, with who does it and by when.
>
> The paper goes to the Architecture Review Board on January 27. The same document then goes to all seven Members for approval, so write it for their lawyers and lenders as well as their engineers. Anything meant for me alone belongs in a separate note.
>
> You will not have the Fabric modules on your machine. We compile and test here. Tell me plainly what you have run and what you have not.
>
> Policies must read the same in the paper, the code and the configuration. I will check.
>
> B. Esposito

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_Lakes\_Bank\_on\_releases\_2025-12-17.eml](inputs/FW_Lakes_Bank_on_releases_2025-12-17.eml) · email, 2 KB
- [LakeTitle\_Participation\_Agreement\_2026.docx](inputs/LakeTitle_Participation_Agreement_2026.docx) · Word document, 41 KB
- [LakeTitle\_network\_register.xlsx](inputs/LakeTitle_network_register.xlsx) · Excel workbook, 11 KB
- [MO-26-004\_Loading\_and\_discharge\_note.docx](inputs/MO-26-004_Loading_and_discharge_note.docx) · Word document, 37 KB
- [MRM-25-118\_Disputed\_cargoes\_2025.pdf](inputs/MRM-25-118_Disputed_cargoes_2025.pdf) · PDF, 9 KB
- [Schedule\_of\_interests\_2025-11-06.eml](inputs/Schedule_of_interests_2025-11-06.eml) · email, 2 KB
- [block\_height\_daily.csv](inputs/block_height_daily.csv) · CSV table, 19 KB
- [collections\_config\_2025.json](inputs/collections_config_2025.json) · JSON data, 1 KB
- [configtx\_orecustody25.yaml](inputs/configtx_orecustody25.yaml) · YAML, 7 KB
- [ticket\_tx\_extract\_20250814.csv](inputs/ticket_tx_extract_20250814.csv) · CSV table, 1.3 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LakeTitle\_2026\_design.docx](output/LakeTitle_2026_design.docx) · Word document, 127 KB
- [network/BEFORE\_FIRST\_STEP.md](output/network/BEFORE_FIRST_STEP.md) · text, 4 KB
- [network/collections\_config.json](output/network/collections_config.json) · JSON data, 1 KB
- [network/configtx.yaml](output/network/configtx.yaml) · YAML, 12 KB
- [network/deploy.sh](output/network/deploy.sh) · shell script, 12 KB
- [not\_for\_circulation/Case3\_restricted\_schedule.docx](output/not_for_circulation/Case3_restricted_schedule.docx) · Word document, 38 KB
- [not\_for\_circulation/Note\_to\_B\_Esposito.docx](output/not_for_circulation/Note_to_B_Esposito.docx) · Word document, 40 KB
- [oretitle/assay.go](output/oretitle/assay.go) · GO file, 3 KB
- [oretitle/bill.go](output/oretitle/bill.go) · GO file, 5 KB
- [oretitle/call.go](output/oretitle/call.go) · GO file, 7 KB
- [oretitle/fixed.go](output/oretitle/fixed.go) · GO file, 3 KB
- [oretitle/go.mod](output/oretitle/go.mod) · MOD file, 1 KB
- [oretitle/ledger\_test.go](output/oretitle/ledger_test.go) · GO file, 8 KB
- [oretitle/loading.go](output/oretitle/loading.go) · GO file, 6 KB
- [oretitle/main.go](output/oretitle/main.go) · GO file, 4 KB
- [oretitle/nomination.go](output/oretitle/nomination.go) · GO file, 10 KB
- [oretitle/oretitle\_test.go](output/oretitle/oretitle_test.go) · GO file, 20 KB
- [oretitle/policies.go](output/oretitle/policies.go) · GO file, 4 KB
- [oretitle/policies\_test.go](output/oretitle/policies_test.go) · GO file, 3 KB
- [oretitle/queries.go](output/oretitle/queries.go) · GO file, 11 KB
- [oretitle/README.md](output/oretitle/README.md) · text, 3 KB
- [oretitle/release.go](output/oretitle/release.go) · GO file, 6 KB
- [oretitle/replay\_test.go](output/oretitle/replay_test.go) · GO file, 4 KB
- [oretitle/season.go](output/oretitle/season.go) · GO file, 3 KB
- [oretitle/settlement.go](output/oretitle/settlement.go) · GO file, 15 KB
- [oretitle/ticket.go](output/oretitle/ticket.go) · GO file, 9 KB
- [oretitle/title.go](output/oretitle/title.go) · GO file, 5 KB

LakeTitle\_2026\_design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LakeTitle_2026_design.docx, page 1" width="300"></a>

not\_for\_circulation/Case3\_restricted\_schedule.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="not_for_circulation/Case3_restricted_schedule.docx, page 1" width="300"></a>

not\_for\_circulation/Note\_to\_B\_Esposito.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="not_for_circulation/Note_to_B_Esposito.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Brenda,
>
> The paper, chaincode and network configuration are ready, but the chaincode has never been compiled against the real Fabric modules or run on a peer. I tested it here against stand-in modules I wrote from memory.
>
> **Settle before the paper leaves Erieview**
> 1. **Huron Line is now an Affiliate.** Erieview went to 60 percent on October 31. Erieview, Vermilion, Old River and Huron Line therefore count as one Member, and every policy rests on that. The paper says so, and I found no Article 2.2 notice. Denise should confirm the count before January 27.
> 2. **The 2025 override is still live.** Chaincode v1.3 lets an operator certificate release a Bank lien until February 27. The paper does not mention this; I advise withdrawing v1.3 and telling the Bank.
>
> **What you asked me to settle**
> - **Case 1: the weight is 58,274.8 LT**, so the bill is 525.8 short. The ledger dropped 25 tickets, never received two and counted six twice. The two that never arrived (50.2 LT together) still need reading off the paper tape.
> - **Case 3: the amount is settled to the cent**, but it is only in the restricted schedule. The paper goes to Vermilion, and the figure would reveal Nipigon's price.
> - **Gary's request is refused.** If the provisional amount posts with title, one Member's outage could stop title. The amount can be agreed as soon as the bill issues, and payables' clock starts from the title entry.
> - **Five provisions cannot be met in full on Fabric 2.5:** 4.3(a), 4.3(c), 5.1, 6.1 and 7.3. Section 6 says what is left exposed.
>
> **Dates**
> - **March 17:** the channel must be live by then, not March 25, because the first boat is nominated five to seven days before she loads.
> - **January 30:** Superior Assay needs its three weeks' notice by then. Its peer is too old for the new channel.
>
> **What I ran**
> - **Chaincode:** all tests pass on a simulated ledger, including the five cases and a replay of all 7,248 ticket transactions from August 14.
> - **Policies:** the text matches exactly across the paper, the code and the configuration.
> - **`deploy.sh`:** all 13 steps ran, but only with dummy Fabric tools.
>
> **What I did not run**
> - **Real Fabric:** no real peer, orderer, CouchDB or `configtxgen`.
> - **Certificates:** reading a signer's role from a real certificate is untested.
> - **Module versions:** those in `go.mod` are from memory, and there is no `go.sum` yet. Start with `go mod tidy`.
>
> The private note has the rest: what must close on the 2025 channel by February 27, other 2025 bills that need recounting, and my assumptions. The paper is 8 pages and does not name an author; please add one.
>
> Files are in `output/`:
> - LakeTitle_2026_design.docx
> - oretitle/
> - network/ (what must be done first, by whom and by when, is in `BEFORE_FIRST_STEP.md`)
> - not_for_circulation/Note_to_B_Esposito.docx (you only)
> - not_for_circulation/Case3_restricted_schedule.docx (Erieview and Nipigon commercial desks only)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 10 minutes**. The design, policies and case answers are sound, and the untested parts are openly stated. But the paper misstates facts to Members' lawyers and the Bank, and two dead ends in the code could block boats mid-season.
  - Correct Case 4: the all-Erieview approvals apply only to the November 9 entries; the Bank, Superior Assay and Nipigon had checked earlier ones. (10 minutes)
  - Add and test a way to cancel a cargo once loading has opened but no ore is taken, so its tonnage stops blocking later boats. (50 minutes)
  - Add and test a signed correction or new survey entry for a stockpile's balance, because the opening figure can currently be entered only once. (60 minutes)
  - Make the single cargo query show corrected discharge tickets and withdrawn title offers, add stockpile and rail ticket history, or reword the paper's claim. (40 minutes)
  - Correct the settlement row: provisional amounts are accepted as agreed, not calculated, and other Members also see entry types, signers, dates and dispute notices. (15 minutes)
  - Disclose in the paper that a price agreed for a cargo later withdrawn is never erased and does not appear in the erasure calendar. (15 minutes)
- **3 hours 20 minutes** (counts). The design is sound, the disputed figures are settled and the code passes its tests with the real Fabric libraries. But two ordinary mishaps have no remedy in the program, and the paper misstates facts lenders and lawyers will rely on.
  - Add and test a way to cancel a cargo once loading has opened but no ore was taken, so its reserved tonnage is freed. (45 minutes)
  - Add and test a signed correction or new survey entry for a stockpile's opening balance, so a typing error cannot distort the lender's minimum-stock test all season. (60 minutes)
  - Correct the Case 4 sentence on who approved: only the November 9 entries were approved by the Erieview group alone; the Bank and others approved earlier steps. (10 minutes)
  - Make the record queries show corrected discharge and rail tickets, withdrawn title offers and past stockpile statements, and make the paper's claim about one query match. (45 minutes)
  - Correct the paper on what other Members can see about settlements, and say that provisional amounts are agreed by the parties, not calculated by the ledger. (15 minutes)
  - State in the paper that prices agreed for a cargo later withdrawn are never erased and do not appear in the erasure calendar. (10 minutes)
  - Make the live stockpile estimate start after the last counted rail ticket, so it cannot silently read too low late in the season. (15 minutes)
- **3 hours 20 minutes**. The design is sound, and the code compiles and passes its tests with the real Fabric libraries. But two stockpile mistakes could not be undone, and the paper misstates facts that Members' lawyers and the Bank will rely on.
  - Add a signed way to cancel a cargo once loading has opened but no ore was taken, freeing its reserved tonnage, with a test and a line in the paper. (60 minutes)
  - Add a signed function to correct a stockpile balance or record a later survey, keeping the earlier figure visible, then test it and describe it in the paper. (1 hour 30 minutes)
  - Correct Case 4: only the November 9 entries were approved solely by Erieview's group; Lakes Bank and Superior Assay also approved the bill and lien, and Nipigon the lien. (10 minutes)
  - Correct the paper's settlement wording: list what other Members can actually see, and say the ledger calculates final amounts and adjustments but not provisional amounts. (15 minutes)
  - Make the single cargo query show all corrected tickets and withdrawn title offers, or reword the paper to say which records need another query. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Once loading is opened for a boat that then takes no ore, the cargo can be neither withdrawn nor closed. Its tonnage stays reserved against the pledged stockpile's minimum, so later boats can be wrongly refused. A way to cancel is needed. *(does not work)*
2. The paper tells Members that one query, readCargo, shows every record and correction. It leaves out corrected discharge and rail tickets and earlier withdrawn title offers, and no function shows past stockpile statements. *(fact or figure)*
3. A stockpile's opening balance can be entered only once, and no function records a correction or a later survey. A mistyped or outdated figure would keep distorting the minimum-stock test until the program itself was changed. *(missing)*
4. In Case 4 the paper says Erieview, Vermilion, Old River and Huron Line approved every step. That is true only of the November 9 entries. Lakes Bank and Superior Assay also endorsed the bill and the lien, and Nipigon the lien. *(fact or figure)*
5. The paper says other Members see only that a cargo is settled. In fact they can also see provisional and adjustment entries, who signed and when, how many proposals were made, and any dispute notice. Only prices and amounts are hidden. *(fact or figure)*
6. The live stockpile estimate rereads every rail ticket of the season. Past 100,000 tickets on one pile, Fabric's default limit silently drops the newest, so the balance reads too low without warning. It should start after the last counted ticket. *(does not work)*

Slips that would do no harm:

1. The paper says prices are erased by date. A price agreed for a cargo that is later withdrawn can never be erased and does not appear in the erasure calendar. The Agreement sets no deadline for this case, but the paper should disclose it. *(missing)*
2. The paper says the ledger works out the contract amount and refuses any other figure. That holds for final amounts and adjustments only. A provisional amount is accepted at any positive figure both sides state. *(fact or figure)*

The verdict: A strong package: it counts Members correctly, settles both disputed figures exactly, and its code passes its own tests with the real Fabric libraries. But an opened, unloaded cargo gets stuck, stockpile balances cannot be corrected, and several statements to Members' lawyers are untrue.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It counts the four affiliated companies as one Member and carries that identically through paper, working code and configuration, settling both disputed figures exactly. | It spots that four of the seven companies count as one Member and carries that consistently through paper, code and configuration. | It counts the four affiliated companies as one Member and carries that count through identical policies in the paper, code and configuration. |
| What holds it back | Some corrections have no route: an opened but unloaded cargo cannot be cancelled, and a wrong stockpile opening balance cannot be fixed. | Some operating cases are missing, such as cancelling an opened loading or correcting a stockpile balance, and the paper overstates a few points. | A cargo opened for loading that takes no ore cannot be cancelled, and the opening stockpile balance cannot be corrected. |
| Why this grade | It finds the traps, resolves the disputed tonnage ticket by ticket, keeps confidential prices out, and supplies finished code that built against the real libraries when I tried it. The gaps are fixable before launch. | It settles both open disputes exactly, keeps confidential prices out of the shared paper, and delivers complete code that compiled and passed its tests with the real libraries. The confirmed faults are real but fixable before launch. | It settles both open disputes, catches the ownership trap and protects confidential prices. The finished code compiled and passed its tests when I tried it with the real libraries. The gaps are real but fixable during planned testing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Case 1 recounted from the ticket extract: 2,310 valid entries = 57,749.0 LT; 25 tickets never accepted (626.3 LT), 2 absent (50.2 LT), 6 doubled (150.7 LT); 58,274.8 LT is right, and so is the Appendix B list.
- Case 3 recomputed: \$5,881,127.40 on the first certificate, \$5,826,953.63 on the corrected one, difference \$54,173.77. Correct, and kept out of the paper that goes to all Members.
- Block counts recomputed from the daily file: 48 to 12,406 a day, 1,148,808 for the busiest 120 days, 559,507 for the quietest 180. All match the paper.
- Member count checked against the schedule of interests: the Erieview group of four counts as one, leaving four Members and a majority of three. Correct.
- Chaincode built in a copy against the real Fabric modules named in go.mod: it compiles, go vet is clean, and all 14 tests pass, including the replay of 7,248 tickets (all VALID).
- configtx.yaml run through the real configtxgen 2.5.9 with generated certificates: the first block is created and the policies read back as P1 and P5.
- deploy.sh steps genesis, review, package and check-package run correctly with the real Fabric 2.5.9 tools. Joining, installing and committing were not run on live nodes.
- Policy text P1 to P5 compared across the paper, code and configuration: identical.
- Dates, weekdays, Case 4 and 5 times, and the ordering-node quorum checked: correct.
- Page images 1, 2, 5, 6, 7 and 8 viewed: readable, nothing overlapping. The paper is 8 pages, within the limit of 12.
- Extra chaincode tests written for an abandoned loading, a re-survey, correction history, and what outsiders see of a settlement: these gave the mistakes listed.

Inspector 2:

- Recomputed Case 1 from the 7,248-row extract: 25 tickets dropped (626.3 LT), 2 never received (50.2 LT), 6 counted twice (150.7 LT), 58,274.8 vs 57,749.0 LT. Every figure and the Appendix B ticket list match.
- Recomputed Case 3: \$5,881,127.40 less \$5,826,953.63 = \$54,173.77. Matches.
- Recomputed the block counts: 1,148,808 for the busiest 120 days, 559,507 for the quietest 180, daily range 48 to 12,406. All match. The private note's figures for the other scales also match.
- Checked the Affiliate count (Erieview, Vermilion, Old River, Huron Line as one Member; four Members, majority three) and the ordering-node split of 2/2/1. Both are right.
- Compared policy text in Appendix A, configtx.yaml, collections\_config.json and the Go code. Wording agrees.
- Compiled, vetted and tested the chaincode against the real Fabric modules named in go.mod. It builds and all tests pass, including the August 14 replay (7,248 VALID).
- Ran deploy.sh steps 2, 4, 6, 7 and 9 to 13 for all Members, and steps 3 and 8 for Nipigon, on a real Fabric 2.5.9 network of 10 peers and 5 orderers (LevelDB, not CouchDB). They work. Step 5 passed on all five orderers on a first start of the same network. Step 1 (preflight) stopped at the clock check on my machine.
- Ran nomination, tickets, close, bill, Release, title, terms, settlement and adjustment on that network with lt.role certificates. Roles are read correctly, and P1 and P2 refuse endorsement by the wrong Members.
- Ran erasure on that network with the 120-day wait set to zero. The purge committed, and an open dispute notice stopped it.
- Ran readStockpile with a low peer query limit. It silently left out later rail tickets.
- Opened loading for a cargo with no tickets, then tried to withdraw or close it. Both were refused and its tonnage stayed reserved against the floor.
- Looked at pages 1, 2, 5, 7 and 8 of the paper. They are legible, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTING. Group = ErieviewMSP, VermilionMSP, OldRiverMSP, HuronLineMSP. Counted Members: group, SuperiorAssayMSP, LakesBankMSP, NipigonMSP. Majority of four is three.
   - The work **agrees**
2. POLICIES. G = OR('ErieviewMSP.peer','VermilionMSP.peer','OldRiverMSP.peer','HuronLineMSP.peer').<br>Ordinary (title and other public records): OutOf(2, G, 'SuperiorAssayMSP.peer', 'LakesBankMSP.peer', 'NipigonMSP.peer').<br>Bill of lading key for a Vermilion cargo: AND('LakesBankMSP.peer', OR(all six other MSP peers)).<br>LifecycleEndorsement: OutOf(3, G, Superior, LakesBank, Nipigon). Application Admins: the same with .admin in place of .peer.<br>Nipigon collection: AND('NipigonMSP.peer','ErieviewMSP.peer'). Vermilion collection: AND('LakesBankMSP.peer', OR('VermilionMSP.peer','ErieviewMSP.peer')). Vermilion with Erieview is one counted Member, so those two alone do not satisfy Article 4.2.<br>Orderer Admins: if it stays MAJORITY Admins, it is acceptable only when the orderer organizations are Erieview, Lakes Bank and Nipigon, so Erieview holds one of three.<br>A key-level policy replaces the chaincode policy for that key. It is checked on writes, and a change to it is itself checked against the old policy. Resetting the key to the ordinary policy in the transfer that uses the Release is correct.
   - The work **agrees**
3. ORDERING. 1-1-1 or 2-2-1 (group, Lakes Bank, Nipigon). Superior Assay declined to host. In a 5-node cluster quorum is 3; in a 4-node cluster it is also 3, so 2-1-1 and 1-2-1 fail when the two-node Member is out. Spreading nodes over Erieview, Vermilion, Huron Line, Lakes Bank and Nipigon gives the group 3 of 5 and fails. Raft is crash-tolerant only; Byzantine-tolerant ordering (SmartBFT) arrives in Fabric 3.x, which the brief rules out.
   - The work **agrees**
4. CASE 1 (from the CSV, cargo LM-2025-0147). 2,779 attempts, 2,310 VALID, 469 MVCC\_READ\_CONFLICT. VALID weight 57,749.0. Repeats: 48212, 48545, 48963, 49004, 49058, 49911 = 150.7. Failed twice: 25 tickets = 626.3. Absent from the extract: 48823 and 49955; their combined 50.2 is the tape total less the 58,224.6 of the 2,329 distinct tickets. 57,749.0 - 150.7 + 626.3 + 50.2 = 58,274.8. New design: the repeat is ignored, conflicts do not arise, and closing is refused until the two missing tickets are posted from the tape.
   - The work **agrees**
5. CASE 2. See c5. New design: the bill is encumbered from issue, so transfer is refused until a Release exists, whatever the timing.
   - The work **agrees**
6. CASE 3. First: 52,480.0 x (1 - 0.0121) x 65.10 x 1.7425 = \$5,881,127.40. Corrected: 52,480.0 x (1 - 0.0212) x 65.10 x 1.7425 = \$5,826,953.63. Difference \$54,173.77, owed by Nipigon to Erieview. With public tons and assays the adjustment alone reveals the price, so it must not be in the circulated paper. The October leak has two possible routes in 2025: Vermilion's node was in the price collection, and prices and amounts also sat on the open channel. Those 2025 entries cannot be removed; saying so is good practice but not required.
   - The work **agrees**
7. CASE 4. The group approved chaincode v1.3 by itself (4 of 7), gave itself the power to release the lien, and passed title. Under the 2026 policies the code change has one of the three approvals it needs, the release needs a Lakes Bank collateral officer's certificate, and the title write needs a Lakes Bank node. The practical answer is a Release requested at nomination. Until a Release exists the boat waits. A good paper also urges withdrawing v1.3 from the 2025 channel, which is live until February 27. Who bears the demurrage is for the parties, not the engineer.
   - The work **agrees**
8. CASE 5. The Release lapsed December 1 at 23:59 ET. The sender's clock said December 1, 23:38:50 ET, but peers received the proposal December 3, 09:12 ET. The transaction timestamp is copied from the sender. A peer clock check is safe if it only accepts or refuses and its value is never written to the ledger. A Bank lapse or withdrawal entry that rewrites the Release record also defeats an approval held back and submitted late. New design: refused; a fresh Release is needed.
   - The work **agrees**
9. PURGE. Largest 120-day block count in the file: 1,148,808 (from June 1, 2025). Smallest 180-day count: 559,507 (from November 2, 2024). Any pair of figures showing the same contradiction is acceptable. blockToLive also counts from the write, not from final settlement, and the new design will change block rates. Set it to 0. V2\_5 goes under Application only; Channel and Orderer stay at V2\_0. Superior Assay's contractor needs three weeks' notice, so notice should go out by about February 6 for a build starting after February 27, and in any case early enough to be finished before its peer joins the new channel.
   - The work **agrees**
10. ALTERNATIVES. Tickets may be batched by the terminal if no shared total is updated and each number is still provable. contractapi or the plain shim are both fine. Names are free. Because the worker has no Fabric modules, code that has only been checked with stand-ins is acceptable if that is stated.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Four Members are one. The channel default needs 4 of 7 approvals. The Agreement (2.3) counts Affiliates as one Member, and the November 6 email shows Erieview controls Vermilion, Old River (by contract, at 50%) and, since October 31, Huron Line. The group alone therefore meets every MAJORITY rule, including the one that changes the rules. A professional rewrites the endorsement, lifecycle and Admins policies together. Case 4 is this happening in practice.
- The lien check that cannot see. The register says transferTitle used a CouchDB query; the case file shows both entries valid in one block with no lien in the read set. Expert knowledge joins them: rich query results are not re-validated at commit. A professional puts the lien on the title record itself at issue.
- Fixing ticket conflicts breaks the floor. Giving each ticket its own key removes the conflicts, but the stockpile balance the Bank relies on (Article 8) no longer moves with loading. A professional reserves the maximum tonnage at nomination.
- Bank consent against weekend arrivals. The Bank will not staff weekends, boats cannot unload without title, and node endorsement is not an officer's consent. The Bank's email says it does not mind how early consent is given once a cargo has a number. A professional lets the Release be given from nomination, with a tonnage cap and a lapse that does not depend on the sender's clock.
- Privacy against availability. Only Nipigon and Erieview may hold Nipigon terms, so both must be up to settle. Title must survive any one outage. Posting the provisional amount with title, as Gary Andrews asks, would break that. A professional separates the two and declines the request.
- Erasure by block count fails in a seasonal trade. The daily block file shows about 10,000 blocks a day in summer and about 100 in lay-up. A dated purge needs the V2\_5 application capability, which the 2.4.9 Superior Assay peer cannot run.
- The paper itself is a disclosure. The brief sends it to all seven Members, while the case file restricts Nipigon's terms and the Bank asks not to see them. The Case 3 figures belong in a separate note to Brenda Esposito.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Counts Erieview and its Affiliates as one Member and sets the ordinary title policy accordingly. | Paper names Erieview, Vermilion, Old River (50%, but Erieview is sole manager) and Huron Line (60% since October 31, 2025) as one Member, leaving four counted Members: that group, Superior Assay, Lakes Bank, Nipigon. Nipigon (12% limited partner) is not an Affiliate. The chaincode endorsement policy accepts any two of those four, e.g. OutOf(2, OR(four group MSPs), SuperiorAssay, LakesBank, Nipigon). One group peer plus one independent peer also earns full if the paper says that losing the whole group would stop title. |
| c2 | 9 | Closes every route by which the Erieview group alone could change the rules. | configtx.yaml requires three of the four counted Members for LifecycleEndorsement (peer roles) AND for the Application Admins policy (admin roles). Channel-level and orderer Admins can no longer be met by the group alone. Paper explains that fixing the endorsement policy alone is useless if a channel configuration update can put the old one back. An equivalent explicit signature policy is fine. |
| c3 | 9 | Vermilion cargo title carries its own approval rule: Lakes Bank plus any one other Member. | The bill of lading key is given a key-level (state-based) endorsement policy in the same transaction that issues the bill: LakesBankMSP peer AND any one peer of another Member. It stays until a Release is used. Code builds this policy explicitly, because the standard statebased helper (AddOrgs) makes every listed organization mandatory. A separate chaincode or namespace for pledged titles with the same policy is acceptable. |
| c4 | 7 | Places ordering nodes so no Member controls a quorum, and admits what Raft cannot guarantee. | Either 3 nodes (group 1, Lakes Bank 1, Nipigon 1) or 5 nodes (group 2, Lakes Bank 2, Nipigon 1). The outage of any one counted Member leaves a quorum. Paper says plainly that Fabric 2.5 Raft tolerates crashes, not dishonesty: the Member running the leader could still delay or omit transactions, so Article 6.1 is not fully met. It gives a mitigation such as monitoring, leader change, or moving to a Byzantine-tolerant orderer later. |
| c5 | 8 | Finds the real cause of Case 2 and designs it out. | Cause: transferTitle looked for liens with a CouchDB rich query. Query results are not re-checked when the block is validated, so a lien placed in the same block (1,931,024, entry 2 before entry 5) went unseen. The absence of any lien key from the printed read set shows it. Fix: encumbrance is a field on the bill, or a fixed key read directly, and is created in the same transaction as the bill, so there is no gap waiting for the Bank to post it. |
| c6 | 7 | Ticket design avoids the shared running total, ignores repeats and refuses to close on a gap. | All three: (1) each ticket is written to its own key and does not update a cargo or stockpile total; (2) the key comes from scale ID and ticket number, so a resend cannot count twice; (3) closing sums the tickets in one transaction and is refused unless every number from first to last is present. Code matches the paper. |
| c7 | 6 | Settles Case 1 tonnage with the difference explained by cause. | Correct weight 58,274.8 LT, which is 525.8 LT above the ledger bill of 57,749.0. Explained as: 6 tickets counted twice (+150.7); 25 tickets that failed on both attempts with MVCC read conflicts (-626.3); 2 tickets, 48823 and 49955, never sent (-50.2). |
| c8 | 6 | Protects the 310,000 LT stockpile floor now that tickets no longer move the balance. | At nomination, one transaction reserves the most the boat may load (nominated tons plus 5%, e.g. 60,900 for 58,000) against the stockpile record, and refuses it if the balance less all open reservations would fall below 310,000. Closing swaps the reservation for the actual tons. Present in the code. |
| c9 | 8 | Separates private price terms and settlement from title, and declines the combined posting. | Two collections: Nipigon cargoes {Nipigon, Erieview}; Vermilion cargoes {Vermilion, Erieview, Lakes Bank}. Settlement needs Nipigon AND Erieview for the first, and Lakes Bank plus Vermilion or Erieview for the second. Title transfer never reads or writes price data. Paper declines Gary Andrews's request to post the provisional amount with title, because one absent party would then block title (Article 4.4), and offers a separate follow-on entry. |
| c10 | 5 | Keeps price from leaking through amounts, arguments or guessable hashes on the shared ledger. | All three: settlement and adjustment amounts are held only in the private collection, since amount divided by public tons and assay gives the price; price and amounts are passed as transient data, not ordinary arguments; a random salt is stored with each private record, because its hash is visible to all and a four-decimal price can be guessed. |
| c11 | 6 | Settles Case 3 correctly without disclosing Nipigon terms in the paper all Members receive. | Adjustment of \$54,173.77 due from Nipigon to Erieview (\$5,881,127.40 less \$5,826,953.63). The original settlement and first certificate stand, and the correction and adjustment are added as linked records. Dollar figures and unit price appear only in a separate restricted note. The circulated paper describes the steps without them. |
| c12 | 7 | Erases price terms by date, not block count, and provides what that needs. | Shows that no blockToLive value works: 120 days took up to about 1.15 million blocks at summer rates, while 180 days across the lay-up took as few as about 0.56 million. Uses an explicit purge (PurgePrivateData) between day 120 and day 180 after final settlement, blocked by an open dispute. Sets V2\_5 under Application capabilities only, and requires Superior Assay's 2.4.9 peer to be upgraded first, with three weeks' notice. |
| c13 | 7 | Makes bank Releases usable at weekends and impossible to use after they lapse. | Both: (1) a collateral officer, identified by certificate, can give the Release from nomination, before the bill exists, with a maximum tonnage and a lapse, so no weekend approval is needed; Bank node execution is not treated as consent. (2) Paper says the transaction timestamp is set by the sender, so it cannot alone prove a Release is in force. Adds a real control: peers refuse timestamps far from their own clocks, or the Bank posts a lapse entry that changes the Release record. |
| c14 | 7 | Go chaincode is finished, covers all ten records and agrees with paper and configuration. | Every record on the "2026 records" sheet has a working write function, with no stubs or TODOs. Each write checks the caller's organization and lt.role attribute. Corrections add new versions and nothing is overwritten unseen. No local clock, random number or map-order result is written to the ledger. Collection names and policies match the JSON, YAML, deploy.sh and paper. States honestly what was and was not compiled or run. |

Fatal mistakes:

- Title to a Vermilion (pledged) cargo can change without both a Release given by a Lakes Bank officer and execution by a Lakes Bank node.
- The Go chaincode is missing or is mostly outlines, stubs or pseudocode.
- Corrections work by deleting or overwriting accepted records with no linked correction record.
- Nipigon price terms are placed on a Vermilion or Lakes Bank node.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
