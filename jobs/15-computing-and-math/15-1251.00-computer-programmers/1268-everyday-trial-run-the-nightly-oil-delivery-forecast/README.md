# Trial-run the nightly oil delivery forecast

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › everyday assignment for O\*NET task 1268

> **O\*NET task:** Conduct trial runs of programs and software applications to be sure they will produce the desired information and that the instructions are correct.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run a new heating-oil delivery forecast program against its specification, follow its operator run sheet, and log every condition tested, defect found and correction needed. |
|:---|:---|
| Employer (invented) | Kingsland Avenue Fuel & Burner Service, Brooklyn, NY |
| To hand over | Completed trial run log (Excel workbook) and zip of test files and run output |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **30 minutes**, so 96.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 24 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hi,
>
> Phones project has swallowed me as of Monday, so DLVFCST is yours. Sorry, I'd hoped to get further! It's Brian's new nightly delivery forecast for dispatch, version 0.9, and it needs its trial run before it goes live on Monday the 21st.
>
> What I need you to do is run it, check what comes out against the spec (rev 1.3, every numbered rule), and fill in our trial run log. Ingrid decides go or no-go from that log, so please put your recommendation on the cover.
>
> Gloria pulled 63 real accounts for me as of Wednesday night, so use 2026-12-09 as the run date. I masked the houses. It's a good mix, but real accounts don't hit everything in the spec, so you'll need to make up some test accounts of your own as well. It's plain Python 3, nothing to install.
>
> Oh, and the run sheet! Thuy will be running this at night from that sheet and nothing else. Please follow it step by step, exactly as written, and log how each step goes on the last tab. If a step is wrong, put down what it should say. The 11 pm master update isn't hooked up yet, so for that one just check the file is there.
>
> Please don't fix anything in the program. Brian will do that from your defects tab, so give him enough to repeat each one.
>
> Back to me and Ingrid by end of day Tuesday the 15th, please:
>
> - the completed log, as .xlsx (use the template)
> - one .zip with your test files and the output from each run, so Brian can rerun the lot
>
> Everything's in the inputs folder: program, ini, three data files, spec, run sheet, blank log.
>
> Thank you!! I owe you a coffee.
>
> Sophia
>
> Sophia Carroll  
> Information Systems, Kingsland Avenue Fuel & Burner Service  
> scarroll@kingslandburner.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [customers.csv](inputs/customers.csv) · CSV table, 4 KB
- [deliveries.csv](inputs/deliveries.csv) · CSV table, 1 KB
- [dlvfcst.ini](inputs/dlvfcst.ini) · INI file, 1 KB
- [dlvfcst.py](inputs/dlvfcst.py) · Python code, 15 KB
- [dlvfcst\_spec.docx](inputs/dlvfcst_spec.docx) · Word document, 41 KB
- [run\_sheet\_dlvfcst.docx](inputs/run_sheet_dlvfcst.docx) · Word document, 38 KB
- [trial\_run\_log\_template.xlsx](inputs/trial_run_log_template.xlsx) · Excel workbook, 10 KB
- [weather.csv](inputs/weather.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DLVFCST\_trial\_run\_log.xlsx](output/DLVFCST_trial_run_log.xlsx) · Excel workbook, 25 KB
- [DLVFCST\_trial\_run\_pack.zip](output/DLVFCST_trial_run_pack.zip) · ZIP archive, 179 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Sophia, Ingrid,
>
> The DLVFCST trial run is done, and my recommendation is **Not ready**. The completed log and the zip of test files are attached. I tested 111 conditions across all 21 rules: 90 passed and 21 failed. They come down to 11 defects: 7 critical, 2 serious and 2 minor.
>
> **Why not ready**
> - **Missing stops:** on the real accounts the program listed 13 stops, and the spec calls for 19. The six missing tanks are exactly 3 days from reserve. Nothing in the output says they were left off.
> - **Critical accounts on credit hold:** class X accounts (nursing homes, clinics, child care) drop off the delivery list. None of the five real ones is on hold today.
> - **Two tickets in one day:** only the last one counts. This happened to 31988 in the real data, so its gallons are 2,597 short in the file for the master update.
> - **K-factor limit:** there is no lower limit, so one bad ticket can pull a K-factor down too far.
> - **Blank dates or weather:** a new account with no last delivery date stops the whole run, with no list for anyone. A blank ticket date or weather reading does the same.
>
> **Run sheet:** steps 3, 5, 7 and 10 need correcting. The command in step 3 doesn't run. Step 5 tells Thuy to throw away a good run whenever she gets RC=4, which will be most nights. Corrected wording is on the last tab.
>
> **To make the 21st:** Brian fixes defects 1 to 7, and 9 if he can. Then all 29 tests are rerun, and the corrected run sheet is walked through once on the operations PC. One command in the zip reruns everything in seconds and shows what still differs from the spec.
>
> **Please check or fill in**
> - **Sophia:** I left "Trial run by" blank on the cover for you.
> - **Ingrid and Brian:** the spec doesn't say what to do with a blank weather reading. I treated it as "no reading", which is the basis for defect 7.
> - **Gloria, three tickets:**
>   - T418796 (11187) is dated the 8th, so it was rejected and that fill never gets posted.
>   - T418823 is for 24771, which isn't on the customer file.
>   - T418809 (16512) shows 129.2 gallons where about 203 was expected, so it may be a keying error.
>
> I ran this on a Linux test machine, not the operations PC, and didn't try printing. For the 11 pm update I only checked that the file is there. I didn't change the program.
>
> Files are in output/:
> - DLVFCST_trial_run_log.xlsx
> - DLVFCST_trial_run_pack.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 2 |
| Without it | 15 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The testing is thorough, the results repeat, and the \"Not ready\" advice is sound. But one crash risk is underrated as a go-live condition, the repeat steps can spoil Brian's retest, and the tester's name is missing.
  - Raise defect 9 (unexpected bad data crashes the program, leaving no delivery list) to Critical, make fixing it a firm go-live condition, and update the cover's counts. (6 minutes)
  - Change the repeat-a-defect instructions in the log and the pack's README to use a scratch copy, so leftover files don't make the rerun script fail a corrected program. (8 minutes)
  - Fill in the blank "Trial run by" box on the cover with the name of the person responsible for the trial. (1 minute)
