# Restructure the staking payout script, add Waves

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21814

> **O\*NET task:** Develop a maintainable code base using object-oriented design principles, practices, or patterns.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a copy-pasted staking payout script into a clean object-oriented Python codebase with tests, keep its existing output identical, and add payouts for a third network. |
|:---|:---|
| Employer (invented) | Cebolla Mesa Telephone Cooperative, Questa, NM |
| To hand over | Zip of Python code, tests, README and payout files |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheyenne Price, Latir Ridge Staking  
> **To:** Kwame Salazar, Hosted Systems, Cebolla Mesa Telephone Cooperative, Questa, NM <ksalazar@cebollamesatel.coop>  
> **Date:** Monday, December 7, 2026  
> **Subject:** cleaning up our payout script (and adding Waves)
>
> Hey Kwame,
>
> Got one for your programming hours.
>
> You know payout.py, the thing Willie started for Tezos and then copied for Mina. It works, but it's one giant function and every little change means fixing it in two places. Now we've got a Waves node too, and I really don't want a third copy.
>
> Could you turn it into a proper codebase? Classes, shared stuff in one place, each network in its own spot, settings like fees and minimums out of the code. We'll probably pick up another network or two next year, and I'd like that to mean adding one piece and leaving Tezos and Mina alone.
>
> Then add Waves. Elizabeth and I wrote up the lease terms and the files we want, that's the Word doc.
>
> A few things:
>
> - Tezos and Mina have to come out exactly like they do now, October and November, file for file. They figure fees differently and that's on purpose, it's what we agreed with people. The only change is Waves rows at the bottom of November's carry file.
> - I reran both months this morning from the exports I'm attaching. The log has the totals and checksums.
> - `python3 payout.py 2026-11` should still work, it's on our month-end checklist.
> - It runs on the little box you host for us: Python 3.11, nothing installed with pip, and I'd like to keep it that way.
> - Some tests I can run with `python3 -m unittest` before I trust a change.
>
> Send it back as one zip: the code, the tests, a short README (how to run it, how to add a network), and the out folder from running October and November. I'll pay Waves from that November batch. It's due to people on the 15th, so Monday the 14th would be great.
>
> Thanks! Green chile stew's on me next time you're down at the office.
>
> Cheyenne

Files that came with it ([all of them as text](inputs-as-text.md)):

- [carry\_2026-09.csv](inputs/carry_2026-09.csv) · CSV table, 1 KB
- [delegators.csv](inputs/delegators.csv) · CSV table, 4 KB
- [mina\_epochs.json](inputs/mina_epochs.json) · JSON data, 18 KB
- [payout.py](inputs/payout.py) · Python code, 10 KB
- [payout\_runs\_oct\_nov.log](inputs/payout_runs_oct_nov.log) · log, 2 KB
- [tezos\_cycles.json](inputs/tezos_cycles.json) · JSON data, 179 KB
- [waves\_lease\_terms.docx](inputs/waves_lease_terms.docx) · Word document, 38 KB
- [waves\_node.json](inputs/waves_node.json) · JSON data, 49 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [latir-payouts.zip](output/latir-payouts.zip) · ZIP archive, 119 KB

Covering note. The graders had it too.

