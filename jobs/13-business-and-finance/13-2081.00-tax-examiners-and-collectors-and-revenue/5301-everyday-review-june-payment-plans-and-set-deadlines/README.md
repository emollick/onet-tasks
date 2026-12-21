# Review June payment plans and set deadlines

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Tax Examiners and Collectors, and Revenue Agents](../README.md) › everyday assignment for O\*NET task 5301

> **O\*NET task:** Impose payment deadlines on delinquent taxpayers and monitor payments to ensure that deadlines are met.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check every open tax payment plan on one collector's desk against payments received, decide each plan's status, and set new payment deadlines for those that fell behind. |
|:---|:---|
| Employer (invented) | Three Creeks Municipal Tax Agency, Columbus, OH |
| To hand over | Excel workbook (Review, Deadlines set and Summary tabs) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams: Desk 4 payment plans**  
> Monday, June 15, 2026
>
> **Natalie Watson** 8:42 AM  
> morning! so with Lars out on leave the June payment plan review for Desk 4 is yours this month, thank you thank you
>
> **Natalie Watson** 8:43 AM  
> cut-off was Friday 6/12, letters go out Thursday 6/18. Every open plan gets looked at: who's paid, who missed, who met their May cure date and who didn't, and what deadline each one gets now
>
> **Natalie Watson** 8:47 AM  
> putting it all in the folder:
> - Lars's May review (start from his numbers, they tied out)
> - the plan register
> - payments 5/16 to 6/12
> - case notes for the same dates
> - Procedure 6.4, which has all the rules on grace, cures, defaults etc
>
> **Natalie Watson** 8:48 AM  
> oh and what I need back is one Excel workbook, June version of the May one. same three tabs, same columns please, I paste them into the director's report and I'm lazy 😅
>
> **Evelyn Ruiz** 8:55 AM  
> hi! I load letters straight off the Deadlines set tab, so dates and amounts need to be final on there. no need to write the letters, we've got the templates
>
> **Natalie Watson** 8:57 AM  
> yes, what Evelyn said. also read the case notes before you start marking people, there's a couple of things in there that aren't in the register or the payment file yet
>
> **Natalie Watson** 8:58 AM  
> if there's one I need to decide on before Thursday just say so in the Comment column and I'll see it. call it Desk4_PPA_Review_June2026.xlsx. ok running to the 9:00, you're the best

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Desk4\_Case\_Notes\_0516-0612.pdf](inputs/Desk4_Case_Notes_0516-0612.pdf) · PDF, 5 KB
- [Desk4\_PPA\_Review\_May2026.xlsx](inputs/Desk4_PPA_Review_May2026.xlsx) · Excel workbook, 19 KB
- [Desk4\_Payments\_0516-0612.csv](inputs/Desk4_Payments_0516-0612.csv) · CSV table, 6 KB
- [PPA\_Register\_Desk4.xlsx](inputs/PPA_Register_Desk4.xlsx) · Excel workbook, 13 KB
- [Procedure\_6-4\_Payment\_Plan\_Monitoring.pdf](inputs/Procedure_6-4_Payment_Plan_Monitoring.pdf) · PDF, 61 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Desk4\_PPA\_Review\_June2026.xlsx](output/Desk4_PPA_Review_June2026.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Natalie, the June review is done, with the same three tabs and columns as May. All 58 open plans are covered. I ran May's figures through the same rules first and they matched Lars's, and June's balances and receipts tie to his May figures and the payment file.
>
> **I need your decision before Thursday on Hilltop Auto Glass (PPA-25-0267).** The full May cure of \$1,090.00 came in 6/9, but the deadline was 6/5, and the 6/5 postmark doesn't count. Procedure 6.4 makes that a default, so a demand for \$3,255.10 is prepared, but you can reinstate.
> - **If you reinstate:** change the Review row to status C, Late Y, next installment 6/22 for \$545.00. Then delete its row from Deadlines set.
>
> | Status | Plans |
> |---|---|
> | Current | 34 |
> | Cure | 7 |
> | Default | 8 (6 new demands, 2 already running) |
> | To Legal | 1 (Southfield Diesel) |
> | Paid in full | 4 |
> | Bankruptcy hold | 2 |
> | Waiting on down payment | 1 |
> | Not activated | 1 (Fontaine) |
>
> **May cures:** Trujillo, Okafor and Brightline met theirs. Vance paid only half and Pettigrew paid nothing, so both get demands. Hilltop was late, as above.
>
> **Evelyn:** there are 13 letters on Deadlines set.
> - The 7 cure letters total \$3,355.00 and are due 7/6, because 7/3 is the holiday.
> - The 6 demands total \$17,364.58 and are due 7/20.
> - All are final except Hilltop. Please hold that one until Natalie decides. I put a reminder in the line under that tab's title.
>
> **From the case notes, not in the register or posted yet:**
> - **Hutchins:** filed Chapter 13 on 5/27, so the plan is on hold and gets no letter.
> - **Rinehart Drywall:** \$520.00 was posted to Dale Rinehart's plan by mistake. I counted it on the company's plan, so it shouldn't be counted again when the correction posts 6/16.
> - **Yarbrough:** I used your new due day, the 15th. The register still shows the 1st.
>
> **Also worth knowing:**
> - **Ferris Road:** they say a check for both missed installments was mailed 6/11. It wasn't in by the cut-off, so the cure letter still goes.
> - **Gahanna Pike and Bostic:** each had a payment with no agreement number, which I matched by account number.
> - **"Prepared by":** I left this blank on the Review tab for you to fill in.
>
> The workbook is `output/Desk4_PPA_Review_June2026.xlsx`.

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

- **Nothing**. Every plan is covered, payments match the records, and the statuses, deadlines and letter amounts follow the rules. The one case needing the supervisor's decision is clearly flagged, with both outcomes spelled out.
- **Nothing** (counts). Payments, balances and totals match the source files, and statuses, deadlines and letter amounts follow the agency's rules. The case notes are reflected, and the one late payment needing the supervisor's decision is clearly flagged.
- **Nothing**. Statuses, balances, deadlines and letter amounts agree with the payments, case notes and written rules. The layout matches May's, and the one case needing the supervisor's decision is clearly flagged with both outcomes spelled out.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook gets all 58 payment plans right: statuses, balances, deadlines and letter amounts match the records and the written procedure. It keeps May's layout and clearly flags the one case the supervisor must decide before letters go out. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every plan's status, deadline and amount follows the procedure, including the tricky holiday dates, bounced checks, misposted payment and three-installment cure. | Every status, deadline and letter amount I checked follows the procedure, including the bounced checks, the misposted payment, the late cure and the holiday shifts. | Every plan's status, deadline and amount follows the procedure, including traps such as misposted money, bounced checks, holiday date shifts and the late cure. |
| What holds it back | The one decision Natalie must make sits mid-list in a long comment, and the "Prepared by" line is left blank. | The one supervisor decision sits mid-list without highlighting, and its undecided demand letter is already on the tab letters are loaded from. | The "Prepared by" line is blank, and the undecided Hilltop demand sits among the final letters with only a header note to hold it. |
| Why this grade | All 58 plans are handled under the rules, and the 13 letters have correct dates and amounts ready to load. The single supervisor decision is flagged. Most experienced staff would slip on at least one trap here. | All 58 plans are reviewed, payments tie to the file, and the 13 letters are ready to load. It avoids traps that would catch many experienced examiners and flags the one case the supervisor must decide. | I checked the tricky accounts against the rules, payments and case notes and all held up. It keeps May's layout, letters can be loaded directly, and the one supervisor decision is clearly flagged. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every plan's payments, missed installments, status and deadline checked out against the payment records and rules. The letter list is ready to load, and the one late payer needing the supervisor's decision is clearly flagged.
- **Nothing** (counts). I recalculated all 58 plans from the register, payments, case notes and rules. Balances, missed payments, deadlines and letter amounts all matched. The one case needing the supervisor's decision is clearly flagged, as she asked.
- **Nothing**. I recalculated all 58 plans against the payments, register and rules, and the amounts and deadlines agree. The case-note exceptions are handled correctly. The one late payer is clearly flagged for the supervisor's own decision.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 58 payment plans carry the right status, balance and deadline, and the 13 new letters have correct dates and amounts. The case notes are applied properly, the one supervisor decision is clearly flagged, and no mistakes were found.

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
| What it does best | Every plan's status, deadline and amount follows the procedure, including the holiday shifts, returned checks, misposted payment and changed due day. | Every plan's status, deadline and amount follows the procedure, including the awkward bounced, misposted, unnumbered and late payments. | Every plan's status, deadline and amount follows the procedure, including the holiday shifts, misposted payment, bounced checks and late cure that trip people up. |
| What holds it back | The Hilltop demand sits among the final letters with only a subtitle note to hold it, so it could be loaded by mistake. | The undecided Hilltop demand sits in the letter-loading tab, held back only by a note under the title. | The "Prepared by" line is blank, and the disputed Hilltop demand sits among the loadable letters with only a header note to hold it. |
| Why this grade | All 58 plans are handled correctly, including several easy-to-miss exceptions. The letters tab is ready to load, and the one decision the supervisor must make is clearly flagged. Most professionals would slip somewhere in this many rules. | All 58 plans are handled correctly, letter dates and amounts are ready to load, and the one decision the supervisor must make is clearly flagged. Most experienced people would slip on at least one of the many exceptions. | All 58 plans are handled correctly in the same layout as May, letters are ready to load, and the one supervisor decision is clearly flagged. Most experienced staff would slip on at least one of the traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 58 plans in code from the register, May balances, payment file, case notes and Procedure 6.4. Every status, amount received, paid to date, balance, past due and missed count matched.
- Plan population: Corrigan, Warrick and Ballard were correctly dropped, and the four plans signed since the May cut-off were added. All account numbers, names and agreement totals match the register.
- Deadlines: 6/18 + 15 days = 7/3, a holiday, so 7/6. 6/18 + 30 days = 7/18, a Saturday, so 7/20. The existing 6/22 demands were kept. All correct.
- Cure amounts: all 7 match every unpaid installment due by 7/6, including Copper Kettle's three installments (975.00) and Grubb's partial (320.00). They total 3,355.00.
- Demand amounts: the 6 new demands equal the full balances and total 17,364.58. The Alum Creek running demand was correctly updated to 5,577.33.
- 12-month cure rule: Szymanski (5/22/25) correctly gets a new cure. Ramsey (11/20/25) and Eastmoor (1/22/26) correctly go to demand.
- Late flags: recomputed for every C and K row. Y for Parsons, Okafor, Lindqvist and Munoz, and N for the rest, as submitted.
- Case notes: the Rinehart misposting, Yarbrough due-day change, Hutchins bankruptcy, Tran duplicate, Hilltop late cure and Fontaine non-activation were all handled as the procedure requires.
- Payments with no agreement number (Gahanna Pike, Bostic) were matched by account. Estimated tax and withholding payments were correctly left out.
- Kessler's 2.50 shortage was treated as paid and added to the next installment (190.00), as the procedure says.
- Recalculated the workbook: Summary formulas cover all rows. 58 plans, balance 131,199.86, received 13,377.65, with no errors.
- Compared layout with the May workbook: same three tabs, columns and data types. Page images are readable with no clipped comments.
- Checked the message's counts, totals and case facts against the workbook and inputs. They agree.

Inspector 2:

- Rebuilt all 58 open plans in code from the register, May balances, payment file and case notes: received, paid to date, balance, past due and installments missed match on every row.
- Coverage: the 4 agreements closed in May dropped off, the 4 signed since were added, and no open plan is missing or duplicated.
- Applied the Procedure 6.4 status table to every plan: all statuses agree (34 C, 7 K, 8 D, 1 R, 4 P, 2 H, 1 W, 1 N).
- Deadlines: cure is 6/18 + 15 days = 7/3 holiday, so 7/6; demand is 6/18 + 30 days = Sat 7/18, so 7/20. Both correct.
- Cure amounts: all 7 match, including Copper Kettle at three installments because 7/5 moves to 7/6, and Grubb's partial payment; total \$3,355.00.
- Demand amounts: all 6 new demands equal the full balance; total \$17,364.58. Alum Creek's running demand is correctly reduced to \$5,577.33.
- 12-month test: Szymanski's 5/22/25 letter is outside it, so cure; Ramsey and Eastmoor are inside it, so demand. Correct.
- Late flags checked against grace dates: Y for Parsons, Okafor, Lindqvist and Munoz and N for the rest. Correct.
- Case-note items handled correctly: Hutchins hold, Rinehart \$520.00 misposting, Yarbrough due day, Tran duplicate, Hilltop late cure, Ferris Road check in mail.
- Payments marked for 2026 estimates or withholding were left out, and the two payments with no agreement number were matched to the right account.
- Kessler's \$2.50 shortage was treated as paid and added to the next installment (\$190.00), as the procedure says.
- Summary formulas cover the full row ranges; recalculated values match the stored ones and the message's counts and totals.
- Ran May's data through the same rules: statuses, missed installments and cure amounts match Lars's review, as the message says.
- Tabs, column headers, number formats and file name match the May workbook and the request; rendered pages show no cut-off text.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 58 open plans are there, and every figure recomputes from the register, payment file and case notes: balances, missed instalments, late flags, cure/demand amounts and moved deadlines. The one open decision (Hilltop) is plainly flagged for Natalie.
- **GPT-6.1 Terra (OpenAI): nothing**. The review covers the open plans, carries the required deadlines and flags Hilltop for the supervisor’s decision before mailing.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 58 agreements belong in the June review: 57 in May, less 3 closed in May (2 P, 1 R), plus 4 signed since 5/15. Status counts: C 34, K 7, D 8, R 1, P 4, H 2, W 1, N 1. Total balance 131,199.86; net received on plans since the May cut-off 13,377.65.
   - The work **agrees**
2. Seven new cure letters dated 6/18/26, all due Monday 7/6/26 (15 days lands on 7/3, an observed holiday), total 3,355.00: Szymanski 314.00; Grubb 320.00 (110.00 rest of May plus 210.00); Ferris Road Tile 936.00; Holcomb 266.00; Whitlatch 368.00; Copper Kettle 975.00 (5/5 returned, 6/5 and 7/6); Adeyemi 176.00.
   - The work **agrees**
3. Six new demand letters dated 6/18/26, all due Monday 7/20/26 (30 days lands on Saturday 7/18), total 17,364.58: Ramsey 1,330.75 and Eastmoor Barber Supply 3,174.40 (second miss within 12 months); Hilltop Auto Glass 3,255.10, Vance 3,053.78 and Pettigrew 1,122.35 (May cure not met by 6/5); Norwich Street Fitness 5,428.20 (returned May check plus June 1, two missed).
   - The work **agrees**
4. May cures due 6/5: Okafor, Brightline and Trujillo met them and return to C. Brightline counts because its money was received 6/5 though posted 6/8. Hilltop's full 1,090.00 arrived 6/9, so it is D with a comment asking the supervisor to decide on reinstatement.
   - The work **agrees**
5. Earlier demands: Dunmore (1,621.50) and Alum Creek Tree Service (5,577.33 after a 500.00 payment) stay D with the existing 6/22/26 deadline and are not on the Deadlines set tab. Castellano and Nakamura-Bell paid in full (P). Southfield Diesel (10,121.14) passed its 5/26 deadline and goes to R. Pruitt and Singh also finish as P.
   - The work **agrees**
6. Case notes change four results: Hutchins is H (Chapter 13 filed 5/27); Yarbrough stays C with next due 6/15 because his due day moved from the 1st to the 15th; Rinehart Drywall stays C because 520.00 posted to Dale Rinehart's plan belongs to it; Dale Rinehart's balance is 1,917.55 without that 520.00.
   - The work **agrees**
7. New agreements: Zeller and Scarlet Oak are C (down payments on time); Fontaine is N (down payment due 6/1 not received); Isaacs is W with 180.00 due Monday 6/22/26 (6/19 is a holiday). Larkspur moves from W to C.
   - The work **agrees**
8. Late = Y for Okafor, Parsons Ave Laundry, Lindqvist and Munoz only. Kessler paid 185.00 of 187.50, within the 5.00 tolerance, so stays C with 190.00 due 6/25/26.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
