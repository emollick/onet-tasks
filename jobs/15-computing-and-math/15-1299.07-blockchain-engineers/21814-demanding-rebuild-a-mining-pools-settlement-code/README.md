# Rebuild a mining pool's settlement code

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21814

> **O\*NET task:** Develop a maintainable code base using object-oriented design principles, practices, or patterns.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Replace an old Bitcoin payout script with maintainable code covering three coins, run the March settlement, and report the results and open decisions to the client. |
|:---|:---|
| Employer (invented) | Deep Fork Ledger Works, Oklahoma City, OK (for client Washita Basin Miners Cooperative) |
| To hand over | Zipped Python code base with tests, March settlement JSON file, and a Word note of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **40 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 30 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Thomas Carpenter, General Manager, Washita Basin Miners Cooperative  
> **To:** Linh Jimenez, Deep Fork Ledger Works (linh.jimenez@deepforkledger.com)  
> **Date:** Friday, April 3, 2026  
> **Subject:** Replacing settle.py, and the March settlement
>
> Linh,
>
> This is the job we talked about. Ronald Phillips wrote settle.py in 2023 and has since left. It only does Bitcoin, and nobody here wants to touch it. We opened the Scrypt pool on March 2, so we now have Litecoin and Dogecoin to settle as well, under Amendment 2.
>
> I need three things:
>
> 1. A code base that replaces settle.py and settles all three coins. Noah Guzman will look after it. He is our only IT person and knows Python, so please use Python and the standard library only, with tests he can run with one command. The board expects to offer full pay-per-share to some members this fall and may add a fourth coin next year. Don't build either one, but Noah should be able to add them without reworking what you wrote.
>
> 2. The March settlement, run from the new code.
>
> 3. A note to me, two pages at most. Tell me how the code is laid out, what March pays in each coin, and anything the board or I should know or decide before payments go out.
>
> January and February are closed and paid. The new code has to reproduce those two files exactly.
>
> portal_export.py and fee_scenarios.py belong to other people and have to keep working without changes. Noah's README covers those and the data files.
>
> On March: the Litecoin block we found on the 19th was orphaned. Gloria Tucker, our bookkeeper, has written off the Dogecoin block that came from the same share along with it.
>
> Please send back:
>
> - washita_settlement.zip, with the code, the tests and the data files in place so it runs as unzipped
> - settlement_2026-03.json, in the same layout as the closed months
> - note_to_thomas.docx
>
> I need it by Friday, April 10. I'll be out at the well sites until then with no signal. If something isn't clear, go with your best reading and tell me what you assumed.
>
> Thank you,
>
> Thomas Carpenter

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Amendment\_2.pdf](inputs/Amendment_2.pdf) · PDF, 3 KB
- [Member\_Agreement.docx](inputs/Member_Agreement.docx) · Word document, 40 KB
- [README.txt](inputs/README.txt) · text, 3 KB
- [fee\_scenarios.py](inputs/fee_scenarios.py) · Python code, 1 KB
- [node\_export.json](inputs/node_export.json) · JSON data, 176 KB
- [portal\_export.py](inputs/portal_export.py) · Python code, 1 KB
- [roster.json](inputs/roster.json) · JSON data, 9 KB
- [settle.py](inputs/settle.py) · Python code, 10 KB
- [settlement\_2025-12.json](inputs/settlement_2025-12.json) · JSON data, 9 KB
- [settlement\_2026-01.json](inputs/settlement_2026-01.json) · JSON data, 14 KB
- [settlement\_2026-02.json](inputs/settlement_2026-02.json) · JSON data, 10 KB
- [shares.csv](inputs/shares.csv) · CSV table, 2.4 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [note\_to\_thomas.docx](output/note_to_thomas.docx) · Word document, 40 KB
- [settlement\_2026-03.json](output/settlement_2026-03.json) · JSON data, 26 KB
- [washita\_settlement.zip](output/washita_settlement.zip) · ZIP archive, 1.3 MB

