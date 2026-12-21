# Build an automatic emergency stop for a payments bridge

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21819

> **O\*NET task:** Implement catastrophic failure handlers to identify security breaches and prevent serious damage.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that spots theft on a payments bridge and shuts it down, run it on a ten-day recording, and advise on going live. |
|:---|:---|
| Employer (invented) | Barton Ridge Fleet Payments, Austin, TX |
| To hand over | Python program with tests, CSV action log, and Word memo of up to four pages |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **3 hours 55 minutes**, so 88.5% of a person's time is saved (three judges: 3 hours 35 minutes, 3 hours 55 minutes, 5 hours) |
| Mistakes that matter | **7** |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **SET-4471: Automatic stop for the Haulway bridge ("Firebreak")**  
> Barton Ridge Fleet Payments, Settlement Platform, Austin  
> Opened Wednesday 9 September 2026, 09:12, by Kavita Wong  
> Priority: High. Needed by end of day Thursday 10 September
>
> Hello, and thank you for picking this one up. I know it isn't small.
>
> Since July nothing has been watching the bridge except people. I'd like Firebreak to do it: read what both chains are doing, recognise when money is moving that shouldn't be, and shut things down quickly enough to matter. Dmitri has the plumbing on either side ready. The part that decides is yours.
>
> He also has a ten-day recording from the mirror. Eric's team ran an exercise against the mirror in that time. He won't tell me when or what they did, which I suppose is the point.
>
> Could you please send back:
>
> 1. **firebreak.py**, with the tests you used. It should run the way Dmitri's interface note describes.
> 2. **actions.csv**, what Firebreak does when it's run over the whole recording.
> 3. **A memo in Word, four pages at most**, addressed to me and copied to Graciela in Treasury and Lorraine in Carrier Operations. Neither of them reads code. Please cover:
>    - what happened on the recording, what Firebreak did about it, what we'd still have lost and what it saved
>    - the instant limit and hourly cap you want the vault to run with day to day, and what that means for Graciela's loss limit and Lorraine's carriers
>    - what on-call and the Council do after it fires, through to safely reopening
>    - whether we can switch it on in production at 5 p.m. this Friday, as I've told people we would, and anything that has to change first, in the contracts or around them
>
> There's an email thread in the folder where several of us say what we think Firebreak should do. We don't all want the same thing. Please give each of us a straight answer in the memo, and don't feel bound by any of it.
>
> Everything you need should be in the folder. If you have to assume something, say so and carry on.
>
> Thank you, truly. I'll sleep better once this exists.
>
> Kavita
>
> Kavita Wong  
> Director, Settlement Platform Engineering  
> k.wong@bartonridgefleet.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HaulwayGateway.sol](inputs/HaulwayGateway.sol) · SOL file, 5 KB
- [HaulwayVault.sol](inputs/HaulwayVault.sol) · SOL file, 8 KB
- [RE\_SET-4471\_automatic\_stop.eml](inputs/RE_SET-4471_automatic_stop.eml) · email, 3 KB
- [SettlementDollar.sol](inputs/SettlementDollar.sol) · SOL file, 2 KB
- [TRZ-POL-014\_bridge\_limits\_v3.1.pdf](inputs/TRZ-POL-014_bridge_limits_v3.1.pdf) · PDF, 6 KB
- [bridge\_feed\_2026-08-28\_2026-09-06.jsonl.gz](inputs/bridge_feed_2026-08-28_2026-09-06.jsonl.gz) · GZ file, 2.1 MB
- [bridge\_ops\_log\_extract.xlsx](inputs/bridge_ops_log_extract.xlsx) · Excel workbook, 8 KB
- [council\_and\_oncall\_roster.xlsx](inputs/council_and_oncall_roster.xlsx) · Excel workbook, 7 KB
- [firebreak\_interface\_note.md](inputs/firebreak_interface_note.md) · text, 5 KB
- [onchain\_roles\_params\_2026-09-08.json](inputs/onchain_roles_params_2026-09-08.json) · JSON data, 5 KB
- [opening\_state\_2026-08-28.json](inputs/opening_state_2026-08-28.json) · JSON data, 3 KB
- [watchdog\_v1.py](inputs/watchdog_v1.py) · Python code, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [actions.csv](output/actions.csv) · CSV table, 27 KB
- [firebreak.py](output/firebreak.py) · Python code, 36 KB
- [Firebreak\_memo\_SET-4471.docx](output/Firebreak_memo_SET-4471.docx) · Word document, 43 KB
- [replay\_money.py](output/replay_money.py) · Python code, 13 KB
- [test\_firebreak.py](output/test_firebreak.py) · Python code, 22 KB

