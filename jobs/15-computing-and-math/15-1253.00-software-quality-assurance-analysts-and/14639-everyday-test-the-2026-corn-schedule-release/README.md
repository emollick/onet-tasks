# Test the 2026 corn schedule release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14639

> **O\*NET task:** Test system modifications to prepare for implementation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a grain elevator software update against its change request, using scripted tickets and replayed harvest tickets, and complete the test workbook with a release decision. |
|:---|:---|
| Employer (invented) | Linn Valley Ag Systems, Cedar Rapids, IA |
| To hand over | Completed Excel test run workbook |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#binbook-release, Thursday, August 20, 2026**
>
> **Isabella Howard** 9:04 AM  
> morning! are you free today for 8.4.0? it's the corn schedule change for Otter Creek. Kevin keyed all the script tickets in staging yesterday and then left for his daughter's wedding, so nobody has actually checked any of it yet
>
> **Isabella Howard** 9:05 AM  
> I need his test run workbook filled in all the way, BB_8.4.0_test_run.xlsx. every case with what it should be and what RC2 gave, then the replays, then the sign-off page. one file back to me, same xlsx
>
> **Kai Martin** 9:09 AM  
> exports are in the folder. I ran the replays last night, release notes say which file is which
>
> **Isabella Howard** 9:11 AM  
> oh and on the replay differences tab, list every ticket that changed in replay 1. for replay 2 nearly all the corn moves because it's supposed to, so only list the ones that don't match what the CR says they should be
>
> **Kai Martin** 9:12 AM  
> please work the expected numbers out from the CR and the calc reference, don't copy them from my export 😅
>
> **Isabella Howard** 9:14 AM  
> ha yes. also if something's wrong, give me the dollars on the replay tickets. Dana will ask me whether growers come out over or under, and I'd like to have it ready. group it by problem, not 50 separate things
>
> **Isabella Howard** 9:15 AM  
> install is penciled in for Tuesday the 25th, so I need a straight ready or not ready on the sign-off page by end of day tomorrow. if it's not ready Kai needs to be able to start fixing from what you wrote
>
> **Isabella Howard** 9:16 AM  
> there are donuts in the kitchen btw. Richard got the good ones

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BB\_8.4.0\_test\_run.xlsx](inputs/BB_8.4.0_test_run.xlsx) · Excel workbook, 12 KB
- [BinBook\_Calculation\_Reference\_8.3.pdf](inputs/BinBook_Calculation_Reference_8.3.pdf) · PDF, 5 KB
- [CR-0418\_2026\_corn\_schedule.docx](inputs/CR-0418_2026_corn_schedule.docx) · Word document, 38 KB
- [release\_notes\_8.4.0\_rc2.txt](inputs/release_notes_8.4.0_rc2.txt) · text, 1 KB
- [replay1\_prod\_8.3.2\_asdated.csv](inputs/replay1_prod_8.3.2_asdated.csv) · CSV table, 55 KB
- [replay1\_rc\_8.4.0\_asdated.csv](inputs/replay1_rc_8.4.0_asdated.csv) · CSV table, 55 KB
- [replay2\_rc\_8.4.0\_2026dates.csv](inputs/replay2_rc_8.4.0_2026dates.csv) · CSV table, 55 KB
- [script\_tickets\_rc\_8.4.0.csv](inputs/script_tickets_rc_8.4.0.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BB\_8.4.0\_test\_run.xlsx](output/BB_8.4.0_test_run.xlsx) · Excel workbook, 24 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Isabella, 8.4.0 RC2 is **not ready** for Tuesday. Eight of the 43 cases fail, and 62 tickets in replay 2 don't match the CR. The CR needs both of those at zero. Kevin's workbook is filled in, including the sign-off page.
>
> **For Dana:** across the replay tickets, growers come out **\$839.46 over** in total. Soybean growers are \$1,161.59 over and corn growers are \$322.13 under.
>
> | Problem | Failed cases | Replay 2 tickets | Growers |
> |---|---|---|---|
> | 1. Soybean shrink uses the exact tenth; it should still round up to the half point | 2 | 37 | \$1,161.59 over |
> | 2. LOCK25 corn is charged the 2026 drying rate | 2 | 19 | \$226.32 under |
> | 3. Corn at exactly 53.0, 52.0, 51.0 or 50.0 lb gets the next dock down; 50.0 also goes on HOLD | 4 | 4 | \$95.81 under |
> | 4. Voided corn under 50.0 lb changes from VOID to HOLD | 0 | 2 | \$0; amounts stay zero |
>
> **What's working:** all seven split cases pass. In replay 1, 14 tickets changed, all by a hundredth of a bushel from the new split rounding, and no dollars moved.
>
> **Kai:** I added a Fix details tab with tickets that show each problem, the right numbers, where to look and what to retest. The causes are my read of the pattern, since I haven't seen the code.
>
> **Not tested yet:**
> - **Oats:** they share the new moisture routine and could have problem 1. No ticket in the cases or replays would show it.
> - **HOLD:** nothing checks that it actually stops a check from being cut.
>
> Both are on the Fix details tab with three smaller gaps, and I'd add them to the next round.
>
> **Before you file it:**
> - **Tested by** is blank for you to fill in. I put 08/20/2026 as the date finished.
> - On the replay differences tab, a plus means RC2 pays the grower too much.
>
> The file is `output/BB_8.4.0_test_run.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | 1 minute | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every case and replay ticket, and all results and dollar totals hold. The "not ready" answer is clear and the developer can start fixing. The blank tester name and clipped heading change nothing anyone does.
- **1 minute** (counts). I recalculated every ticket and the failures, dollar totals and \"Not ready\" verdict are all right. The developer can start fixing from it. Only the tester's name is missing from the sign-off page.
  - Type the tester's name in the blank "Tested by" line on the sign-off page, which was meant to be filled in completely. (1 minute)
- **2 minutes**. I recalculated every test case and replay ticket, and all results, dollar totals and the \"Not ready\" verdict hold up. The developer can start fixing from it. Only the tester's name is missing from the sign-off page.
  - Fill in the empty "Tested by" line on the sign-off page with the name of the person who stands behind the test results. (2 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Tested by" line on the sign-off page is blank, and nothing says a name is still needed. The request was for that page to be filled in completely, so it should carry a name or a note asking for one. *(missing)*
2. On the Fix details tab, the heading over the second table is cut off at the left and reads "he cases or the replays". It should show in full: "Not covered by the cases or the replays". *(layout or craft)*

The verdict: The test results, dollar effects and \"Not ready\" decision all hold up when recalculated, and the four problems are explained clearly enough for the developer to start fixing. Only two small slips remain: a blank tester name and one cut-off heading.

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
| What it does best | Finds all four software faults, including the voided-ticket one no scripted case catches, with correct dollar totals and leads the developer can act on. | It finds all four faults, including the voided-ticket one no scripted case catches, and gives correct dollars for each, split by grower type. | Finds all four faults, including the voided-ticket one the script misses, with exact dollar effects and clear leads for the developer. |
| What holds it back | The "Tested by" line on the sign-off page is blank with no note, and one heading on the fix tab is cut off. | The "Tested by" line on the sign-off page is blank, with no note asking for a name. | The "Tested by" line is left blank without a note, and one heading on the fix tab is cut off. |
| Why this grade | My own recalculation matched its 8 failed cases, 62 unexplained tickets and dollar totals. It gives a clear "Not ready", answers the over-or-under question, and names untested gaps. Only a blank name and a clipped heading need fixing. | Every case and replay is filled in correctly, the "Not ready" answer is clear, and the developer can start fixing from it. It also lists what remains untested. Only a blank name and a clipped heading fall short. | My own recalculation matched its 8 failed cases, 62 wrong replay tickets and dollar totals. It gives a plain "Not ready", answers the over-or-under question, and lists untested gaps. Only a blank name and a clipped heading need fixing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every test and replay ticket from the rules, and all results, dollar totals and the "not ready" verdict hold. The loose wording and clipped heading mislead nobody, because correct worked figures sit beside them.
- **Nothing** (counts). I recalculated every test and replay ticket, and all the results, dollar totals and the "not ready" verdict hold. The developer can start fixing from it. One loosely worded rate and a clipped heading mislead nobody.
- **Nothing**. I recalculated every ticket: all 43 results, the 62 mismatches and the dollar totals are right. The "not ready" verdict is sound and the developer can start fixing. The wording slip and clipped heading mislead nobody.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Fix details tab says the faulty drying charge is \$0.05 and \$0.06 "per exact tenth". Those rates are per full point of moisture, prorated to the tenth. The worked figures in the same row are correct. *(wording)*
2. On the Fix details tab, the heading "Not covered by the cases or the replays" is centred in a very narrow column, so its first words are cut off. It should be left-aligned like the tab's title. *(layout or craft)*

The verdict: The test results, replay counts, dollar effects and \"not ready\" decision are all correct, and the developer gets clear details to start fixing from. The only flaws are one loosely worded drying rate and one cut-off heading, neither of which would mislead.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Finds all four defects, including the void-to-hold one no scripted case catches, with correct ticket counts and dollars for each. | Every expected figure checks out, and all 62 wrong replay tickets are grouped into four clear problems with exact dollars over and under. | It finds all four defects, including voided tickets turning to HOLD that no scripted case catches, with exact dollars and tickets for each. |
| What holds it back | Small wording and layout slips on the added Fix details tab, such as a drying rate described as per tenth instead of per point. | The added Fix details tab has small flaws: one drying rate is loosely worded and one heading is cut off. | The added Fix details tab has a loosely worded drying rate and a section heading that is cut off. |
| Why this grade | Every figure I recomputed matched. It gives a clear "not ready", groups failures into four problems with dollars, tells the developer where to look, and flags untested risks. Many testers would miss the voided-ticket fault. | I recalculated every ticket and got the same failures, counts and dollar totals. It gives a plain "not ready", finds the easily missed voided-ticket fault, tells the developer where to start, and flags untested gaps. | My own recalculation matched its replay counts and dollar totals. It gives a clear "not ready", groups the problems, answers Dana's question and lets Kai start fixing. It also flags untested risks many testers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the settlement calculation from the CR and the calc reference, then ran it on the 8.3.2 production file: all 309 tickets matched on every field, so the model is sound.
- Ticket cases TC-01 to TC-36: every expected value, actual value and Pass/Fail matches my recalculation. 28 pass and 8 fail (TC-14, 16, 18, 20, 27, 28, 32, 34).
- Split cases TC-37 to TC-43: expected and actual owner bushels, accounts, percentages and totals are all right. All 7 pass.
- Replay 1: exactly 14 tickets changed, all in sp1\_bu by 0.01 and all explained by R6. The list is complete and no dollars moved.
- Replay 2: 223 tickets differ from 8.3.2 and 62 do not match the CR. The same 62 tickets are listed, with the right expected and RC2 values.
- Dollars by problem: soybeans +\$1,161.59 (37 tickets), LOCK25 drying -\$226.32 (19), test weight edges -\$95.81 (4), voids \$0 (2), net +\$839.46. All match the workbook and the message.
- LOCK25 sub-totals (-\$230.91 on 17 tickets, +\$4.59 on 2) and the soybean range of \$5.28 to \$60.09 are right.
- Fix details claims checked: 20 locked replay tickets all flagged, 48638 masks problem 2 at 15.9%, lightest locked load is 51.0 lb, the other three voids are over 54 lb, and no replay oats are over 14.0%. All true.
- Expected results for the proposed new cases (oats 14.3%, LOCK25 at 49.5 lb, void at 48.0 lb, 900126 re-rate) agree with the rules.
- Original template labels and case text are unchanged, the count formulas give the right totals, and there are no error cells or hidden sheets or rows.
- Looked at the page images for the Sign-off, Ticket cases, Split cases and Fix details tabs and the first and last Replay differences pages: readable except one clipped section heading on Fix details.

Inspector 2:

- Rebuilt the 8.3 and CR-0418 calculation in code: it reproduces all 309 production tickets exactly, so it is a sound reference
- Ticket cases: all 36 expected and actual values, statuses and Pass/Fail results match my recalculation (28 pass, 8 fail)
- Split cases: all 7 cases match on owner bushels, totals and the owner 1 adjustment
- Replay 1: exactly 14 tickets changed, all sp1\_bu by 0.01 under R6, and all 14 are listed
- Replay 2: 223 tickets differ from 8.3.2 and 62 do not match the CR; the same 62 are listed with the right expected, RC2 and difference values
- Dollars by problem: +1,161.59 on 37 soybean tickets, -226.32 on 19 LOCK25 tickets, -95.81 on 4 test weight tickets, 0 on 2 voids, net +839.46; all match
- Fix details facts: 20 locked tickets, 48638 at 15.9%, the other three voids over 54 lb, no oats over 14.0%, lightest locked load 51.0 lb; all true
- Original workbook labels and prefilled cells are unchanged, and the sign-off count formulas give the right totals
- Page images: everything is readable except one clipped heading on the Fix details tab
- Not ready verdict agrees with the CR release condition

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scripted cases: 43 run, 35 pass, 8 fail. Ticket cases 36 run, 28 pass, 8 fail (TC-14, 16, 18, 20, 27, 28, 32, 34). Split cases 7 run, 7 pass. Expected values recalculated from CR-0418 and the 8.3 Calculation Reference.
   - The work **agrees**
2. Replay 1: 309 tickets compared, 14 differ from 8.3.2, all only in sp1\_bu by 0.01, all explained by R6 split rounding; 0 unexplained.
   - The work **agrees**
3. Replay 2: 309 tickets compared, 223 differ from 8.3.2 in a calculated field (184 corn, 39 soybean); 62 do not match the CR and fall into four problems.
   - The work **agrees**
4. Problem 1, soybean shrink prorated to the tenth instead of rounded up to the half point for scale dates from 09/01/2026 (TC-32, TC-34): 37 replay tickets, growers overpaid \$1,161.59 in total.
   - The work **agrees**
5. Problem 2, LOCK25 contracts get the 2026 drying charge instead of the 2025 one; shrink and test weight are right (TC-27, TC-28): 19 of 20 locked replay tickets wrong, growers underpaid \$226.32 net (17 under, 2 over; ticket 48638 at 15.9% matches by coincidence).
   - The work **agrees**
6. Problem 3, corn at exactly 53.0, 52.0, 51.0 or 50.0 lb is docked at the next lower test weight row, and 50.0 wrongly goes to HOLD (TC-14, 16, 18, 20): 4 replay tickets (48487, 48570, 48596, 48765), growers underpaid \$95.81.
   - The work **agrees**
7. Problem 4, voided corn tickets with test weight under 50.0 change from VOID to HOLD: replay tickets 48285 and 48699, \$0 effect, seen only in the replay because TC-36 used 55.2 lb.
   - The work **agrees**
8. Release decision: Not ready, because the CR requires every scripted case to pass and every replay difference to be explained. Net effect across the replay is growers overpaid \$839.46 (1,161.59 - 226.32 - 95.81).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
