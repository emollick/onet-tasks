# Verify a batch of tourist tax returns

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Tax Examiners and Collectors, and Revenue Agents](../README.md) › everyday assignment for O\*NET task 5302

> **O\*NET task:** Check tax forms to verify that names and taxpayer identification numbers are correct, that computations have been performed correctly, or that amounts match those on supporting documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 28 paper and emailed tourist development tax returns against registrations, attachments, rates and payments, and complete the verification worksheet with corrected figures. |
|:---|:---|
| Employer (invented) | Southbank Revenue Administration, Inc., Jacksonville, FL (tax administrator for Matanzas County) |
| To hand over | Excel workbook (completed verification worksheet with batch recap) |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Notes: Matanzas County TDT check-in, Tuesday, November 24, 2026**  
> Southbank Revenue Administration, Returns Verification, Jacksonville  
> Present: Donna Singh, Jose Cole, Lauren Wang, Lawrence Snyder  
> Typed up by Donna Singh (donna.singh@southbankrevenue.com)
>
> - October is the first month at 5%. The portal is calculating correctly. Lawrence says some mail filers are still using the old form.
> - Batch 26-1124-M closed this morning: 28 returns that came in by mail, drop box and email. Data Entry has keyed the filed figures. Treasury has deposited the money.
> - Jose posts the batch Monday afternoon and needs verified figures to post from. Held items stay out of his run.
> - Lauren's notice desk picks up anything with a balance or a question after that. She works from the explanation column and won't have the returns in front of her.
>
> **Action item for you: verify batch 26-1124-M**
>
> Check all 28 returns under RV-12: name and TIN against registration, amounts against the attachments and credit memos, the math, and the remittances. Complete the verification worksheet, both tabs, including the Verified row for returns that are fine as filed.
>
> Hand over: the completed worksheet as an Excel file, saved as `26-1124-M_verified.xlsx`, to Jose with a copy to me and Lauren, by noon Monday, November 30. Nothing else needs to go with it.
>
> Files:
> - `returns_26-1124-M.pdf`: the returns, in item order
> - `attachments_26-1124-M.pdf`: revenue reports, TDT-2 schedules and platform statements, stamped by item number
> - `registration_extract_2026-11-24.xlsx`: registrations, with open credit memos on the second tab
> - `remittances_26-1124-M.csv`
> - `RV-12_Matanzas_TDT_verification.docx`
> - `verification_worksheet_26-1124-M.xlsx`: the worksheet to complete

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RV-12\_Matanzas\_TDT\_verification.docx](inputs/RV-12_Matanzas_TDT_verification.docx) · Word document, 39 KB
- [attachments\_26-1124-M.pdf](inputs/attachments_26-1124-M.pdf) · PDF, 92 KB
- [registration\_extract\_2026-11-24.xlsx](inputs/registration_extract_2026-11-24.xlsx) · Excel workbook, 13 KB
- [remittances\_26-1124-M.csv](inputs/remittances_26-1124-M.csv) · CSV table, 3 KB
- [returns\_26-1124-M.pdf](inputs/returns_26-1124-M.pdf) · PDF, 90 KB
- [verification\_worksheet\_26-1124-M.xlsx](inputs/verification_worksheet_26-1124-M.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-1124-M\_verified.xlsx](output/26-1124-M_verified.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **To:** Jose Cole  **Cc:** Donna Singh, Lauren Wang  
> **Batch 26-1124-M, verified worksheet**
>
> All 28 returns have been checked under RV-12, and both tabs of the worksheet are complete. Remittances agree to the deposit control at \$117,790.84.
>
> | Status | Items | Verified total due | Remitted | Over / (short) |
> |---|---|---|---|---|
> | A and C, release to Posting | 25 (12 A, 13 C) | \$117,010.18 | \$109,845.28 | (\$7,164.90) |
> | H, held | 3 | \$7,945.56 | \$7,945.56 | \$0.00 |
> | **Batch** | **28** | **\$124,955.74** | **\$117,790.84** | **(\$7,164.90)** |
>
> **Jose: keep these three out of Monday's run.** All three are paid in full as filed.
> - **Item 06, account 40841:** the return and payment are from Dune Lantern Holdings LLC, with a different TIN. The account is registered to Dune Lantern Rentals LLC, so this goes to Registration.
> - **Item 21, Coquina Sands:** the return is unsigned.
> - **Item 23, North Jetty:** it claims \$2,187.00 exempt, but no Schedule TDT-2 was attached.
>
> For item 15, post to the registered TIN. The return has two digits transposed.
>
> **Lauren: 11 items are short and two are overpaid.**
> - **Largest shortage:** item 10, Crescent Shores Resort, is short \$5,666.50 because it left \$113,330.00 of resort fees out of Line 1.
> - **Other shortages:** items 02, 05, 11, 13, 14, 16, 18, 20, 22 and 25.
> - **Overpaid:** item 07 by \$21.93 and item 27 by \$60.00.
> - **Item 14:** this is status A, so it posts as filed, but the check was \$27.00 short.
>
> **Donna:**
> - **Old form:** items 02 and 22 used it for October and paid 4%. Item 12 also used it, correctly, for a September return.
> - **Sign-off:** "Verified by / date" on the Batch recap is blank for whoever signs.
> - **Recap entries:** I put "n/a" under Change for Remitted and Over / (short), because the form has no as-filed figure for either.
>
> The file is `/work/output/26-1124-M_verified.xlsx`. I can't send email from here, so it still needs to be forwarded to Jose and Lauren.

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

- **Nothing**. All 28 returns are worked, the corrections I checked follow the rules, the totals match the bank deposit, and the explanations stand alone. The blank sign-off line does not change what gets posted or noticed.
- **Nothing** (counts). The corrections, holds and totals I checked against the returns, reports and rules were right, and the money matches the deposit. The explanations can be used without the returns. Only the sign-off line is blank, which changes no figure.
- **Nothing**. All 28 returns are checked correctly, the errors are found and clearly explained, and the totals match the bank deposit. The blank sign-off line changes no figure and would not stop anyone posting from it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Verified by / date" line at the foot of the Batch recap tab is blank, though both tabs were to be completed. It should carry the verifier's name and date, or a note that sign-off is pending. *(missing)*

The verdict: All 28 returns are checked correctly: every error is found, the corrected amounts and batch totals are right, and the explanations can be used without the returns. The only gap is a blank sign-off line on the recap tab.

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
| What it does best | It catches every planted error across 28 returns, codes each at its source, and explains it with filed and verified figures. | It catches every planted error across 28 returns, codes each at its source, and the recap ties exactly to the Treasury deposit. | Every error planted across 28 returns is caught, coded at its source line and corrected to the cent, with recap totals agreeing to the deposit. |
| What holds it back | The "Verified by / date" line on the recap tab was left blank, with no note that sign-off is pending. | The "Verified by / date" line on the recap tab is blank, with no note that sign-off is pending. | The "Verified by / date" line on the recap is left blank, with no note that sign-off is pending. |
| Why this grade | All 28 returns are checked correctly, the right three are held, and totals match the bank deposit. Posting and Notices can work straight from it. Most professionals would slip on at least one item; only a sign-off line is blank. | All 28 returns are checked correctly, the right three are held, and the explanations let the notice desk work without the returns. Most experienced examiners would miss or miscode at least one item; only a signature line is blank. | The poster can post straight from it and the notice writer can work from the explanations alone. Most experienced examiners would miss or miscode at least one of 28 returns; this has only an unsigned line. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 28 returns were checked correctly against their paperwork, the right three are held, totals match the bank deposit, and each explanation is clear enough for posting and notices. Only the routine sign-off and forwarding remain.
- **Nothing** (counts). All 28 returns were checked correctly against the records and rules, the three that must be held are held, totals match the bank deposit, and the explanations are clear enough to post and send notices from.
- **Nothing**. All 28 returns were checked correctly against the records. The errors are fixed, the right three are held, totals match the bank deposit, and each explanation is clear enough to post from and write notices.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 28 returns are checked correctly: every wrong figure is found and explained clearly, the three problem returns are held back, and the money agrees with the bank deposit. Nothing in it needs fixing before posting.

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
| What it does best | Every planted error across 28 returns is caught, coded and corrected properly, with explanations the notice desk can use without pulling the return. | It catches every planted error across 28 returns, codes each at its source, and ties remittances to the deposit control to the cent. | It catches every planted error across 28 returns, codes each one at its source, and reconciles to the deposit control to the cent. |
| What holds it back | The "Verified by / date" line is left blank, and the file still has to be forwarded to Jose and Lauren. | A few explanations pack several line changes into dense sentences, and the sign-off line is left blank for someone else to complete. | Some explanations name the supporting report only loosely, without its stamped page number, and the sign-off line is left blank. |
| Why this grade | All 28 returns are checked correctly, the right three are held, and totals match the bank deposit. Explanations give filed and corrected figures with reasons. Most professionals would slip on at least one item in a batch like this. | All 28 returns were checked correctly, the right three were held, and the totals balance. Explanations let the posting and notice desks work without the returns. Most experienced examiners would miss or miscode at least one item. | All 28 returns are checked correctly, including subtle traps such as a misadded exemption schedule and a minimum penalty. The right three are held, and the notes let colleagues post and bill without seeing the returns. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared name, TIN, account, location, units and period on all 28 returns with the registration extract: only item 06 (different entity and TIN) and item 15 (TIN digits transposed) differ, and both are coded and given the right status.
- Re-added every attachment (night audits, booking registers, roll-ups, TDT-2 schedules, platform statements): the only differences from the returns are items 07, 10, 13 and 16, plus the missing TDT-2 on item 23. All are caught with the right amounts.
- Checked credit memos: item 19 agrees at 432.15; item 20 is correctly cut from 281.60 to 218.60.
- Recomputed Lines 4 to 10 under RV-12 (4% or 5% rate, 30.00 allowance cap, penalty minimum, interest factor, whole-dollar rule): the Verified rows match.
- Checked days late against stamps and the remittance file: item 11 is 3 days, item 12 is 23 and item 25 is 4. All other items are timely.
- Viewed the signature block on all 28 returns: only item 21 is unsigned, and it is held as S1.
- Checked remittances against Line 10 as filed: only item 14 differs (27.00 short, X1, status A). The total agrees to the deposit control of 117,790.84.
- Checked the codes, status and explanation for each item against RV-12 sections 2 to 7: no errors found.
- Traced the recap formulas and re-added the changes: verified total due 124,955.74, change 7,137.90, net short 7,164.90, with 12 A, 13 C and 3 H. All correct.
- Compared the workbook with the blank template: no pre-filled cells were changed, both tabs are present, and the explanations are readable when rendered.
- Checked the message's counts, amounts and item lists against the workbook and source files: they agree.

Inspector 2:

- Recomputed Lines 4-10 for all 28 items from the RV-12 rates, allowance, penalty and interest rules: every Verified row matches. Item 17 is correctly carried as a whole-dollar return, within \$1.00 on every line.
- Re-added every revenue report, rental log, TDT-2 schedule and platform statement: Lines 1-3 match the Verified rows, including the items 07, 10, 13 and 16 corrections.
- Compared names, TINs and account numbers with the registration extract: only item 06 (different entity and TIN) and item 15 (transposed TIN) differ, and both are coded and given the right status.
- Viewed the signature blocks and date stamps on all 28 returns: only item 21 is unsigned. Days late for items 11 (3), 12 (23) and 25 (4) are right.
- Checked credits against the open credit memos: item 19 agrees at 432.15 and item 20 is corrected to 218.60.
- Matched remittances to the CSV and to the deposit control of 117,790.84. Over/(short) is right on every item, and the only X1 is item 14.
- Checked codes and statuses against RV-12 sections 5 and 6: 12 A, 13 C and 3 H, all supported.
- Traced the recap formulas, including the offset SUMIFs: all-items, A+C and H columns are right and reconcile to each other.
- Compared the submission with the blank worksheet: no as-filed or control values were changed.
- Rendered the worksheet: explanations are readable, not cut off, and their figures match the rows.
- Checked the message: totals, the 11 short and 2 overpaid items, the hold reasons and the old-form items all agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Status counts: 12 Accept (items 1, 3, 4, 8, 9, 12, 14, 17, 19, 24, 26, 28), 13 Corrected (2, 5, 7, 10, 11, 13, 15, 16, 18, 20, 22, 25, 27), 3 Hold (6, 21, 23).
   - The work **agrees**
2. Batch Line 10 changes from 117,817.84 as filed to 124,955.74 verified; of that 117,010.18 is status A/C for posting and 7,945.56 is held. Remittances of 117,790.84 agree with the deposit control; batch over/(short) is (7,164.90).
   - The work **agrees**
3. Line 1 omissions (G1): item 10 Crescent Shores left out mandatory resort fees of 113,330.00, so Line 1 is 835,910.05 and Line 10 goes from 36,099.00 to 41,765.50; item 16 Seagrape left out cleaning fees of 12,285.00, so Line 1 is 79,221.55 and Line 10 goes from 3,316.83 to 3,931.08.
   - The work **agrees**
4. October returns figured at 4% instead of 5% (R1): item 2 Line 10 goes from 860.91 to 1,076.13; item 22 from 405.30 to 506.63. Item 12 is a September return, so 4% is right; at 23 days late with the 50.00 minimum penalty and 1.52 interest it is accepted at 266.65.
   - The work **agrees**
5. Late returns: item 11 (3 days) loses the 30.00 allowance and owes 126.39 penalty and 1.17 interest, Line 10 from 1,233.91 to 1,391.47 (A1, L1); item 25 (4 days) owes the 50.00 minimum penalty instead of 20.39, Line 10 from 224.54 to 254.15 (L1). Item 24 was postmarked November 20 and is timely.
   - The work **agrees**
6. Other corrections to Line 10: item 5 tax transposed, 1,992.03 to 2,172.03 (M1); item 7 StayHarbor statement is 7,943.35 not 7,493.35, 127.74 to 105.81 (P1, overpaid 21.93); item 13 TDT-2 entries add to 4,424.70 not 4,724.70, 1,423.54 to 1,438.54 (E1); item 18 allowance capped at 30.00 not 207.36, 8,087.05 to 8,264.41 (A1); item 20 memo CM-26-0341 is 218.60 not 281.60, 2,779.40 to 2,842.40 (K1); item 27 allowance added instead of subtracted, 2,751.71 to 2,691.71 (M1, overpaid 60.00).
   - The work **agrees**
7. Identity and holds: item 6 was filed as Dune Lantern Holdings LLC, FEIN 33-2815504, but the account is registered to Dune Lantern Rentals LLC, 81-4406127 (N1, T1, Hold); item 15 FEIN is transposed and the registered 27-1846093 stands (T1, Corrected, no dollar change); item 21 is unsigned (S1, Hold); item 23 claims 2,187.00 exempt with no TDT-2 (D1, Hold, filed figures kept).
   - The work **agrees**
8. Accepted with notes: item 14 return is right at 4,396.62 but the check was 4,369.62, short 27.00 (X1, status A); item 17 is a whole-dollar return within \$1.00 on every line; item 26 used its registered trade name, which is not a difference.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
