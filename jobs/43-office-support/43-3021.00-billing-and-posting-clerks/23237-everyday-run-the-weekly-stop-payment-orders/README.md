# Run the weekly stop-payment orders

[All jobs](../../../README.md) › [Office support](../../README.md) › [Billing and Posting Clerks](../README.md) › everyday assignment for O\*NET task 23237

> **O\*NET task:** Post stop-payment notices to prevent payment of protested checks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Process a week of stop-payment requests at a farm cooperative, producing the bank's stop file, an updated log, and a notice for store counters. |
|:---|:---|
| Employer (invented) | Bogue Phalia Growers Cooperative, Leland, MS |
| To hand over | Bank stop-payment file (CSV), updated stop payment log (Excel), and counter notice (PDF) |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **BOGUE PHALIA GROWERS COOPERATIVE, Leland, Mississippi**  
> **WORK ORDER FIN-20618**  
> **Opened:** Friday, February 20, 2026, 7:52 AM  
> **From:** Donna Hunt, Disbursements Manager  
> **Assigned to:** Posting Desk  
> **Due:** today. The bank's cutoff is 5:00 PM  
> **Subject:** Weekly stop-payment run, 2/20
>
> Good morning,
>
> It's stop-payment Friday, and thank you for taking this one. Amy is at the Shelby office helping Curtis close out the gin season, so the whole run is yours this week.
>
> The packet has 23 request forms, all approved. Two were phoned in to the bank on Tuesday and Wednesday, so those need their written confirmation in today's file. Two requests we held last week have come due as well, and the late August and early September stops are ready for their renewal look.
>
> Please send me back:
>
> 1. **The stop file for Levee Merchants Bank** (.csv), in the bank's layout and ready for Scott to upload.
> 2. **The stop payment log** (.xlsx), our same workbook brought up to date through today. Every request needs a line, including any you can't place. Say why in the notes and I'll call those folks myself.
> 3. **The counter notice** (PDF, letter size), ready to print and post at the stores, scale houses and gin offices. Last week's was Notice 2026-07. The old template went away with Amy's old computer, so lay out a fresh one. It only needs to be plain and easy for someone to check at a busy counter.
>
> The check register was run this morning, and the bank's paid list goes through close of business yesterday. FIN-114 has our rules, and the bank's guide covers the file.
>
> Leave the voids and reissues alone for now. Amy will do those Monday once the bank confirms.
>
> I know it's a stack. I appreciate you, and I'm at my desk all day.
>
> Donna
>
> **Attached:** Stop_Payment_Requests_wk_2026-02-20.pdf, Check_Register_2026-02-20.xlsx, LMB_Paid_Checks_0201-0219.csv, Stop_Payment_Log_FY26.xlsx, FIN-114_Stop_Payments.docx, LMB_Stop_File_Guide_v3.2.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Check\_Register\_2026-02-20.xlsx](inputs/Check_Register_2026-02-20.xlsx) · Excel workbook, 101 KB
- [FIN-114\_Stop\_Payments.docx](inputs/FIN-114_Stop_Payments.docx) · Word document, 39 KB
- [LMB\_Paid\_Checks\_0201-0219.csv](inputs/LMB_Paid_Checks_0201-0219.csv) · CSV table, 33 KB
- [LMB\_Stop\_File\_Guide\_v3.2.pdf](inputs/LMB_Stop_File_Guide_v3.2.pdf) · PDF, 6 KB
- [Stop\_Payment\_Log\_FY26.xlsx](inputs/Stop_Payment_Log_FY26.xlsx) · Excel workbook, 17 KB
- [Stop\_Payment\_Requests\_wk\_2026-02-20.pdf](inputs/Stop_Payment_Requests_wk_2026-02-20.pdf) · PDF, 27 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BPGC0417\_STOP\_20260220\_01.csv](output/BPGC0417_STOP_20260220_01.csv) · CSV table, 2 KB
- [Stop\_Payment\_Log\_FY26.xlsx](output/Stop_Payment_Log_FY26.xlsx) · Excel workbook, 21 KB
- [Stop\_Payment\_Notice\_2026-08.pdf](output/Stop_Payment_Notice_2026-08.pdf) · PDF, 46 KB

