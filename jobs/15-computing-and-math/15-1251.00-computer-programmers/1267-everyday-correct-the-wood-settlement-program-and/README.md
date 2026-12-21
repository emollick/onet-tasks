# Correct the wood settlement program and rerun it

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › everyday assignment for O\*NET task 1267

> **O\*NET task:** Correct errors by making appropriate changes and rechecking the program to ensure that the desired results are produced.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fix a timber dealer's new settlement program so payments follow the written rules, rerun two weeks, and list what each payee was shorted. |
|:---|:---|
| Employer (invented) | Granby Lane Software, LLC, Columbia, SC |
| To hand over | Corrected Python program, rerun registers, statements and advance ledger, Excel list of payee differences, and short reply |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Abernathy, Pine Tree Hill Wood Company  
> **To:** John Lee, jlee@granbylanesoftware.com  
> **Date:** Tuesday, November 17, 2026, 8:12 AM  
> **Subject:** WOODPAY 3.0 is paying wrong. Corrected program needed by end of day Wednesday
>
> John,
>
> The settlement program you put in on November 2 does not follow our rules. The old one tied out to the penny through the week ending October 31. Checks for the week ending November 7 went out from the new one, and they are wrong. I have also done a trial run for November 14 and have not posted it.
>
> I have listed six items with my own figures in items_to_correct.xlsx. Those are examples. I did not check every payee or every load, so fix the cause, not the ticket. The Settlement Rules govern. The second sheet is Luna's November 7 settlement done by hand, and your program must match it to the cent.
>
> Send me:
>
> 1. The corrected woodpay.py. We run it with the same command and the same files, so do not change those or the register layout. Add your changes to the revision history at the top.
> 2. The register and statements for both weeks from the corrected program. Run and post November 7 first, then run November 14 from that ledger. Do not post November 14. Selam will do that Friday when she cuts the checks.
> 3. The advances.csv that results.
> 4. An Excel list for November 7 showing every payee, the net we issued, the correct net, the difference, and which of my items caused it. Selam will cut make-up checks from it, so include the payees with no difference.
>
> In your reply, tell me what was wrong in the program for each item, in a sentence or two. I do not need more than that.
>
> The ticket, rate and setup files are right. We checked them against the mill tickets and the contracts.
>
> Denise Abernathy  
> Office Manager  
> Pine Tree Hill Wood Company, Lugoff

Files that came with it ([all of them as text](inputs-as-text.md)):

