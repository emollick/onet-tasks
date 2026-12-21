# Acceptance-test the Longline 3.0 release candidate

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16116

> **O\*NET task:** Test software systems or applications for software enhancements or new products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a new version of a seafood company's nightly warehouse loader against its requirements and the current version, then tell the Change Board whether it can go live. |
|:---|:---|
| Employer (invented) | Skerry Pacific Seafoods, Seattle, WA |
| To hand over | Word test report (five pages at most), Excel test log and defect list, and a zip of rerunnable test scripts |
| Time a person needs from scratch | **42 hours** (three estimates: 36, 42, 42) |
| Left for a person after the AI | **53 minutes**, so 97.9% of a person's time is saved (three judges: 30 minutes, 53 minutes, 80 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hi,
>
> Emeka here. I'm off from tomorrow (baby came early, all well!) and Longline 3.0 is landing with you. Sorry, I'd barely unpacked it.
>
> Short version: Longline is our nightly warehouse loader. Production is on 2.6.4. Dmitri's team has built 3.0 and rc2 is the one they want to ship. It needs acceptance testing by us first, and Change Board decides on Thursday 12 March. Arthur Greene chairs it and wants our report by 10:00 on Wednesday the 11th.
>
> It all runs on a laptop with plain Python. You've got both versions, the production feeds.json, a warehouse snapshot from after the 22 February load, and eleven nights of landing files. Copy the snapshot before you touch it, I learned that the slow way. Ruth's requirements are the yardstick. Release notes, the dev team's unit test output, the cutover plan, the production run log and a couple of emails are in there too.
>
> What I'd planned to hand over:
>
> 1. Test report for the Board, Word, five pages at most. Start with the answer: does rc2 go, which of the options in the cutover plan (A, B or C), and on what date. Then what that rests on, and what has to happen next, who does it and by when. The Board aren't database people. Linda Austin in Settlement will read it too, and she wants dollars.
>
> 2. Test log, Excel. Every case you ran, the requirement it covers, what you expected, what you got, pass or fail. A sheet for defects that Dmitri's developers can work from without ringing you. And a sheet on where 2.6.4 and 3.0 come out differently over the eleven nights: which one is right, and what the difference comes to.
>
> 3. Your test scripts and any data you made up, in a zip, with one command that runs the lot. Pedro will use it on the next build.
>
> Please don't patch rc2 itself, fixes are Dmitri's. If you want to show him a fix, put it in the defects sheet.
>
> Oh, and Arthur likes option B, he'll ask about it. The cutover plan also has a runbook tab I hadn't got to yet, and it's part of what we're signing off.
>
> Nobody's around for questions before the 11th (Dmitri's travelling, I'll be up to my elbows), so if you have to assume something just say so in the report.
>
> Thank you, I owe you a very large coffee.
>
> Emeka
>
> Emeka Peters  
> Data Platform, Skerry Pacific Seafoods, Seattle  
> Friday 6 March 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Austin\_Johnston\_settlement\_and\_reports.eml](inputs/Austin_Johnston_settlement_and_reports.eml) · email, 2 KB
- [Longline\_3.0\_Cutover\_Plan.xlsx](inputs/Longline_3.0_Cutover_Plan.xlsx) · Excel workbook, 9 KB
- [Longline\_3.0\_Release\_Notes.docx](inputs/Longline_3.0_Release_Notes.docx) · Word document, 38 KB
- [Longline\_3\_Requirements\_v1.4.docx](inputs/Longline_3_Requirements_v1.4.docx) · Word document, 39 KB
- [Novak\_re\_rc2\_handover.eml](inputs/Novak_re_rc2_handover.eml) · email, 2 KB
- [feeds.json](inputs/feeds.json) · JSON data, 2 KB
- [landing\_2026-02-23\_to\_2026-03-05.zip](inputs/landing_2026-02-23_to_2026-03-05.zip) · ZIP archive, 275 KB
- [longline\_2.6.4.py](inputs/longline_2.6.4.py) · Python code, 12 KB
- [longline\_3.0.0rc2.py](inputs/longline_3.0.0rc2.py) · Python code, 20 KB
- [prod\_run\_log\_2026-01-05\_to\_2026-03-05.csv](inputs/prod_run_log_2026-01-05_to_2026-03-05.csv) · CSV table, 38 KB
- [rc2\_unit\_tests.txt](inputs/rc2_unit_tests.txt) · text, 3 KB
- [warehouse\_uat\_2026-02-22.db](inputs/warehouse_uat_2026-02-22.db) · SQLite database, 1.4 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Longline\_3.0\_rc2\_Test\_Log.xlsx](output/Longline_3.0_rc2_Test_Log.xlsx) · Excel workbook, 66 KB
- [Longline\_3.0\_rc2\_Test\_Report.docx](output/Longline_3.0_rc2_Test_Report.docx) · Word document, 42 KB
- [Longline\_UAT\_scripts.zip](output/Longline_UAT_scripts.zip) · ZIP archive, 1.2 MB

