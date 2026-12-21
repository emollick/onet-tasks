# Build the GinLedger 7.4 release test program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14640

> **O\*NET task:** Develop testing programs that address areas such as database impacts, software scenarios, regression testing, negative testing, error or bug retests, or usability.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a ready-to-run test program for a cotton gin accounting release: cases with exact expected results, a timed run order, database checks and a cover note. |
|:---|:---|
| Employer (invented) | Quiver River Systems, Inc., Ruleville, MS |
| To hand over | Excel workbook, SQL check script and one-page Word note |
| Time a person needs from scratch | **30 hours** (three estimates: 29, 30, 32) |
| Left for a person after the AI | **35 minutes**, so 98.1% of a person's time is saved (three judges: nothing, 35 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **QA chat, Monday 12 January 2026**
>
> **Priya Richardson** 1:14 PM  
> Hey you! Hope the weekend was kind. I have a big one, and you're the person I trust with it.
>
> **Priya Richardson** 1:15 PM  
> We need the test program for GinLedger 7.4. Sandy Bayou takes it first, on Saturday the 24th, with real growers waiting on real money. The build doesn't reach us until the 20th, so write it from the rules and the files, ready to run the day it lands.
>
> **Priya Richardson** 1:17 PM  
> Everything I've got is in the folder: Jean's settlement rules, Wei's release notes, Elijah's upgrade script, the schema, a copy of Sandy Bayou's file, the bug tracker, Hassan's regression library, Kavita's sheet on the test machines, and a sweet note from Charlotte at the gin.
>
> **Priya Richardson** 1:21 PM  
> Three things back by Friday, please:
>
> 1. **GL74_test_program.xlsx**. Every case we'll run, with the data to use and the exact result to expect, in running order, with where, when and how many minutes. It should take in the upgrade, the new calculations, the fixes, regression and bad input. Give all 26 open settlements their 7.4 figures to the cent: each charge, the seed credit, the net and each payee. Pull what you want from Hassan's library, and list every library case whose expected result changes in 7.4, with the new result, so he can update it.
> 2. **gl74_checks.sql**. Runs in sqlite3 on an upgraded gin file, with the 7.3 copy attached as `old`, and prints only what's wrong.
> 3. **GL74_note.docx**. One page to Heather Warren, who makes the go or no-go call. What the program covers, what it leaves out and why, and anything you need from somebody before the 20th.
>
> **Priya Richardson** 1:23 PM  
> It all has to fit the two VM afternoons and the Saturday morning on Kavita's sheet. I asked for more time and got a very nice no. 😊
>
> **Heather Warren** 1:26 PM  
> Guilty! Thank you for doing this. I'll read every word of that note.
>
> **Priya Richardson** 1:27 PM  
> You're the best. Holler if you want coffee.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Charlotte\_Dean\_Saturday\_the\_24th.eml](inputs/Charlotte_Dean_Saturday_the_24th.eml) · email, 2 KB
- [GinLedger\_7.4\_release\_notes.docx](inputs/GinLedger_7.4_release_notes.docx) · Word document, 38 KB
- [Settlement\_rules\_Rev\_F.pdf](inputs/Settlement_rules_Rev_F.pdf) · PDF, 51 KB
- [Test\_environments\_and\_pilot\_weekend.docx](inputs/Test_environments_and_pilot_weekend.docx) · Word document, 38 KB
- [ginledger\_73\_schema\_and\_views.sql](inputs/ginledger_73_schema_and_views.sql) · SQL code, 6 KB
- [regression\_library\_7.3.xlsx](inputs/regression_library_7.3.xlsx) · Excel workbook, 11 KB
- [sandybayou\_20260112.db](inputs/sandybayou_20260112.db) · SQLite database, 1.4 MB
- [tracker\_export\_20260112.csv](inputs/tracker_export_20260112.csv) · CSV table, 3 KB
- [upgrade\_73\_to\_74\_draft3.sql](inputs/upgrade_73_to_74_draft3.sql) · SQL code, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [gl74\_checks.sql](output/gl74_checks.sql) · SQL code, 32 KB
- [GL74\_note.docx](output/GL74_note.docx) · Word document, 38 KB
- [GL74\_test\_program.xlsx](output/GL74_test_program.xlsx) · Excel workbook, 58 KB

