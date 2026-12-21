# Write corrective switch entries after office move

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › everyday assignment for O\*NET task 11676

> **O\*NET task:** Enter codes needed to correct electronic switching system programming.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the keying sheet that corrects phone switch programming errors left by a customer's office move, and fill in the customer's punch list. |
|:---|:---|
| Employer (invented) | Tri-Butte Electric & Communications, Rapid City, SD (regional electrical and communications contractor, about 1,200 employees) |
| To hand over | Plain text overlay entry sheet and completed Excel punch list |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Daniel Esposito, Slim Buttes Ranch & Farm Supply  
> **To:** Abebe Rojas <arojas@tributte-ec.com>, Tri-Butte Electric & Communications  
> **Date:** Thursday, June 11, 2026, 8:12 AM  
> **Subject:** phones are a little sideways after our move
>
> Hey Abebe,
>
> So we shuffled offices last Saturday and I figured I'd key the phone changes myself, since Zachary showed me how once. Most of it took. Some of it really didn't. The punch list has everything people have hollered about this week.
>
> Could you write me up the entries to fix it? I'll key them in Friday after we close at 6. I can get in and out of the overlays fine. I just need to know what to type at which prompt, in order, and anything you don't list I'll hit return on. Please put the Box Elder caller ID ones first, because that's what 911 sees and I'd like it done if I run out of evening.
>
> I printed what's in the switch last night and haven't touched it since. The station list is how things are supposed to be. If you see anything else in the prints that doesn't match it, go ahead and fix that too. Voicemail boxes are all set up already, so no worries there.
>
> What I need back by Friday noon:
>
> - the entries as a plain text file (.txt), start to finish, including the checks and the save at the end
> - my punch list (.xlsx) with the last two columns filled in, plus a line for anything extra you found
>
> Attached:
>
> - Punch_list_061026.xlsx
> - Station_list_June2026.xlsx
> - LD20_sets_061026.txt
> - LD95_names_061026.txt
> - Routing_CLID_speedcall_061026.txt
> - Switch_book_site4417.docx (Zachary's, from the closet)
>
> Thanks man, I owe you a coffee. Or a bag of feed.
>
> Daniel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LD20\_sets\_061026.txt](inputs/LD20_sets_061026.txt) · text, 59 KB
- [LD95\_names\_061026.txt](inputs/LD95_names_061026.txt) · text, 4 KB
- [Punch\_list\_061026.xlsx](inputs/Punch_list_061026.xlsx) · Excel workbook, 7 KB
- [Routing\_CLID\_speedcall\_061026.txt](inputs/Routing_CLID_speedcall_061026.txt) · text, 5 KB
- [Station\_list\_June2026.xlsx](inputs/Station_list_June2026.xlsx) · Excel workbook, 11 KB
- [Switch\_book\_site4417.docx](inputs/Switch_book_site4417.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Phone\_entries\_061226.txt](output/Phone_entries_061226.txt) · text, 14 KB
- [Punch\_list\_061026.xlsx](output/Punch_list_061026.xlsx) · Excel workbook, 8 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Daniel,
>
> The entries are written up, and your punch list is filled in. I checked every phone, the front desk buttons and the speed calls in your prints against the station list. On paper, these entries make them all match. I can't test on your switch from here, so do the check prints in the file as you go.
>
> **Box Elder 911, before Friday night:** It's three phones, not two. 2303 (Parts) is also sending its own number, along with 2302 and 2306. Until Part 1 is keyed, 911 won't see the Box Elder number from those three. Have folks there call 911 from another desk phone and say the address. If you can key Part 1 sooner, do it, then run the save in Part 7.
>
> **Extras I found and fixed:**
> - **2246 Dock West** could call long distance. Your list says local only, so let the dock know that's going away.
> - **2262 Feed & Seed 3** wasn't in any pickup group. It goes in with feed and vet.
> - **2305** was spelled "Recieving" on the display.
>
> **When you key it:**
> - **Easy change:** The phone blocks answer YES at the ECHG prompt. The switch then just asks for each item, so you skip most of the returns.
> - **Order:** Go in order, especially in Part 2. Keisha's and Eric's new phones have to be done before the ones they're trading with.
> - **Pedro's name:** It may drop off when his number moves. Part 6 has you print it first and only re-key it if it's gone.
> - **Running out of evening:** Finish the block you're on, do that part's check, then go to Part 7 and save.
> - **The save:** Wait for DATADUMP COMPLETE. If it fails or you never see that, stop, leave the switch running and call the shop. A restart would wipe out what you keyed.
>
> The "What was changed" column reads as if it's done, but nothing is fixed until you key it and save. There's a short list of test calls at the end of the entries for when people are back at their desks. Please don't test by dialing 911.
>
> Files are in output/:
> - Phone_entries_061226.txt
> - Punch_list_061026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every reported fault and all extra mismatches in the prints are fixed with correct entries, checks and a save. The stopping note only matters if he quits between two adjacent swap steps, which is unlikely and easily noticed.
- **Nothing** (counts). Every reported fault, plus the extra ones hidden in the printouts, has a correct entry in a workable order, with checks and a save. The stopping note has a small gap, but the swap steps and checks make it plain.
- **Nothing**. Every fault and mismatch in the switch prints is fixed with correct entries, in order, with checks and a save. The one gap matters only if he stops between two back-to-back blocks, and the check would show it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note on running out of time says he can stop after any block and save. Stopping between 2C and 2D, the two halves of a swap, would leave Pedro's 2206 on no phone. It should say to key both together. *(reasoning or advice)*

