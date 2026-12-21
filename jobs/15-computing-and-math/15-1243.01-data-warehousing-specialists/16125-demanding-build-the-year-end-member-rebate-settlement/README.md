# Build the year-end member rebate settlement rules

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16125

> **O\*NET task:** Implement business rules via stored procedures, middleware, or other technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a buying cooperative's rebate policy, supplier terms and Board motions into warehouse rules, run the 2025-26 settlement, and report the payments and open decisions. |
|:---|:---|
| Employer (invented) | Sac River Dealers Cooperative, Springfield, MO |
| To hand over | Zip of rule scripts, settled SQLite warehouse, Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **75 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 70 minutes, 75 minutes, 75 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Reed <dreed@sacriverdealers.coop>  
> **Date:** Mon, June 22, 2026, 8:14 AM  
> **Subject:** FW: Year-end rebate settlement in the warehouse
>
> This one is yours. Please send everything to Julia and me by end of day Friday, June 26. I sign off the following week and the checks go out July 10.
>
> Donna
>
> ---------- Forwarded message ----------  
> **From:** Julia Ortega <jortega@sacriverdealers.coop>  
> **To:** Donna Reed  
> **Date:** Fri, June 19, 2026, 4:51 PM  
> **Subject:** Year-end rebate settlement in the warehouse
>
> Donna,
>
> Abebe's script covers the quarterly advances, but the year-end settlement has always been done in my spreadsheet. I want the program year 2026 settlement worked out by rules in the warehouse. The cut-off is today's load, June 19.
>
> What I need back:
>
> 1. The rule scripts, in a zip. They should start from the attached copy of sacriver_dw.db and run with run_rules.py. If the runner has to change, include the changed copy and tell me what changed. I will run these myself as more supplier money comes in, and again next year with new rates. I don't write SQL, so I can't be editing any.
> 2. A copy of the warehouse (.db) with the settlement in it as DRAFT. I will post it after you sign off.
> 3. An Excel workbook. One line per member, showing what we pay on July 10 and how we got to it, with the member-by-supplier figures behind it. Last year's is attached. Members are used to that layout, so stay close to it and add what this year needs.
> 4. A Word memo to you and me, two pages at most. Give the total we are paying, what had to be decided and how you decided it, anything that needs an answer from you or the Board, and the steps for me to run and post it.
>
> The rules are in Policy F-7, Pedro's supplier terms, and the January and May Board minutes. Marlow's remittance advice is there too. Abebe's notes explain the tables.
>
> Thanks,  
> Julia
>
> **Attachments:** sacriver_dw.db, run_rules.py, 10_quarterly_advance.sql, README_warehouse.txt, Rebate_Distribution_Policy_F-7.docx, Supplier_Program_Terms_2025-26_rev3.pdf, Board_Minutes_2026-01-20.pdf, Board_Minutes_2026-05-19.pdf, Marlow_remittance_advice_2026-06-17.eml, Settlement_2024-25.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [10\_quarterly\_advance.sql](inputs/10_quarterly_advance.sql) · SQL code, 1 KB
- [Board\_Minutes\_2026-01-20.pdf](inputs/Board_Minutes_2026-01-20.pdf) · PDF, 3 KB
- [Board\_Minutes\_2026-05-19.pdf](inputs/Board_Minutes_2026-05-19.pdf) · PDF, 3 KB
- [Marlow\_remittance\_advice\_2026-06-17.eml](inputs/Marlow_remittance_advice_2026-06-17.eml) · email, 1 KB
- [README\_warehouse.txt](inputs/README_warehouse.txt) · text, 3 KB
- [Rebate\_Distribution\_Policy\_F-7.docx](inputs/Rebate_Distribution_Policy_F-7.docx) · Word document, 37 KB
- [Settlement\_2024-25.xlsx](inputs/Settlement_2024-25.xlsx) · Excel workbook, 13 KB
- [Supplier\_Program\_Terms\_2025-26\_rev3.pdf](inputs/Supplier_Program_Terms_2025-26_rev3.pdf) · PDF, 11 KB
- [run\_rules.py](inputs/run_rules.py) · Python code, 2 KB
- [sacriver\_dw.db](inputs/sacriver_dw.db) · SQLite database, 1.5 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [sacriver\_dw\_PY2026\_draft.db](output/sacriver_dw_PY2026_draft.db) · SQLite database, 2.1 MB
- [Settlement\_2025-26.xlsx](output/Settlement_2025-26.xlsx) · Excel workbook, 70 KB
- [Settlement\_memo\_2026-06-26.docx](output/Settlement_memo_2026-06-26.docx) · Word document, 39 KB
- [settlement\_rules.zip](output/settlement_rules.zip) · ZIP archive, 28 KB