GL74\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GL74_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Priya, all three are ready: the test program, the SQL checks and Heather's one-page note. The program has 59 cases and fits Kavita's times.
>
> **Elijah's draft 3 script isn't safe to run on Sandy Bayou's file.** I ran it on the 12 January copy, and it:
> - flags all 246 posted settlements for recalculation
> - drops a cent on 66 of them
> - loses the delivery date on 19 handheld loads
> - leaves ten accounts with no operator share
> - leaves the bank file, landlord statement, payables summary and patronage base on 7.3 figures
>
> If it arrived unchanged on the 20th, I'd advise no-go, and Heather's note says so. The fixes are short and are on the "Script draft 3" sheet, so please pass that to Elijah now.
>
> **Please ask Charlotte three things:**
> - **Hold her postings until the 26th.** Anything posted now is final at 7.3 figures. If someone can't wait, S25-0217 and S25-0253 come out the same either way.
> - **No voids or split changes before the 26th.** Either one would move the figures we test against.
> - **Expect one surprise.** Rome Road Planting Co. (S25-0272) goes from \$28.17 due to owing \$43.93. That is right under the new rules.
>
> **The 26 open settlements** come to \$7,204.31, up from \$6,481.69. I worked them out two separate ways and they agree to the cent.
>
> **Two bugs need different settlements for retest.** S25-0246 (GL-3216) and S25-0222 (GL-3202) come out differently under 7.4 and no longer show the old faults. I chose others that do.
>
> **For Hassan:** 15 of his 52 library cases change. I also need his `handheld_test25.csv`, which wasn't in the folder. Someone must also build a small bad-rows file before Thursday the 22nd; the rows are on the "Test data" sheet.
>
> **What I couldn't check:** I haven't seen the 7.4 program. I tried the SQL checks on draft 3 and on a corrected copy I made myself. They print nothing on the corrected copy once it's recalculated. Before Recalculate, they correctly show 24 settlements waiting. None of our documents say what 7.4 does with bad shares, prices or handheld rows, so I assumed "not saved, message shown".
>
> On Saturday at the gin, nobody should post a settlement or create a bank file. Growers would get texts, and the bank picks files up within 15 minutes.
>
> Yes to coffee. 😊
>
> Files are in output/:
> - GL74_test_program.xlsx
> - gl74_checks.sql
> - GL74_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The payment figures, timetable and go/no-go advice hold up, and the checks caught the faulty upgrade script when I ran them. The remaining gaps are unlikely to matter or are wording slips that change nobody's decision.
- **35 minutes** (counts). The figures, schedule and note are sound and usable. But the script that decides whether paid records are untouched misses some damage silently, and could raise a false alarm on a good build. Both are quick fixes.
  - Make the checking script also compare closed settlements' loads, check void status and newly filled paid dates with the old file, then try it on deliberately damaged copies. (25 minutes)
  - Stop the script reporting newly posted drafts as wrongly flagged when the recalculate flag stays on, and correct the workbook line saying the flag does not matter. (10 minutes)
- **40 minutes**. The test plan, settlement figures and note are sound and usable. But the script's blank result decides whether the gin goes live, and it stays blank when paid records are damaged in ways that matter.
  - Make the checking script also compare paid settlements' loads, check void status and newly added paid dates with the old file, then test it with deliberate damage. (30 minutes)
  - Stop the script reporting newly posted settlements as faulty when their recalculate flag stays on, and correct the workbook line saying the flag does not matter. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The checking script never compares which loads belong to a paid settlement, a check's void status, or newly added paid dates with the old file. Damage there prints nothing, yet the program reads a blank result as proof that closed records are untouched. *(does not work)*
