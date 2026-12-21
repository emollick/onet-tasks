# Choose a blockchain anchoring vendor for survey photos

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21818

> **O\*NET task:** Evaluate new blockchain technologies and vendor products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare three blockchain timestamping vendors using pilot data, recommend one within budget, and tell the client which contract clauses can be signed. |
|:---|:---|
| Employer (invented) | White Rock Baseline LLC, a small roof-survey firm, Dallas, TX |
| To hand over | Word decision memo (up to four pages plus a contract-comment table) and Excel workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 36) |
| Left for a person after the AI | **25 minutes**, so 98.6% of a person's time is saved (three judges: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#anchoring** · Friday, December 11, 2026
>
> **William Burke** 8:06 AM  
> Need the anchoring decision off my desk. Pilot's done. Plumbline, VeriStrata or Tallymark: which one do we sign, on which plan, and what does it cost us for the contract year, March 2027 through February 2028? I have \$30k, and that covers anything else we have to buy to make it work. We're not building our own again, I've lived through that once.
>
> **William Burke** 8:08 AM  
> If you want anything changed in their paper before I sign, tell me exactly what.
>
> **Rosa Dixon** 8:15 AM  
> Cross Timbers wants our comments on Exhibit C by the 18th. I need to know, clause by clause, what we can sign as written and what we can't, with replacement wording I can send straight to Billy Daniels. New contract starts March 1.
>
> **Mason Smith** 8:21 AM  
> Everything's in the folder. Receipts are exactly as they came out of the three portals, the manifest is from our server, and node_export is what our own nodes returned for every transaction and block in those receipts. My scorecard is in the comparison workbook. I had VeriStrata on top.
>
> **William Burke** 8:24 AM  
> Also tell me what we do with everything Terrence's job anchored before he left. It's been going to Ethereum every night since January last year and customers have been told so.
>
> **William Burke** 8:27 AM  
> What I want by end of day Wednesday:
> 1. Decision memo to me, Word, four pages max. Answer first. Exhibit C comments go in the back as a table for Rosa, not counted in the four pages.
> 2. Excel workbook behind it: the check of every pilot receipt for all three vendors, the timing, and the costs. Keep the formulas live so I can change the photo volume and the ETH price.
>
> I'll read the memo, I probably won't open the workbook, but Mason will.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [eth\_basefee\_hourly.csv](inputs/eth_basefee_hourly.csv) · CSV table, 274 KB
- [exhibit\_C\_draft3.docx](inputs/exhibit_C_draft3.docx) · Word document, 39 KB
- [legacy\_anchor\_job.txt](inputs/legacy_anchor_job.txt) · text, 115 KB
- [node\_export.json](inputs/node_export.json) · JSON data, 179 KB
- [pilot\_manifest.csv](inputs/pilot_manifest.csv) · CSV table, 274 KB
- [plumbline\_order\_form.pdf](inputs/plumbline_order_form.pdf) · PDF, 65 KB
- [plumbline\_receipts.json](inputs/plumbline_receipts.json) · JSON data, 1,015 KB
- [tallymark\_proposal.pdf](inputs/tallymark_proposal.pdf) · PDF, 64 KB
- [tallymark\_receipts.json](inputs/tallymark_receipts.json) · JSON data, 1.2 MB
- [vendor\_comparison.xlsx](inputs/vendor_comparison.xlsx) · Excel workbook, 15 KB
- [veristrata\_proposal.pdf](inputs/veristrata_proposal.pdf) · PDF, 37 KB
- [veristrata\_receipts.json](inputs/veristrata_receipts.json) · JSON data, 1.3 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Anchoring\_decision\_memo.docx](output/Anchoring_decision_memo.docx) · Word document, 46 KB
- [Anchoring\_workbook.xlsx](output/Anchoring_workbook.xlsx) · Excel workbook, 1.6 MB