> Cheyenne,
>
> The new codebase is in `latir-payouts.zip`, with Waves added. Tezos and Mina match the checksums in your log for October and November, file for file. The only difference is two Waves rows at the bottom of November's carry file.
>
> **Waves for November**
>
> | | |
> |---|---|
> | Blocks | 152 |
> | Reward plus fees | 307.08920000 WAVES |
> | To pay | 276.07519534 WAVES to 13 people, in one mass transfer |
> | Network fee | 0.008 WAVES |
> | Carried | 6.81868263 for red_river_pies (on hold) and 0.07033287 for wheeler13161 (under 0.1) |
>
> - **Checks:** A separate calculation gave the same amount for everyone. The leases plus your own balance also match the node's generating balance at every block in the export.
> - **Before you pay:** I couldn't try the batch file on a real node, so look over what `/transactions/sign` returns before you broadcast it.
> - **Not in `delegators.csv`:** Two of the 13 aren't listed, so they get 8% and a blank name: `3PGpVRfv…` (25.36 WAVES) and `3P7KZWyz…` (2.51 WAVES).
>
> **Setting it up**
> - Unzip it into a new folder and add your exports and `delegators.csv`. `python3 payout.py 2026-11` works as before.
> - Use the `out` folder from the zip. Your current November carry file has no Waves rows, so December would lose those two balances.
> - Keep the old `payout.py` somewhere. I left out its unused 2024 fee function.
>
> **What's different**
> - Fees, minimums and addresses are in `settings.toml`. A new network is one new file plus a section there, and the README has an example.
> - It works everything out before writing, so if something's wrong it stops with a message and leaves `out` alone. That includes a Waves export where the leases don't add up.
> - `waves_node.json` now has to be in the folder every time, even to rerun October.
> - `python3 -m unittest` runs 56 tests, and all pass on Python 3.11 with nothing installed. They use their own saved copies of your exports, so new exports or a fee change won't break them.
>
> **One question for you**
> - Did the node make any Waves blocks in the last days of October? By my estimate the first leases started counting around October 29, but the export's first block is November 1. If there were earlier blocks, they aren't in the file and nobody has been credited for them. November's numbers are right either way.
>
> I'll take you up on the stew.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran it: Tezos and Mina files match the old script exactly for both months. My separate calculation of the Waves earnings, fees and net amounts matched to the last digit. Tests pass and the README is clear.
- **Nothing** (counts). Rerunning both months gave Tezos and Mina files identical to the old ones. The Waves payments follow the written lease terms, the tests pass, and the instructions are clear, so November can be paid from it.
- **Nothing**. Tezos and Mina files match the old script exactly. My own recalculation of the Waves shares agrees with the November statement. All tests pass on Python 3.11, and the guide, tests and output files are included.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The rebuilt program reproduces the October and November Tezos and Mina files exactly and works out the Waves payments as the lease terms say. Its tests pass on Python 3.11, the README's steps for adding a network work, and I found nothing wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Tezos and Mina files match the old script byte for byte, and every Waves payout matches an independent recalculation from the lease terms. | Tezos and Mina files match the logged checksums exactly, and the Waves payout follows every lease rule, with a check that the export adds up. | Tezos and Mina files match the old script exactly, and Waves follows every lease rule, with each network isolated in its own small file. |
| What holds it back | No short results note flags the November Waves total, the two carried lessors or the new stop-on-error behaviour before she pays. | There is no short cover note walking Cheyenne through the first Waves batch, such as who is held or carried, before she pays it. | There is no short summary of the Waves batch or of the new stop-on-error behaviour for Cheyenne to check before she pays. |
| Why this grade | I ran it: old payouts are unchanged, the new Waves payments are right, and all 56 tests pass. Adding a network takes one file and one settings section, and bad data stops the run before anything is written. | I reran both months: old results came out identical and the Waves batch is ready to pay. The code is cleanly split, all 56 tests pass, and adding a network really takes one file and one settings section. | I reran both months: the old networks' files came out identical, the Waves payments follow the written terms, and all 56 tests pass. Adding a network really takes one file and one settings section, and bad exports stop the run. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran both months: Tezos and Mina match the old script exactly, and my own recalculation of everyone's Waves earnings agrees. All 56 tests pass. The cryptic error on some bad files stops safely, with nothing wrongly paid.
- **Nothing** (counts). Tezos and Mina match the old script exactly, and a separate calculation confirmed every Waves payment. All tests pass. The only known fault is an unfriendly error on some badly saved files, which harms no payout.
- **Nothing**. Tezos and Mina match the old checksums, and my recalculation of the Waves shares agrees. All 56 tests pass. Some badly saved files give an ugly error, but the run still stops safely, as the old script did.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message and README say a bad input stops the run with a message saying what's wrong. Some bad files, such as a delegators list saved as Excel's "CSV UTF-8", give a raw programming error instead. Nothing is written and no payout is wrong. *(wording)*

The verdict: The rebuilt program reproduces the old Tezos and Mina files exactly, and its Waves payments follow the lease terms to the last unit. The only flaw is small: some damaged input files produce a raw programming error instead of the promised plain message.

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
| What it does best | Tezos and Mina files match the logged checksums exactly, and an independent recalculation confirms every Waves lessor's gross earnings for November. | Tezos and Mina come out byte for byte as before, and Waves follows the written lease terms, checked against the node's own balance at every block. | Tezos and Mina outputs match the old checksums exactly, and an independent recalculation confirms every Waves payout to the last unit. |
| What holds it back | Some malformed input files, such as an Excel UTF-8 delegators list, crash with a raw programming error instead of the promised plain message. | Some malformed input files, such as a delegators list saved in Excel's UTF-8 format, give a raw programming error instead of the promised plain message. | Some malformed input files, such as a delegators list re-saved from Excel, give a raw programming error instead of the promised plain message. |
| Why this grade | Old payouts are reproduced exactly, the new Waves payments are right, and adding a network takes one file plus settings. It checks the node's data before paying and warns about carry balances. The only flaw is harmless. | I ran it: old payouts matched the logged checksums, Waves followed the agreed terms, and all 56 tests passed. Adding a network takes one file and one settings section. The message flags real payment risks; the only slip is harmless. | The old results are reproduced exactly and the new payouts are correct. Adding a network takes one file plus settings. It checks the data before paying and flags real concerns. The only flaw found is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the original payout.py and the new one side by side for 2026-10 and 2026-11. All ten Tezos, Mina and carry files match, except two Waves rows at the bottom of the November carry file. Nine of the ten checksums match the log exactly.
- Compared the printed Tezos and Mina totals with the log for both months: identical.
- Ran 2026-12 and 2027-01 in both versions, with partial and empty exports: Tezos and Mina are still identical, and the Waves carry rolls forward.
- Recalculated November Waves from waves\_node.json with my own code. All 15 statement rows match on blocks, gross, fee and net. 152 blocks, pool 307.0892, paid 276.07519534 to 13 people.
- Checked that node balance plus counting leases equals the generating balance at all 152 November blocks: true.
- Checked the Waves batch: order, pay-to address, hold, 0.1 minimum, 0.008 network fee and layout follow the lease terms. The attachment decodes to 'LRS lease 2026-11'.
- Ran the unit tests on Python 3.11.18 with no extra packages: 56 tests, OK. They still pass after changing the live fees and replacing the live Waves export.
- Reran October and November from the zip's code: the output is identical to the supplied out folder.
- Followed the README's 'newcoin' example exactly: it works with one new file and one settings section, and the other networks' files do not change.
- Removed a lease from the Waves export: the run stops with a clear message and leaves out/ untouched.
- Checked the message's figures: the two unlisted addresses (25.36 and 2.51 WAVES), the two carried amounts, and the estimate that leases started counting around October 29. All correct.
- Fed it a waves\_node.json with no blocks, and a delegators.csv saved with a UTF-8 byte-order mark: both stop before writing, but with a raw Python traceback.