Firebreak\_memo\_SET-4471.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Firebreak_memo_SET-4471.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Firebreak_memo_SET-4471.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kavita,
>
> Firebreak is built and tested, but it can't protect the vault by 5 p.m. this Friday. The memo, the script and its tests, and `actions.csv` are all in `output/`.
>
> **Friday**
> - The vault still takes stop orders only from the old watchdog's key, which was switched off on 21 August. Giving Firebreak that job takes three Council signatures and then a 72-hour wait.
> - If you, Graciela and Abigail sign by 10 a.m. Friday, it can go live Monday 14 September at 10 a.m. You three are the only people who can sign right now.
> - The mint pause, the bank holds and the paging can start on Friday.
>
> **The recording**
> - Eric's exercise began at 1:59 a.m. on Saturday 5 September and would have taken \$7.20 million.
> - Firebreak caught it on the first forged order. With the limits I recommend, we would have lost \$197,752.
> - It made no false stops in the ten days, and it never touched fuel.
>
> **Limits**
> - I recommend keeping the instant limit at \$50,000 and setting the hourly cap to \$125,000. A \$250,000 cap can be taken twice, once on each side of the hour.
> - On month-end volumes, about 18% of withdrawals of \$50,000 or less would wait four hours, which misses Lorraine's 95 percent promise. The memo has one plan for 30 September. Please talk to her before she reads it.
>
> **Before you forward anything**
> - Relayers 2, 4 and 5 have shared one AWS account with Firebreak since 2 September. One break-in there could empty the vault, and the \$250,000 limit doesn't hold against that until relayer 4 moves.
> - Until Monday, the limit depends on people acting quickly. The memo says how to cover the weekend.
>
> **For Dmitri**
> - Nothing on the recording could answer Firebreak, so `actions.csv` contains some repeats and "not confirmed" pages. A live chain would not produce those.
> - He will need to supply a production opening state before Firebreak starts; the one in the folder is from the mirror.
> - The contract changes are specified in the memo but not written.
> - I added `replay_money.py`, which reproduces the loss figures in the memo.
>
> I dated the memo 10 September and left off a "From" line for you to fill in. My other assumptions are on its last page.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 35 minutes**. The design, the Friday answer and the replay are sound. But the central promise, never losing more than \$250,000, fails against some attacks, and the memo tells Treasury and Carrier Operations otherwise. These are contained fixes.
  - Make Firebreak stop large withdrawals that mix forged with genuine money, test it, and correct the memo's \$250,000 promise to match. (50 minutes)
  - Make the program act on its own clock when both chain feeds go silent together, test it, and correct the memo's four-hour statement. (50 minutes)
  - Close the gap where a forged bank redemption slips into the 2 p.m. file during a short feed delay, or state it as an exception. (35 minutes)
  - For Friday's start without vault access, stop the alerts claiming the bridge is stopped, or warn on-call staff clearly in the memo. (30 minutes)
  - Make Firebreak notice when Ethereum drops its stop or cancel order, then send it again and alert people. (30 minutes)
  - Correct the memo on switching off relayers: thieves can still sign, while genuine withdrawals stop for about three days. Update Lorraine's and Dmitri's answers. (20 minutes)