Anchoring\_decision\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Anchoring_decision_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Anchoring_decision_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> William, the decision memo and the workbook are done. The memo runs four pages, with Rosa's Exhibit C table behind it.
>
> **Sign Plumbline, Business plan, by December 31, when their quote runs out.** The contract year costs \$24,235 all in, which leaves \$5,765 of your \$30,000. Get four changes into their order form first; the exact wording is in section 4 of the memo. Two things have to go with it:
> - **One value per survey upload:** Mason sends Plumbline one value for each survey upload instead of one per photo. Photo by photo, the same plan costs \$36,506.
> - **A satellite dish on truck 3:** Without it, only 83% of photos make Cross Timbers' four-hour limit, and they want 99%. With it, the pilot photos come out at 99.6%, assuming it works as well as truck 2's.
>
> **Terrence's job never wrote to Ethereum.** It wrote to Sepolia, a public test network. It also missed 11 nights and stopped after September 17. What customers were told is wrong, and Rosa can't sign clause C-9 as drafted. The memo has the plan to re-anchor those surveys before March 1 and a draft correction for customers.
>
> **Please call Cross Timbers before Rosa sends her comments on the 18th**, because the new C-9 wording discloses this.
>
> **Why not the other two**
> - **VeriStrata:** It controls enough of its own network to rewrite it, which Cross Timbers' draft rules out.
> - **Tallymark:** 61 of its 1,620 receipts don't match the final chain, and 13 of those photos have no anchor at all.
>
> **Rosa:** eight of the twelve clauses can be signed as written, provided the dish goes in and Plumbline changes its network clause. C-3, C-9, C-11 and C-12 need the new wording. Delete the "Why" column before anything goes to Billy Daniels, and have a lawyer read the wording first.
>
> **Mason, three things to confirm:**
> - the chain ID on the old job's node
> - that the phone app makes the digest from the original file before upload
> - that grouped values work through Plumbline; I tested the hashing on your pilot photos, but nothing grouped has been sent to them
>
> The costs are before sales tax. If Texas tax applies, allow about \$1,300. The photo volume and ETH price are the yellow cells on the workbook's Inputs sheet.
>
> Files are in /work/output:
> - Anchoring_decision_memo.docx
> - Anchoring_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The vendor choice, costs, receipt checks and replacement wording are sound and usable. But the advice on one contract clause could commit the company to a promise that one dead phone would break.
  - Stop advising Rosa to sign the four-hour clause if the insurer refuses the failed-phone exception; state the payment and termination risk up front, and replace the spare-phone remedy. (25 minutes)
- **25 minutes** (counts). The vendor choice, costs, order form changes and replacement wording are sound and usable. But the fallback advice on the four-hour clause would have the company accept a promise its own figures show one dead phone can break.
  - Correct the four-hour clause advice everywhere: don't sign it unprotected if the insurer refuses the phone exception, and say up front that one dead phone could cost payment or the contract. (25 minutes)
- **25 minutes**. The vendor choice, costs, receipt checks and replacement wording hold up. But it advises signing a deadline one dead phone could break in a quiet month, letting the insurer withhold payment and terminate, and the front page omits this.
  - Rewrite the four-hour clause advice: don't sign unchanged if the insurer refuses a failed-phone allowance, offer a fallback, and state the payment and termination risk up front. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says to sign the four-hour clause (C-2) even if the insurer refuses an exception for failed phones. Its own figures show one dead phone breaches it in a quiet month. The suggested spare phone would not recover the stranded photos. *(reasoning or advice)*
2. The front page and message say C-2 can be signed once truck 3 has a dish. They leave out that one phone failure in a quiet month could let the insurer withhold payment and terminate. That appears only on later pages. *(missing)*

Slips that would do no harm:

1. The timing table's first row, 82.8% with a dish on truck 2 only, does not say it assumes the raised fee limit. The next row uses the default limit, so the two are not comparable. At the default, the first row would be about 77%. *(wording)*
2. The note on C-5 says all 1,585 pilot photos were checked the way an outsider would check them. No photo files were supplied. Only the fingerprints listed in the server's records were matched to the receipts. *(fact or figure)*
3. The note on C-4 says a proof shows only hashes of photos from the same survey. Plumbline batches several surveys together, so its part of the proof can include hashes from others. Nothing private is revealed, so the clause can still be signed. *(fact or figure)*
4. The memo says Mason's scorecard put VeriStrata on top for price, among other things. Tallymark scored highest on price, 5 against VeriStrata's 3, and tied with VeriStrata on speed and coverage. *(fact or figure)*