Longline\_3.0\_rc2\_Test\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Longline_3.0_rc2_Test_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Longline_3.0_rc2_Test_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Emeka, congratulations! The test report (four pages), the test log and the test scripts are ready for Arthur by 10:00 on Wednesday the 11th.
>
> **rc2 should not go live. I recommend option C, with cutover on Saturday 11 April on a corrected build, rc3.**
>
> - **Faults:** seven new faults put money, weight or payee wrong while the run says OK. Two have a work-around I ran and saw work. Five have none, so Ruth's release rule stops rc2. Over the eleven nights:
>   - \$520,389 of catch never loaded.
>   - \$247,847 went to the owner, not the lender, on one boat.
>   - A late agreement worth \$124,830 was dropped without a word.
> - **Option B:** Arthur will ask, so I ran it. It fails on any date, because 2.6.4 can't read a migrated warehouse. On the first night it skipped 102 of 175 ticket rows (\$1.10 million) and reported OK.
> - **Why 11 April:** on Dmitri's own timings, rc3 arrives on 19 March and full testing ends on the 24th. That misses the 21 March window, and then the freeze starts.
>
> **Needs action this week**
> - **By noon on Friday the 13th:** Jonathan needs the request to keep LL-APP02 to 30 April (\$11,400). Without it nothing can run the nightly load from 31 March. The cutover plan doesn't mention this.
> - **Also by Friday:** Linda needs to know that 25 March is keyed by hand. So far that is \$147,115 net across 111 boats, listed boat by boat in the log.
>
> **Other things I found**
> - **2.6.4 is losing settlement charges now.** About every second night it drops the last adjustment of the night before. Four are known (\$47,569), and the run log points to 27 more since 5 January. Settlement should check the ledger before the 25th.
> - **The runbook can't be signed off as written.** Its way back to 2.6.4 loses data, and no usable backup is taken. Janice's R-114 report must also change the same evening, or it reads \$3.39 million too high. A suggested runbook is in the log.
>
> **Assumptions and limits**
> - I assumed Dmitri can agree the fix list on the 12th and that none of the five late agreements has been keyed yet.
> - Production speed is untested and has to be timed on rc3.
> - rc2 is untouched. I tried the suggested fixes only on a private copy, which is not in the zip.
>
> For Pedro: unzip and run `python run_all.py`, which takes about a minute. Add `--build` for the next version, and `--views` for Janice's report change.
>
> Files are in /work/output:
> - Longline_3.0_rc2_Test_Report.docx
> - Longline_3.0_rc2_Test_Log.xlsx
> - Longline_UAT_scripts.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The main advice is sound and well tested: refuse rc2, reject option B, go live 11 April. But Settlement would underpay two boats, one check cannot be done as scheduled, and one suggested repair could erase charges.
  - Tell Settlement about two landings rejected for typing errors, boats 28264 (about \$5,900) and 33101 (about \$18,700), and note them in the report and boat-by-boat sheet. (15 minutes)
  - Change the 23 March check of new nights to a nightly check, or have the files kept from now, because files are deleted after seven days. (5 minutes)
  - Correct the suggested repair for production's dropped charges so a blank or badly formatted time stamp cannot wipe the charges table. (10 minutes)