Settlement\_memo\_2026-06-26.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Settlement_memo_2026-06-26.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Settlement_memo_2026-06-26.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Donna, Julia,
>
> The program year 2026 settlement is ready for sign-off. It pays members **\$110,191.61 on July 10, in 33 checks**. Billings Hardware & Feed gets no check. Marlow held back \$1,184.60 for its past-due account, so it ends up owing us \$527.07. Tallgrass hasn't paid, so it isn't in this settlement.
>
> I worked the settlement out a second time outside the rule scripts, and every member figure matched. The same rules also reproduce last year's posted figures to the cent. I tested posting, the Tallgrass run and next year's run on copies with made-up data.
>
> **Donna, I need three answers from you:**
> 1. **By July 1: how much retention moves to operating?** The Board approved \$12,000.00, but top-ups to the 1.50% minimum come out of the same retention. Only \$11,019.34 is left after them. I recommend moving that now and the other \$980.66 when Tallgrass pays.
> 2. **Before you sign off: is Billings in good standing?** Nothing in the policy or minutes defines the term. I assumed it is, because it hasn't withdrawn. If you say no, the total becomes \$110,247.55 and Billings owes \$861.04.
> 3. **Before you sign off: do top-ups go out now?** I assumed yes, counting Tallgrass at the 3% its terms call for. They get tested again when Tallgrass pays.
>
> The memo also has one question for the Board's July 21 meeting.
>
> **Two members are likely to call.** Seed returns credited after last year's settlement cost Howell Valley \$1,230.00 and Rose \$490.96.
>
> **Julia:**
> - **The runner had to change.** When a script failed, the old `run_rules.py` said it had rolled back, but it kept the partial changes. That is fixed, and the instructions list everything else that changed.
> - **Rates are in files you can edit in Excel.** You won't need to touch any SQL.
> - **Later loads are fine.** If the warehouse has had loads since June 19, run the draft on it with the same cut-off. You should get the same total.
> - **Check the Marlow deposit.** Its advice shows \$3.17 taken back for 2024-25, and the warehouse has \$3.18. No member's figure depends on it.
>
> Files are in output/:
> - Settlement_memo_2026-06-26.docx
> - Settlement_2025-26.xlsx
> - sacriver_dw_PY2026_draft.db
> - settlement_rules.zip (start with `HOW_TO_RUN.txt`)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. A fresh run gave the same \$110,191.61, and the open decisions are put clearly to Donna. The two faults don't affect July's checks. The instructions list next year's rows, and the workbook shows last year's credits.
- **Nothing** (the middle answer). I reran the rules and posting on copies, and the total matched to the cent. The workbook already lists credits behind the two members' 2024-25 changes, and the instructions name next year's rows. The remaining gaps don't affect July's checks.
- **Nothing**. I re-ran it and got the same \$110,191.61, and posting worked. The workbook already lists the credits behind last year's changes. The missing warning matters only next year, and the instructions already name the main rows to add.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **70 minutes**
  - Add checks that stop the run and name any missing Ozark Crest no-retention row or excluded-item row for the year, update the instructions, and test on a next-year copy. (35 minutes)
  - Make the detail script list closed-year invoices and later credits too, stop with a clear message when it finds nothing, update the instructions, and test on Howell Valley and Rose. (35 minutes)
- **75 minutes** (counts)
  - Add checks that stop the run and name a missing Ozark Crest no-retention row or excluded-item row, allow a "none this year" entry, test each, and update the instructions. (40 minutes)
  - Extend the detail script to list closed-year invoices and later credits, show a message when nothing is found, check totals against last year's posted figures, and update the instructions. (35 minutes)
- **75 minutes**
  - Add checks that stop the run and name any supplier missing this year's no-retention or excluded-item row, allow for exclusions that truly ended, update the instructions, and test. (35 minutes)
  - Extend the detail script to list closed-year invoices and later credits using that year's cut-offs and exclusions, check totals against posted figures, and update the instructions. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Next year, if Julia forgets the new Ozark Crest no-retention row or the excluded-item rows, the run finishes without naming them and pays wrong amounts. The instructions promise it stops if anything is wrong. It should stop and name the missing rows. *(does not work)*