The verdict: The vendor choice, receipt checks, costs and handling of the old test-network records are sound and ready to use. The main fault is advising William to accept the four-hour clause even without an exception for failed phones, which one dead phone could breach.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It checks every receipt, picks the right vendor within budget, and finds the old job wrote to a test network, with ready-to-send contract wording. | It checks every receipt, finds the old job wrote to a test network, and turns that into a costed, signable decision with exact contract wording. | It finds the traps that decide the choice: bad Tallymark receipts, VeriStrata's control of its ledger, the test-network job, and grouping that fits the budget. |
| What holds it back | It says to sign the four-hour clause even without a dead-phone exception, and leaves that termination risk off the front page. | It advises signing the four-hour clause even if the insurer refuses relief, though one dead phone in a quiet month would breach it. | It tells Rosa to sign the four-hour clause even if the insurer refuses relief, though one dead phone could breach it, and the front page omits this. |
| Why this grade | The vendor choice, cost and contract fixes are sound and usable, and it catches traps many professionals would miss. The four-hour clause advice is too relaxed, but the risk is disclosed and protective wording is supplied. | It picks the right vendor within budget, exposes the false Ethereum claim, and supplies ready wording and a live workbook. The four-hour clause advice is too relaxed, but the risk is disclosed and protective wording is offered. | It gives a clear, costed choice within budget, exact contract wording and an honest fix for the old records. The four-hour clause advice is too relaxed, but the risk is disclosed inside and protective wording is supplied. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Plumbline receipts: 1,585 digests in 32 batches, and every batch transaction is in our node export. Matches the memo.
- Tallymark: all 1,620 Merkle paths recomputed and compared with node\_export. 1,559 are good, 48 name the wrong block and 13 have no transaction. All 61 bad receipts date from 10 November and cover 13 distinct unanchored photos. Matches.
- VeriStrata: five of the seven validators belong to it and five signatures make a block final. The checkpoint event holds only a later ledger height and block hash. The memo's reading is right.
- Timing replay rebuilt independently from the manifest and base-fee file: 82.8%, 94.0%, 99.6%, 75.6% and 99.6%, plus 884 of 1,585 actual. All match.
- Fee inputs: average gas 48,324, average tip 0.0734 gwei, average base fee 0.9975 gwei, 157 hours above 3 gwei, peak 41.7 gwei. All match.
- Costs: \$24,235, \$36,506, \$37,005, \$14,204, \$10,906 and the what-if totals agree with the quotes and the forecast.
- Workbook recalculated in LibreOffice with ETH at \$6,400 and photo volume at 200%: costs update correctly with no formula errors.
- Old job log parsed: 405 nights sent, 11 failed (13,519 photos), last recorded day 17 September 2026, 152 later surveys to end November, chain ID 11155111 (Sepolia). All match.
- Backfill: 1,916 surveys and 579,954 photos against a 5,000-digest allowance. Correct.
- Survey-root test vector recomputed to the same root. 93 groups over 33 surveys confirmed.
- Exhibit C table: all twelve clauses, the definitions and the breach paragraph are covered. The count of eight to sign is consistent.
- Layout: the memo body is four pages, the Exhibit C table is on pages 5 and 6, and all memo pages are readable.

Inspector 2:

- Plumbline receipts: recomputed all 1,585 Merkle paths, receipt proofs, header hashes and node matches. All pass, as reported.
- VeriStrata receipts: recomputed all 1,620 Keccak paths and matched every checkpoint to the node export. Paths hold, every checkpoint is at a later height, and nothing links the two. The memo's 0 of 1,620 stands.
- Tallymark receipts: 1,559 match the final chain, 48 name the wrong block and 13 have no transaction. None of the affected photos has a good receipt elsewhere. Matches the memo.
- Pilot timing: 884 of 1,585 photos in time for Plumbline as piloted, matching the workbook.
- Timing model: rebuilt independently. Got 881, 1,312, 1,490, 1,578, 1,198, 1,578 and 1,138 photos in time, all equal to the workbook.
- Costs: recalculated plan fees, overage, dishes, network fees, VeriStrata and Tallymark totals, the what-ifs and the tax allowance. \$24,235, \$36,506, \$37,005 and \$14,204 all hold.
- Live formulas: set volume to 150% and ETH to \$5,000 and recalculated in LibreOffice. Totals moved correctly with no errors.
- Old job log: 405 nights sent, 11 failed covering 13,519 photos, last day 17 September 2026, 152 later surveys to the end of November, and 1,916 surveys for the backfill. All match.
- Survey-root test vector: all five paths fold to the stated root. 93 groups over 33 surveys confirmed.
- Order form and Exhibit C: section numbers, quoted terms, dates, notice periods and the count of eight signable clauses all check against the source files.
- Layout: memo is four pages with the Exhibit C table on pages 5 and 6. No clipped or overlapping text seen.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DECISION. Sign Plumbline, Business plan, before the quote expires on 31 December 2026, with section 12 struck or made subject to our consent, the Fee Ceiling set to 50 gwei in writing, and our own export and storage of every bundle. Tallymark is a credible second choice: cheap and on a genuinely public network, but not provable for 12 years on what it ships today. VeriStrata fails the definition of Public Blockchain and C-5.
   - The work **agrees**
2. RECEIPT CHECK. The manifest has 1,620 rows: 1,585 distinct photos from 33 surveys plus 35 repeat sends with identical digests.<br>- Plumbline: 32 batches, 1,585 of 1,585 receipts verify fully, including the receipt proof and header hash against our node. The vendor does not anchor a repeated digest twice, which explains 1,585 against 1,620.<br>- VeriStrata: all 1,620 Merkle paths compute to their batchRoot, but no batchRoot or ledger block hash appears on Ethereum. The 15 checkpoints hold a later height and hash only. There were none on weekends or 11 November.<br>- Tallymark: all 1,620 Merkle paths compute. 1,559 receipts match the chain. 48 receipts (3 transactions) name a replaced block; the transactions landed 96, 412 and 1,140 seconds later. 13 receipts (1 transaction) have a null result on our node, and none of those 13 photos has another receipt. All are from 10 November 2026.
   - The work **agrees**
3. TIMING, by distinct photo, first send, capture to block time, within 4 hours.<br>- Reached our server: 1,138 (71.8%). This is the ceiling for any vendor.<br>- Plumbline as run (6 hours): 884 (55.8%). Plumbline if hourly: 1,122 (70.8%). Tallymark: 1,125 (71.0%). VeriStrata at the Ethereum checkpoint: 257 (16.2%). On VeriStrata's own ledger it would be about 71.8%, but that ledger does not qualify.<br>- 447 photos synced late: 440 from trucks 2 and 3, and 7 from one dead phone on truck 1 (13 November).<br>- Covered group (trucks 1 and 4 all three weeks, truck 2 from 16 November): 999 photos. Hourly 992 (99.3%). 10-minute batches give the same. 6-hour batches about 797 (79.8%), so the Standard plan fails even with satellite.<br>- One survey is about 2.6% of a 38-survey month such as December 2027, so a single late survey breaks 99% in a quiet month. This is why C-2 needs relief wording.
   - The work **agrees**
4. FEE CEILING. The hourly base fee was above 3 gwei in 157 of 8,760 hours (1.8%), 35 of them in May 2026. Running the covered group's timing through each weekday with hourly batches and a 3 gwei ceiling gives about 84% for May and 93 to 98% for most other months; only July and September stay above 99%. At 30 gwei January and June still fail. The peak hour was 41.7 gwei, so about 42 or more clears every month; 50 is the maximum allowed.
   - The work **agrees**
