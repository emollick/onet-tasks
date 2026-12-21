# Verify the Q2 dividend distribution instructions

[All jobs](../../../README.md) › [Office support](../../README.md) › [Brokerage Clerks](../README.md) › everyday assignment for O\*NET task 8153

> **O\*NET task:** Verify ownership and transaction information and dividend distribution instructions to ensure conformance with governmental regulations, using stock records and reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a milling company's draft dividend file against transfer agent records and return a corrected file, an exception schedule and a share reconciliation. |
|:---|:---|
| Employer (invented) | Kaw Point National Bank, Securities Transfer Division, Kansas City, MO |
| To hand over | Excel workbook: verified instruction file, exception schedule and share reconciliation |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **10 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patricia Morris, Corporate Secretary, Osage Prairie Milling Company, Marshall, Missouri  
> **To:** Dakota Bennett, Securities Transfer Division, dakota.bennett@kawpointnational.com  
> **Date:** Thursday, May 21, 2026  
> **Subject:** Osage Prairie Milling, issue 4417: verification of Q2 dividend instructions
>
> Dear Dakota Bennett:
>
> Our Board has declared a dividend payable June 5, 2026 to holders of record on May 15, 2026. A certified copy of the resolution is attached, together with the draft distribution instructions prepared by our Controller, Dana Rogers. Ms. Rogers carried the file forward from the February dividend and entered the changes she had heard about from holders.
>
> Before we release any payment, please verify the draft against the records your division keeps for us: the certificate ledger, the transfer journal, the shareholder master and the holder forms you have received. We need to be certain that each holder of record is correctly stated, that the withholding rate on each line is one the tax regulations support, and that each payment instruction is properly authorized.
>
> Kindly return one Excel workbook containing:
>
> 1. The verified instruction file, complete for every holder of record, in the same column layout as the draft so that we may load it directly.
> 2. A schedule of exceptions listing each line you changed, added, removed or placed on hold, with the draft entry, the verified entry, the record relied upon and the rule that applies. Where we need something from a holder to clear the item, please say what.
> 3. A share reconciliation from the draft total to the shares outstanding in the resolution.
>
> Please do not calculate the dividend or tax amounts. Our accounting department will do so from your verified file.
>
> We would be grateful to have the workbook by Thursday, May 28, so that checks and deposits can be prepared in time.
>
> Respectfully,
>
> Patricia Morris  
> Corporate Secretary  
> Osage Prairie Milling Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Board\_Resolution\_Dividend\_2026-04-28.pdf](inputs/Board_Resolution_Dividend_2026-04-28.pdf) · PDF, 3 KB
- [Certificate\_Ledger\_4417\_run052026.csv](inputs/Certificate_Ledger_4417_run052026.csv) · CSV table, 25 KB
- [Holder\_Forms\_Images\_0304-0371.pdf](inputs/Holder_Forms_Images_0304-0371.pdf) · PDF, 30 KB
- [OPM\_Dividend\_Instructions\_2026Q2\_DRAFT.xlsx](inputs/OPM_Dividend_Instructions_2026Q2_DRAFT.xlsx) · Excel workbook, 23 KB
- [STP\_4.12\_Dividend\_PrePayment\_Review.docx](inputs/STP_4.12_Dividend_PrePayment_Review.docx) · Word document, 38 KB
- [Shareholder\_Master\_4417\_run052026.xlsx](inputs/Shareholder_Master_4417_run052026.xlsx) · Excel workbook, 27 KB
- [Transfer\_Journal\_4417\_run052026.pdf](inputs/Transfer_Journal_4417_run052026.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OPM\_Dividend\_Instructions\_2026Q2\_VERIFIED.xlsx](output/OPM_Dividend_Instructions_2026Q2_VERIFIED.xlsx) · Excel workbook, 40 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Morris:
>
> The verified workbook is ready. The file now carries 150 holders of record and 1,184,250 shares, which agrees with the Board resolution and with our certificate ledger at close of business May 15. The draft had 147 lines and 1,184,750 shares.
>
> **What changed**
> - I removed 4 lines, added 7 and changed 36. The other 107 draft lines stand, including one existing hold, Floyd Kinderknecht. Each of these items is on the Exceptions tab.
> - The 500-share difference is the net of two errors. The 1,500 shares repurchased from Harold Brandmeyer were still included, and 1,000 bought by Corinne Ballard were missing. Eight other transfers had shares on the wrong holder without affecting the total.
>
> **Please do not release these five lines (10,350 shares)**
> - **Returned mail:** Floyd Kinderknecht, Lester Yoakum and Beatrix Solberg
> - **Notice of death:** Everett Mossbarger
> - **Adverse claim:** Colleen Vanlandingham
>
> Dwight Fenstermaker, held in the draft, can now be paid at his new address.
>
> **Payment changes I did not accept**
> - **Roscoe Denham:** his payment to a lender has no medallion guarantee, so he is paid by check.
> - **The Stubblefields:** only one joint owner signed the bank change, so the old account stands.
> - **Vivian Haverkamp:** her form arrived after the record date, so direct deposit starts with the next dividend.
>
> **Forms that would lower withholding if received before payment**
> - **Signed W-9:** Eagleton, Mikulski, Raskin, Pruitt, Fratelli, Zumwalt, and the Hollenbeck estate (with its tax number)
> - **W-8BEN with line 9 completed:** Charbonneau and Whitcombe
>
> Rodney Kilpatrick's new W-9 is not enough after a second IRS notice; he needs Social Security Administration validation. Loretta Vandiver struck the backup withholding certification on hers, so 24% applies.
>
> **Three points to note**
> 1. Hollis Pennington's new bank account comes from our master record dated February 24. The signed form was not among the images I reviewed, so I suggest it be pulled before his deposit goes out.
> 2. If the February dividend used the rates in this draft, some holders may have been under- or over-withheld. Your accounting department should check Raskin, Eagleton, Kilpatrick, Charbonneau, Mikulski, Wesseling, Montano, Lassiter and the Zion Church fund.
> 3. The file reflects our records through May 20. It does not include OFAC screening, which another department handles, and I calculated no dividend or tax amounts.
>
> The first tab keeps the draft's column layout. Lines are renumbered, changed entries are shaded, and Remarks gives the exception number. I also added control totals to the reconciliation tab for checking the load.
>
> Respectfully,
>
> Dakota Bennett  
> Securities Transfer Division  
> Kaw Point National Bank
>
> Attachment: output/OPM_Dividend_Instructions_2026Q2_VERIFIED.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rebuilding the list from the bank's records gave the same 150 holders, share counts, tax rates, payment details and holds. Shares total 1,184,250, matching the board resolution. Every change is explained, and the layout matches the draft.
- **Nothing** (counts). Every holder, share count, tax rate, hold and payment instruction agrees with the bank's records and forms. The total matches the 1,184,250 shares outstanding, changes are explained, and the draft's column layout is kept.
- **Nothing**. Every holder, share count, tax rate and payment instruction checked agrees with the bank's records and rules. The total matches the board's 1,184,250 shares, each change is explained, and the file keeps the draft's column layout.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook can be relied on: all 150 shareholders, their share counts, tax rates, payment details and holds match the bank's records, and the total ties to the Board's 1,184,250 shares. Every change is explained with its source. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | Every holder, share count, tax rate and payment instruction agrees with the bank's records, and each change cites its record and rule. | Every one of the 150 holder lines agrees with the ledger, master and holder forms, including the late, rejected and unsigned items that are easily missed. | Every holder, share count, hold, withholding rate and payment instruction agrees with the bank's records, and shares tie exactly to 1,184,250. |
| What holds it back | The exceptions schedule is dense, repeating long rule wording across many rows, so the few items needing holder action are not pulled together. | The exceptions schedule is dense and repeats long rule text, with no short summary of which holders need contacting before payment. | The exceptions schedule is dense, repeating long rule citations and listing 48 items without putting the most urgent holder follow-ups first. |
| Why this grade | I rechecked all 150 holders against the ledger, master and forms and found no errors. It catches the subtle traps, ties exactly to 1,184,250 shares, and says what each holder must supply. Most clerks would miss something. | I rechecked shares, tax rates, bank details and holds against the bank's records and found no errors. The total ties exactly to 1,184,250 shares, and every change is explained. Most clerks would miss at least one trap. | I rechecked all 150 lines against the ledger and holder records and found no errors. It catches the subtle traps most clerks would partly miss, explains each change, and can be loaded directly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every holder, share count, tax rate, hold and payment instruction agrees with the bank's records, and the total matches the Board resolution. The incomplete list of February withholding checks is unrequested side advice and does not affect this dividend.
- **Nothing** (the middle answer). All 150 holders, shares, tax rates, holds and bank details match the bank's records, and the total agrees with the Board's figure. The message's incomplete February recheck list was an unrequested extra and doesn't affect this payment.
- **Nothing**. Every holder, share count, tax rate, hold and bank instruction agrees with the bank's records, and shares total 1,184,250. The only gap is three names missing from an unrequested side note about February's dividend.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Check the three holders' tax form dates in the bank's records, then add MacAulay, Vandiver and Pruitt to the message's list of February withholdings to recheck.
- **10 minutes** (counts). Check every holder's tax form status as of the February payment, then add MacAulay, Vandiver and Pruitt to the message's recheck list, with a short reason for each.
- **12 minutes**. Check February tax form status for all holders against the shareholder records, then add MacAulay, Vandiver and Pruitt to the message's recheck list, with a short reason for each.