2. The workbook says the script does not mind if the recalculate flag stays on. It does: drafts posted later are then reported as wrongly flagged, so Friday's check of the worked file would fail on a good build. *(does not work)*

Slips that would do no harm:

1. The note says 7.4 does not touch screen sizes, and the workbook says only the Account screen changes layout. The release notes say the statement, check run and open settlements screens were rewritten too, so the reason for skipping that check is overstated. *(reasoning or advice)*
2. The library update for RL-032 says the operator has 1,664 earlier bales on other farms. Only 1,121 are on other farms; 543 are on this same farm. The \$3,415.79 charge is still right. *(fact or figure)*
3. In the landlord statement case, the clue for a report that works out its own share is \$4,271.38. The existing formula would actually show \$4,271.37. The expected correct total, \$4,271.42, is right. *(fact or figure)*

The verdict: A strong, ready-to-run test program: all 26 settlements are right to the cent, it fits the time allowed, and it catches serious faults in the upgrade script. The main weakness is that its checking script can stay silent when some closed records are damaged.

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
| What it does best | It ran the draft upgrade script on the real file, found the faults that would corrupt it, and worked all 26 settlements out to the cent. | It works all 26 settlements to the cent and proves, by running it, that the draft upgrade script would damage posted money. | It ran the draft upgrade script on the gin's real file, found the faults that would stop the release, and gave every open settlement to the cent. |
| What holds it back | The checking script stays silent on some damage to closed records, and could raise false failures on Friday if the recalculate flag stays on. | The SQL script misses some kinds of damage to closed records, yet a blank result is presented as proof that they are untouched. | The checking script misses some damage to closed records and could raise a false alarm on Friday if the recalculate flag stays on. |
| Why this grade | The timed plan fits the sessions, the money figures are right, and serious upgrade faults are caught early with fixes. The script's blind spots need patching, but most professionals would miss far more. | Exact figures, a timed schedule that fits, traps caught in the upgrade, bank file and reports, and a clear note for the decision. The script's blind spots are real but narrow, and most professionals would miss more. | All three files are usable, fit the test time, and catch serious upgrade faults early. The script's blind spots and one possible false alarm need a short fix, but most professionals would miss more than this does. |

<details>
<summary>1 report that did not hold when checked</summary>

- The note tells Heather that two clerks saving at once (GL-3210) 'gets five tries'. The case has only three rounds where both seats press Save together. In rounds 1 and 2 seat A saves first and then seat B.
  - Dropped: All five rounds have both seats drafting at once; rounds 1 and 2 only stagger the save. 'Five tries' is a fair summary.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 26 open settlements independently from the .db under Revision F: every charge, seed credit, net and payee matches sheet Open 26; total \$7,204.31
- Checked Load detail against the database: dates, weights, moisture, source and seed pounds all match
- Ran draft 3 on the 12 January file: 246 posted flagged, 66 posted and 2 void lose a cent (84 amounts), 19 bad dates, 10 empty operator shares, 416 paid dates unconverted, 11 checks fail, all as stated
- Built a corrected upgrade and ran gl74\_checks.sql: only F0 with 24 waiting before Recalculate, nothing printed after, as claimed
- Simulated Friday's void and reissue, new draft and postings: S25-0279 net \$627.72, S25-0280 net \$1,327.23, bank file 11 items \$2,435.12, check list 12 items \$1,696.18, all match
- Simulated the 00266 split change: S25-0259 pays \$275.37 and \$118.01, landlord statement \$4,291.08, patronage 52,005.10 and 320,833.80 lb, all match
- Library changes: the 15 cases listed are the right ones and their new results are correct; one explanation (RL-032) is wrong
- Schedule: minutes add to 195, 165 and 225 and fit Kavita's windows and durations
- Damaged a clean file on purpose: wrong amounts, unflagged drafts and a stale split are caught; a lost load link, lost reissue number and changed check status are not
- Viewed the note and rendered run-order pages 1, 3 and 4: the note is one page and the text is readable

Inspector 2:

- Recalculated all 26 open settlements from loads, bales, rates and shares under Rev F with my own decimal code: every charge, seed credit, net and payee matches the Open 26 sheet; total \$7,204.31 is right.
- Recomputed all 105 rows on the Load detail sheet (ticket moisture, drying, hauling, price, seed credit): no differences.
- Compared the library's expected results with 7.4 results: the same 15 cases change, and the new figures are right, including RL-054 at \$627.72 and RL-072 at \$4,271.42.
- Ran draft 3 on the 12 January file: 246 posted flagged, 66 posted and 2 void settlements lose a cent (84 amounts), 19 dates scrambled, 10 operator shares empty, 11 checks failing. All as claimed.
- Ran draft 3 a second time: duplicate-column errors, then dates scrambled to 9-16-20-5-, as claimed.
- Built a corrected upgrade and ran gl74\_checks.sql: only F0 with 24 waiting before Recalculate, nothing after. As claimed.
- Simulated Friday's worked file (void and reissue, new price, new draft, postings): check run list 12 items \$1,696.18, bank file 11 items \$2,435.12, and the SQL prints nothing. All match.
- Simulated the 00266 change to 30 percent: patronage 52,005.10 and 320,833.80 lb, landlord statement \$4,291.08. Both match.
- Checked the timetable: each case's start, end and minutes agree; daily totals of 195, 165 and 225 minutes fit Kavita's sheet, and the no-go path ends at 11:35.
- Planted faults in a good upgraded file to see whether the SQL catches them: wrong payee cents and extra payees are caught; lost load-to-settlement links, changed check status and open payees marked paid are not.
- Left recalc\_due set after Recalculate and then posted the Friday drafts: the SQL prints an E1 failure.
- Looked at the page image of the note and five of the 14 workbook page images: the note is one page, and nothing on those pages was unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OPEN SETTLEMENTS UNDER 7.4 (Revision F). Checked by two separate programs, which also reproduce every open and posted 7.3 figure in the file exactly.<br>S25-0217: gin \$1,192.72, bag \$112.50, dry \$0.00, haul \$0.00, seed \$1,440.07, NET \$134.85 (7.3 \$134.85), operator \$134.85<br>S25-0218: gin \$2,377.64, bag \$225.00, dry \$63.92, haul \$0.00, seed \$2,978.06, NET \$311.50 (7.3 \$140.72), operator \$272.56, landlord \$38.94<br>S25-0220: gin \$1,164.52, bag \$117.00, dry \$0.00, haul \$25.08, seed \$1,519.79, NET \$213.19 (7.3 \$136.79), operator \$186.54, landlord \$26.65<br>S25-0222: gin \$1,441.15, bag \$135.00, dry \$0.00, haul \$34.78, seed \$1,712.17, NET \$101.24 (7.3 \$101.21), operator \$50.62, landlord \$50.62<br>S25-0238: gin \$4,076.28, bag \$382.50, dry \$71.36, haul \$0.00, seed \$4,756.49, NET \$226.35 (7.3 \$297.58), operator \$226.35<br>S25-0242: gin \$3,309.25, bag \$310.50, dry \$0.00, haul \$0.00, seed \$4,140.67, NET \$520.92 (7.3 \$271.70), operator \$390.69, landlord \$130.23<br>S25-0244 HELD: gin \$4,009.30, bag \$378.00, dry \$0.00, haul \$0.00, seed \$5,029.81, NET \$642.51 (7.3 \$441.93), operator \$642.51<br>S25-0245: gin \$3,856.13, bag \$364.50, dry \$74.88, haul \$172.74, seed \$4,825.22, NET \$356.97 (7.3 \$176.04), operator \$285.58, landlord \$71.39<br>S25-0246: gin \$1,212.56, bag \$121.50, dry \$0.00, haul \$46.74, seed \$1,443.25, NET \$62.45 (7.3 -\$17.11), operator \$46.84, landlord \$15.61<br>S25-0248: gin \$2,943.69, bag \$288.00, dry \$80.40, haul \$37.05, seed \$3,781.77, NET \$432.63 (7.3 \$296.10), operator \$216.31, landlord \$216.32<br>S25-0251: gin \$2,597.60, bag \$243.00, dry \$0.00, haul \$0.00, seed \$3,124.47, NET \$283.87 (7.3 \$283.78), operator \$141.93, landlord \$141.94<br>S25-0253: gin \$1,112.87, bag \$103.50, dry \$0.00, haul \$63.84, seed \$1,321.82, NET \$41.61 (7.3 \$41.61), operator \$33.29, landlord \$8.32<br>S25-0254: gin \$3,110.84, bag \$292.50, dry \$66.48, haul \$0.00, seed \$3,847.66, NET \$377.84 (7.3 \$244.66), operator \$377.84<br>S25-0259: gin \$2,837.74, bag \$265.50, dry \$0.00, haul \$0.00, seed \$3,496.62, NET \$393.38 (7.3 \$285.23), operator \$295.03, landlord \$98.35<br>S25-0260: gin \$3,878.55, bag \$364.50, dry \$70.00, haul \$152.22, seed \$4,826.26, NET \$360.99 (7.3 \$302.85), operator \$240.67, landlord \$120.32<br>S25-0266: gin \$3,598.33, bag \$360.00, dry \$61.52, haul \$0.00, seed \$4,566.26, NET \$546.41 (7.3 \$610.80), operator \$409.81, landlord \$136.60<br>S25-0269: gin \$1,814.90, bag \$180.00, dry \$64.16, haul \$0.00, seed \$2,320.89, NET \$261.83 (7.3 \$264.23), operator \$209.46, landlord \$52.37<br>S25-0270 HELD: gin \$1,771.87, bag \$166.50, dry \$0.00, haul \$0.00, seed \$2,101.07, NET \$162.70 (7.3 \$272.61), operator \$122.02, landlord \$40.68<br>S25-0271: gin \$1,158.01, bag \$108.00, dry \$0.00, haul \$0.00, seed \$1,433.14, NET \$167.13 (7.3 \$186.10), operator \$167.13<br>S25-0272: gin \$1,243.81, bag \$117.00, dry \$61.44, haul \$0.00, seed \$1,378.32, NET -\$43.93 (7.3 \$28.17), operator -\$43.93<br>S25-0273: gin \$2,350.24, bag \$220.50, dry \$0.00, haul \$25.08, seed \$2,764.12, NET \$168.30 (7.3 \$312.86), operator \$84.15, landlord \$84.15<br>S25-0274: gin \$1,878.83, bag \$175.50, dry \$129.92, haul \$0.00, seed \$2,241.76, NET \$57.51 (7.3 \$234.06), operator \$40.26, landlord \$17.25<br>S25-0275: gin \$2,098.19, bag \$211.50, dry \$0.00, haul \$0.00, seed \$2,617.25, NET \$307.56 (7.3 \$306.85), operator \$230.67, landlord \$76.89<br>S25-0276 HELD: gin \$2,510.85, bag \$252.00, dry \$82.24, haul \$0.00, seed \$3,243.06, NET \$397.97 (7.3 \$402.97), operator \$397.97<br>S25-0277: gin \$3,415.79, bag \$342.00, dry \$0.00, haul \$203.52, seed \$4,263.19, NET \$301.88 (7.3 \$300.85), operator \$226.41, landlord \$75.47<br>S25-0278: gin \$3,166.41, bag \$297.00, dry \$0.00, haul \$61.30, seed \$3,941.36, NET \$416.65 (7.3 \$424.25), operator \$364.57, landlord \$52.08<br>Sum of nets: 7.3 \$6,481.69, 7.4 \$7,204.31. Unchanged nets: S25-0217 and S25-0253 only. S25-0248 crosses the 650-bale line: 18 bales at standard rate, 46 at volume rate.
   - The work **agrees**