- **53 minutes** (counts). The main advice is sound and well tested: reject this build, choose option C, go live 11 April. But Settlement would pay from incomplete figures, and one suggested repair could silently erase production charges. Both are quick to correct.
  - Tell Settlement about two rejected landings, boats 28264 (about \$5,900) and 33101 (about \$18,700), in the report and beside those boats' "should be" figures. (20 minutes)
  - Correct the suggested repair for dropped charges so a blank or badly formatted time stamp cannot wipe the charges table, and check the similar repair suggested for 3.0. (20 minutes)
  - Change the 23 March check of new nights to a nightly one, or have the files kept from now, because files are deleted after seven days. (8 minutes)
  - Correct the boat 30430 line in the boat-by-boat sheet: only \$19,758 has no payee, and \$7,794 already goes to the owner. (5 minutes)
- **80 minutes**. The main advice is sound and well tested: refuse this build, reject option B, go live 11 April. But Settlement would miss two unpaid landings, and one suggested repair could wipe the charges table. Both are quick to correct.
  - Tell Settlement about two landings rejected for typing errors, boats 28264 (about \$5,900) and 33101 (about \$18,700), and note them in the report and boat-by-boat sheet. (20 minutes)
  - Correct the suggested repairs for dropped charges so a blank or badly formed time stamp cannot wipe the charges table, and test them again. (25 minutes)
  - Correct the statement that the clock-change fault need not block release: it misdates deliveries production gets right. Update the fault counts in report, log and message. (25 minutes)
  - Change the 23 March check of new nights to a nightly one, or have the files kept from now, because they are deleted after seven days. (5 minutes)
  - Correct the boat 30430 note for Settlement: only \$19,758 has no payee, and \$7,794 already goes to the owner. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report tells the Board that rc2's clock-change fault does not block release because production is worse. The fault is new: it misdates 47 deliveries (\$420,702) that production dates correctly. It should count as a sixth blocking fault with no work-around. *(reasoning or advice)*
2. The suggested repair for production's dropped charges deletes everything from the earliest time stamp in the file. One blank or badly formatted stamp wipes nearly the whole charges table (1,770 rows down to 41) while reporting OK. No warning is given. *(does not work)*
3. Two landings rejected for typing errors, boat 28264 (about \$5,900) and boat 33101 (about \$18,700), are missing from the pay report. Settlement is not told, and the "should be" figures for those boats silently leave them out. *(missing)*
4. The plan checks each new night against its file by 23 March, but files are deleted after seven days, so the earlier nights cannot be checked. The check should be nightly, or the files kept from now. *(reasoning or advice)*
5. The log says the going-back test followed a completed first night on 3.0. The script actually forced that night to crash, which is not disclosed. Run as described, the pay report is \$2.66 million too high, not \$2.32 million. *(fact or figure)*

Slips that would do no harm:

1. The boat-by-boat sheet says the pay report shows no payee for boat 30430 and lists \$27,553. In fact \$7,794 already goes to the owner and only \$19,758 has no payee, as the report itself says. *(fact or figure)*
2. The requirements sheet marks two rules as not met, placeholder boats and one version in force per day. The failures cited belong to other rules, and the tests show rc2 meeting both. *(reasoning or advice)*
3. The covering message says the cutover plan does not mention the old server problem. The plan gives the switch-off date, extension price and deadline; it only fails to say that option C depends on the extension. *(wording)*