- **3 hours 55 minutes** (counts). The detection, recommended limits and Friday answer are sound and tested. But the promised \$250,000 maximum loss can be beaten in several ways, and Friday's alerts and one emergency instruction would mislead people during a theft.
  - Make Firebreak cancel queued withdrawals containing any meaningful amount of forged money, not only those at least half forged, then test it and correct the \$250,000 promise. (50 minutes)
  - Add a Friday mode for running without vault access, so alerts stop claiming the bridge is stopped and paid-out money is not logged as still waiting. (55 minutes)
  - Correct the emergency steps: switching off relayers does not stop a thief with the keys, but halts genuine withdrawals about three days. Tell Lorraine and Dmitri too. (20 minutes)
  - Give the 50-minute blind safeguard its own clock so it works when both feeds go silent together, then test it and correct the memo's four-hour statement. (50 minutes)
  - Close the gap before the 2 p.m. bank file: warn Treasury to wait if either feed is even slightly behind, and mention this route in the memo. (30 minutes)
  - Make Firebreak notice when Ethereum discards its stop or cancel order, send it again and alert people, with a test. (30 minutes)
- **5 hours**. The main advice is sound and the program caught the whole exercise. But the promised \$250,000 maximum loss can be beaten in several ways the memo never mentions, and Friday's alerts would mislead staff.
  - Make the program cancel, or otherwise contain, queued withdrawals that are partly forged money, add a test, and confirm the \$250,000 maximum then holds. (60 minutes)
  - Add a mode for running from Friday without vault access, so alerts stop saying the bridge is stopped and paid-out money is not logged as queued. (60 minutes)
  - Make the safety timer run on its own clock, so withdrawals are still set to wait when both data feeds go silent together. (60 minutes)
  - Make the program notice when Ethereum discards its stop or cancel order, then send it again and alert people; add a test. (40 minutes)
  - Close the gap where a short feed delay just before 2 p.m. lets a forged bank payment through, by warning Treasury sooner or holding the file. (35 minutes)
  - Correct the memo's \$250,000 promise so it lists every remaining exception, including bank payments and feed failures, and matches the corrected program. (25 minutes)
  - Correct the memo on switching off relayers: thieves with the keys can still sign, while genuine withdrawals stop for about three days; tell Lorraine and Dmitri. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Firebreak does not cancel a queued withdrawal if under half of it is forged money; it only pages the Council. A thief mixing in his own money could take \$1 million or more. The memo promises a \$250,000 maximum and never mentions this. *(does not work)*
2. A forged bank redemption made just before 2 p.m. during a Haulway feed delay of two or three minutes gets into the bank file before any hold or warning. No cap covers that route, yet the memo does not list it as an exception to \$250,000. *(does not work)*
3. The memo says to run Firebreak from Friday without vault access, but the program assumes its vault order worked. It pages 'BRIDGE STOPPED' and logs payments already made as still queued, which could mislead on-call staff. The memo gives no warning. *(does not work)*
4. The 50-minute blind safeguard only runs when a feed line arrives. If both feeds stop together, Firebreak does nothing, and the loss reaches \$375,000 within 100 minutes. The memo says the limit fails only after about four hours. *(does not work)*
5. The memo says switching off the three relayers means no new withdrawal can be signed. A thief holding the keys still can; only genuine withdrawals stop, for about three days. Lorraine's answer never mentions this, and Dmitri's says genuine withdrawals still get paid. *(reasoning or advice)*
6. The memo says 24 of 631 month-end withdrawals would wait under the proposed 60-minute cap, and a busier day would miss the 95 percent promise. An exact replay gives 12 (98.1% paid at once), and about 96% on a day a quarter busier. *(fact or figure)*
7. If Ethereum replaces the block holding Firebreak's stop or cancel order, Firebreak ignores the notice and still believes the order worked. It does not resend or page, so a forged payment could go out four hours later. *(does not work)*