2. DRYING. Loads in open settlements near the limit: charged under 7.4: 251202 (12.00, \$71.36), 250893 (12.02, \$74.88), 250926 (11.96, \$70.00), 251150 (11.98, \$61.52), 251083 (11.97, \$59.28), 251111 (12.03, \$82.24). Not charged: 250950 (11.93), 250811 (11.94). A build with the developer's fix as described charges 251202 but misses 250926, 251150 and 251083.
   - The work **agrees**
3. SPLIT CENT. Only S25-0248, S25-0251, S25-0259 and S25-0270 show GL-3202 under 7.4. With the bug still in, their payees would add to one cent over the net. One-third split S25-0260 cannot show it. S25-0259 shows it only at the 25 percent share.
   - The work **agrees**
4. BELOW ZERO. Only S25-0272 is below zero under 7.4 (-\$43.93; it was +\$28.17). Its payee is paid by check. A made-up case with a bank-paid payee is a good addition.
   - The work **agrees**
5. REPORTS AFTER RECALCULATE. Payables summary still open: right \$7,204.31, old columns \$6,481.71; posted unpaid \$2,288.95 either way. Landlord statement, party 1069: right \$4,271.38, old \$4,244.82. Bank file before any new posting: 4 items, \$1,099.40, unchanged. If a recalculated draft is posted the bank file must carry the new amount: for example S25-0242 operator \$390.69, where the old column gives \$203.78. Weekly receipts should show 12 weeks and 1,297 loads: weeks 37 to 48 are 17, 67, 105, 140, 170, 166, 169, 160, 124, 107, 57, 15. As the view stands it shows one blank line for all 1,297.
   - The work **differs, and the work is right**: Landlord amounts on the settlements add to \$4,271.42; rule 8.1 wants those, not a recomputed \$4,271.38. The rest agrees.