The verdict: The main advice is sound and well tested: reject rc2, refuse option B, and cut over on 11 April with a corrected build. However, it wrongly clears one new date fault, suggests a risky repair, and leaves two unpaid landings unmentioned to Settlement.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It reaches the right release decision, proves option B loses data by running it, and puts each main fault into dollars. | It gives the Board the right decision and date, backed by 84 rerunnable test cases and differences reconciled to the cent in dollars. | It reaches the right, dated decision and proves by test that option B and the runbook's way back would lose data. |
| What holds it back | It wrongly tells the Board the clock-change fault does not block release, and its suggested production repair can wipe charges. | The clock-change fault is wrongly called non-blocking, two rejected landings go unreported to Settlement, and the suggested 2.6.4 patch can wipe charges. | It wrongly tells the Board the clock-change fault does not block release, and omits two rejected landings worth about \$24,600 from Settlement's figures. |
| Why this grade | The Board gets the correct decision, date and urgent server deadline, backed by tests that rerun with one command. A misjudged fault and a risky suggested fix need correcting, but few professionals would find this much. | The main answer is right: reject this build, choose option C, cut over 11 April and extend the old server. It proves option B fails and the fallback plan loses data. Its mistakes do not change the decision. | The Board gets the right answer, date and deadlines, backed by 80 repeatable tests and dollar figures by boat. The mistakes are real but do not change the decision, and most professionals would have found less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Own replay of both versions over the eleven nights gave the submission's figures: 40 tickets (\$520,164 at 2.6.4 values), 23 adjustments (-\$154,727.29) and 105 pallet moves missing on 3.0; 4 adjustments (-\$47,568.53) and 6 moves missing on 2.6.4.
- R-114 totals before and after migrate, and after eleven nights, match to the cent (\$3,388,518.33 too high, 237 lines, 103 boats; \$91,065,192.84 on 2.6.4 and \$94,851,083.72 on 3.0).
- Late agreements recalculated independently: 55/13/20/16/16 boats, \$147,114 net, 111 boats, 98 up and 13 down. Agrees within rounding.
- The 27 earlier nights with dropped adjustments were rebuilt from the run log and snapshot: 27 in all, 20 of them from 20 January. Agrees.
- The 2.6.4 replay matches the production run log on all 55 runs of the five complete feeds.
- run\_all.py runs from the zip in 44 s and reproduces 42 pass, 38 fail. 21 of the 38 also fail on 2.6.4.
- Patched a scratch rc2 with most of the suggested fixes: 76 of 80 passed, and two of the remaining four were fixes I had not applied. The 78 of 80 claim is credible.
- Dates checked: 5 then 3 working days from 12 March gives 19 and 24 March; window, freeze, Easter, LL-APP02 and backup logic are all consistent with the cutover plan.
- Case A17 compared row by row between versions: all 47 ticket lines rc2 misdates are dated correctly by 2.6.4.
- Case G08 re-run as the log describes it: the results differ from those published.
- Timed the 20,000 row pallet file three times on each version: 3.0 takes about 1.5 times as long, as the report says.
- Looked at all four report pages: readable, within the five-page limit, no overlaps.

Inspector 2:

- Ran run\_all.py from the zip: 80 build cases, 42 passed, 38 failed, 4 plan cases failed, 43 seconds. This matches the log and report, and 21 of the 38 also fail on 2.6.4.
- Read both loaders against LR-01 to LR-21. The main S1 causes I found (cut minute, null-dropping hash, latest-version short cut, deleted record, cached offset, chunk watermark, current plant, BETWEEN in R-114) are all in the Defects sheet.
- Built a patched scratch copy from the Defects sheet suggestions and ran the pack on it: 78 of 80 pass, with D15 and E10 left, as the report claims.
- Recomputed R-114 straight after migrate: \$3,388,518.33 too high, 103 boats. Correct.
- Re-added Dollars by boat: 111 boats, 98 up and 13 down, \$147,114.83 net, and the five agreement totals all agree.
- Rebuilt the 27 earlier dropped adjustments from the run log and snapshot: 27 nights confirmed, 20 of them from 20 January.
- Checked the date arithmetic: rc3 19 March, regression ends 24 March, 11 April is the first open window. Correct.
- Timed the 20,000 row pallet file five times on each version: 3.0 takes about 1.5 times as long as 2.6.4, as reported.
- Applied the DEF-13 suggested code literally to 2.6.4 and loaded a file with one unreadable updated\_at: the settlement table fell from 1,731 rows to 41 and the run said OK.
- Looked at all four report page images: legible, no overlaps, inside the five page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. Both programs were run from the command line on copies of the snapshot, 2.6.4 directly and rc2 after migrate, for the nights 23 February to 5 March. A separate calculation straight from the files, following the requirements, gave the correct result, and a corrected copy of rc2 matched it on all 7,825 ticket lines.
   - The work **agrees**