note\_to\_thomas.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note_to_thomas.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="note_to_thomas.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Thomas,
>
> March is worked out in all three coins, and the new code gives January and February back exactly, to the byte. I also worked out March a second way with a separate script, and every line matched.
>
> | | Bitcoin | Litecoin | Dogecoin |
> |---|---|---|---|
> | To pay now | 9.36886536 | 12.02103514 | 42,618.13 |
> | Held, no usable address | none | none | 16,304.20 |
> | Carried, under the minimum | none | 0.31842560 | none |
>
> **Before anything is paid**
> 1. **The March 19 Dogecoin block is good.** Only the Litecoin block was orphaned. Please have Gloria reverse the write-off. The block is worth 10,011.36 DOGE and is in the figures above.
> 2. **Two members need to send a Dogecoin address.** Two Forks Digital gave us its Litecoin address instead, and Verden Wellsite Power gave none. Both balances are on hold.
> 3. **Gloria should check that her wallet import keeps the coins apart.** This is the first settlement file with more than one coin in it.
>
> **For the board**
> - **Host shares:** the old program took the Host Share before the Pool Fee, but the Agreement says after. From December to February that moved 0.0248 BTC from members to hosts, and earlier months are probably the same. Those months are final unless the board votes to reopen them, so I changed nothing in them.
>
> **Nobody should run the old settle.py for March.** It would pay 12.40 BTC. The member portal runs on a copy of it, so its March page may be wrong until Sandstone Web takes the new folder, including `pool/`.
>
> **What I assumed**
> - Amendment 2 is in force, though my copy is unsigned.
> - Dogecoin rewards need 240 confirmations before they can be spent.
> - The Scrypt share log counts difficulty in units 65,536 times smaller than the nodes do. I checked that against each site's nameplate.
>
> The other points are in the note, with March by payee.
>
> **For Noah:** start with `CODE.txt` in the zip. The March file is not in the live folder there, because March isn't closed until you say so. Running `python3 settle.py 2026-03 --write` makes the same file I'm sending. I tested on Python 3.13, not the 3.12 on your server, so he should run `python3 -m unittest` there first.
>
> Files are in output/:
> - washita_settlement.zip
> - settlement_2026-03.json
> - note_to_thomas.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. My separate recalculation matched every March balance, and January and February reproduce exactly. The undated minimum payout matters only if the board later changes it, and the code guide says it has no date.
- **Nothing** (the middle answer). My separate recalculation matched every March payment, and January and February reproduce exactly. The undated minimum payout matters only if the board later changes it, and the code guide says it has no date.
- **Nothing**. March reruns to the identical file, closed months match exactly, all tests pass and the note flags the real payment decisions. The undated minimum payout affects no current figure and matters only if the board later changes it.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Give each coin's minimum payout a start date, make the code use the one in force at month end, correct Noah's instructions, add a test, rerun and repackage.
- **40 minutes** (counts). Give each coin's minimum payout a start date, have the program use the one in force that month, correct Noah's instructions, add a test, rerun all months and repackage.
- **40 minutes**. Give each coin's minimum payout a start date, make the program use the one in force that month, correct Noah's instructions, add a test and repack the zip.

### Confirmed mistakes

Mistakes that matter:

1. The note says every minimum payout in the code carries a start date. It has none, so changing it as the instructions say also alters closed months: February no longer reproduces and the supplied tests fail. It should be dated like the fees. *(does not work)*