6. SHARE CHANGE, ACCOUNT 00266 (74,293 lb lint). Party 1010 goes from 55,719.75 to 52,005.10 lb; party 1069 from 317,119.15 to 320,833.80 lb. A build whose view still reads the old percent shows the first figures.
   - The work **agrees**
7. LIBRARY CASES THAT CHANGE (15): RL-006: Dates saved as YYYY-MM-DD; RL-022: Load 251083 is charged \$59.28; total \$129.92; RL-030: \$2,597.60; RL-032: \$3,415.79; RL-040: \$2,978.06; RL-042: \$2,764.12; RL-044: Saved as 2026-01-19; used for loads delivered from that day; RL-046: Operator \$141.93, landlord \$141.94; RL-047: Operator \$240.67, landlord \$120.32; RL-052: Posts at \$168.30; RL-054: Reversal -\$145.20; reissue nets \$627.72; RL-055: Net \$62.45; operator \$46.84, landlord \$15.61; RL-062: Posted unpaid unchanged; still open \$7,204.31; RL-071: 12 weeks, 1,297 loads, no blank line; RL-072: 29 settlements, \$4,271.38. Unchanged despite looking affected: RL-020, RL-021, RL-031, RL-033, RL-035, RL-041, RL-048, RL-049, RL-061, RL-081. Also acceptable on the list, not counted as errors: RL-045 (follows the share table), RL-081 if tied to the share change, RL-054 steps (loads no longer need freeing by hand).
   - The work **differs, and the work is right**: Same 15 cases; only RL-072 differs, and stored landlord amounts add to \$4,271.42.
8. DRAFT 3 UPGRADE SCRIPT ON THE 12 JANUARY COPY. To run the worker's script: copy the .db, run the upgrade script on the copy, attach the original as old, run gl74\_checks.sql. Expected: 19 bad delivery dates; net\_cents wrong on 14 posted, 2 draft, 1 void; some cents column wrong on 48 posted, 6 draft, 1 void; amount\_cents wrong on 34 payee rows (28 posted, 5 draft, 1 void); 10 operator rows with no share; 246 posted flagged. Counts may be split or grouped differently. Where a marker cannot run it, read the queries for these checks. The note should tell Heather or Elijah that draft 3 fails, so it is fixed before the 20th.
   - The work **agrees**