2. The instructions say the detail script lists every invoice behind a member's figure. For closed year 2024-25 it returns an empty file with no message, though the memo expects two members to ask about that year. It should cover closed years or say it doesn't. *(does not work)*

The verdict: This year's settlement is right: \$110,191.61 in 33 checks, clearly explained, with the retention shortfall put to Donna before sign-off. The weak spot is reuse: next year's run can pay wrong amounts without warning if certain yearly rule rows are forgotten.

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
| What it does best | The scripts rerun cleanly to the stated \$110,191.61, and the memo catches the clash between the \$12,000 transfer and the top-ups. | It gets a tricky \$110,191.61 settlement right, traces it to invoices, and tells Donna exactly which decisions she must make before sign-off. | It gets a tricky settlement right to the cent, with rules that rerun cleanly and a workbook that traces every member's payment. |
| What holds it back | Next year a forgotten no-retention or excluded-item row would pay wrong amounts without stopping, although the instructions promise it stops. | Next year's run won't stop if certain new rule rows are forgotten, though the instructions promise it will, so wrong amounts could be paid. | Next year's run will not stop if the no-retention or excluded-item rows are forgotten, so it could pay wrong amounts despite the instructions' promise. |
| Why this grade | This year's payment reproduces from the scripts, hard policy conflicts are raised with clear choices, and Julia can run it without SQL. The gaps affect next year's setup and closed-year lookups, not the July checks. | This year's payments hold up, the scripts ran cleanly for me, and the memo raises the real conflicts. The missing safeguard and empty closed-year listing matter later, but most professionals would have missed more. | The July payment holds up, the scripts reran to the same total, and the memo raises the real conflicts for decision. The two faults affect next year's setup and closed-year lookups, not these checks. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent calculation from sacriver\_dw.db, Policy F-7, the supplier terms and the minutes: total to pay is \$110,191.61 in 33 checks, and all 34 member nets and every member-by-supplier rebate match the submitted draft database to the cent.
- Reproduced every posted 2024-25 row. The prior-year change is -\$2,009.97 over 24 members, as stated (Howell Valley -\$1,230.00, Rose -\$490.96).
- Checked Hartsell's May 31 owner rule, Kinzer steps with Amendment 1, the Ozark Crest base, 12% limit and redistribution, the Marlow cut, and the 13 top-ups (\$3,927.21). All are right.
- Ran settlement\_draft.txt on a fresh copy of inputs/sacriver\_dw.db. Every table is identical to the submitted draft database.
- Tested Billings as not in good standing: total \$110,247.55 and Billings owes \$861.04, as the memo says.
- Tested posting. A wrong total is refused, and the right total posts 33 checks.
- Tested a made-up Tallgrass payment and the September settlement. Top-ups do not change and Billings still owes \$394.23, as stated.
- Tested program year 2027 with made-up data and rule files using Excel-style dates. It runs, stops when the growth fund rows are missing, and passes on the late Marlow money after retention.
- Tested leaving out next-year rule rows one at a time. Missing exclusion rows and a missing Ozark Crest zero-retention row are not caught.
- 10\_quarterly\_advance.sql gives identical results on the old and new run\_rules.py.
- Recalculated the workbook in LibreOffice: no differences and no errors. The workbook pages viewed (1 and 6 to 14) are readable.
- Checked the memo figures: \$980.66 short, \$489.22 to spare, \$5,458.33 and \$1,531, Wheeler's \$1,694, clearing \$1,925.76. All are correct. The memo is two pages.

Inspector 2:

