# Prepare the April claims statistical report

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Claims Adjusters, Examiners, and Investigators](../README.md) › everyday assignment for O\*NET task 21441

> **O\*NET task:** Prepare reports to be submitted to company's data processing department.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Code a utility's April claim closings and six rejected March records onto the monthly form its data processing department loads, with control totals that match the payment register. |
|:---|:---|
| Employer (invented) | Three Forks Energy Corporation, Tulsa, OK |
| To hand over | Excel workbook (completed CS-14 form: detail and transmittal tabs) |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Griffin <ruth.griffin@threeforksenergycorp.com>  
> **To:** Caleb Okafor <caleb.okafor@threeforksenergycorp.com>  
> **Date:** Tuesday, May 5, 2026, 8:12 AM  
> **Subject:** April CS-14 for Data Processing
>
> Caleb,
>
> You have the April CS-14 this month. Albert Powell in Data Processing loads it Thursday night, and I need it by noon Thursday so I can sign it off first.
>
> Attached:
>
> - closing summaries for everything we closed in April, including the one Brian reopened and reclosed
> - life-to-date payment register through April 30 for those claims
> - Data Processing's edit listing from the March batch. Six of our records kicked out. The file summaries for those six are at the back of the closing packet.
> - the blank CS-14 form
> - the coding guide, January revision
>
> Code every April closing from the summaries and take the dollars from the register. Fix the six March rejects and send them in the same batch. Then fill in the transmittal. The total has to tie to the register, which covers the March six as well.
>
> Send me one Excel file, the completed CS-14 with both tabs, named the way the guide says. Put yourself down as preparer and leave the approval line blank for me. No cover memo needed.
>
> Keith, Cheryl, James and Brian have all closed out their notes, so what's in the packet is final.
>
> Ruth
>
> Ruth Griffin  
> Manager, Claims  
> Three Forks Energy Corporation, Tulsa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CS-14\_coding\_guide\_rev\_2026-01.pdf](inputs/CS-14_coding_guide_rev_2026-01.pdf) · PDF, 13 KB
- [CS-14\_form\_blank.xlsx](inputs/CS-14_form_blank.xlsx) · Excel workbook, 11 KB
- [CS14-202603-A\_edit\_listing.txt](inputs/CS14-202603-A_edit_listing.txt) · text, 3 KB
- [closing\_summaries\_2026-04.pdf](inputs/closing_summaries_2026-04.pdf) · PDF, 23 KB
- [payment\_register\_LTD\_2026-04-30.csv](inputs/payment_register_LTD_2026-04-30.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CS14\_202604\_A.xlsx](output/CS14_202604_A.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ruth,
>
> The April CS-14 is done and ties to the register. I checked all 45 records against the guide's edits and found no errors. Both tabs are filled in, with Caleb Okafor as preparer and the approval line blank for you.
>
> | | |
> |---|---|
> | Records | 45 (38 N, 1 R, 6 C) |
> | Paid Loss | \$188,183.36 |
> | Paid Expense | \$20,796.65 |
> | Recovery | \$16,761.95 |
> | Net Incurred | \$192,218.06 |
> | Payment register total | \$192,218.06 (difference 0.00) |
>
> The 36 April files make 39 records because A26-0109 and G26-0206 have more than one claimant or coverage line.
>
> **March rejects:** All six are corrected. G26-0094 had a second error behind the one on the listing. The loss date was wrong, and the state was also coded OK for a Coffeyville, Kansas loss, so it would have kicked out again. I checked the other five in full and found nothing further.
>
> **Coding calls to look at before you sign:**
> - **G26-0356 (OzarkLink hit our main):** I coded Unit 20, Cause 201, because the gas came from our main. Disposition is 32, with OzarkLink Fiber named in Remarks. The alternative is Unit 90, if you read it as tied to no Company unit.
> - **E26-0622 (customer's elm limb on the service drop):** I coded Cause 111 rather than 901, because the limb fell on our line. Damage is 12, treating the mast and weatherhead as part of the house.
> - **E26-0160:** The \$385.00 to Redbud Electric is in Paid Loss, not Expense, because it repaired the claimant's panel.
> - **E26-0092:** The \$640.00 core-credit refund reduces Paid Loss. It is not shown as a recovery.
>
> None of these changes total Net Incurred. Changing a Cause code changes the hash total; the Transmittal recalculates if you edit the Detail tab. Net Incurred on each Detail row is a typed value, so re-enter it if you change a dollar amount.
>
> I dated the form 05/05/2026, the day of your request. Change it if you want the sign-off date instead.
>
> The file is `output/CS14_202604_A.xlsx`.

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

- **Nothing**. Every April closing and all six March rejects are included and coded in line with the guide. Each record's dollars match the payment register, the total ties exactly, and the approval line is blank for Ruth's sign-off.
- **Nothing** (counts). Every April closing and all six March rejects are in, coded in line with the guide. Each record's dollars match the payment register, the total ties to the cent, and only Ruth's approval line is blank.
- **Nothing**. All April closings and the six March corrections are coded correctly from the files. The total matches the payment register to the cent, and the form is complete except for the manager's signature, left blank as asked.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The batch is complete and ready for sign-off. All 45 records match the claim files, the coding guide and the payment register, the six rejected records are properly fixed, and the total ties to the cent. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 45 records are coded correctly, including the tricky ones, and every claim's dollars tie to the payment register to the cent. | All 45 records are coded correctly from the files, and the dollars tie to the payment register to the penny, claim by claim. | All 45 records are coded correctly under the guide, and every dollar ties to the payment register at \$192,218.06. |
| What holds it back | Net Incurred is typed in rather than calculated on each detail row, a minor point that does not affect the load. | The second error hidden in one March reject is noted only in a short remark, so the manager could miss it. | Close coding calls, such as assigning the third-party gas main hit to Gas Operations, are not flagged for the manager signing off. |
| Why this grade | Most people coding 45 claims by hand would miss something, such as a hidden second error in a rejected record. This batch catches them all, balances exactly, follows the guide and is ready to sign. | The form is ready to sign and load. It gets the tricky codes right, catches a second hidden error in a rejected record, and balances exactly. Most experienced people would miscode at least one or two records. | Every claim is coded by the rulebook, including the tricky ones. All six rejected records are properly fixed, one with a hidden second error, and totals match the register. Most professionals would miss at least one code. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 45 records match the claim files and coding rules, the dollars tie exactly to the payment register, and the six rejected records are fixed. The few judgement calls are sensible and flagged. It only awaits the manager's sign-off.
- **Nothing** (counts). All 45 records match the claim files and coding guide, every dollar ties to the payment register, and the six rejects are properly fixed. The few judgment calls are sensible and pointed out for the manager before signing.
- **Nothing**. All 45 records match the claim files and the coding guide, the dollars tie exactly to the payment register, and the six March rejects are properly fixed. The manager can review it and sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The form is complete and ready to sign. All 45 records match the closing summaries and coding guide, the total ties to the payment register at \$192,218.06, and all six March rejects are properly fixed, including a second error the listing did not show.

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
| What it does best | All 45 records are coded correctly and tie to the register, including a hidden second error on one March reject. | All 45 records are coded by the guide, and every dollar ties to the payment register claim by claim, including the six March corrections. | All 45 records are coded soundly from the files, and every claim's dollars tie to the payment register with no difference. |
| What holds it back | Net Incurred is typed on each row, so changing a dollar amount means re-entering it by hand. | Net Incurred is typed on each row rather than calculated, and arguable codes are explained only in the message, not in the file. | Net Incurred is typed rather than calculated on each row, and the fiber-cut claim's operating unit remains a debatable call. |
| Why this grade | The form is complete, balances to the penny and can be signed and loaded as is. It avoids the coding traps that usually catch people and briefly flags the few debatable calls for the manager. | Every claim is there, the money matches to the cent, and it caught a hidden second error in a rejected record. It also flags the few debatable codes for the manager. Most experienced examiners would miscode at least one record. | The form can be signed and loaded as it stands. It avoids the coding traps, catches a hidden second error in a rejected record, ties to the cent, and briefly flags the few debatable calls for the manager. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Claims coverage: all 36 April files and all 6 March rejects are in the Detail tab. That makes 45 records (38 N, 1 R, 6 C), with claimants and lines split correctly on A26-0109 and G26-0206.
- Dates: loss, report and close dates on all 45 records match the closing summaries.
- State and district: every record agrees with the place of loss and Table A, including 121 for Claremore and Broken Arrow and KS/160 for G26-0094.
- Dollars: I rebuilt Paid Loss, Paid Expense and Recovery from the register for every claimant and line. There were no differences, including the voided check on A26-0379, the core-credit refund on E26-0092 and the prior payment on E25-1845.
- Register total: the AMOUNT column sums to 192,218.06, which equals total Net Incurred.
- Codes: I read unit, line, cause, damage, contractor and disposition against each summary and the guide. All are supported, and the two debatable calls (G26-0356 and E26-0622) are disclosed in the message.
- Occurrence numbers: linked events use the lowest claim number, including the open files E26-0145 and G26-0264. The count of 37 is right.
- Edits E01 to E25: no record fails. All remarks are 40 characters or fewer.
- March rejects: each listed error is corrected, and the hidden state error on G26-0094 was also found and fixed.
- Transmittal: formulas traced and totals agree. Hash total is 10,802, there are 11 records with no paid loss, and the register difference is 0.00. The preparer is filled in and the approval line is blank.
- Form: file name, batch number, column headings, sort order and number formats match the guide and the blank form.
- Message: its figures and claims agree with the workbook and the source files.

Inspector 2:

- Completeness: all 36 April files (39 records after splitting A26-0109 and G26-0206) and all 6 March rejects are in Detail; 45 records, none missing or repeated.
- Dollars: rebuilt Paid Loss, Paid Expense, Recovery and Net Incurred for every record from the payment register. All 45 tie, and the total is 192,218.06.
- Payment classification: voided check, core-credit refund, salvage, joint-owner share, contractor shares, judgment costs, Medicare and provider payments all follow guide section 3.
- Dates: loss, report and close dates for all 45 records match the closing summaries, including the reclose date on E25-1845.
- State and District: each place of loss checked against Table A; all correct, including 121 for Claremore and Broken Arrow.
- Unit, Line, Cause, Damage, Contractor and Disposition: coded independently from the summaries. No wrong codes found; the Unit 20 choice on G26-0356 is defensible and is disclosed in the message.
- Occurrence numbers: the shared events (E26-0145, E26-0422, E26-0456, G26-0264) use the lowest claim number; 37 different occurrences confirmed.
- March rejects: each listed error is fixed, and the second error on G26-0094 (State OK to KS) was found and fixed. Remarks give the error number and field, within 40 characters.
- Guide edits E01 to E25: no record fails.
- Transmittal: counts, line totals, hash total 10802, 11 records with no paid loss and difference 0.00 all recomputed and correct; formulas cover the full Detail range.
- Form: file name, batch number, sort order, column layout, text formats, preparer name and blank approval line are as the guide and request require.
- Message: the figures and statements in it agree with the workbook and the source files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch CS14-202604-A, file CS14\_202604\_A.xlsx, has 45 records: 38 N (35 new closings; A26-0109 gives three records and G26-0206 two), 1 R (E25-1845), 6 C. One record per claimant and line.
   - The work **agrees**
2. Totals from the register: Paid Loss 188,183.36; Paid Expense 20,796.65; Recovery 16,761.95; Net Incurred 192,218.06, equal to the register sum of AMOUNT (difference 0.00).
   - The work **agrees**
3. By line (records / loss / expense / recovery / net): GLPD 30 / 89,610.40 / 6,918.50 / 14,451.95 / 82,076.95; GLBI 6 / 56,091.72 / 13,301.15 / 0.00 / 69,392.87; ALPD 7 / 31,513.24 / 577.00 / 2,310.00 / 29,780.24; ALBI 2 / 10,968.00 / 0.00 / 0.00 / 10,968.00.
   - The work **agrees**
4. Other controls: cause-code hash total 10802; 37 different occurrences; 11 records with no paid loss.
   - The work **agrees**
5. Shared occurrences use the lowest claim number on the event, open claims included: E26-0145 for E26-0160, -0172 and -0204; G26-0264 for G26-0323 and G26-0300; E26-0422 for E26-0462; E26-0456 for E26-0477.
   - The work **agrees**
6. March rejects: A26-0249 line ALPD; E26-0058 net 1,965.00; E26-0280 district 121; G26-0094 loss date 20260109 and also state KS; G26-0166 disposition 10; G26-0300 occurrence G26-0264. All action C, with error numbers in Remarks.
   - The work **agrees**
7. Money classification: E26-0092 motor shop refund of 640.00 reduces Paid Loss to 10,740.00 and is not a recovery; E25-2143 Paid Loss 2,107.00 includes costs in the judgment; E25-2503 Paid Loss 5,683.22 includes the Medicare repayment; A26-0379 void and reissue leave 2,284.60; E24-1368 expense 11,081.15.
   - The work **agrees**
8. Full coding key (claim-suffix line: district/unit/cause/damage/contractor/disposition): A25-2550-01 ALPD: 140/30/404/17/0000/10; A26-0109-01 ALBI: 110/20/403/50/0000/10; A26-0109-01 ALPD: 110/20/403/17/0000/10; A26-0109-02 ALBI: 110/20/403/52/0000/10; A26-0379-01 ALPD: 170/10/402/17/0000/10; A26-0532-01 ALPD: 121/60/407/17/0000/30; A26-0625-01 ALPD: 160/20/406/17/0000/11; A26-0671-01 ALPD: 110/90/408/29/0000/40; E24-1368-01 GLBI: 170/10/306/51/0000/20; E25-1666-01 GLPD: 121/90/901/10/0000/22; E25-1972-01 GLBI: 150/10/106/54/0000/40; E25-2143-01 GLPD: 180/10/304/20/0000/21; E25-2405-01 GLPD: 121/40/110/14/4107/10; E25-2503-01 GLBI: 130/90/305/50/0000/10; E26-0092-01 GLPD: 180/10/102/10/0000/10; E26-0160-01 GLPD: 121/10/101/10/0000/10; E26-0172-01 GLPD: 121/10/101/12/0000/10; E26-0204-01 GLPD: 121/10/101/18/0000/10; E26-0225-01 GLPD: 140/10/107/17/0000/10; E26-0329-01 GLPD: 110/60/108/10/4141/32; E26-0413-01 GLPD: 160/30/304/16/4135/10; E26-0422-01 GLPD: 110/10/103/11/0000/11; E26-0456-01 GLPD: 130/10/112/13/0000/10; E26-0462-01 GLPD: 110/10/103/18/0000/31; E26-0477-01 GLPD: 130/10/112/13/0000/10; E26-0509-01 GLPD: 140/60/304/16/0000/10; E26-0511-01 GLPD: 150/10/104/11/0000/31; E26-0540-01 GLPD: 121/10/105/11/0000/10; E26-0575-01 GLPD: 110/40/110/13/4107/32; E26-0622-01 GLPD: 140/10/111/12/0000/30; G24-0429-01 GLBI: 140/20/303/50/0000/41; G25-2287-01 GLPD: 110/20/301/15/4122/10; G26-0206-01 GLBI: 160/20/203/55/0000/10; G26-0206-02 GLBI: 160/20/203/55/0000/10; G26-0278-01 GLPD: 160/20/205/12/0000/10; G26-0323-01 GLPD: 170/20/206/10/0000/10; G26-0356-01 GLPD: 180/20/201/18/0000/32; G26-0517-01 GLPD: 130/20/302/14/0000/11; E25-1845-01 GLPD: 130/10/101/10/0000/10; A26-0249-01 ALPD: 110/10/401/17/0000/10; E26-0058-01 GLPD: 140/40/110/12/4107/10; E26-0280-01 GLPD: 121/10/101/10/0000/10; G26-0094-01 GLPD: 160/20/302/20/0000/11; G26-0166-01 GLPD: 130/20/301/15/0000/10; G26-0300-01 GLPD: 170/20/206/10/0000/10
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