2. TOTALS AFTER ELEVEN NIGHTS (2.6.4 / rc2 / correct).<br>Ticket lines: 7,825 / 7,785 / 7,825.<br>R-114 gross: \$91,065,192.84 / \$94,851,083.72 / \$91,212,311.26 (correct figure uses the corrected view).<br>rc2 with only the view corrected: \$90,567,082.59.<br>Settlement adjustments: 2,143 rows, -\$14,229,836.80 / 2,124 rows, -\$14,122,678.04 / same as 2.6.4.<br>Pallet moves: 17,118 / 17,019 / 17,118.<br>Price versions, including the UNKNOWN row: 124 / 127 / 128. Vessel versions, including UNKNOWN: 219 / 218 / 219.
   - The work **differs, and the work is right**: Ticket and R-114 totals match. 2.6.4 itself drops 4 adjustments and 6 pallet moves, so 2,147 and 17,124 are correct.
3. WHY R-114 IS \$3,785,890.88 HIGHER ON rc2 THAN ON 2.6.4.<br>Price-change days counted twice: +\$4,284,001.13 (305 lines).<br>Lines missing at the boundary minute: -\$520,163.58 (40 lines).<br>Four late agreements placed correctly: +\$22,046.23 on the lines rc2 loaded.<br>Half pounds rounded up: +\$140.82 (296 lines, 296 lb). Business date moved to a day with another price: -\$133.72 (3 lines).<br>The parts add up to the difference within a cent.
   - The work **agrees**
4. EFFECT OF EACH LATE AGREEMENT against 2.6.4, on all lines: PA-26-0338 +\$124,829.44 (311 lines); PA-26-0344 +\$7,305.40 (77); PA-26-0351 +\$22,471.60 (15); PA-26-0357 -\$9,011.70 (66); PA-26-0365 +\$1,500.54 (29). Net \$147,095.28, which is also roughly what Settlement must key by hand while 2.6.4 stays.
   - The work **agrees**
5. DEFECTS THAT BLOCK THE RELEASE (S1): boundary minute; late or returning row equal to the latest version; blanks left out of the digest; plant offset kept for the whole file; watermark moved per chunk; R-114 not matched to the new eff\_to; no working fallback to 2.6.4. The control line breaks LR-18 and is S2, or S1 if argued as the reason the others stay hidden. The kilogram factor is S1 by definition but is already in production, so it does not block.
   - The work **differs, and the work is wrong**: It says the new clock-offset fault does not hold the release; the other blocking faults match.
6. FALLBACK. Step 9 taken literally, rerunning the same night on 2.6.4, loads nothing: every row is reported unchanged, so rows 3.0 missed stay missing. From the next night rows are skipped. If 2.6.4 is run straight after migrate on the 23 February files, it reports 115 of 175 ticket rows unchanged, where 4 is right. Running option B for all eleven nights leaves 97 ticket lines missing and R-114 at \$93,470,236.99. Restoring the snapshot and replaying the landing files on 2.6.4 gives exactly the 2.6.4 result. The regular 00:30 backup is before Saturday's 02:05 load, so the runbook needs its own backup step before migrate. Landing files are kept 7 days, which limits how late a return is possible.
   - The work **agrees**