Stop\_Payment\_Notice\_2026-08.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Stop_Payment_Notice_2026-08.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Stop_Payment_Notice_2026-08.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Donna,
>
> The stop file, the updated log and Notice 2026-08 are ready. **Scott needs to upload the stop file before 5:00 today.** Please post the notice only after that, because it lists today's stops as in force.
>
> **Stop file:** 24 records totaling \$151,859.06, and it balances to its trailer record.
>
> | Type | Records | Fees |
> |---|---|---|
> | New stops | 17 | \$204 |
> | Phone confirmations (218117 Fratesi, 91219 Southfork) | 2 | already charged |
> | Renewals (215425, 215865, 90017, 90053, 440756) | 5 | \$60 |
>
> **Requests not placed, for your calls**
>
> | Request | Check | Payee | Why |
> |---|---|---|---|
> | 0081 (held last week) | 91130 | Merigold Fasteners, \$1,182.07 | Paid 2/17 |
> | 0085 | 60641 | K A Mabry, \$538.75 | Paid 2/11; his daughter says no check came |
> | 0096 | 442171 | Employee 12410, \$947.22 | Paid 2/12; he says it disappeared from the break room |
> | 0086 | 60466 | C V Cotten, \$296.31 | Homer has the check; void only |
> | 0088 | 91005 | Bluff City Motor Rewind, \$2,207.90 | Already stopped 1/30 under 0074 |
> | 0099 | E020861 | Planters Forklift, \$2,415.00 | ACH, so it can't go in this file |
> | 0098 | 218129 | Roundaway Farms, \$7,316.92 | Held; its tenth bank day is 2/24, so it goes in next Friday's run |
>
> - **Bluff City:** The register shows 91005 voided 2/2, but I can't find a replacement check. That may be why they keep calling.
> - **Planters Forklift:** I have not contacted Scott, so please pass this one to him today. It went out 2/10, and the usual five-banking-day window for a reversal has probably closed. You may need to ask the vendor for a refund.
>
> **Two forms corrected to the register**
> - **0090, Mound Lake:** The form said \$12,480.15, but the check is \$12,408.15.
> - **0094, J S Heathman:** The form said check 60587, which is N F Holcombe's and already paid. Hers is 60578, with the same date and amount.
>
> **Other log changes**
> - The other held request, 0080 (Buckshot, 218121), had not been paid, so it is in today's file.
> - 0095 covers two checks, so it has lines A and B.
> - 0015 (\$47.25) is now Expired.
> - 0017 and 0024 are under \$100, so I left them to lapse on 2/22 and 3/5. They are still on this notice.
> - Bank confirmation numbers are blank for Treasury to fill in.
>
> **Notice:** It lists all 89 stops in force, 19 of them marked NEW, on one sheet. Print it two-sided at actual size. The missing gin drafts show only as number ranges, so the notice doesn't give the reason.
>
> I left the voids and reissues for Amy.
>
> Files are in output/:
> - BPGC0417_STOP_20260220_01.csv
> - Stop_Payment_Log_FY26.xlsx
> - Stop_Payment_Notice_2026-08.pdf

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