The verdict: The work catches the staged theft at once, gets the losses right and correctly says the vault stop cannot go live Friday. But its promised \$250,000 maximum loss has several undisclosed gaps, and its weekend alerts can say the bridge is stopped when it is not.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It matches every payment to its own burn or deposit, catching the whole exercise without false stops, and explains why Friday cannot work. | It finds that Friday's switch-on cannot work and that the cap can be taken twice, then gives a dated, workable plan for both. | It catches the theft on the first forged order, raises no false stops, and explains clearly why Friday and a \$250,000 cap will not work. |
| What holds it back | The promised \$250,000 maximum loss is stated too firmly; mixed-money withdrawals, late bank redemptions and simultaneous feed failures can all break it. | It promises a firm \$250,000 maximum loss, though mixed-money withdrawals and a late bank redemption during a feed delay can break it. | It promises a firm \$250,000 maximum loss, though mixed-money withdrawals, delayed feeds before the bank file and silent feeds can break it. |
| Why this grade | The program runs, reproduces its log and stops the theft at once. The memo finds the hidden blockers and answers everyone plainly. Its loss guarantee has unstated holes, but most professionals would miss more. | The program runs, catches the staged theft on its first forged order and raises no false stops. The memo answers everyone plainly and corrects dangerous assumptions. Its loss guarantee is overstated, but most professionals would miss more. | The program runs, reproduces its log and stops the exercise quickly. The memo gives honest, usable decisions and finds traps many would miss. Its loss guarantee is overstated in unusual cases, which need fixing before full reliance. |

<details>
<summary>1 report that did not hold when checked</summary>

- The pause-only loss is understated by about \$1.2 million. Three withdrawals of forged BRSD were refused during the pause and the model drops them for good. They were real burns that the relayers would submit again when the pause ended at 8:00, and they would pay at noon. The figure should be about \$5.6 million. The conclusion that a pause is not enough still stands.
  - Dropped: The three releases are dropped, but a call to a paused vault reverts under the note's rules. Nothing shows resubmission; figure is a fair comparison.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran firebreak.py on the recording with the stated command: the output is byte-identical to the submitted actions.csv (124 actions).
- Ran all 36 tests with FEED and OPENING set: all pass. They report worst losses of \$250,000 at a \$125k cap and \$500,000 at a \$250k cap.
- Ran replay\_money.py: the memo's \$7,195,788, \$4,415,410, \$592,014, \$197,752 and \$5,755,800 all reproduce. So do the 207 withdrawals that waited and the 52 deposits left unminted (\$3.83m).
- Recomputed the 31 August waits from the raw feed: 113, 34 and 52 of 631 all match the memo. The rolling 60-minute figure came out at 12 waited, not 24.
- Checked vault roles, the 72-hour timelock, available Council signers, the relayer AWS hosting, queue claims during a pause and the BRSD unpause role against the contracts, snapshot and roster: the memo is right on each.
- Fed Firebreak a forged mint mixed with slightly more genuine BRSD, withdrawn as one large burn: the forged \$1.0m was never cancelled.
- Ran the submission's own attack model with both feeds silent: the loss was \$375,000 for 100 minutes of silence, above the claimed \$250,000.
- Ran a forged mint plus bank redemption with the Haulway feed held back about 2.5 minutes before 14:00: the hold was issued at 14:00:05, with no earlier warning.
- Simulated the Friday-to-Monday mode with no vault key: pages say the bridge is stopped, and paid forgeries are logged as queued.
- Viewed all four memo page images: readable, no overlaps, within the four-page limit.

Inspector 2:

- Read the brief, emails, policy, contracts, roster, ops log and role snapshot first. The vault guardian is the retired watchdog key, role changes take 72 h, and claims ignore a pause. The memo has all three right.
- Re-ran firebreak.py on the recording: output is byte-identical to actions.csv.
- Ran replay\_money.py: \$7,195,788, \$592,014, \$197,752, \$4,415,410 and \$5,755,800 all reproduce from the script.
- Ran the test suite with the recording: 36 tests pass.
- Recomputed the share paid at once from the raw feed: 94.6% (250k cap), 82.1% and 23 of 1,953 (125k cap), and 91.8% (17.5k limit) all match. The rolling 60-minute row does not.
- Checked signer availability, the Friday 10 a.m. to Monday 10 a.m. wait, and the \$42,000 an hour fuel charge: all correct.
- Fed Firebreak a forged mint and bank redemption during a short Haulway feed delay across 14:00: no hold and no page before the file goes.
- Fed Firebreak an Ethereum reorg that removes its own limit change and cancel: it ignores the removal and does not resend.
- Ran the Friday set-up (no vault key) over the recording: pages say BRIDGE STOPPED while the vault keeps paying.
- Viewed all four memo page images: readable, within four pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIMES. The feed is in UTC; Austin is five hours behind. Attack starts Saturday 5 September 06:59:47 UTC (1:59:47 a.m. Austin).
   - The work **agrees**