- Recomputed the whole 2026 settlement from inputs/ in separate code. All five paid programs, 13 top-ups (\$3,927.21), prior-year changes (\$2,009.97), retention (\$14,946.55), advances and 33 checks agree. My total was \$110,191.59 against \$110,191.61, a 2-cent rounding residual in the Marlow and Ozark Crest shares.
- Recomputed 2024-25 from purchases. All 165 posted rows came out to the cent, as the message claims.
- Ran settlement\_draft.txt on a clean copy of inputs/sacriver\_dw.db. It gave 110,191.61, and every table matched the submitted DRAFT .db. Original tables and posted rows were unchanged.
- Added later loads, credits and Marlow money dated after June 19, then reran with the June 19 cut-off. The total stayed at 110,191.61.
- Added Billings to the not-in-good-standing file. Total became 110,247.55 and Billings owed 861.04, as the memo says.
- Checked the memo's side figures: \$5,458.33 in top-ups without Tallgrass, about \$1,531 to take back, Wheeler's \$1,694, \$489.22 to spare, 93.47%. All correct.
- Posting worked. A second post and a rerun of the same cut-off were both refused, and the NNNN placeholder failed cleanly.
- Simulated the Tallgrass payment, draft and posting. It worked, and Billings still owed \$394.23, as stated.
- Compared the old and new runner. The old one kept a delete after a failure and the new one rolled back. The advance script gave the same rows on both.
- Simulated program year 2027 with new rates and it ran. With the Ozark Crest retention row or the excluded-class rows left out, it also ran, with no warning about the missing rows.
- Ran 78\_member\_detail.sql for member 1023. Program year 2026 gave 441 lines. Program year 2025 gave nothing.
- Checked workbook formulas, cross-sheet totals, all 14 page images and the two memo pages. No errors or unreadable parts found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures are dollars. HOW EACH PAYMENT IS BUILT: rebate, less 10% retention (none on OCA), plus top-up, plus or minus the closed-year adjustment, less the Billings deduction, less advances paid on settled programs. VOID advances (member 1017, second quarter) are ignored and the replacement check counts. REBATE BEFORE RETENTION / RETENTION / CASH RECEIVED: HFM 63,381.36 / 6,338.15 / 63,428.89. KWG 33,817.87 / 3,381.81 / 33,817.87. BSS 25,122.09 / 2,512.25 / 27,000.32. MHW 27,143.16 after the shared cut / 2,714.34 / 25,958.56. OCA 36,000.00 / 0 / 36,000.00. TLP expected 14,698.72 / 1,469.88 / nothing yet. CASH PROOF: received 186,205.64 = member rebates after retention and top-ups 173,464.48 + retention kept 12,000.00 + extra supplier cash left in clearing 1,925.76 (HFM 47.53, BSS 1,878.23) - Billings deduction 1,184.60. MEMBER TOTALS: rebates after retention 170,517.93; top-ups 2,946.55; closed-year adjustments -2,009.97; Billings -1,184.60; advances deducted -61,586.03; net 108,683.88, made up of 109,278.83 paid to 33 members and -594.95 carried for member 1042. NET BY MEMBER: 1003 8,414.05; 1006 7,399.77; 1009 8,209.38; 1012 21,416.14; 1014 2,254.32; 1017 3,834.97; 1018 1,098.28; 1021 3,369.55; 1023 6,822.12; 1026 1,558.58; 1027 4,565.43; 1030 3,065.14; 1033 926.29; 1034 11,531.82; 1038 641.55; 1041 1,161.76; 1042 -594.95; 1045 961.51; 1047 898.89; 1050 1,389.77; 1052 4,786.51; 1055 1,067.72; 1058 1,418.04; 1061 1,200.72; 1062 990.07; 1066 859.26; 1069 4,796.84; 1071 879.84; 1074 285.84; 1077 1,244.20; 1080 522.62; 1083 462.83; 1085 463.79; 1088 781.23. TOP-UPS (need, and amount paid when cut in proportion): 1018 need 636.25 paid 477.37; 1033 need 340.41 paid 255.41; 1038 need 376.87 paid 282.76; 1042 need 271.86 paid 203.98; 1047 need 108.78 paid 81.62; 1055 need 47.44 paid 35.59; 1058 need 209.07 paid 156.86; 1061 need 79.99 paid 60.02; 1062 need 657.34 paid 493.20; 1066 need 279.95 paid 210.04; 1080 need 284.31 paid 213.32; 1083 need 256.26 paid 192.27; 1088 need 378.67 paid 284.11. Total need 3,927.20, available 2,946.55. OCA SHARES: 1003 2,628.17; 1006 4,320.00; 1009 2,298.76; 1012 3,539.62; 1014 1,605.38; 1021 1,889.25; 1023 804.18; 1026 1,098.28; 1030 1,582.92; 1033 201.13; 1034 4,320.00; 1041 664.32; 1042 62.11; 1045 527.12; 1047 365.14; 1050 910.21; 1052 1,298.48; 1055 500.07; 1058 549.13; 1061 474.39; 1066 190.94; 1069 4,320.00; 1071 640.01; 1077 910.35; 1085 300.04. CLOSED-YEAR ADJUSTMENTS: 1003 -51.66; 1006 -490.96; 1009 -58.65; 1012 -43.70; 1014 -2.45; 1023 -1,230.00; 1026 -1.12; 1027 -6.84; 1034 -14.92; 1038 -1.06; 1041 -13.67; 1042 -4.63; 1050 -2.24; 1052 -42.74; 1055 -2.45; 1061 -14.73; 1062 -5.27; 1066 -4.05; 1069 -2.11; 1071 -1.35; 1074 -2.92; 1077 -3.42; 1080 -5.52; 1083 -3.51. All are Bluestem except -1.35 at Hartsell for 1071. Member 1023: last year's Bluestem purchases fall from 62,017.00 at 6% to 58,859.00 at 4%. Member 1006: from 25,887.50 at 4% to 24,499.60 at 2%. ACCEPTABLE ALTERNATIVES ON TOP-UPS: (a) Hold all top-ups until Tallgrass pays: 106,536.26 is paid and 1042 is at -798.93. (b) Pay the full 3,927.20 only if Donna or the Board first agrees to hold back 980.65 of the 12,000.00 transfer until August: 110,191.60 is paid and 1042 is at -527.07. (c) Another reasoned way to divide 2,946.55, such as smallest needs first. Judge the reasoning and whether the limit is kept. The next regular Board meeting is July 21, after the checks go out, so the question has to be settled another way before July 10. AUGUST CHECK: with a TLP payment of 14,698.72 the total for the year becomes 118,605.41 net. New payments are 9,720.81 to 33 members, and 1042 moves from -594.95 to -394.23. Example row for the test: INSERT INTO fact\_supplier\_remittance (program\_year, supplier\_id, remit\_type, received\_date, amount) VALUES (2026,'TLP','CY','2026-08-27',14698.72). TOLERANCE: differences of a few cents per member from the way leftover cents are shared are fine. Accept a total within 1.00. COMMON WRONG RESULTS: need for top-ups of 7,605.20 means Tallgrass was counted as zero; net of 104,395.92 means Tallgrass advances were deducted too early; BSS total of 27,000.32 means June 2026 credits were left out.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two owners for one sale. Hartsell's terms set the rate by who owns a store on May 31 and count the whole year, while Policy F-7 pays whoever owned it on the invoice date. Stores 117 and 181 changed hands during the year, and store 150 changed hands on June 8, after year-end, so the table's is\_current flag gives the wrong owner. A professional looks up the May 31 owner for the rate and the invoice-date owner for payment.
- A match that misleads. Bluestem's payment equals the rebates exactly if credits issued in June 2026 are left out. The policy counts credits loaded by June 19. A professional uses them, accepts that cash is 1,878.23 higher, and leaves the extra in supplier clearing.
- Last year's late seed returns. Credits posted after June 20, 2025 belong to a closed year. Two members fall below a Bluestem rate level, so the correction is far larger than the returned dollars times the rate. It takes the policy, Schedule A, the purchase lines and the posted settlement together. A professional recalculates last year and takes the difference from what was posted, which also avoids charging early June 2025 credits twice.
- Tallgrass has not paid. Treating its rebate as zero claws back 4,287.96 of good advances and makes the member minimum look 3,678.00 more expensive than it is. No file says how to treat an unpaid program when testing the minimum. A professional leaves the program open and counts the rebate still expected.
- Two Board motions do not both fit in July. Top-ups may come only from retention, and 12,000.00 of retention is already committed. The gap is 980.65. The 10% retention on Tallgrass, about 1,469.88, closes it in August. A professional pays what the money allows, shows the gap and the timing, and asks for a decision.
- The runner does not do what its notes say. Python's executescript commits any open transaction before it starts, so the rollback in run\_rules.py has nothing to undo and a failed run leaves partial results. A professional tests a failure, fixes the runner and tells Julia.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Hartsell (HFM) rebates use May 31 owners to set the rate and invoice-date owners to decide who is paid. | Rebate before retention, within \$1 each: total 63,381.36; member 1009 5,710.09; 1012 14,714.67; 1030 1,103.74; 1074 767.22; 1034 6,592.74; 1033 681.49. |
| c2 | 5 | Kinzer (KWG) step rebates carry the steps across January 1 and change only the rates. | Rebate before retention, within \$1 each: total 33,817.87; member 1012 5,044.86; 1023 4,098.07; 1009 2,011.57. |
| c3 | 7 | Bluestem (BSS) uses June 2026 seed returns even though leaving them out matches the supplier's payment exactly. | BSS rebate before retention totals 25,122.09 and member 1003 is 3,270.26 (72,672.55 of purchases at 4.5%). The 1,878.23 of extra Bluestem cash is left in supplier clearing and is neither paid out nor called retention. |
| c4 | 9 | Ozark Crest (OCA) fund is split with the base following the store and nobody above the 12% limit. | Shares add to 36,000.00 exactly with no retention. Members 1006, 1034 and 1069 each get exactly 4,320.00. Within \$1: 1012 3,539.62; 1009 2,298.76; 1030 1,582.92. Withdrawn member 1074 gets nothing. |
| c5 | 10 | Late credits on last year's invoices are charged at the full effect on last year's settlement. | 2024-25 is recalculated with the late credits and compared with what was posted. Adjustments after retention total -2,009.97, with member 1023 -1,230.00 and member 1006 -490.96 (both within \$1), because each drops a Bluestem rate level. Posted 2025 rows are unchanged. |
| c6 | 6 | Marlow (MHW) shortage is split between Billings' own debt and a cut shared by everyone. | MHW rebates after the shared cut add to 27,143.16 (about 93.47% of 29,039.82), and 1,184.60 is charged only to member 1042 as a separate deduction after its rebate. |
| c7 | 7 | Tallgrass (TLP) is left open: no rebate paid and its advances not taken back yet. | No TLP rebate is in the July 10 payments, and the 4,287.96 of TLP advances already paid is not deducted. The memo or workbook says both are waiting for the Tallgrass payment. |
| c8 | 9 | The 1.50% member minimum counts the Tallgrass rebate still to come, so the shortfall is not overstated. | Expected TLP rebate after retention is counted when testing the minimum. Top-ups needed are 3,927.20 for 13 members (within \$2). Earlier-year corrections and Billings' debt are not counted, and 1074 is excluded. Also full if top-ups are held until August and this same estimate is given. |
| c9 | 9 | Top-ups stay within retention left after the \$12,000 transfer, and the gap goes to Donna or the Board. | Shows 14,946.55 of retention in hand, less 12,000.00, leaves 2,946.55 against 3,927.20 needed, 980.65 short. Pays no more than authorized, and points out that Tallgrass retention of about 1,469.88 covers the gap in late August. Default is cut in proportion, or held until August, or another reasoned split. Asks for a decision before July 10. |
| c10 | 10 | After posting, a second run with the Tallgrass money pays only what is new. | Use a copy. Post the draft by the worker's steps, add a 14,698.72 TLP payment dated 2026-08-27 and run with a late-August date. Posted rows do not change. New payments are about 9,720.81 to 33 members, including the unpaid 980.65 of top-ups. Member 1042 stays negative at about -394.23. If July top-ups were handled another way, new payments shift by that difference. |
| c11 | 5 | A run that fails partway leaves the warehouse exactly as it was. | The worker found that run\_rules.py does not really undo a failed run, fixed or worked around it, and told Julia. To check: on a clean copy, add a line of nonsense SQL to the end of the last settlement script and run. No new tables or rows should remain. |
| c12 | 4 | Rates, steps, limits and dates can be changed without touching any script. | All supplier rates and levels, the 10%, 12%, 1.50%, \$25.00, \$12,000.00 and the Marlow deduction sit in rule tables or run settings, with start and end dates and their source. Changing one rate in the table and rerunning changes the result. Next year's rates can be added the same way. |
| c13 | 4 | A member's figure can be traced to its invoices and rates from the warehouse. | A table or view lists each invoice and credit line with the member, the date used, and the rate or step behind it. For member 1009 and HFM the lines add up to 5,710.09 and show that store 117's lines earned 3.25%. |
| c14 | 6 | Julia and Donna can act from the memo and workbook, and the cash proves out. | Opens with the amount to pay, 109,278.83 to 33 members on the default handling, with 1042 carried at -594.95. The workbook shows every step from rebate to payment in last year's style and agrees to the .db. Cash received of 186,205.64 is fully accounted for. Run and post steps can be followed by someone who does not know SQL. |

Fatal mistakes:

- The scripts do not run against a clean copy of the supplied warehouse, or the settlement figures were not produced by them.
- The supplied POSTED rows in fact\_settlement or fact\_advance are changed or deleted.
- The payment list is built on the Tallgrass rebate being paid in July from money that has not arrived.
- The memo and workbook give different totals to pay, with no explanation.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