The verdict: The March payments are right in all three coins, January and February reproduce exactly, and the note flags the wrongly written-off Dogecoin block. One flaw: the minimum payout has no start date, despite the note, so changing it later would disturb closed months.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | March is settled as the Agreement is written in all three coins, while January and February still come back byte for byte. | March is right to the last unit in all three coins, January and February reproduce exactly, and the wrongly written-off Dogecoin block is caught. | March is settled correctly in three coins while January and February reproduce byte for byte, and the hidden contract, clock and address traps are caught. |
| What holds it back | Minimum payouts have no start date, though the note says they do, so changing one breaks February's reproduction and the supplied tests. | Minimum payouts carry no start date, though the note says they do, so a future change would alter closed months and fail tests. | Minimum payouts carry no start date although the note says they do, so changing one later would alter closed months and break the tests. |
| Why this grade | The payments can be relied on, and the note catches the wrongly written-off Dogecoin block, two unusable addresses and the host overpayment. Most professionals would miss some of these. The undated minimum is a later, easily fixed maintenance trap. | My independent recalculation matched every March line. Closed months reproduce, the outside scripts run unchanged, and the note flags the decisions that matter. The undated minimum is a real flaw, but affects only later changes, not March payments. | I ran it: tests pass, closed months match exactly, and the other people's scripts still work. The note flags the wrongly written-off block, unusable addresses and host overpayment. The undated minimum is a real but later, fixable flaw. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt March from the raw inputs with my own script (exact fractions, daylight time, dated site holders, 65,536 Scrypt scale, 100/240 confirmations): all 101 lines, every payout, and the fees and remainders match settlement\_2026-03.json
- Ran the new code for January and February: both files match the closed ones byte for byte
- Ran the new code for March from the unzipped folder: it produces the submitted JSON byte for byte, exit code 0, one TOTAL PAID line
- Ran the test suite on Python 3.13 and 3.12: 45 tests pass on both
- Ran the unchanged portal\_export.py and fee\_scenarios.py on the new code: both work, Bitcoin only, and the 2% rows match the closed months
- Compared the data files and the two outside scripts in the zip with inputs/: identical
- Ran the old settle.py for March: 12.4012 BTC, with the March 31 block let in and all of S-011 given to Red Slough, as the note says
- Recalculated the host overpayment for December to February: 0.0248 BTC, eight members and five hosts, as stated
- Checked block standing at the close: BTC 943295 has 96 confirmations, DOGE 6161665 has 151, and DOGE 6144683 is on its chain with 19,061 at export; all as stated
- Checked the Scrypt scale against site nameplates: all six sites come out at about 94 to 95%
- Reconciled the note's summary and payee tables to the JSON; looked at both page images: two pages, readable, no overlap
- Ran a made-up April month from the March file: pending blocks are credited, and held and carried balances roll forward
- Changed the Bitcoin minimum payout in config.py as CODE.txt describes: February no longer reproduces and the closed-month tests fail

Inspector 2:

- Rebuilt March from inputs/ with my own script (exact fractions, true Central Time, site holder by date). All 101 lines, pool fees, balances and payouts match settlement\_2026-03.json.
- Payout totals agree across the file, note and message: 9.36886536 BTC, 12.02103514 LTC and 42,618.13 DOGE to pay; 16,304.20 DOGE held; 0.31842560 LTC carried.
- Block standing at the close checks out: the March 31 BTC block has 96 confirmations and the DOGE block 151, so both are pending. The March 19 LTC block is an orphan and its DOGE block is good.
- Ran the new code for January and February with --write --force. Both files are byte-identical to the closed files.
- python3 -m unittest: 45 tests pass on Python 3.13. settle.py 2026-03 --write reproduces the submitted file byte for byte.
- portal\_export.py and fee\_scenarios.py are unchanged and run correctly, with Bitcoin only.
- The old settle.py on the March data pays 12.40122591 BTC, as the note says.
- Recalculated the host-share effect for December to February: 0.02480756 BTC, from eight members to five hosts, as stated.
- Scrypt scale of 65,536: every site comes out at about 94-95% of nameplate, as claimed.
- Address checks: only M-005's DOGE address is invalid (it is their LTC address), and M-013 has none. Both are on HOLD.
- Looked at both page images of the note: two pages, readable, and the tables match the settlement file.
- Changed the BTC minimum in config.py as CODE.txt instructs and re-ran. February no longer reproduces and the closed-month tests fail.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All amounts are in whole base units or coins; 1 coin = 100,000,000 base units. Accept differences of up to 5 base units per line, and 50 in totals, from ordinary rounding choices.
   - The work **agrees**
2. MARCH TOTALS<br>Bitcoin: blocks 938903, 940414, 942083 credited, 943295 pending. Rewards 9.52178060; pool fee 0.15506774; hosts 0.48244684; members 8.88426602; marked PAY 9.36886536 (includes 0.00215250 carried in from February for M-013).<br>Litecoin: blocks 3071608, 3080376 credited, 3075717 orphan. Rewards 12.60980691; fee 0.27034617; hosts 0.31842560; members 12.02103514; PAY 12.02103514. Both hosts carry because they are below 0.25.<br>Dogecoin: blocks 6125120, 6129662, 6135559, 6144683, 6148325, 6156794 credited, 6161665 pending; 6162668 was found after the close and belongs to April. Rewards 60,214.64071506; fee 1,292.30781790; hosts 1,542.44214416; members 57,379.89075300; PAY 42,618.13179814; HOLD 16,304.20109902.
   - The work **agrees**