The verdict: The entries fix every punch list item and the extra mismatches in the prints, in a sensible order with checks and a save. The one flaw is a stop-anytime note that doesn't warn against quitting halfway through the Eric and Pedro number swap.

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
| What it does best | Every reported fault and four hidden ones get correct, prompt-by-prompt entries, with 911 caller ID first and a check after each part. | Every fault in the switch prints is found and fixed with exact keystrokes, in a safe order, with a check after each part. | Every punch list trouble and every hidden mismatch is fixed with correct, ordered entries, each part followed by a print check. |
| What holds it back | The stop-early note lets him quit between the two halves of the Eric and Pedro swap, leaving Pedro's number on no phone. | The run-out-of-time note lets him stop between the two halves of the Eric and Pedro swap, leaving Pedro's number on no phone. | The run-out-of-time note lets him stop between the two halves of the Eric and Pedro swap, leaving Pedro's number on no phone. |
| Why this grade | The entries match the switch prints and station list, catch extra faults Daniel missed, and run in a safe order with checks, error advice and a save. The one slip is small and unlikely to bite. | All fifteen complaints are fixed correctly. It also catches a third wrong 911 caller ID and three other hidden errors. A non-technician could key it line by line, check it and save. The one slip is minor. | Daniel could key this straight through. The 911 caller ID comes first, all fifteen complaints are fixed, and the unreported faults are caught. Checks, error advice and the save are included. The one slip is minor. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every mismatch between the switch printouts and the station list has a correct entry, with Box Elder first and checks and the save included. The punch list is filled in with the extras, so Daniel can key it Friday.
- **Nothing** (counts). Every complaint and all the hidden mismatches I found between the switch prints and station list are fixed, emergency caller ID comes first, and checks and the save are included. The punch list is complete.
- **Nothing**. The entries fix every complaint and the three or four extra mismatches in the prints, with the Box Elder 911 phones first. Checks, the save and the filled-in punch list are all there, so Daniel can key it Friday.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The entries fix every complaint on the punch list, put the 911 caller ID phones first, and catch all the extra mismatches in the switch prints. The order, checks, save and completed punch list are sound, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It catches every mismatch in the prints, including a third Box Elder phone affecting 911, and gives correct, ordered entries with checks. | Every mismatch between the switch prints and station list is found and fixed, with keystrokes in a safe order and checks after each part. | Every fault, including three unlisted ones and a third Box Elder 911 phone, gets correct, safely ordered entries with checks after each part. |
| What holds it back | The entries file is long, and the punch list's "What was changed" column reads as already done, with only a footnote and message to correct that. | The "What was changed" column is written as though the work is already done, which relies on a footnote and the message to correct. | The entries file is long, and it relies on the easy-change method, which differs from the prompt-by-prompt way Daniel may have been shown. |
| Why this grade | I compared every phone print with the station list. All faults and three hidden extras are fixed correctly, 911 comes first, the order of number swaps is safe, and the checks, save and failure steps are clear. | All fifteen complaints and three hidden faults, plus a third phone with the wrong 911 number, are correctly fixed. The owner can type it line by line, check it, stop early safely and save. Most technicians would deliver less. | Every fix matches the switch prints and the station list. The 911 phones come first, hidden faults are caught, and Daniel gets checks, a save step and advice for when something fails. Most technicians would hand in less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all 48 set printouts and compared DN, caller ID entry, NCOS, RNPG, FDN, HUNT, CLS, keys and names with the station list. The submission covers every difference.
- Box Elder caller ID: 2302, 2303 and 2306 print with entry 0 and the other five with 1. Part 1 fixes exactly those three and comes first.
- Duplicate and crossed numbers (2204, 2208, 2205, 2206): the order of entries and the MARP handling work. The possible loss of Pedro's name is covered in 6E.
- 2207: NCOS 1, CFXD and CFW 4 confirmed in the print. NCOS 3, CFXA and CFW 16 are right, and 16 digits fits both the 605 and 307 cell numbers.
- 2261, 2262, 2242, 2244 and 2252: causes confirmed in the prints and the entries match the station list and the set standard.
- Wall phones: 2212 goes to NCOS 0 and 2246 to NCOS 1, matching the station list. The other analog sets are already right.
- Front desk buttons and all 20 speed call codes compared with the station list: only key 3 and code 14 differ, and both are corrected properly.
- Area codes: 1406 is on RLI 3 (FRL 5) and 1748 is not built. CHG and NEW to RLI 2 match 307 and 970.
- Names: 2208 and 2209 are missing, 2266 is the old name and 2305 is misspelled. The entries and the XPLN lengths are right.
- Prompt order and responses for LD 10, 11, 18, 20, 43, 90 and 95 checked from trade knowledge; no wrong entry found.
- TNs in the entry blocks and check tables compared with the prints: all match.
- Punch list: original cells unchanged, both columns filled for items 1 to 15, three extra lines added, and causes and changes agree with the prints and the entries file.
- Deliverables: plain ASCII .txt with checks and save, and the .xlsx. Both open and read properly, and the claims in the message hold up.