### Confirmed mistakes

Mistakes that matter:

1. The message names nine holders whose February tax withholding should be rechecked, but omits Bruce MacAulay, whose foreign tax form had lapsed by then. Loretta Vandiver and Wendell Pruitt, with no valid tax form on file, also belong on the list. *(missing)*

The verdict: The payment file is accurate and ready to load: holders, shares, tax rates, bank details and holds all match the bank's records. The one fault is in the covering message, whose list of February withholdings to recheck leaves out three holders.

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
| What it does best | Every holder, share count, withholding rate and payment instruction in the load file agrees with the bank's records and procedure, with each change sourced. | All 150 holders' shares, withholding rates and payment instructions agree with the ledger, master and forms, with every change explained by record and rule. | Every holder, share count, tax rate and payment instruction in the verified file agrees with the transfer records and ties to 1,184,250 shares. |
| What holds it back | The message's side list of holders to recheck for February withholding leaves out MacAulay, Vandiver and Pruitt. | The volunteered list of February withholding to recheck leaves out MacAulay, Vandiver and Pruitt, so accounting could miss past under-withholding. | The message's list of holders whose February withholding should be rechecked omits MacAulay, Vandiver and Pruitt. |
| Why this grade | I checked all 150 lines against the ledger, master and forms and found no errors. Every trap was caught and explained. The only slip is an incomplete list in an extra note about February's dividend, outside the request. | I recomputed the file against the bank's records and found no wrong line; shares tie exactly to the resolution and the traps were caught. The one flaw sits in an extra note about February, not the requested workbook. | The payment file can be loaded as it stands: I rechecked it against the ledger and holder records and found no wrong line. The only real slip is an incomplete side list about February, which nobody asked for. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt record-date holdings from the certificate ledger: 150 holders, 1,184,250 shares, 65,750 treasury. All 150 submitted lines match on account, shares and registration.
- Traced every transfer journal item, including those posted on or after the record date, the rejected gift and the pending sale. All are treated correctly.
- Compared address, TIN, pay method, ABA and bank account on every line with the master and the imaged forms. Every difference is supported by a good-order form.
- Ran the check digit on every ABA number in the file. All pass, and the draft's 101916244 for Trujillo fails, as the schedule says.
- Worked out withholding rate and tax form for every line from W-9, W-8BEN expiry, treaty, B and C notice, exempt code and awaiting-TIN rules. All agree.
- Viewed all 15 imaged forms. The missing signatures, struck item 2, blank line 9, empty medallion box and received dates are as the schedule describes.
- Tested holds: 5 lines, 10,350 shares, all supported by RPO, DEC or ADV flags. The Fenstermaker release is supported by his address change received 05/06/26.
- Compared draft with submission field by field: 4 removed, 7 added, 36 changed, 1 hold confirmed, 106 others unchanged. All changes are on the Exceptions tab and shaded.
- Checked certificate numbers, share counts, dates, draft and verified line numbers and Exc. cross-references on the Exceptions tab. All are correct.
- Recalculated the reconciliation and control totals: 1,184,750 less 500 equals 1,184,250, and all proof differences are zero. The 265 and 263 position counts are confirmed.
- Compared column layout and data types with the draft. They are the same, so the file can be loaded as asked.
- Checked the statements and counts in the cover message against the workbook and inputs. They are supported.