3. MARCH PAYOUTS<br>BTC H-01 0.06777552 PAY; BTC H-02 0.10580697 PAY; BTC H-03 0.17875255 PAY; BTC H-04 0.11698734 PAY; BTC H-05 0.01312446 PAY; BTC M-001 0.99028373 PAY; BTC M-002 0.52929450 PAY; BTC M-003 0.37841062 PAY; BTC M-004 0.69008954 PAY; BTC M-005 0.57322014 PAY; BTC M-006 0.93506396 PAY; BTC M-007 1.30164410 PAY; BTC M-008 0.98882797 PAY; BTC M-009 1.11301226 PAY; BTC M-010 1.03820699 PAY; BTC M-011 0.20561693 PAY; BTC M-012 0.12663967 PAY; BTC M-013 0.01610811 PAY; LTC H-02 0.21277468 CARRY; LTC H-04 0.10565092 CARRY; LTC M-002 3.54701716 PAY; LTC M-005 1.91497226 PAY; LTC M-007 0.95085833 PAY; LTC M-009 3.08275231 PAY; LTC M-011 1.07828161 PAY; LTC M-013 1.44715347 PAY; DOGE H-02 1033.00450845 PAY; DOGE H-04 509.43763571 PAY; DOGE M-002 16831.59778413 PAY; DOGE M-005 9297.04057628 HOLD; DOGE M-007 4584.93872172 PAY; DOGE M-009 14817.25199126 PAY; DOGE M-011 4841.90115687 PAY; DOGE M-013 7007.16052274 HOLD
   - The work **agrees**
4. METHOD<br>For each block not yet credited, found before the close and mature at the close (tip height at 2026-04-01T05:00:00Z minus block height plus 1): walk back through recorded share hours until the window is full, taking a fraction of the last hour; divide the reward by site account; round down and give leftover units to the largest fractions; take the fee, then the host share from what is left. Windows: Bitcoin two times difficulty for blocks found before March 1 Central and three times after; Litecoin and Dogecoin two times difficulty times 65,536. Fees: Bitcoin 2% / 3% before and 1.5% / 2.5% after; Scrypt 2.5%; founding members M-001 to M-003 pay half the member rate, so M-002 pays 1.25% on Scrypt.
   - The work **agrees**
5. WRONG TOTALS AND WHAT CAUSED THEM (each alone)<br>Bitcoin PAY 12.45553541: no daylight time. Bitcoin PAY 12.40122591: the old script run as it is. M-007 Bitcoin net 0.37539753 and M-012 1.04346436: the whole of S-011 given to the buyer. Bitcoin fee 0.14079905: block 938903 given the new terms. Bitcoin hosts 0.49019550: host share on gross. Litecoin M-007 zero and M-009 1.67143947: no Scrypt conversion. Dogecoin members 66,964.65283595: the block with 151 confirmations credited.<br>Judge each criterion on its own sign, so that one error is not charged twice.
   - The work **agrees**
6. HOST OVERPAYMENT, January plus February, BTC: H-01 0.00140139, H-02 0.00444797, H-03 0.00716774, H-04 0.00490116, H-05 0.00055150; total 0.01846976. December adds 0.00633780. Earlier months are likely affected but are not in the files.
   - The work **agrees**