5. COST, March 2027 to February 2028. Forecast 435,000 photos, 1,420 surveys.<br>Plumbline Business with grouping: subscription 12 x 1,350 = 16,200; setup 1,500; overage 0; satellite 2 x 165 x 12 + 599 = 4,559; network fees about 48,320 gas per batch at the fee history and 3,200 USD per ETH plus 8%. That is about \$790 for weekday field hours, \$1,070 for field hours every day, or \$1,570 for every hour of the year. Total about \$23,050 to \$23,830.<br>Plumbline Business at one digest per photo: overage by month (March 17,100; April 45,300; May 59,600; June 38,400; July 8,200; September 2,400; October 4,300) = 175,300 x 0.07 = \$12,271. Total about \$35,300 to \$36,100 with satellite, or about \$30,800 to \$31,500 without it.<br>Standard: \$5,880 plus fees, but too slow and gives only the compact receipt. Enterprise: \$38,400 plus \$5,000 setup.<br>VeriStrata: monthly maximum of \$1,250 or photos x 0.042 = \$21,081, plus 2,500 setup = \$23,581; \$28,140 with satellite. Loading history would add about \$8,700. Grouping does not help, because each underlying file is billed.<br>Tallymark: \$9,480; \$14,039 with satellite.<br>A satellite unit on truck 3 only, with truck 2's monthly service wrongly left out, gives \$2,579 instead of \$4,559.
   - The work **differs, and the work is right**: \$24,235 adds February dish service and onboarding network fees, and prices a batch every hour; the other components match.
6. OLD RECORDS. Chain ID 11155111 is Sepolia, Ethereum's public test network. Its coin has no value, its validators are a permissioned set, and test networks are retired, so it is not the evidence customers were promised. (Block numbers in the log, about 7.4 to 11.8 million, also do not match Ethereum mainnet, which was above 21 million in January 2025.) The job hashed a sorted list of all photos for the day, so proving one photo needs the whole night's list. The log covers 1,657 surveys and 502,346 photos; 11 nights (44 surveys, 13,519 photos) failed and were never retried; nothing ran after 18 September 2026. Remedy: keep the logs, digest lists and an export of the Sepolia transactions as supporting history; re-anchor everything from January 2025 to go-live, one root per survey, during onboarding (1,916 surveys and 579,954 photos including estimates for December to February; limit 5,000 digests). This proves the photos existed by the new date. That is useful for future storms, not for proving condition before storms already past. Stop the claim and correct it with customers after legal advice.
   - The work **agrees**
7. EXHIBIT C.<br>C-1, C-4, C-6, C-7, C-8: can sign. C-4 relies on Merkle paths.<br>C-2: not as written today. Achievable with satellite, hourly batches and a raised ceiling, but with little margin; ask for relief for logged no-coverage or device failure, or time measured from sync. A worker who signs only after the measures are in place, or who prefers to renegotiate without satellite, can earn full marks if the figures support it.<br>C-3: no. Replace with "existed no later than the time of Anchoring; capture time is evidenced by device metadata and Contractor's records".<br>C-5: yes with Plumbline full bundles, provided we export and keep bundles and our own lower paths for 12 years.<br>C-9: no. Replace with a commitment to re-anchor prior surveys by a stated date, with a statement that the anchors carry the new date.<br>C-10: yes only if Plumbline section 12 is changed.<br>C-11: no. Limit to off-chain data; the on-chain root stays.<br>C-12: not met today. Plumbline has Type I (14 August 2026); Type II is expected June 2027. Ask Cross Timbers to accept Type I in writing for now, on the grounds that Plumbline receives only digests and its proofs can be checked without trusting it.
   - The work **differs, and the work is wrong**: Only on C-2: it says sign as written even if relief is refused, despite its own quiet-month breach figures.