Inspector 2:

- Rebuilt record-date holdings from the certificate ledger: 150 accounts, 1,184,250 shares, 65,750 in treasury. All 150 submitted share counts and registrations match.
- Compared every address, TIN, pay method, ABA number and bank account with the shareholder master. The only differences are those supported by imaged forms. All ABA check digits pass.
- Worked out the withholding rate and tax form for every line from the master codes, imaged forms, STP 4.12, W-8BEN expiry and the B/C notices. All 150 lines are right.
- Looked at all 15 imaged forms. Vandiver item 2 struck, Pruitt unsigned, Stubblefield joint signature missing, Denham medallion box empty and Whitcombe line 9 blank are all handled correctly.
- Checked the holds. The five HOLD lines (10,350 shares) and the Fenstermaker release are correct.
- Compared the draft with the verified file cell by cell. 4 removed, 7 added and 36 changed, each with an exception item. Shading matches the changes exactly.
- Traced every certificate and book-entry number and every draft/verified line number on the Exceptions tab. All agree with the ledger and files.
- Checked the reconciliation formulas and control totals. Net adjustment is -500, all differences are zero, and the 265 open positions are confirmed.
- Viewed rendered pages of the Exceptions and Share Reconciliation tabs. No cut-off or unreadable text found.
- Checked the message's counts and lists against the files. They agree, except for the February look-back list.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The workbook provides the verified holder instructions, documented exceptions and a share reconciliation; the holdings and control totals agree with the supplied records.
- **Muse Ember (Meta): nothing**. Workbook is complete and usable as stands: same layout as draft, 150 holders totalling 1,184,250 shares tying to resolution and ledger, with every change in the exceptions schedule citing record, rule and holder action needed, and no dividend amounts calculated.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Holders of record 05/15/2026: 150 accounts holding 1,184,250 shares, excluding 65,750 treasury. From the certificate ledger: issued on or before 05/15 and not cancelled on or before 05/15. Ties to the resolution. The draft has 147 lines and 1,184,750 shares.
   - The work **agrees**