- [advances.csv](inputs/advances.csv) · CSV table, 2 KB
- [items\_to\_correct.xlsx](inputs/items_to_correct.xlsx) · Excel workbook, 12 KB
- [rates.csv](inputs/rates.csv) · CSV table, 1 KB
- [register\_2026-11-07\_as\_issued.csv](inputs/register_2026-11-07_as_issued.csv) · CSV table, 1 KB
- [settlement\_rules\_rev7.pdf](inputs/settlement_rules_rev7.pdf) · PDF, 5 KB
- [setup.json](inputs/setup.json) · JSON data, 3 KB
- [tickets.csv](inputs/tickets.csv) · CSV table, 18 KB
- [woodpay.py](inputs/woodpay.py) · Python code, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [advances.csv](output/advances.csv) · CSV table, 2 KB
- [makeup\_checks\_2026-11-07.xlsx](output/makeup_checks_2026-11-07.xlsx) · Excel workbook, 14 KB
- [register\_2026-11-07.csv](output/register_2026-11-07.csv) · CSV table, 1 KB
- [register\_2026-11-14.csv](output/register_2026-11-14.csv) · CSV table, 1 KB
- [statements\_2026-11-07.txt](output/statements_2026-11-07.txt) · text, 27 KB
- [statements\_2026-11-14.txt](output/statements_2026-11-14.txt) · text, 27 KB
- [woodpay.py](output/woodpay.py) · Python code, 19 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise,
>
> The corrected program, version 3.1, is attached with both weeks' registers and statements, the new advances.csv and the make-up list. Luna's November 7 settlement matches your hand sheet on all 26 loads, 13,599.36. Your other "Correct" figures match too, except the 108,736.26 in item 2. That was the issued column, and the correct gross for the week is 113,909.19.
>
> **Make-up checks for November 7 come to 11,689.06.** Ten payees are owed, two have no difference, and nobody was overpaid. The largest was not on your list: Bailey Family Trust is owed 5,359.62. Their advance was paid back by the week ending October 3, and the program took half their check anyway.
>
> **What was wrong**
>
> 1. **Rates:** Every load was priced at the rates in effect on the Saturday that ended the week. It now uses the rates on the day the load was scaled. This had overpaid 14 loads on 26-118.
> 2. **Rounding:** Amounts were carried unrounded and only rounded when printed, so columns did not add. Each load, share and recovery is now rounded to the cent, half up, before it is added.
> 3. **Saturday loads:** The week stopped at 12:00 a.m. Saturday, so all Saturday loads were left out without being listed. There were five on November 7.
> 4. **False duplicates:** Tickets were matched by number alone. They are now matched by mill and number. This had also dropped Kowalski's KCM 40700. I also made the program catch a ticket keyed again under a different week's date; there are none now.
> 5. **Fuel:** A computer rounding error made 0.40 over the base count as three steps instead of four. Steps are now counted exactly. November 7 was not affected.
> 6. **Advances:** Ledger dates were compared as text, so September recoveries were not counted as paid back. They are now compared as dates. This hit Kowalski and Bailey.
>
> **Before Friday:** Put the new woodpay.py and advances.csv in the program folder together, replacing the old ones. November 7 is already posted in that ledger. November 14 is run but not posted, with a net of 102,550.22. Selam can run it with `--post` when she cuts the checks.
>
> John
>
> Files are in output/:
> - woodpay.py
> - register_2026-11-07.csv
> - statements_2026-11-07.txt
> - register_2026-11-14.csv
> - statements_2026-11-14.txt
> - advances.csv
> - makeup_checks_2026-11-07.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran the corrected program and it reproduced every file handed in. It matches Luna's hand settlement to the cent and fixes all six causes. The make-up check list adds up and covers every payee.
- **Nothing** (counts). The corrected program runs with the same command and reproduces every file handed in. An independent recalculation matched every payee's gross for both weeks, Luna's hand settlement agrees to the cent, and the make-up check list adds up.
- **Nothing**. I re-ran the program and got identical files. It matches Luna's hand settlement to the cent and the listed examples I checked. The make-up check list covers every payee, adds up, and can be paid from.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The corrected program fixes all six faults at their cause, matches the hand-worked Luna settlement to the cent, and reproduces every file handed in. The make-up check list is right for all twelve payees, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | All six faults are fixed at the cause, and the results reproduce exactly and match Denise's figures and Luna's hand settlement to the cent. | All six faults are fixed at the cause, Luna matches the hand figure of 13,599.36, and rerunning the program reproduces every output file exactly. | All six faults are fixed at their cause, and rerunning the program reproduces every delivered file exactly, matching Luna's hand settlement to the cent. |
| What holds it back | No separate reply explaining each item is in the folder; the explanations appear only in the program's revision history. | No separate reply message is in the folder; the item-by-item explanation appears only in the program's revision history. | No separate reply is in the folder; the item-by-item explanation sits only in the program's revision history, in fairly technical words. |
| Why this grade | Rerunning the program reproduced every file exactly. It also caught payees Denise had not listed, such as the Bailey Trust's \$5,359.62. The check list breaks each difference down by cause, so Selam can cut checks directly from it. | The corrected program pays everyone properly, including cases the client had not listed, such as Bailey's 5,359.60 wrongly withheld. The check list is ready to use and traces each difference to its cause, beyond what most would supply. | The corrected program follows the settlement rules, and both weeks and the advance ledger check out. The make-up list shows every payee and splits each difference by cause, so checks can be cut from it with confidence. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran the corrected program on the original files and it reproduced every delivered file exactly. It follows the written rules and matches the hand-figured settlement to the cent. The make-up check list adds up and covers every payee.
- **Nothing** (counts). I reran the corrected program and it reproduced every register, statement and ledger file exactly. It matches the hand-figured settlement to the cent, fixes all six causes, and the make-up check list adds up and explains each difference.
- **Nothing**. Rerunning the corrected program on the original files reproduced every delivered file exactly. It follows the written rules, matches Luna's hand settlement to the cent, and the make-up check list adds up and explains each difference.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The corrected program follows the settlement rules, matches the Luna hand sheet to the cent, and reproduces every register, statement and ledger line supplied. The make-up check list is right at 11,689.06, and the reply explains each fault briefly. Nothing is wrong with it.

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
| What it does best | It fixes the cause of all six faults, matches Luna's hand settlement to the cent, and ties every make-up check to its causes. | It fixes the cause of all six faults, and rerunning the program reproduces every register, statement and ledger file exactly. | It fixes the cause of all six faults, matches Luna's hand settlement to the cent, and finds the unlisted 5,359.62 owed to Bailey. |
| What holds it back | The reply and workbook run slightly beyond the short explanation and simple list Denise asked for. | The reply runs slightly past the brevity she asked for, and the workbook carries two supporting sheets she did not request. | The reply explains causes slightly beyond the sentence or two requested, and the workbook carries two extra sheets she did not ask for. |
| Why this grade | I reran the program and it reproduced every file exactly. The pay figures follow the rules, the check list is ready to use, and it flags a large underpayment the client had not listed. | The corrected program matches the hand-worked settlement to the cent and follows the written rules. The make-up list is ready for cutting checks, explains every difference, and flags a large underpayment the client had not noticed. | Rerunning the program reproduced every register, statement and ledger exactly. Every fix follows the written rules, the make-up list can be used to cut checks, and the reply flags the largest error the client had missed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent settlement from the rules, using exact fractions. All 12 payees and the TOTAL line match the submitted registers on gross, recovery and net for both 11/7 (113,909.19 / 7,236.23 / 106,672.96) and 11/14 (105,045.19 / 2,494.97 / 102,550.22).
- Ran the submitted woodpay.py on the original inputs: 11/7 with --post, then 11/14 without. Registers, statements and advances.csv are byte-identical to those handed in. Re-posting 11/7 leaves the ledger unchanged.
- Ran the original 3.0 program: it reproduces the as-issued register, so the 'net issued' figures in the make-up list are right.
- Checked the program against Denise's items: Luna 26 loads and 13,599.36; KCM 40473 at 527.86 and 185.96; TPP 118439 at 501.30; LFL 40943 at 461.62; Kowalski recovery 612.45. All match.
- Parsed every statement page for both weeks: tons times rate equals amount, columns add to totals, shares add to gross, and gross less recovery equals net on all 24 pages.
- Checked the ledger: Bailey's recoveries reach 10,000.00 by the week ending 10/3. The 11/7 rows were replaced correctly, and 11/14 is not posted.
- Checked the make-up workbook: differences, item attribution, load list and formulas all tie to 11,689.06. All 12 payees are listed and the pages are readable.
- Checked voids and duplicates for both weeks: KCM 40555, LFL 40730, MCB 773657 and TPP 119350 are the only tickets not paid, and each is correct.
- Checked the claims in message.md: 14 loads overpaid on 26-118, five Saturday loads, ten payees owed, and item 5 having no effect on 11/7. All are true.
- Compared the code with the original: command, file names and register columns are unchanged, and the revision history was updated.