- **15 minutes** (counts). The testing is thorough and the \"Not ready\" verdict is sound. But one program-stopping fault is left optional for go-live, the repeat steps can spoil the retest, and the tester's name is missing. All are quick fixes.
  - Rate defect 9 (unexpected bad data stops the program) as Critical, make fixing it a firm condition for going live, and update the cover's defect counts and reasons. (6 minutes)
  - Change the steps for repeating defects so the programmer works in a scratch copy; otherwise leftover files make the rerun script fail a correctly fixed program. (8 minutes)
  - Fill in the blank "Trial run by" box on the cover with the name of the person responsible for the trial. (1 minute)
- **19 minutes**. The testing is thorough and the \"Not ready\" verdict is sound. But one crash is under-rated by the form's own scale, the repeat steps can spoil the retest, and the tester's name is missing. All are quick fixes.
  - Re-rate defect 9, the crash on any unexpected bad value, as Critical, make fixing it a firm condition for going live, and update the cover's counts and reasons. (8 minutes)
  - Change the steps for repeating each defect, and the matching readme note, to use a scratch copy, so leftover files don't make a fixed program look broken. (10 minutes)
  - Fill in the blank "Trial run by" box on the cover with the tester's name. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. The steps for repeating a defect leave output files inside the test's input folder. The rerun script then reports a correctly fixed program as failing, or crashes. The steps should use a scratch copy or say to delete the leftovers. *(does not work)*
2. Defect 9, where any unexpected bad value crashes the program with no delivery list, is rated Serious and its fix is only "if at all possible". The form rates "Program stops" as Critical, so fixing it should be a firm condition for going live. *(reasoning or advice)*

Slips that would do no harm:

1. The "Trial run by" box on the log's cover is blank, and nothing says a name still has to be filled in. The request was for a completed log. *(missing)*