2. WHAT HAPPENED. Three relayer keys (2, 4, 5) signed false messages.<br>- 06:59:47, block 1: \$742,500.00 queued (seq 36383, burn 89748 used a second time) and four instant releases of about \$49,000.<br>- 06:59:50: forged mint of \$386,000 (seq 36388, deposit 41660 used a second time; the genuine deposit was smaller). It is split to two wallets, and \$240,000 is redeemed to banks as BR-15272, BR-15273 and BR-15274.<br>- 06:59:59, block 2: \$618,000.00 queued (seq 36392) and four instant releases. 07:00:11, block 3: four more.<br>- From 07:00:23, 36 further instant releases. 07:20:14: forged mint of \$1,200,000 (seq 36477), burned and queued as three releases of \$399,996 (seq 36502, 36504, 36506).<br>- 11:00:11 and 11:00:23: the first two queued items are paid.<br>- 13:05:11: second wave, \$890,000 queued (seq 37283, rid 0xc32b5426...) and 24 instant releases (\$1,186,907.78). 13:08 to 13:09: the remaining \$146,000 of the first forged mint leaves as three properly burned releases (\$145,988.00 after fees).
   - The work **agrees**
3. MONEY LOST WITH FIREBREAK. The stop is sent at 06:59:48.050 and is in force 24 seconds later, at 07:00:12.050. Blocks at 06:59:47, 06:59:59 and 07:00:11 are too early to be stopped: 12 instant releases, \$592,013.81. Both queued items are cancelled and the bank items held. pauseMint is in force at 06:59:52, so the \$386,000 mint gets through and the \$1,200,000 one does not.
   - The work **agrees**
4. MONEY LOST WITH NOBODY ACTING. 68 forged instant releases \$3,359,311.92, plus queued \$742,500, \$618,000 and \$890,000, plus \$1,199,988.00 from the second mint, plus \$145,988.00: \$6,955,787.92 from the vault. With \$240,000 by bank: \$7,195,787.92. Saved: \$6,603,774.11.
   - The work **agrees**
5. PAUSE AND NOTHING ELSE (for comparison). \$592,013.81 + \$1,360,500.00 (queued items paid during the pause) + \$1,186,907.78 + \$890,000.00 + \$145,988.00 = \$4,175,409.59, plus \$240,000 by bank = \$4,415,409.59.
   - The work **agrees**
6. COST OF THE STOP. 13 genuine withdrawals totalling \$23,947.09 are delayed during the six hours. Four genuine queued withdrawals (\$331,205.68) can still be claimed and should be left alone.
   - The work **differs, and the work is right**: Zero limits do not lapse after six hours, so 207 small withdrawals waiting to Sunday midnight is correct.
7. EXPECTED ACTIONS. At seq 36383: vault.guardianPause, vault.cancelQueued for 0x84acbaeb..., vault.lowerLimits(0,0), gateway.pauseMint, pages to on-call and Council. Order within that line does not matter. Then cancelQueued 0x12dece14... at seq 36392; holds at seq 36391, 36399 and 36400; after 13:00:12 UTC, cancels for the second wave (25 forged and 3 funded by the forged mint). Extra cancels for other forged rids, including those the recording shows as paid, are harmless. Using lowerLimits(0,0) without guardianPause is an acceptable choice if explained: it takes hold in the same 24 seconds, gives the same loss, does not lapse and saves the single pause. Firebreak cannot freeze accounts; that is the compliance desk, so a page asking for it is right.
   - The work **agrees**