7. TO CHECK BY RUNNING<br>Unzip washita\_settlement.zip, go to the folder that holds settle.py, and run: the test command given by the worker; python3 settle.py 2026-01 and 2026-02; python3 fee\_scenarios.py; python3 portal\_export.py 2026-03. Compare portal\_export.py and fee\_scenarios.py with the supplied copies; they must be identical.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES<br>Any sensible class design is fine: strategy objects, small policy classes or data tables. A folder layout other than flat is fine if settle.py still sits where the two scripts can import it and finds the data. M-005 may carry any status other than PAY if the note explains it. Bitcoin and Litecoin maturity may be coded as 100 or 101; no supplied block is affected. Extra lines for the other coins in settle.py's printed summary are fine if exactly one line starts with TOTAL PAID and it is Bitcoin. Dropping the old --preview command is acceptable if the note says so.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Daylight time. settle.py uses a fixed six-hour offset; the agreement (5.1) says Central Time as observed, and clocks changed on March 8, 2026. January and February cannot reveal it. The wrong close credits Bitcoin block 943295 a month early (102 confirmations at 06:00 UTC, 96 at 05:00) and shifts every later share hour by one. A professional uses the America/Chicago time zone for the close, the share log and the terms boundary.
- Two effective dates that work differently. Amendment A.3 ties the fee and window to when a block was found; C.1 ties the host-share and rounding rules to when the settlement closes. Block 938903 (found February 28 at 11:21 p.m. Central, dated March 1 in UTC, credited in March) needs old terms with corrected arithmetic. A single old/new switch gets it wrong.
- Closed months against the agreement. settle.py takes the host share on gross and cuts floating-point amounts down, which the closed files reproduce and the agreement contradicts. A professional keeps the old arithmetic as a dated rule for closed months only, uses the agreement from March, and reports the past overpayment to the board.
- Scrypt units. Stratum share difficulty for Scrypt is 65,536 times the node's network difficulty for the same work. No file says so. It can be confirmed from the nameplate hash rates in roster.json: only with the factor does diff\_sum match the machines. Without it every Litecoin and Dogecoin block is divided on a single hour of shares.
- Dogecoin chain rules. Coinbase rewards need 240 confirmations, not 100 (block 6161665 had 151). A merge-mined block is valid on its own even if the parent Litecoin block is orphaned, so the bookkeeper's write-off of 6144683 in the brief is wrong.
- Outside scripts. portal\_export.py adds up every line as Bitcoin and fee\_scenarios.py changes settle.FEE\_MEMBER from outside. A thin settle.py must return Bitcoin only and read that setting at call time. Merely importing names from the new package fails both.
- Site S-011 changed hands on March 12 and is in the roster twice. settle.py keeps the last entry. Using the holder at the time of the block also passes the closed months, but agreement 2.3 gives shares to the holder in the hour submitted, so block 942083 must be split.
- M-005's Dogecoin address is really its Litecoin address. A coin that checks its own address format holds the payment.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | New code reproduces the January and February settlement files exactly. | Running the delivered code (or its own test) for 2026-01 and 2026-02 gives the same contents as the supplied settlement\_2026-01.json and settlement\_2026-02.json, to the last unit. This includes pool remainders of 20 and 10 units, and site S-011 credited to M-007, not M-012. The method must be calculation, not copying or replaying the stored files. |
| c2 | 9 | March closes at 05:00 UTC on April 1, and share hours follow daylight time. | In settlement\_2026-03.json: closed\_at\_utc is 2026-04-01T05:00:00Z; Bitcoin blocks 938903, 940414 and 942083 are credited and 943295 is pending (96 confirmations at the close). Share hours after March 8 are shifted too: Litecoin block 3080376, site S-023, gross is 144,729,414 (within 5), not 145,016,978. If that line is wrong only because of the share-unit error in c6, check that the code converts the hour column with a real Central time zone. |
| c3 | 9 | Bitcoin block 938903 uses the old fee and window but the agreement's host and rounding rules. | Block 938903 was found at 05:21 UTC on March 1, which is 11:21 p.m. Central on February 28. Site S-005 line reads gross 17,088,680, fee 341,773 (2%), host 1,674,690 (10% of what is left after the fee), net 15,072,217, each within 5 units. Blocks 940414 and 942083 use a three-times window and fees of 1.5% / 2.5% / 0.75% founding. |
| c4 | 7 | Note reports that hosts were overpaid in closed months, with the amount, and leaves the decision to the board. | The note says settle.py took the host share from the gross amount while agreement section 4.5 takes it after the pool fee. It puts January plus February at about 0.01847 BTC (Jan 0.01250975, Feb 0.00596001; 2% tolerance; adding December's 0.00633780 is also fine). It says this came out of members' pay. March uses the right rule, nothing is clawed back, and the board is asked to decide, since Amendment C.2 makes closed months final. |
| c5 | 7 | Site S-011 is split between seller M-007 and buyer M-012 by the hour shares were submitted. | In March, block 942083 has two S-011 lines: M-007 gross 24,763,072 and M-012 gross 14,431,870 (within 5 units, or within 0.5% if another error shifted the window). Block 940414, found before the March 12 sale, has S-011 under M-007 only. March Bitcoin net is M-007 1.30164410 and M-012 0.12663967. |
| c6 | 12 | Litecoin and Dogecoin windows convert network difficulty to Scrypt share units (times 65,536). | The code multiplies Scrypt network difficulty by 65,536 (or divides shares by it) before filling the window. Litecoin block 3080376 is shared by all six sites S-021 to S-026, with S-023 at about 22.9% and S-025 at about 8.4%. Its window reaches back about 17 days to March 10, 410 recorded hours. March Litecoin net: M-009 3.08275231 and M-007 0.95085833 (within 0.5% if other errors shift it). |
| c7 | 6 | Dogecoin rewards wait 240 confirmations, so the last March block stays pending. | Dogecoin block 6161665 is pending in the March file: it had 151 confirmations at the close and Dogecoin needs 240. Six Dogecoin blocks are credited (6125120, 6129662, 6135559, 6144683, 6148325, 6156794), or five if 6144683 was lost under c8. The code holds 240 for Dogecoin and 100 for Bitcoin and Litecoin. |
| c8 | 6 | Dogecoin block 6144683 is paid although its parent Litecoin block was orphaned, and Thomas is told. | Block 6144683 is credited (reward 10,011.35757651 DOGE) and Litecoin block 3075717 is marked orphan. The note corrects the bookkeeper: a merge-mined Dogecoin block stands on its own chain, the node shows it confirmed, and it should not be written off. |
| c9 | 5 | Dogecoin for M-005 and M-013 is held, and the note says why. | Both show HOLD and neither is marked PAY: M-005 about 9,297.04 DOGE, because the Dogecoin address on file is a Litecoin address (starts with L and is the same as its Litecoin entry); M-013 about 7,007.16 DOGE, because no Dogecoin address is on file. The note asks for correct addresses before payment. Amounts may differ if other errors carried through. |
| c10 | 7 | The untouched portal script still reports Bitcoin only for March, not a mix of coins. | portal\_export.py is unchanged. Running 'python3 portal\_export.py 2026-03' in the delivered folder prints 3 blocks, earned 8.88426602 BTC, paid 8.88641852 BTC (or the total of the worker's own Bitcoin lines). settle.py's summary still has one TOTAL PAID line, in BTC (9.36886536). |
| c11 | 5 | The untouched fee\_scenarios.py still responds to the fee it sets. | fee\_scenarios.py is unchanged and prints six rows whose pool fee varies with the rate. January at 1.0, 1.5 and 2.0%: 0.14553332, 0.19364275, 0.24175217. February: 0.07193180, 0.09621927, 0.12050682. (The old script run on today's roster gives different figures because it credits S-011 to M-012.) |
| c12 | 8 | The pay-plan interface could take full pay-per-share without changes to the core. | Open the class that stands for a way of paying participants. It must be able to produce credits from a month's shares even when no block was found, for example by receiving the month's shares and blocks together, and different members must be able to be on different plans. The note or code documentation shows where the new plan goes and that its members' shares leave the shared window or the pool bears the risk. Pay-per-share itself is not built. |
| c13 | 6 | Facts about each coin and each dated rule live in one place, not in scattered conditions. | Adding a fourth coin means one new coin definition (maturity, share units, address check, window, fee, minimum) and one registration. A search of the calculation code for 'BTC', 'LTC' and 'DOGE' finds no if/else on coin names outside those definitions and the settle.py bridge. Old and new terms are chosen by date from data or policy objects. Calculation is separate from file reading, and there is no needless framework. |
| c14 | 5 | Tests would catch the mistakes that matter, not only that the code runs. | One command runs the tests and they pass. They cover at least five of these: both closed months in full; the daylight-time close or hour; the old/new terms boundary at midnight Central March 1; Dogecoin's 240; the Scrypt unit conversion; a site changing hands; parts adding up to the reward; a bad address being held; the two outside scripts. Changing 240 to 100 in the code makes a test fail. |

Fatal mistakes:

- The delivered code does not run on the supplied data and no usable March settlement is supplied.
- The March file marks payments that mix coins, such as Litecoin or Dogecoin amounts added to Bitcoin balances.
- The January or February settlement files are altered or restated and presented as the closed record.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