2. Accounts removed (4; 15,100 sh): Gansevoort 1,850; Dubrowski IRA 2,000; Pfannenstiel JT TEN 5,250; Keasling Estate 6,000. Accounts added (7; 16,900 sh): Huddleston 2,250 (sale posted 05/19, after record date); Paul Keasling 3,000; Whitcombe 3,000; Pfannenstiel Family Trust 5,250; Overholt UTMA 500; Dubrowski 2,000; Fratelli 900.
   - The work **agrees**
3. Share changes on retained lines (net -2,300): Eberhart 2,900 to 2,000; Amsden 6,350 to 4,100; Brandmeyer 4,600 to 3,100 (repurchase to treasury); K Nygaard 2,150 to 950 and L Nygaard 1,500 to 2,700 (transfer T-26-014 rejected, no guarantee); S Overholt 3,900 to 3,400; Weatherby 8,800 to 10,650; Ballard 1,800 to 2,800. Reconciliation: 1,184,750 - 15,100 + 16,900 - 2,300 = 1,184,250. The net -500 is Ballard +1,000 (one-sided entry) and Brandmeyer -1,500.
   - The work **agrees**
4. U.S. withholding corrected to 24%: Raskin (no W-9), Pruitt (W-9 unsigned), Vandiver (item 2 struck), Eagleton (first B notice unanswered), Kilpatrick (second B notice; a W-9 alone does not cure, needs SSA/IRS validation), Hollenbeck Estate (TIN applied for, 60 days passed), Mikulski (draft used the old 28%); new holder Fratelli also 24%. Corrected to 0%: Stoltzfus and Fairbairn (valid W-9s in hand), Zion Church Endowment (exempt code 1, Tax Form NONE).
   - The work **agrees**
5. Foreign withholding corrected: Charbonneau 15% to 30% (W-8BEN signed 08/22/2022 expired 12/31/2025); Wesseling 30% to 15%; Montano 15% to 10%; Lassiter 15%/1042-S to 0%/1099-DIV (U.S. person, W-9 on file). New holder Whitcombe 30% (W-8BEN line 9 blank). MacAulay stays at 15% on the new W-8BEN received 05/12; Thornbury-Hale stays at 15%, form valid through 12/31/2026.
   - The work **agrees**
6. Payment instructions corrected: Trujillo ABA 101916244 to 101912644 (fails check digit); Brightwell CHK to ACH 286573416/6307; Haverkamp back to CHK (form received 05/18, after cutoff); Denham back to CHK (third-party payee, no medallion guarantee); Stubblefield back to ACH 101915735/7499 (one joint owner did not sign); Pennington bank account 5520 to 6747. Quigley's ACH is confirmed, no change.
   - The work **agrees**
7. HOLD lines (5 accounts, 10,350 sh): Yoakum and Solberg (returned mail), Mossbarger (death notice), Vanlandingham (court order/adverse claim), Kinderknecht (already held in draft). Fenstermaker is released to PAY at 508 Cedar Ln, Liberty, MO. Rountree address updated to 1940 Eastwood St Apt 12. Lindqvist is retitled Lindqvist-Moore. Cartwright TIN last four 4718 to 4781.
   - The work **agrees**
8. In all, 47 lines differ from the draft: 36 changed, 7 added, 4 removed. Verified file by rate: 131 at 0%, 1 at 10%, 5 at 15%, 10 at 24%, 3 at 30%; 90 CHK and 60 ACH.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