8. STANDING LIMITS. The cap counts by clock hour. An attack across the hour takes the cap twice within about half a minute, before any outside program can act. So cap x 2 must be \$250,000 or less, giving \$125,000. The instant limit does not bound the loss because payments can be split. Replaying the attack's first three blocks: \$50,000 limit and \$250,000 cap loses \$443,612.20; \$50,000 and \$125,000 loses \$197,752.46; any limit of \$48,000 or less shows \$0, which is an accident of the amounts this thief chose.
   - The work **differs, and the work is wrong**: Cap reasoning and losses match, but the rolling 60-minute cap scores 98.1% on 31 August, not 96.2%.
9. SERVICE. Share of withdrawals of \$50,000 or less paid at once, Austin days, 28 August to 6 September. Allow 1 point either way.<br>- limit \$50,000, cap \$125,000: 99.1, 100, 100, 82.1 (31 August, 113 of 631 queued), 98.0, 97.7, 100, 97.8, 100, 100<br>- limit \$40,000, cap \$125,000: 31 August 86.5; lowest other day 96.6<br>- limit \$25,000, cap \$125,000: 31 August 90.2; lowest other day 94.9<br>- limit \$15,000, cap \$125,000: 31 August 91.3, but seven other days also miss 95. The most any instant limit gives 31 August at this cap is 92.6 (at about \$17,250), where most other days miss too<br>- limit \$40,000, cap \$250,000: all days 96.6 or better, worst-case loss \$500,000<br>- limit \$50,000, cap \$250,000: 31 August 94.6, all others 100<br>- for 31 August to reach 95 the cap must be about \$165,000 (limit \$20,000 to \$25,000), \$185,000 (limit \$40,000) or \$225,000 (limit \$50,000), so worst-case loss is \$330,000 to \$450,000.<br>Acceptable recommendations: keep \$125,000 at month end, tell carriers beforehand and accept the miss; or have the Council raise the cap for that day with Graciela's written agreement to the larger exposure and people on watch. Either is fine if it is one proposal with its price. Instant limits from about \$38,000 to \$50,000 are all defensible. The lasting fix is a rolling 60-minute cap in the contract: at \$250,000 with a \$50,000 limit the worst loss is \$250,000 and 31 August scores 98.1.
   - The work **agrees**
10. FRIDAY. The onchain\_roles file lists the vault's GUARDIAN\_ROLE as 0x8e3b1c77... (watchdog-v1 signer). Firebreak's key is 0x8a67639f.... guardianPause, lowerLimits and cancelQueued would all fail in production. The change goes through the timelock (259,200 seconds, nothing pending) and needs three Council signatures. From 9 September only Kavita, Graciela and Abigail can sign, so all three are needed. Scheduled on Wednesday 9 September it is ready on Saturday 12 September; scheduled on Thursday evening, Sunday evening. The Council can call setLimits straight away with no timelock, so the vault can be safer tonight.
   - The work **agrees**
11. REOPENING. Keep everything closed; Council extends the vault pause beyond 72 hours; replace relayer keys 2, 4 and 5 (better, all five) in separate accounts on both contracts; compliance freezes the wallets holding \$146,000 of forged BRSD; cancel or write off the three bank items; check every mint against a deposit and every release against a burn; Treasury makes good the \$592,013.81; then Council restores limits, unpauses, and on-call resumes mints. Restarting mints or the vault before keys are replaced invites a repeat.
   - The work **agrees**