The verdict: The testing is thorough and accurate: it finds every known fault, corrects the run sheet and rightly says not ready. However, following its repeat steps spoils the retest script, and one crash defect is rated too low.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It tests every spec rule with exact expected figures, finds eleven real defects, and supplies a rerun script that correctly confirms a fixed program. | It tests all 21 rules with worked expected figures, finds the dangerous defects, and supports a clear "Not ready" with real account numbers. | It tests every numbered rule with 111 conditions, finds eleven real defects and gives Brian repeatable cases with expected results worked out from the spec. |
| What holds it back | Following its repeat steps leaves output in the test input folders, which then makes the rerun script wrongly fail a corrected program. | Defect 9, a crash on any unexpected value, is under-rated as Serious, and fixing it is only "if at all possible" before go-live. | The repeat steps leave output in the test input folders, which can make the rerun script wrongly fail a corrected program. |
| Why this grade | The no-go call is right and well evidenced, and Brian can repeat every defect. I fixed the program and all 29 tests passed. The messy repeat steps, one under-rated defect and a blank name are easily put right. | The no-go call is right and well proved, every rule is tested, and the programmer can rerun everything with one command. The under-rated crash and leftover files from the repeat steps are real but easily corrected. | Ingrid gets a clear, well-supported "Not ready" and Brian can repeat every fault. Few professionals would test this thoroughly. The leftover-files trap, the soft condition on defect 9 and the blank tester name are quickly put right. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The "Not ready" verdict is right and well evidenced, and every fault found can be repeated. The under-rated crash defect is openly described with its risk, and the programmer can easily clear leftover test output himself.
- **Nothing** (the middle answer). The log gives a clear, well-supported "not ready", covers every rule, and lets the programmer repeat each fault. The remaining slips don't change the decision, and the program's own message explains the repeat-run snag.
- **Nothing**. The "Not ready" verdict is sound. Every rule was tested, the defects can be repeated and the run sheet corrections are right. The crash risk is disclosed despite its lower rating, and the rerun snags are easily worked around.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **24 minutes**
  - Re-rate defect 9 as Critical, say one bad field leaves dispatch without a list, and require its fix before go-live on the defects tab, cover, counts and covering message. (12 minutes)
  - Make the rerun script skip any leftover output folder when copying test inputs, check it by rerunning after manual repeats including 14b, and rebuild the zip. (12 minutes)
- **30 minutes** (counts)
  - Re-rate defect 9 as Critical, describe the blank-field crash in its entry, and make its fix mandatory before go-live, updating the cover's counts and reasons and the message. (15 minutes)
  - Change the rerun script to skip leftover output when copying test inputs, add a clean-up note to the repeat instructions, then rerun with leftovers present and re-zip. (15 minutes)
- **30 minutes**
  - Re-rate defect 9 as Critical, describe the lost dispatch list, and make its fix mandatory before go-live, updating the cover's counts, reasons and conditions and the covering message. (15 minutes)
  - Make the rerun script skip leftover output when copying each test's input folder, adjust the instructions, check it after running tests by hand, and rebuild the zip. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Defect 9, where any unexpected bad value crashes the run, is rated Serious and its fix is optional before go-live. The form rates "program stops" as Critical. With defects 1 to 7 fixed, one blank class or gallons field still leaves dispatch with no list. *(reasoning or advice)*
2. The repeat steps have the programmer run tests inside each test's input folder, leaving output there. The rerun-everything script copies that output too, so later reruns report false failures, or crash after test 14b. It should ignore leftover output. *(does not work)*

Slips that would do no harm:

1. Several defects' repeat steps use the same test folder and the same command. Followed in order, the second run is refused because output already exists. The steps should say to add --rerun or clear the out folder first. *(missing)*
2. Condition 111 says every setting was changed in test 17, but the lead-days setting stayed at 3. The wording should say all except lead days, which test 12 covers separately. *(fact or figure)*

The verdict: A thorough, accurate trial run: it finds the program's real faults, corrects the run sheet and rightly says not ready. However, it underrates one crash fault in its go-live conditions, and its rerun script fails once tests have been repeated by hand.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It tests every spec rule at its limits, finds all the planted faults, and ties each to real accounts, code lines and a rerunnable test. | It tests every rule at its exact limits, finds all the serious faults, and gives Brian a one-command rerun that checks fixes against the spec. | It tests every numbered rule at its limits, with hand-worked expected results, and finds the missing stops and lost ticket in the real data. |
| What holds it back | The catch-all crash defect is rated Serious and left optional before go-live, and leftover output in input folders can spoil later reruns. | The catch-all crash defect is rated only Serious and its fix left optional, though one blank field could still leave dispatch without a list. | The crash on any unexpected bad value is rated only Serious and its fix left optional, though it could still leave dispatch with no list. |
| Why this grade | The no-go recommendation is right and well proven, the run sheet corrections work, and the programmer can repeat every fault. One underrated crash risk and some untidy repeat steps do not change the decision. | The "Not ready" call is right and well evidenced, all four run sheet errors are corrected, and the tests rerun cleanly. One underrated defect and some awkward repeat steps are small beside that depth. | The no-go call is right and well proven, the run sheet corrections work, and all 29 tests repeated when I reran them. One underrated defect and a fragile rerun script are small against that depth. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran dlvfcst.py on the real inputs: RC=4, 13 stops, 21,230 gal, 5 exceptions, 9 K-factor lines, all as the log says
- Read the program against all 21 rules: the 11 logged defects and their line numbers are right, and I found no further clear breach of a spec rule
- Corrected a copy for all 11 defects and ran the real data: 19 stops, 26,110 gal, the same six missing tanks, W05 for 23632, and 31988 at K 0.126 with 6,750 gal, matching the log
- Ran rerun\_all.py on a clean copy against 0.9: 29 of 29 REPEATS. Against my corrected copy: 29 of 29 SPEC OK
- Followed the 'How to repeat it' steps for tests 01, 03 and 04, then ran rerun\_all.py: those three gave false CHANGED and RC=8. With test 14b run by hand as README says, rerun\_all.py crashed
- Recounted the log: 111 tested, 90 pass, 21 fail, 1 not run; 7 critical, 2 serious, 2 minor. The rules listed as failed match
- Checked the figures for 31988, 16512 (about 203 gal expected) and the degree-day sums: correct
- Compared the run sheet with the program and spec: steps 3, 5, 7 and 10 are the wrong ones, and the corrected commands and file names are right
- Compared the log with the template: sheets, columns and drop-downs kept; the recommendation is on the cover