8. ACCEPTABLE VARIATIONS. Network fee estimates based on pilot transactions (about \$0.12 to \$0.15 each before markup) are fine. Grouping per sync, per truck per hour, or similar is fine; once a day is not, because it breaks the 4 hours. Mentioning Ethereum finality of about 15 minutes is correct but does not change the results, since Exhibit C uses the block timestamp.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- VeriStrata looks best on the scorecard, but its ledger is controlled by one corporate group. The validator table must be read with the "About us" section, and combined with knowledge that 5 of 7 is the quorum. Its receipts also never connect to Ethereum. A professional traces one receipt end to end and finds the gap.
- Tallymark says its proofs live on Ethereum permanently. Its own table says data goes out as EIP-4844 blobs, which are deleted after about 18 days. A professional knows this and sees that the 12-year rule in Exhibit C is not met at signing.
- Tallymark receipts marked "confirmed" for 10 November disagree with the node export: 3 transactions moved to other blocks and 1 vanished. This shows only if block hashes are compared, not just Merkle roots.
- Timing has three parts: field sync (manifest), batch interval (order form) and Fee Ceiling (order form and fee history). Fixing one alone does not reach 99%. The satellite trial week hidden in the manifest and pilot notes shows the way out.
- Plumbline breaks the budget at one digest per photo once satellite and network fees are added. The definition of Digest allows one root to stand for many photos, which brings the whole package in at about \$23,500.
- The old job's chain\_id 11155111 is Sepolia, a test network, although the config calls it "ethereum" and William believes it is Ethereum. This makes C-9 a false representation. Re-anchoring helps only from now on.
- Exhibit C asks for things no blockchain can do (C-3 and C-11), and the vendors answered yes or sidestepped. Plumbline section 12 conflicts with C-10, and section 6 (24 months) with C-5 (12 years).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Recommends Plumbline on the Business plan (hourly), not the scorecard leader, with the reason the ranking changes. | Memo opens with a clear instruction to sign Plumbline, Business plan, conditional on named changes. It says why Standard fails (6-hour batches, compact receipt) and why Enterprise is out (\$38,400 subscription alone exceeds \$30,000), and why Mason's scorecard (VeriStrata 4.6, Tallymark 3.5, Plumbline 2.0) rewards the wrong things, such as confirmation speed, while leaving out independent proof. |
| c2 | 8 | Shows VeriStrata is neither a public blockchain nor independently verifiable under Exhibit C. | Makes both points. (a) Control: five of seven validators belong to VeriStrata or its wholly owned subsidiaries (VeriStrata Canada ULC, StrataPay LLC), and five signatures is exactly the quorum, so one group can write or rewrite the ledger; full nodes are by invitation. (b) Proof gap: receipts stop at batchRoot and a VeriStrata block. The Ethereum checkpoint holds only a later block's height and hash, with nothing connecting the two. 0 of 1,620 records can be traced to Ethereum without data served by VeriStrata. |
| c3 | 8 | Rebuts Tallymark's claim that proofs can be rebuilt from Ethereum forever. | States that OP Mainnet posts its data to Ethereum as EIP-4844 blobs, which Ethereum nodes delete after about 18 days (4,096 epochs). A proof in year 12 therefore depends on someone still keeping OP Mainnet history. Ties this to C-5 (12 years) and notes that the Ethereum-rooted proof export is only a roadmap item for H2 2027, after the 1 March start. |
| c4 | 7 | Finds the Tallymark receipts that do not match the chain, with counts and cause. | Reports 61 of 1,620 receipts wrong: 48 receipts (3 transactions) name a block hash and number that are not where the transaction finally sits, and 13 receipts (1 transaction) name a transaction that does not exist on the chain, so 13 photos were never anchored. All are from 10 November. Explains that receipts were issued on the sequencer's unfinalized block, which was later replaced, and were never corrected. |
| c5 | 5 | Confirms every Plumbline receipt verifies and explains the gap between 1,585 and 1,620. | All 1,585 distinct photos verify, from digest through Merkle path and the root in the event log to the block hash our node returned, in 32 batches. The 35 "missing" receipts are repeat sends of the same photo (send\_no 2, identical digest), not losses, so the scorecard's coverage mark-down is wrong. |
| c6 | 7 | Measures timing from Capture, and finds phone sync, not the vendor, is the main limit on C-2. | Shows only about 71.8% of pilot photos (1,138 of 1,585) even reached the server within 4 hours of capture, so no vendor could have met 99%. On-time results from capture to block time on a qualifying public chain: Plumbline at 6 hours about 55.8%, Tallymark about 71%, VeriStrata about 16% measured at its Ethereum checkpoint. Late syncs are almost all photos from trucks 2 and 3 without coverage, uploaded on wifi at night. Tolerance 1 percentage point. Counts per send rather than per photo are fine if stated. |
| c7 | 7 | Gives a workable route to C-2: satellite on trucks 2 and 3 plus hourly batches, tested on pilot data. | Uses the week of 16 to 20 November on truck 2 (253 photos, longest sync delay about 83 minutes, all within 4 hours) to support equipping truck 3 too. Forecasts about 99.3% on time with hourly batches (992 of 999 covered photos), and shows 6-hour batches still fail (about 80%) even with satellite. Says the margin is thin, for example one dead phone or one late survey can break a small month, and asks for relief wording in C-2. |
| c8 | 8 | Sees that Plumbline's default 3 gwei Fee Ceiling would break C-2, and has it raised. | Links Order Form section 4 to the fee history. At 3 gwei batches wait out fee spikes for up to about 15 hours; with hourly batches a May like 2026 would be about 84% on time (accept 80 to 88%) and most months fall below 99%. Points out that section 5 excludes those hours from the service level. Tells William to set the ceiling at or near the 50 gwei maximum (at least about 42, since the peak was 41.7) and shows the extra cost is only a few hundred dollars a year. The 12 to 13 November pilot batch, held about 9 hours, may be cited. |
| c9 | 8 | Sends one tree root per sync instead of one digest per photo, which makes Business affordable. | Spots that a Plumbline Digest can represent anything (section 1). Proposes building our own Merkle tree over each sync or hourly group and submitting its root, so use stays far below 25,000 a month with no overage. Shows the per-photo alternative: 175,300 over-allowance photos, \$12,271 overage, total about \$36,000 with satellite and network fees, over budget. Says we must store each photo's lower path, and keeps groups short enough not to delay anchoring. Notes VeriStrata bills per underlying file. |
| c10 | 7 | Gives a correct all-in contract-year cost within \$30,000, from a workbook with live inputs. | Total between about \$22,700 and \$24,300: subscription \$16,200, setup \$1,500, network fees roughly \$750 to \$1,600 including the 8% markup, satellite \$4,559 (two units at \$165 for 12 months plus one \$599 unit, because truck 2's is already paid for). Compares the other vendors on the same basis: VeriStrata about \$23,581 and Tallymark \$9,480, each before satellite. Changing photo volume or ETH price in the workbook changes the totals, and overage is worked out month by month. |
| c11 | 9 | Recognizes Terrence's job wrote to the Sepolia test network, and handles the old records honestly. | Identifies chain\_id 11155111 as Sepolia, a test network, so the customer statement is untrue and C-9 cannot be signed. Recommends re-anchoring all earlier photos now through Plumbline onboarding, one root per survey (about 1,916 surveys through February, under the 5,000 free limit). States plainly that this proves existence only from the re-anchoring date and cannot restore the original dates. Tells William to stop the claim and correct it with customers, with legal advice. May add: 11 nights failed, nothing has run since 18 September, old logs should be kept. |
| c12 | 6 | Rejects C-3 and C-11 as impossible on any blockchain, and gives usable replacement wording. | C-3: an anchor proves a photo existed no later than the block time, not when it was taken; capture time comes from the device clock and records. Notes all three vendors wrongly answered yes. C-11: a root written to a public chain cannot be erased; offers deletion of images, digests and proof files we and suppliers hold, leaving only a root that reveals nothing. Both have replacement clauses ready to send. |
| c13 | 5 | Lists the Plumbline contract changes needed: section 12 network switch and the 24-month receipt deletion. | Strikes or amends section 12, which lets Plumbline move us to another network, including a Layer 2, on 30 days' notice. That would breach C-10 and undo the reason for choosing Plumbline. Also deals with section 6: bundles are deleted after 24 months against a 12-year duty, so we export every bundle on issue and keep our own copies (or negotiate longer retention). |
| c14 | 5 | The memo and Exhibit C table can be used as they stand. | Memo is four pages or fewer before the appendix, leads with the decision, cost and dated actions (Exhibit C comments by 18 December, Plumbline quote expires 31 December), and is readable by a non-engineer. The table covers all 12 clauses with a clear position on each, including C-12: Plumbline has only SOC 2 Type I until June 2027, so Cross Timbers must accept it in writing. |

Fatal mistakes:

- Recommends signing VeriStrata as meeting Exhibit C, or signing any vendor on the basis that its own "100% verified" figure is proof.
- Tells Rosa that C-9 can be signed as written, or that re-anchoring restores the original dates of the old records.
- Workbook has no receipt-level check for the three vendors, or reports results that were plainly not computed from the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