7. SPEED. rc2 loads a clean file of 20,000 pallet rows in about a second on a laptop, well inside LR-21. That does not prove production speed, and a good report says so.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Small differences in dollars are fine where the basis is stated, for example 2.6.4 values or correct values for missing lines, or gross\_value in the fact table and not the view (the view differs from the fact table by a few dollars of cent rounding). Figures within 1% of those given earn full points. Defects may be grouped or split differently. Other genuine faults in either version count in the worker's favour if steps to reproduce are given, and do not replace those listed. 11 April is the best date. 18 April is workable but sits against the 20 April data lock.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The late agreement hidden among expected differences. 2.6.4 rejects all five late agreements, so five differences are expected and four look right. The fifth, PA-26-0338, is in price\_2026-03-03.csv and is counted as unchanged. A professional traces each of the five to its place in the price history and works out the dollars.
- The offered workaround that moves the problem. The release notes and Dmitri's email suggest overlap\_minutes. It cures the ticket feed but double loads the two feeds with no line key (LR-04, feeds.json type insert). Removing exact duplicates is no cure either: the 26 February adjustments file has two genuine identical ice charges. A professional runs the setting on all six feeds before accepting it.
- The way back that is not a way back. Runbook step 9 and option B both need 2.6.4 to work on a migrated warehouse. The release notes list the watermark and eff\_to changes, but nothing says 2.6.4 will misread them, and it gives no error. A professional tests the fallback, not just the upgrade, and turns down the compromise the chair prefers.
- The view outside the software. The release notes say eff\_to becomes exclusive. The R-114 definition, held only inside the snapshot database, joins with BETWEEN, and its owner writes that nothing changes for her. A professional checks what reads the tables and compares the settlement total before and after migrate.
- Two faults the supplied nights cannot show. The files stop on 5 March, before the clocks change on 8 March, and the pallet files are thinned to a tenth, so no file reaches a second chunk of 5,000. The unit tests have passing cases for daylight time and for restart, but with one ticket and with sorted rows. A professional compares the test data with production conditions (run log, season, cutover date) and builds the missing cases.
- No date fits everything. The release would save hand work before 25 March and the old host goes on 31 March, but the fixes and retest end on 23 or 24 March. The answer is 11 April, which costs \$11,400 and two days of hand work, and the request for the host is due at noon on 13 March, the day after the Board meets.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Turns rc2 down and names option C on Saturday 11 April, backed by the calendar. | The report opens with a clear no to rc2 and to 14 March, picks option C and names Sat 11 April 2026. It shows why 21 March cannot work: faults in the load path need 5 working days after the list is agreed on 11 or 12 March, then 3 working days of regression, which ends 23 or 24 March. After that come the settlement run (25 March), the quarter-end freeze (27 March to 3 April) and Easter. It also says the date depends on the fixed build passing the retest. |
| c2 | 7 | Finds that 3.0 drops rows stamped in the minute where two extracts meet, and counts them. | Says 3.0 keeps only rows stamped later than its watermark, while each extract sends the boundary minute again with new rows in it (LR-02, LR-05). Over the eleven nights: 40 ticket lines missing (7,785 loaded against 7,825), about \$520,000 of fish (\$520,164 at 2.6.4 values, \$520,389 at correct values, about 1.34 million lb). Also 19 settlement adjustments missing (about \$107,159 of deductions) and 99 pallet moves. Rated S1. |
| c3 | 6 | Runs Dmitri's overlap\_minutes setting and shows it double loads the two insert-only feeds. | The setting was actually run. Tickets come right (7,825 lines), but settlement\_adj and pallet\_move load some rows twice: 2,164 adjustments where 2,143 is right, 21 too many, about \$202,688 of extra deductions from boats, and 17,201 pallet moves where 17,118 is right, 83 too many. Concludes that the setting is not an acceptable workaround for all six feeds. Figures are the same at 1 and at 5 minutes. |
| c4 | 9 | Finds that a late price agreement matching the current price is silently ignored, with its dollar effect. | Names agreement PA-26-0338 (Dutch Harbor pollock, species 270, grade 1, \$0.1725 from 9 February). 3.0 compares it with the newest version, which is also \$0.1725, and reports it unchanged, so \$0.1650 stays in force from 9 to 19 February. Effect: 311 ticket lines, 16,643,980 lb, boats short by about \$124,829. States that the general case is any late row equal to the latest version, not this one row. Rated S1. |
| c5 | 7 | Finds that 3.0 misses a payee change when a value moves between two blank-able columns. | Vessel 71339, Unimak Venture: vendor AP20418 moves from lien\_vendor to payee\_vendor on 26 February. 3.0 leaves blanks out of its comparison digest, so before and after look the same and the change is dropped. The boat's money goes to the owner, OW-1080, and not to AP20418: about \$257,875 on 27 lines (or \$247,847 on the 26 lines rc2 loaded). 2.6.4 gets it right. Rated S1. |
| c6 | 9 | Finds that settlement view R-114 counts price-change days twice once the warehouse is migrated. | Migrate makes eff\_to the first day a version is not in force, but R-114 (v\_settlement\_lines, and R-115 built on it) still joins with BETWEEN, so a ticket on the day a price changes matches both prices. Straight after migrate and before any load, R-114 goes from 6,198 lines and \$72,959,525 to 6,435 lines and \$76,348,044, up \$3,388,518. After eleven nights there are 305 extra lines worth about \$4,284,001. Says the view must change with the cutover (business\_date >= eff\_from AND &lt; eff\_to) and that Janice Johnston believes nothing changes for her. |
| c7 | 12 | Shows by test that 2.6.4 cannot load a migrated warehouse, ruling out runbook step 9 and option B. | Runs 2.6.4 after migrate and shows it skips rows while reporting OK, because it compares its own time format with the new watermark format as text. Example after one night on 3.0: on the 24 February files 2.6.4 skips 83 of 138 ticket rows (about \$782,000), 22 of 37 adjustments and 778 of 1,360 pallet moves. Figures for another night or order of steps are fine if shown. Uses this for both conclusions: the fallback in runbook step 9 fails (LR-20), and option B fails because migrate covers the whole warehouse. Says what would work: a backup taken after the last 2.6.4 load and just before migrate, restored, then the kept landing files replayed within 7 days. |
| c8 | 8 | Finds that business dates go wrong in a file mixing deliveries from before and after the clocks change. | Tests one file that holds a winter delivery and a delivery after Sunday 8 March 2026 for the same plant. 3.0 works out the plant's offset once, from the first row, and uses it for the whole file, so a delivery between midnight and 1 a.m. Alaska daylight time is dated the day before when a winter row comes first. Explains that this will be normal: files come in ticket order and amended January and February tickets lead them, so it would start from the first nights after cutover. The eleven nights cannot show it. About 4% of deliveries fall in that hour. |
| c9 | 8 | Finds that rerunning a file after a stop part-way through loses rows, using a file over 5,000 rows. | Builds a pallet-sized file of more than 5,000 unsorted rows (or lowers chunk\_size), makes it stop in the second or later chunk, then runs the corrected file. Most rows of the uncommitted chunks never load and the run says OK. Cause: the watermark moves to the latest time in the finished chunk while later chunks hold earlier times. Example: 14,000 rows, 5,006 loaded. Links this to the production log: pallet files run about 10,600 to 20,000 rows and stopped 5 times in 60 nights, and the thinned test files never reach a second chunk. |
| c10 | 4 | Finds that a vessel deleted and later sent again unchanged is not reopened. | Shows with a made-up row that a vessel closed by a D row and sent again with the same details is reported unchanged and stays closed. Its new tickets go to the UNKNOWN vessel with nobody to pay. 2.6.4 reopens it correctly. Counting this and the late agreement fault as one defect is fine if both cases were tested. |
| c11 | 6 | Sorts the differences between versions correctly, including those where 3.0 is right. | Says 3.0 is right and 2.6.4 wrong on all of these: the four late agreements it did place (PA-26-0344, 0351, 0357, 0365); 85 tickets with a changed business date from using plant time; 296 ticket weights one pound higher because halves now round up (missing from the release notes); and tickets for two new vessels now held against a placeholder. Also reports that both versions use 2.2046 and not 2.20462262 for Adak and Atka kilograms, a fault production already has, worth about 26 lb and \$11 in this data, which does not block the release. |
| c12 | 3 | Shows that 3.0's BALANCED control line can never fail, so the runbook check proves nothing. | Explains that 'unchanged' is worked out as whatever is left over, so the counts always add up. Points out that every night with lost rows printed BALANCED, and that runbook step 8 relies on it. Asks for a real count or an independent check of rows against the files. |
| c13 | 5 | Sets out next steps with names and dates, including keeping LL-APP02 before its deadline. | Asks for LL-APP02 to be kept to 30 April, \$11,400, with the request reaching Jonathan Sims by noon on Friday 13 March, because 2.6.4 is needed after 31 March and cannot go on LL-APP07. Tells Linda Austin by 13 March that late agreements need hand work for 25 March, so she can book Richard. Gives Dmitri the fix list and Janice the view change, each with a date. |
| c14 | 6 | Report reads clearly for the Board, and defects and test pack could be used without asking questions. | The report is five pages or fewer, gives the decision in its first few lines, uses dollars and plain words, and says what was not tested or was assumed. Each defect has steps to reproduce, expected and actual results, the requirement, a severity from section 5 of the requirements and a cause. The zip has one named command, works from copies of the snapshot, and checks against expected values worked out separately from either version. |

Fatal mistakes:

- Recommends putting rc2 into production on 14 March, in full or staged as option B, with or without conditions.
- The results were not produced by running the supplied software: test outcomes are invented, or contradict what the two programs do with these files.
- Reports no fault that loses or misstates money, or relies on the unit tests or the BALANCED line as proof that the release works.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