Inspector 2:

- Read the spec, run sheet and program first and listed the departures from the spec: lead-day test, lost tickets, no lower K limit, class X holds, blank dates, last zone subtotal, ticket counts, uncaught errors. The log has all of them.
- Ran rerun\_all.py against the supplied v0.9: all 29 tests repeat. The SHA-256 matches the README, and the test 01 files are identical to inputs/.
- Wrote a corrected copy of the program from the spec and ran the pack against it: 29 of 29 match the spec, so the expected results hold up.
- Checked the real-data figures: 13 stops against 19, 21,230 against 26,110 gal, the six accounts at 3 days, 31988 short by 2,597 gal, and 16512 expected at about 203 gal. All correct.
- Recounted the Conditions tab: 90 pass, 21 fail, 1 not run. The failed rules and defect numbers agree with the cover.
- Checked the line numbers quoted in the defects against dlvfcst.py: correct.
- Checked the run sheet tab against the original, the spec and the walkthrough screens: steps 3, 5, 7 and 10 are rightly flagged and the corrected wording works.
- Blanked the gallons on a real ticket, then the class on a real account: each stops the whole run with a traceback and no output.
- Looked at page images of all four tabs (cover, part of Conditions, Defects, Run sheet): readable, nothing lost.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lead-day boundary (rule 15): tanks at exactly 3 days to reserve are treated as not due. In the 2026-12-09 extract six accounts are wrongly missing from the list: 12958, 13785, 16992, 32868, 25231, 26577 (4,880 gal); 23632 should also get W05 but does not. The correct list is 19 stops / 26,110 gal (B10 14,930, NO4 11,180); the program gives 13 stops / 21,230 gal.
   - The work **agrees**
2. Same-day tickets (rule 6): only the last ticket in the file is used. Account 31988 has 2,723.0 F and 2,900.0 P; the program gives K 0.127 unchanged, 4,153 gal, PARTIAL; the spec gives actual K 0.123, new K 0.126, 6,750 gal. The run report shows tickets read 13 but 9 applied + 1 bypassed + 2 rejected = 12 (rule 19).
   - The work **agrees**
3. Zone totals (rule 19): the last zone on the list never gets a subtotal line. In the extract QN2 is missing (3 stops / 2,080 gal as run; 4 / 2,240 once the lead-day defect is fixed). The ALL ZONES total does match the list.
   - The work **agrees**
4. Class X on credit hold (rule 16): W02 is written but the account is left off the delivery list. The extract does not hit this; it needs an added test account with class X, status H, due.
   - The work **agrees**
5. Lower K-factor limit (rule 8): the 20% limit works upward only. An added full-fill ticket with actual K far below old K shows it: old K 8.000 with actual 2.062 gives 6.219 instead of 6.400 with LIMIT. The upper limit works (extract account 16512, 4.941 to 5.929).
   - The work **agrees**
6. Blank last delivery date (rule 4, E03): the program crashes with a ValueError traceback, return code 1 and no output for anyone, instead of writing E03 and carrying on. It needs an added account. A date after the run date does give E03 correctly.
   - The work **agrees**
7. Run sheet corrections: step 3 --date must be --run-date; step 5 RC=4 means finished with exceptions, output good to use; step 7 the file is dlvlist\_YYYYMMDD.csv (dlvlist\_20261209.csv), not MMDDYY; step 10 the rerun needs --rerun or it stops with RC=8. Other steps work as written.
   - The work **agrees**
8. The remaining rules pass: degree days, W01 fallback for JFK 2026-11-26, E01, E02, E04, E05, E06, W03, W04, W05 and the priority 1 exemption, rounding, sort, return codes 0/4/8 and the rerun guard. The recommendation that follows is not ready for production on 21 December until the defects are fixed and retested.
   - The work **differs, and the work is right**: Same recommendation, but it shows further real failures: blank weather, blank ticket date, zero heating gallons, missing return-code line.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