Inspector 2:

- Wrote my own settlement in exact fractions from the rules and inputs. Every payee's gross, recovery and net matches the submitted registers for both weeks (106,672.96 and 102,550.22 net).
- Ran the submitted woodpay.py with the same commands on the original inputs, posting Nov 7 and then running Nov 14 unposted. Both registers, both statements and advances.csv came out byte-identical to the submission.
- Ran the original 3.0 program. It reproduces the as-issued Nov 7 register, so the 'net issued' figures and the stated causes hold.
- Luna's Nov 7 settlement is 26 loads, 693.84 tons, 13,599.36, which matches Denise's hand sheet.
- Checked the Correct figures in items\_to\_correct.xlsx for KCM 40473, TPP 118439, LFL 40896, KCM 40726, KCM 40687, LFL 40943, Wilson's gross and Kowalski's recovery. All were matched.
- On every statement page, each load equals tons times rate rounded half up, and the columns, shares and gross all add.
- Searched the ticket file for duplicates, voids and cross-week repeats. Only LFL 40730, KCM 40555, TPP 119350 and MCB 773657 turned up, and all are handled under rule 2.
- Posted Nov 14, then re-posted Nov 7 and Nov 14. The ledger lines were replaced, not doubled, and the totals did not change.
- Compared all 21 rows of the workbook's Loads affected sheet with 3.0 and 3.1 output. Issued, correct, tons, dates and products all match, and no affected load is missing.
- Make-up list: all 12 payees are there, the differences add to 11,689.06, the item split ties to each payee, and the causes named are right.
- Viewed all three workbook page images. They are readable, with nothing cut off or overlapping.
- Checked the claims in the message (14 overpaid loads, five Saturday loads, KCM 40700, Bailey paid back by 10/3, fuel step error, ten payees owed). All are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Causes in woodpay.py: (1) price\_loads looks up the rate by week\_ending, not the load's scale date; (2) float amounts are never rounded per load (half up) before summing; (3) select\_loads compares timestamps with Saturday midnight, so every Saturday load is dropped; (4) duplicates are keyed on ticket number alone, not mill plus number; (5) int((3.90-3.50)/0.10) in float gives 3 steps, not 4; (6) open\_advance compares m/d/yyyy dates as text, so September recoveries (and 11/7, when running 11/14) are ignored.
   - The work **agrees**