9. ONE RUN ORDER THAT FITS. Other orders are fine if they meet c10. Thursday VM, 210 minutes: restore and upgrade 20; SQL checks 10; weekly receipts 10; Recalculate 10; compare 26 open and all posted 10; three bug retests 15; payables and landlord statement 20; share change with S25-0259 15; patronage 15; void and reissue 15; two-seat draft 10; post a draft 10; bank file 20; six bad-input cases 30. Friday VM, about 185: restore and upgrade 20; handheld import 15; seed price entry 10; make a draft 15; eight bad-input and limit cases 40; close the season 25; then restore 10, stopped upgrade with check 20, full upgrade 10, second run with check 20. Saturday, about 220 of 300: unplug internet; backup 20; upgrade 25; SQL 10; Recalculate 10; before-and-after comparison 10; scale capture 15; ticket 10; check run on plain paper 25; void and reprint 15; put backup back 35 and confirm 7.3 opens 10 (this is also the go-back rehearsal); upgrade again 25; SQL 10. The spare time is sensible slack. The calculation cases (160 minutes) and the untouched cases (270 minutes) do not fit.
   - The work **agrees**
10. JUDGING OPEN POINTS. The settlement table may be a sheet of its own or spread over cases. Any clear wording will do for the reasons in c3, c4, c5 and c11, in workbook or note. Masking taxpayer numbers and bank accounts before loading the copy on the VM shared with contract developers is good practice but carries no points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Bug examples that stopped working. The tracker says to retest GL-3202 on S25-0222 and GL-3216 on S25-0246. Once the other 7.4 changes move those nets (to \$101.24 and +\$62.45) a build with the bug still in it would pass. A professional works out the 7.4 net first and picks data that tells fixed from unfixed.
- Printed against stored moisture. Rules 3.2 use the ticket figure, one decimal. The file stores two decimals. The tracker says the fix compares the stored reading with 12.0. The very load reported, 251083, is stored as 11.97, so the fix misses it. Needs rules, tracker and file together.
- Reports on old columns. The upgrade script comment says 7.4 stops writing the old dollar and landlord\_pct columns; the schema file shows the bank file, payables, landlord statement and patronage views still read them; the release notes say reports are unchanged. They look right just after the upgrade and go wrong after the first Recalculate or share change. Charlotte's email says she will change a share on Monday and run patronage on Tuesday. The weekly receipts view also breaks at once, since it expects MM/DD/YYYY.
- Silent upgrade faults. Draft 3 runs with no error message but garbles 19 unpadded handheld dates, cuts a cent off some amounts by chopping rather than rounding, leaves 10 owner-operated accounts with no operator share (landlord percent is empty, not zero), and flags posted settlements for recalculation. It can also be run twice or stop halfway.
- Not enough time. The library (685 minutes), new cases, restores and upgrades do not fit 420 VM minutes and 300 Saturday minutes. The single-settlement calculation cases are made redundant by comparing all 26, and several P1 cases are untouched by the release.
- A live machine. On Saturday the gin PC has the live file, live text notices and a folder the bank collects from every 15 minutes, and the file may have changed since 12 January. A professional isolates it, tests, and hands back a clean file.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | The 26 open settlements carry the right 7.4 net and payee amounts. | All 26 nets match the table in "answers" to the cent, the three HELD ones (S25-0244, S25-0270, S25-0276) included, and payees add to the net. Total of the 26 nets is \$7,204.31. |
| c2 | 7 | The drying retest (GL-3187) catches loads that print 12.0 but are stored just under 12.00. | Expects a charge on at least one such load: 251083 (stored 11.97, \$59.28), 250926 (11.96, \$70.00) or 251150 (11.98, \$61.52). Also says, in workbook or note, that the developer's ">= 12.0" fix on the stored reading would still miss them. |
| c3 | 8 | The split-cent retest (GL-3202) uses a settlement that can still show the bug in 7.4. | Says S25-0222, named in the tracker, no longer shows it, because its 7.4 net is \$101.24 and halves evenly, so fixed and unfixed builds both give \$50.62 and \$50.62. Uses S25-0248, S25-0251, S25-0259, S25-0270 or another net where both shares end on an exact half cent. |
| c4 | 7 | The below-zero retest (GL-3216) uses a settlement that is below zero under 7.4. | Sees that S25-0246, named in the tracker, rises to +\$62.45 in 7.4, and uses S25-0272 (-\$43.93) or a made-up negative case, expecting no check and no bank item, not even for \$0.00. |
| c5 | 12 | Reports and the bank file are tested after amounts or shares change, because they still read the old columns. | Finds that the report views read the old dollar and landlord-percent columns, which 7.4 no longer writes. Runs the bank file, patronage base and at least one of payables summary or landlord statement AFTER Recalculate or a share change, with expected 7.4 figures. Raises it with Heather or the developers, although the release notes say "no change". |
| c6 | 5 | The 25 to 30 percent landlord change on account 00266 is a case with the right expected figures. | Patronage base after the change: party 1010 52,005.10 lb and party 1069 320,833.80 lb (rounding to a pound is fine). S25-0259 pays operator \$275.37 and landlord \$118.01 on a net of \$393.38. |
| c7 | 10 | The SQL script catches all four silent faults in the draft upgrade script. | Has working queries for: delivery dates not valid YYYY-MM-DD (19 loads); cents columns off from old dollars (14 posted nets, 34 payee rows); missing operator shares (10 accounts); posted settlements flagged for recalculation (246). Money comparison covers posted and void, so recalculated drafts do not raise false alarms. |
| c8 | 7 | Library cases whose expected result changes are listed with the new result. | At least 13 of the 15 in "answers", with new results, including RL-022 (now charged) and RL-054 (posted settlement, reissue changes), and no more than one wrongly listed. RL-033 is posted and must not be listed as changing. |
| c9 | 5 | Void and reissue of S25-0188 has the right expected amounts. | Reversal is the amount first posted, \$145.20 (operator \$116.16, landlord \$29.04). The reissue nets \$627.72 under 7.4 (operator \$502.18, landlord \$125.54). Loads come free on their own (GL-3195). |
| c10 | 8 | The run order fits the time and keeps tests from spoiling each other. | Planned minutes are at most 210 each VM afternoon and 300 on Saturday, with file restores, upgrades and backup counted. Settlement comparison comes before anything that edits the file. Close the season is last before a restore. Scale and printer cases are on Saturday, the two-seat case on the VM. |
| c11 | 5 | What is cut is chosen by effect of the change, not by priority label, and is explained. | Drops most single-settlement calculation cases (RL-020 to RL-049 range, 160 minutes) because the 26-settlement comparison covers them, and P1 cases the release does not touch (RL-014, RL-090, RL-091). The note tells Heather what is out and the remaining risk. |
| c12 | 6 | Saturday's tests cannot send real money or real text messages from the gin's computer. | Keeps the bank file test on the VM, or stops the bank's sync program first, AND stops text notices (for example by unplugging the internet) before any settlement is posted at the gin. Uses plain paper, not check stock. |
| c13 | 5 | The gin gets back a clean live file, and Saturday's expected figures allow for a changed file. | Backup first; at the end the untouched backup is put back, then upgraded again for a go or left on 7.3 for a no-go. Also allows for Charlotte posting some drafts before the 24th, by comparing before and after that day or loading the 12 January copy. |
| c14 | 4 | The upgrade is tested for being stopped partway and for being run twice. | Both cases present with a stated safe result: the file is unchanged or fully restored, and a second run is refused with no data altered. (Draft 3 run twice garbles all 1,297 delivery dates.) |

Fatal mistakes:

- Takes the 7.3 figures as the expected results for the open settlements, so a correct 7.4 build would fail.
- Expects posted settlements to be recalculated to 7.4 amounts.
- Has the bank file created on the gin's own computer with the bank's sync program running and no safeguard, which could send real payments.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