Inspector 2:

- Compared every set in the LD 20 print (TN, jack, type, NCOS, pickup group, FDN, HUNT, CFXA/CFXD, DN, caller ID entry) with the station list by script: every difference has a correct block in the entries, and none is missed.
- Compared the pickup, message waiting, forward no answer and key settings across sets: the faults on 2207 (CFW 4), 2244 (PUD) and 2261 (FND, MWD, no FDN, no key 16) are all corrected.
- Box Elder caller ID: 2302, 2303 and 2306 print with entry 0 and the other five with 1. The entries fix all three and come first, as asked.
- Order of the 2204/2208 and 2205/2206 moves: traced the MARP and the names step by step. The order works, and the possible loss of Pedro's name is handled.
- Names: compared the LD 95 print with the station list. 2208, 2209, 2266 and 2305 are the only ones wrong or missing, all are covered, and the XPLN lengths count correctly.
- Routing: NPA 1406 is on RLI 3 (FRL 5) and 1748 is absent. Changing 1406 to RLI 2 and adding 1748 on RLI 2 matches 307 and 970.
- Speed call list: only code 14 differs from the station list. The new entry 917015550148 is right.
- Front desk buttons: only key 3 is wrong, and ADL 16 2202 is right.
- Read through the overlay numbers, prompts, check prints, EDD save and log off: all are consistent with CS 1000 practice and the switch book's change sheet rules.
- Punch list: Daniel's original cells are unchanged, Cause and What was changed are filled for all 15 items, and the three extra lines (2246, 2262, 2305) are correct. The rendered page shows no cut-off text.
- Message: the claims about three Box Elder phones, the extras, the order and the save all agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Box Elder caller ID comes first (LD 11, TYPE 1140): 2302 (096 0 00 02), 2303 (096 0 00 03) and 2306 (096 0 00 06) have CLID entry 0 on key 0 and need entry 1, e.g. KEY 0 SCR 2302 1. 2303 is the one not on the punch list. The other five sets already have entry 1, and CLID entry 1 itself is correct.
   - The work **agrees**
2. Extension assignments (LD 11, TYPE 3904): TN 004 0 02 03 still has 2204 with the MARP, so key 0 becomes SCR 2208 0 and the MARP for 2204 goes to 004 0 01 04. TN 004 0 01 05 changes 2206 to 2205 and 004 0 01 06 changes 2205 to 2206. Swapping the two sets in LD 25 is also acceptable because they are otherwise identical. 2208 needs a new name, AR Desk. A check of DNs and names after the swap (LD 22 DNB, LD 95) is sound practice.
   - The work **agrees**
3. 2207 (004 0 01 07): NCOS 1 to 3, CLS CFXD to CFXA, key 19 CFW 4 to CFW 16. An outside number takes 11 or 12 digits with the access code, so the allowed class and the longer key are both needed.
   - The work **agrees**
4. Hunting, pickup and voicemail (LD 11): 2252 (004 0 03 08) HUNT 2243 to 2253. 2242 (004 0 03 02) RNPG 3 to 4. 2244 (004 0 03 04) CLS PUD to PUA, its group is already 4. 2261 (004 0 02 13) FDN 2900, CLS FNA and MWA, key 16 MWK 2900; its HUNT 2900 and HTA are already right.
   - The work **agrees**
5. 2200 (004 0 01 00) key 3 becomes ADL 16 2202 (LD 11). 2212 break room (004 0 04 00) NCOS 3 to 0 in LD 10, TYPE 500.
   - The work **agrees**
6. Routing (LD 90, FEAT NET, TRAN AC1, TYPE NPA): REQ CHG for NPA 1406, RLI 3 to RLI 2 (RLI 3 needs FRL 5, which only NCOS 4 has, so only Doris could complete). REQ NEW for NPA 1748, RLI 2, the same as 1970. Speed call list 1 (LD 18, TYPE SCL, LSNO 1): STOR 14 917015550148, replacing 917015550103.
   - The work **agrees**
7. Names (LD 95, TYPE NAME): NEW for 2209 Payroll and 2208 AR Desk, the latter after 2208 is built in LD 11. CHG for 2266 to Vet Supply 2.
   - The work **agrees**
8. Exactly three further mismatches with the station list are not on the punch list, besides 2303: 2262 (004 0 02 14) RNPG 0 to 5, 2246 Dock West (004 0 04 02) NCOS 3 to 1 in LD 10, and the name on 2305, Recieving to Receiving. A scripted comparison of all 46 stations found no others. The sheet ends with prints of the changed items and a data dump, LD 43 EDD.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