- **Nothing**. The bank file balances and matches the check register, with paid, held and electronic items properly kept out. The log covers every request with reasons, and the counter notice lists every active stop on one clear sheet.
- **Nothing** (counts). The bank file balances and matches the check register. Every request is logged with the right outcome, the five due renewals are done, and the two-page counter notice lists all 89 stops in force, following the co-op's rules.
- **Nothing**. The bank file balances and follows the bank's layout. Every request is logged with the right outcome, the five renewals are correct, and the counter notice matches all 89 stops in force. It can be uploaded and posted today.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The bank file balances and follows the bank's layout, the log accounts for every request with clear reasons, and the counter notice lists all 89 stops in force on one sheet. Checked against the source files, nothing was found wrong; it is ready to use.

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
| What it does best | The bank file balances to the cent, and every wrong, paid, duplicate, held or electronic request was caught and handled by the co-op's own rules. | It catches every trap in the request stack, and the bank file balances and follows the bank's layout exactly. | Every stop, renewal and phone confirmation is correct, and checks that were already paid, duplicated, in hand or electronic were all kept out of the bank file. |
| What holds it back | No cover note summarises the exceptions, so Donna must pick the people she needs to call out of the log's notes column. | No short cover note pulls together the paid, held and electronic-payment items Donna must call about; she has to find them in the log. | No short cover note pulls together the requests that could not be placed, so Donna must pick her calls out of the log. |
| Why this grade | All 24 bank records match the source files and the totals balance. The log handles every trap correctly, and the two-sided notice is complete and easy to read. Most clerks would miss at least one of these details. | The bank file, log and notice agree and follow the rules. Wrong form details, already-paid checks, a duplicate and a too-early request were all handled correctly, where most clerks would slip at least once. | The bank file balances and follows the layout, wrong form details were caught and corrected, the log explains each unplaced request, and the two-sided notice is easy to read. Most clerks would slip somewhere in this stack. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The bank file balances and every stop matches the check register. Paid, duplicate and electronic items were kept out, the log follows the house rules, and the notice lists all 89 live stops on one readable sheet.
- **Nothing** (counts). The bank file balances and matches the check register. Every request is logged with the right outcome, renewals and dates follow the rules, and the notice is complete, clear and fits one sheet.
- **Nothing**. Every stop matches the check register, none has been paid, and the bank file balances. The log covers all requests with correct dates and fees, and the one-sheet counter notice lists every stop in force.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The bank file balances and follows the bank's layout, the log accounts for every request, and the counter notice lists all 89 stops on one readable sheet. Two errors on the request forms were caught and corrected, and no mistakes were found.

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
| What it does best | Every stop, renewal, hold and rejection is handled correctly, and the bank file balances and follows the bank's layout exactly. | Every trap in the packet is caught: wrong amount, transposed check number, paid, duplicate, held and electronic payments, and the bank file balances exactly. | Every request is placed, held or refused correctly, with the two wrong forms caught and corrected to the check register. |
| What holds it back | The notice is dense, with small rows on both sides, so it is somewhat tight to read at arm's length. | The notice is dense, especially the full back page, so checking it at arm's length at a busy counter takes some care. | The notice is dense, and the closing message packs in a lot of detail for a manager working to a deadline. |
| Why this grade | It caught the wrong amount, the wrong check number, the paid checks, the duplicate and the mail-wait hold. The file, log and notice agree, and the message gives the manager a clear call list. | The bank file, log and notice agree with each other and with the records and rules. Bad request forms were corrected or explained, and the manager gets a clear call list. Most clerks would miss something here. | The bank file, log and counter notice agree with each other and follow the rules. It caught paid checks, a duplicate, a wrong amount and a wrong check number that many clerks would miss. It is ready to use today. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all 23 forms and the 2 held requests against the register, paid list, log and FIN-114 myself: 17 new stops, 2 phone confirmations, 5 renewals and 7 not placed or still held. The submission matches.
- Stop file layout: 10 fields per D record, zero fill, accounts, issue dates, payee cleaning, reason codes, references and file name all follow guide v3.2.
- Stop file trailer recalculated: 24 records, \$151,859.06, check number total 3973467. It balances.
- Amounts and check numbers traced to the register: 218106 is \$12,408.15 and J S Heathman is 60578. Both form errors were corrected and noted in the log.
- Paid list checked: 91130 paid 2/17, 60641 paid 2/11, 442171 paid 2/12. No stop in the file is on a paid check, and none of the renewed checks has been paid.
- Ten-bank-day wait recounted with the 2/16 bank holiday: 218129 reaches day ten on 2/24, so Held is right. 218106, 218121 and the patronage checks mailed 1/30 are past the wait.
- Renewal window of 2/20 to 3/6 checked: the five stops of \$100 or more are renewed, to 8/28 and 9/5. The two under \$100 are left to lapse, and 0015 is set to Expired.
- Log compared cell by cell with the original: only the expected lines changed. Expiry dates, fees, written confirmation dates, A and B lines and cell formats are right.
- Notice matched to the log by code: all 89 stops in force appear once with the right date, payee and amount, and 19 are marked NEW. Payroll shows no amounts or employee numbers, and no reasons are given.
- Notice page images viewed: letter size, two pages, legible, no overlaps, and the counter instructions are complete.
- Message claims checked: fees of \$204 and \$60, 91005 voided 2/2 with no replacement check in the register, and the Planters ACH dated 2/10. All hold.

Inspector 2:

- Worked all 23 forms, the 2 held requests and the renewals from the inputs independently. My result was 17 new stops, 2 phone confirmations, 5 renewals and 7 not placed or held, which matches the submission.
- Stop file layout: every D record has 10 fields, with correct accounts, zero-filled numbers, amounts, dates, payee text, reason codes and references. It has no header row, quotation marks or blank lines.
- Stop file trailer recalculated: 24 records, \$151,859.06, check number total 3973467. All three balance.
- Every check in the stop file was compared with the bank's paid list, and none has been paid. Amounts, payees and dates agree with the register, or with the log for older renewals and the blank drafts.
- Form errors: 218106 is correctly \$12,408.15, not \$12,480.15. The Heathman check is correctly 60578, not 60587, which is Holcombe's and was paid 2/13.
- Paid checks 91130 (2/17), 60641 (2/11) and 442171 (2/12) were confirmed on the paid list and logged as not placed.
- Mail wait: with the 2/16 bank holiday, the tenth bank day for 218129 is 2/24, so Held is right. The other mailed reason 01 checks are past their wait.
- Renewals: the Active stops of \$100 or more expiring by 3/6 are exactly the five renewed. The new expirations of 8/28 and 9/5 and the \$24 fees are right.
- Phone orders: expirations of 8/17 and 8/18, written confirmation dates and \$30 fees are right.
- Log compared cell by cell with the original: only the expected lines changed, no lines were lost, and 0095 is split into A and B. 0015 is Expired, and the filter and date formats carry through.
- Notice compared with the log: all 89 Active stops are listed with correct dates, payees and amounts, and 19 are correctly marked NEW. Payroll shows only number and date, and no reasons are given.
- Notice page images: two letter-size pages, legible, with no overlaps or cut-off text. All the counter instructions are present.
- Message claims checked: fees of \$204 and \$60, 91005 voided 2/2 with no replacement check found in the register, and the E020861 payment date. All hold up.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Bank file BPGC0417\_STOP\_20260220\_01.csv has 24 D records: 17 action A (16 checks plus one range), 2 action C, 5 action R. Trailer reads T,24,151859.06,3973467 (A \$97,371.60, C \$34,817.40, R \$19,670.06).
   - The work **agrees**
2. New stops (A), using register amounts: GS 218153, 218106 (\$12,408.15, form said \$12,480.15), 218170 (\$48,212.36), 214958, 218121 (held request SPR-26-0080, due 2/18 and still unpaid); AP 91195, 91206, 91040; PR 442146, 442088; PT 60433, 60519, 60578 (form said 60587; payee and amount match 60578), 60734, 60735, 60702; GD range 3131-3150 at 0.00. All expire 08/20/2026, fee \$12 each.
   - The work **agrees**
3. Phone orders confirmed (C): GS 218117 \$15,877.40, PH-21588, expires 08/17/2026; AP 91219 \$18,940.00, PH-21604, expires 08/18/2026. Six months run from the call date. Fee stays \$30; Written Conf. Sent 02/20/2026.
   - The work **agrees**
4. Not placed: SPR-26-0085 check 60641 paid 02/11/2026; SPR-26-0096 check 442171 paid 02/12/2026; held SPR-26-0081 check 91130 paid 02/17/2026; SPR-26-0086 check 60466 in hand; SPR-26-0088 check 91005 duplicate of SPR-26-0074; SPR-26-0099 E020861 is ACH, to Scott Wagner.
   - The work **agrees**
5. SPR-26-0098 check 218129 is Held until 02/24/2026: mailed 2/9, tenth bank business day with Presidents Day 2/16 left out.
   - The work **agrees**
6. Renewals (expire by 3/6 and \$100 or more): SPR-26-0019, 0020, 0021 move from 02/28/2026 to 08/28/2026; SPR-26-0023, 0025 move from 03/05/2026 to 09/05/2026; fees to date become \$24. SPR-26-0017 (\$71.60) and 0024 (\$62.80) are left to lapse but stay Active; SPR-26-0015 (\$47.25, ran out 2/15) becomes Expired.
   - The work **agrees**
7. Updated log has 105 request lines (83 + 22 new, SPR-26-0095 split into -A and -B): 89 Active, 4 Recovered, 6 Not placed - paid, 2 Not placed - ACH, 1 duplicate, 1 in hand, 1 Held, 1 Expired. Fees To Date total \$1,416.00 (was \$1,152.00). Bank Conf. No. blank on new lines.
   - The work **agrees**
8. Counter notice is No. 2026-08, dated 02/20/2026, listing all 89 stops in force: GS 24, AP 40, PR 15, PT 8, GD 2 ranges. 17 are new in this file, or 19 counting the two phoned in this week. Payroll shows check number and issue date only, no reasons are given, and it fits one sheet front and back with the counter instructions and ext. 4410.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