2. Week ending 2026-11-07 corrected: 130 loads, 3,435.44 tons, gross 113,909.19, recovered 7,236.23, net 106,672.96 (issued: 123 loads, net 94,983.88 on the TOTAL line; payee nets as issued sum to 94,983.90). Not paid: KCM 40555 void entry and LFL 40730 true duplicate.
   - The work **agrees**
3. Luna (L02), week ending 2026-11-07: 26 loads, 693.84 tons, net 13,599.36, matching the client's hand sheet.
   - The work **agrees**
4. 11/7 differences, correct net less issued net: L01 2,960.23 (14,732.07); L02 1,391.48; L03 0.01; L04 0.00; L05 522.00; O21 308.41; O22 5,359.62 (10,719.22); O23 0.00; O24 936.06; O25 70.41; O26 70.41; O27 70.43. The payee lines total 11,689.06.
   - The work **agrees**
5. 11/7 causes by item: L01 items 3, 4, 6 (a load line is also a cent low, with no net rounding effect); L02 and O24 items 1, 2, 3, 4; L03 item 2; L05, O25, O26 item 3; O27 item 3 plus 2 cents of rounding; O21 items 2, 3, 4, with half of the added gross recovered against its advance; O22 item 6 plus 2 cents of rounding; L04 and O23 none.
   - The work **differs, and the work is right**: O24 and O27 omit a rounding cent or two; the split depends on correction order, and the work's adds exactly.
6. advances.csv after posting 11/7: L01 recovery 612.45 (was 2,077.38), L04 1,486.37 unchanged, O21 5,137.41 (was 4,829.00), and the O22 line of 5,359.60 is gone because that advance was repaid in the week ending 10/3. No lines for 11/14.
   - The work **agrees**
7. Week ending 2026-11-14 corrected, run after the corrected 11/7 posting: 119 loads, 3,159.07 tons, gross 105,045.19, recovered 2,494.97 (L04 1,034.49, its remaining balance; O21 1,460.48), net 102,550.22. Fuel is 0.28 a ton. Not paid: MCB 773657 void and TPP 119350 true duplicate.
   - The work **agrees**
8. Payees the client did not name are also affected: the rate change on 26-127 effective 11/12 mispriced five loads of 11/9 to 11/11, ticket KCM 40700 (Kowalski, 26-104) was dropped on 11/7, and KCM 40955 and LFL 41080 were dropped on 11/14.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