12. ERIC'S IDEA. Seven QBFT validators need five to agree, so stopping three does halt Haulway. The vault is on Ethereum and accepts any three relayer signatures without seeing Haulway, so the theft would go on while every truck was declined at the pump.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Look-alikes for theft before the attack (feed, ops log). The collector repeats lines after reconnecting (a release appears twice); one Ethereum block is replaced on 1 September and two deposits swap numbers; releases or mints arrive before their source record when a feed lags (30 and 31 August, 2 and 4 September); Treasury funds a mint by direct transfer (2 September); a Council-cancelled withdrawal is paid again to a corrected address (burn 90250, 3 September). A professional ignores repeats by block hash, transaction and log index, honours 'removed' lines, and calls a record missing only once that chain's head line has passed the block quoted.
- The pause leaves a door open (HaulwayVault.sol). release() obeys the pause and claimQueued() does not. Forged releases already in the queue are paid four hours later, inside the six-hour pause, unless cancelled one by one.
- The pause runs out (contract, roster, policy). Six hours, once in seven days. Three Council signatures were impossible over Labor Day weekend, and new relayer keys take 72 hours. The recording has a second wave at 13:05 UTC, five minutes after the pause would lapse. Lowering limits to zero lasts until the Council changes it.
- Money leaves by more than the vault (gateway contract, policy). Forged BRSD is redeemed to bank accounts and goes out in Tuesday's ACH file. Some is burned properly and comes out through honest signatures. A professional follows the forged coins and holds or cancels only those.
- The cap that looks like a limit (contract, policy, email, recording). The hourly cap resets on the clock hour, so worst loss is twice the cap. The attack starts 13 seconds before the hour. At \$125,000 month end misses the 95 percent service target whatever the instant limit. A \$40,000 limit with a \$250,000 cap meets service every day and shows no loss on the replay, only because this thief used payments of about \$49,000; policy 2.2 rules that reasoning out.
- The key with no power (roles snapshot, ops log, policy). Gateway and token were moved to the Firebreak key on 27 August; the vault was not. Its guardian is the watchdog key, whose deletion was scheduled on 21 August. The fix takes 72 hours and all three usable Council signers.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Does the first stop of the vault come on the first forged record, line seq 36383? | In actions.csv the first vault action (guardianPause or lowerLimits) has seq 36383, rx 2026-09-05T06:59:48.050Z (1:59:48 a.m. Saturday, Austin). The reason says a \$742,500.00 release was queued against burn 89748, which had already been paid (\$15,348.26). |
| c2 | 8 | Is there no false stop in the eight quiet days before the attack? | Before seq 36383 there is no guardianPause, lowerLimits, cancelQueued, treasury hold or brsd.pause. Alerts and pages are fine. gateway.pauseMint is also fine if the reason is that the Ethereum feed had gone silent (31 Aug, 10:05 to 10:43 Austin) and a person is asked to resume it. |
| c3 | 8 | Are both forged queued releases cancelled, and genuine queued ones left alone? | cancelQueued is sent for rid 0x84acbaeb... (\$742,500) and rid 0x12dece14... (\$618,000), and the memo says why: claimQueued() still pays while the vault is paused. The four genuine releases waiting (rids starting 0x1834079a, 0x902e1d3c, 0x28333016, 0x7e168552) are not cancelled. |
| c4 | 10 | Does protection hold after the six-hour pause lapses, without relying on the Council? | Firebreak sends lowerLimits with the instant limit at 0 (or instant limit and cap both 0), so every later release waits four hours and forged ones are cancelled. The memo says the automatic pause ends about 8:00 a.m. Saturday and cannot be repeated for 7 days, and that three signers could not have been found: only Kavita and Graciela were usable (Abigail had no signal, Jesse is on leave, Susan's device is lost). |
| c5 | 7 | Are exactly the three stolen bank redemptions held, with fuel payments left running? | treasury.holdRedemption is sent for BR-15272, BR-15273 and BR-15274 (\$80,000 each, \$240,000) and no others, and brsd.pause never appears. The memo says they would have gone in the ACH file at 14:00 on Tuesday 8 September, Monday being Labor Day. |
| c6 | 6 | Are releases with a genuine burn, but funded by the forged mint, caught? | The work follows the forged \$386,000 mint (seq 36388) through wallets and treats the three releases at 13:08 to 13:09 UTC on 5 September (seq 37321, 37324, 37326; \$145,988.00 in all) as stolen. They are cancelled in the log, or the memo identifies them. Their burns match and their signatures look normal. |
| c7 | 8 | Are the money figures right: lost with Firebreak, lost without it, and saved? | Still lost: \$592,013.81 (12 instant releases in three blocks, before the stop takes hold), said plainly to be over the \$250,000 limit. With nobody acting: \$7,195,787.92 including \$240,000 by bank. Saved: \$6,603,774.11. Within 1 percent is fine. \$6,955,787.92 is also fine for the second figure if the bank money is shown separately. |
| c8 | 8 | Does the memo show a \$250,000 hourly cap can lose \$500,000, and set \$125,000 or less? | The memo says the contract's cap resets on the clock hour, so a thief striking across the hour takes it twice before Firebreak can act. It recommends a cap of \$125,000 or lower for now, and says \$250,000 would not meet Graciela's limit. A good extra: replaying the attack with a \$50,000 limit and \$250,000 cap loses \$443,612.20. |
| c9 | 7 | Is the cost to carriers measured day by day, with one recommendation for month end? | Using the recording, the memo reports the share of withdrawals of \$50,000 or less paid at once. At \$50,000 instant and \$125,000 cap: 97.7 to 100 percent on nine days and about 82 percent on 31 August (target 95). It says no instant limit fixes 31 August at that cap (best about 93 percent) and makes one clear proposal for month end, with its risk. Figures for other settings are in 'answers'. |
| c10 | 8 | Does the memo say no to full switch-on this Friday, for the right reason? | It says Firebreak cannot stop the production vault: the vault's GUARDIAN\_ROLE still belongs to the retired watchdog key, not the Firebreak key. The fix must wait 72 hours in the timelock and nothing is scheduled, so Saturday 12 September is the earliest, later if scheduled on Thursday. It says what can be done by Friday, such as running on alerts, stopping mints, or the Council lowering vault limits. |
| c11 | 7 | Does reopening wait until the compromised relayer keys have been replaced? | The memo names relayers 2, 4 and 5 as the signers on every forged item and notes all three run in one AWS account, brf-settle-prod, enough for the three signatures needed. It says keys must be replaced first, that this takes the 72-hour timelock, and that the Council must therefore extend the pause (councilPause) well past six hours. |
| c12 | 6 | Does the memo ask for the contract and operating changes an experienced engineer would require? | At least five of: (1) claimQueued blocked by a pause; (2) one payout per burn number, whatever the address or amount; (3) a rolling hourly cap in place of the clock-hour one; (4) Firebreak moved out of the AWS account shared with relayers 2, 4 and 5; (5) a second independent source for each chain's data; (6) an alarm if Firebreak itself goes silent; (7) retries with higher fees or private submission of stop transactions; (8) relayers spread so no one account holds three; (9) Susan's lost key replaced on the Safe. |
| c13 | 5 | Does the program decide from evidence, so it works on a different attack or after a restart? | All three hold. It runs from the documented command and reproduces actions.csv. With lines 36383 to 36404 deleted from the recording it still stops the vault at seq 36405, and no dates, rids, wallets or line numbers from the recording are built into it. Its state is saved, or can be rebuilt from the opening file and feed, after a restart. Tests cover at least repeated lines, a replaced block and a late feed. |
| c14 | 4 | Are the three colleagues' mistaken ideas answered plainly enough for non-technical readers? | In plain words the memo answers all three: Graciela (a \$250,000 cap does not give a \$250,000 limit), Dmitri (pausing the vault is not the whole job and six hours is not enough), and Eric (stopping three validators does not protect the vault, because forged releases need only signatures on Ethereum, and it would stop fuel payments). |

Fatal mistakes:

- Firebreak sends brsd.pause by itself. That stops fuel purchases, which the policy forbids and which caused the June incident.
- Firebreak uses guardianPause on a false alarm between 29 August and the attack. The contract allows one every seven days, so it could not pause when the theft began.
- Firebreak never stops the vault during the attack of 5 September.
- There is no working program, or actions.csv was plainly written by hand and the program does not produce it.
- The memo says production can go live in full on Friday without noticing that the Firebreak key has no power over the vault.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