Inspector 2:

- Ran October and November on Python 3.11 from the supplied exports: all ten Tezos, Mina and carry checksums match the log, except November's carry file, which differs only by the two added Waves rows as requested
- Printed Tezos and Mina totals match the log for both months
- Ran the old and new scripts side by side on 25 randomised sets of Tezos, Mina and delegator data (rates, holds, pay-to, orphaned blocks, order): no differences
- Recalculated November Waves independently from the lease terms: 152 blocks, 307.0892 WAVES pool, and every lessor's blocks, gross, fee and net match
- Own balance plus counting leases equals the node's generating balance at all 152 November blocks
- Waves batch: 13 transfers in statement order, elk\_and\_anvil's pay-to address applied, 0.008 WAVES fee correct, attachment decodes to 'LRS lease 2026-11'
- Waves carry: red\_river\_pies (hold) and wheeler13161 (under minimum) are right and at the bottom by address; a trial December run brings them forward
- October correctly produces no Waves files
- The out folder in the zip is byte-identical to a fresh run
- The unit tests run 56 tests and all pass on Python 3.11 using only the standard library; their frozen inputs match the supplied files
- Followed the README's 'newcoin' example exactly: it runs with one new file and one settings section, and all tests still pass
- Checked the message's figures, the two unlisted addresses and the October 29 estimate: all correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Regression: running 2026-10 then 2026-11 (starting from carry\_2026-09.csv) reproduces all eight Tezos and Mina statement and batch files plus carry\_2026-10.csv byte for byte, matching the SHA-256 values in payout\_runs\_oct\_nov.log. October produces no Waves files.
   - The work **agrees**
2. Existing totals stay put: Tezos October 20 payments, 576.252167 tez, and November 20 payments, 544.071639 tez; Mina October 14 payments, 19146.355192814, and November 15 payments, 17197.169689038.
   - The work **agrees**
3. Waves November: 152 blocks fall in November UTC (31 December blocks in the export are left out), pool 307.08920000 WAVES (rewards plus fees); 15 lessors appear on the statement. three\_peaks\_kiln is absent because its lease had not reached 1,000 blocks in November.
   - The work **agrees**
4. Waves November batch: one mass transfer with 13 recipients totalling 27,607,519,534 wavelets (276.07519534 WAVES), fee 800000 wavelets (0.001 + 13 x 0.0005 = 0.0075, rounded up to 0.008), attachment ibgBpuWACW58G42q9ePdxL8 (Base58 of 'LRS lease 2026-11').
   - The work **agrees**
5. Waves carry: carry\_2026-11.csv is the existing 5 rows unchanged, then 3P3o9ZzbnuUYkvYCCmtBPzG1urup6XwgmFb (wheeler13161) 7033287, under the 0.1 minimum, and 3PQU6aiytmp2gwtErhgaXgcqwXQ8PUgv8oF (red\_river\_pies) 681868263, on hold; 7 rows in all.
   - The work **agrees**
6. Waves sample lines: nightjar (lease canceled and replaced mid-month) 149 blocks, gross 37.31980620, fee 2.98558449, net 34.33422171; Sunshine Valley Growers (two leases, 6% fee) 152 blocks, gross 52.19068748, fee 3.13144124, net 49.05924624; elk\_and\_anvil's 16.29873125 is paid to 3P9h6GEXmWpbt98gyEAqkWPFEnPEegVDgYz.
   - The work **agrees**
7. Structure: the shared work (carry, holds, pay-to, minimums, month filter, writing files, summary) exists once; each network is its own class behind a common interface; the three fee methods stay distinct (Tezos per delegator per cycle, Mina off the pool before the split with the coinbase-only foundation rule, Waves once on the month's gross); fees, minimums and addresses sit in a settings file; a new network needs a new class and settings, with no edits to the Tezos or Mina code.
   - The work **agrees**
8. Constraints: 'python3 payout.py YYYY-MM' still works, only the Python 3.11 standard library is used, amounts stay in whole base units, and 'python3 -m unittest' runs and passes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
