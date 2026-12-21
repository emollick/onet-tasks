# Verify a self-insured employer's annual loss run

[All jobs](../../../README.md) › [Office support](../../README.md) › [Statistical Assistants](../README.md) › everyday assignment for O\*NET task 9792

> **O\*NET task:** Check source data to verify completeness and accuracy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a workers' compensation loss run against control totals, last year's file, payments and the client's incident log, then prepare the exception workbook and query letter. |
|:---|:---|
| Employer (invented) | Coenties Actuarial Consulting, LLC, New York, NY |
| To hand over | Excel verification workbook and Word query letter |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-2026-0187**
>
> | | |
> |---|---|
> | **Firm** | Coenties Actuarial Consulting, LLC, New York, NY |
> | **Opened** | Monday, September 14, 2026 |
> | **Requested by** | Jennifer Warren, ACAS, Consulting Actuary (jwarren@coentiesactuarial.com) |
> | **Assigned to** | Austin Thompson, Statistical Assistant |
> | **Client** | Kessler-Dunne Building Services, Inc. (self-insured workers' compensation) |
> | **Due** | Wednesday, September 16, 2026, end of day |
> | **Subject** | Verification of loss data valued June 30, 2026 |
>
> **Description**
>
> Fort Hamilton Claim Services has sent the June 30, 2026 loss run for Kessler-Dunne. Please verify it for completeness and accuracy before I begin the annual reserve review.
>
> Please follow Office Procedure 4. The comparison sources are attached: the administrator's transmittal letter and disbursement register, last year's loss run as we used it, last year's query log, and the client's incident log, which Mr. West sent on September 2.
>
> **Please return**
>
> 1. The verification workbook (.xlsx), with the sheets listed in the procedure.
> 2. The query letter to Mr. Duane Roberts at Fort Hamilton (.docx), ready for my signature, dated September 17, 2026, with a copy to Mr. West. Kindly request answers and a corrected loss run by September 30.
>
> I shall rely on the workbook to decide which figures may be used while the queries are outstanding. The disposition and the effect on incurred should therefore be clear for each exception. Please do not correct the loss run itself.
>
> **Attachments**
>
> - KDB_WC_LossRun_2026-06-30.xlsx
> - KDB_WC_LossRun_2025-06-30_as_used.xlsx
> - FHCS_Transmittal_Letter_2026-09-08.pdf
> - FHCS_KDB_Disbursement_Register_FY2026.csv
> - KDB_Incident_Log_FY2026.xlsx
> - KDB_2025_Query_Log.xlsx
> - CAC_Procedure_4_Loss_Data_Verification.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAC\_Procedure\_4\_Loss\_Data\_Verification.docx](inputs/CAC_Procedure_4_Loss_Data_Verification.docx) · Word document, 38 KB
- [FHCS\_KDB\_Disbursement\_Register\_FY2026.csv](inputs/FHCS_KDB_Disbursement_Register_FY2026.csv) · CSV table, 63 KB
- [FHCS\_Transmittal\_Letter\_2026-09-08.pdf](inputs/FHCS_Transmittal_Letter_2026-09-08.pdf) · PDF, 6 KB
- [KDB\_2025\_Query\_Log.xlsx](inputs/KDB_2025_Query_Log.xlsx) · Excel workbook, 6 KB
- [KDB\_Incident\_Log\_FY2026.xlsx](inputs/KDB_Incident_Log_FY2026.xlsx) · Excel workbook, 9 KB
- [KDB\_WC\_LossRun\_2025-06-30\_as\_used.xlsx](inputs/KDB_WC_LossRun_2025-06-30_as_used.xlsx) · Excel workbook, 41 KB
- [KDB\_WC\_LossRun\_2026-06-30.xlsx](inputs/KDB_WC_LossRun_2026-06-30.xlsx) · Excel workbook, 47 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FHCS\_Query\_Letter\_2026-09-17.docx](output/FHCS_Query_Letter_2026-09-17.docx) · Word document, 41 KB
- [KDB\_WC\_Verification\_2026-06-30.xlsx](output/KDB_WC_Verification_2026-06-30.xlsx) · Excel workbook, 99 KB

FHCS\_Query\_Letter\_2026-09-17.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FHCS_Query_Letter_2026-09-17.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FHCS_Query_Letter_2026-09-17.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've prepared the verification workbook and the query letter to Mr. Roberts, which is ready for your signature. The loss run is not yet fit to use as it stands. There are 27 queries, 13 items cleared from documents on file, and 3 points for your attention. I did not change the loss run.
>
> **Tie-out:** The loss run is below the control totals by 1 claim and \$103,370.28 of incurred. Three claims explain all of it:
>
> | Claim | Problem | Correction to incurred |
> |---|---|---|
> | KD-24-0033 | Open claim missing from the loss run | +\$140,870.28 |
> | KD-21-0016 | Recovery not deducted | −\$22,500.00 |
> | KD-23-0042 | Outstanding total does not match its parts | −\$15,000.00 |
>
> **Interim figures:** Section 5 of the Tie-Out sheet gives these by accident year, for your decision.
>
> | | Claims | Total incurred |
> |---|---|---|
> | Loss run | 404 | \$7,311,961.79 |
> | Interim | 405 | \$7,414,836.60 |
> | If every proposed value is confirmed | 403 | \$7,380,844.60 |
>
> The interim column uses corrections supported by documents on file. Where Fort Hamilton changed older data without explanation, it keeps last year's value; this affects KD-22-0037, KD-23-0010 and KD-21-0040.
>
> **Do not rely on incurred for these until Fort Hamilton answers:**
> - **KD-20-0026:** incurred is exactly \$500,000.00, so the reserve appears to have been cut to the retention. Use it only where losses are limited to the retention.
> - **KD-25-0014:** it is open and still being paid, but has no reserve.
> - **KD-25-0028:** it appears to include \$3,377.50 paid after June 30. I reduced paid but left incurred as reported.
> - **Incident FY26-041:** the client sent it to Fort Hamilton on February 9, but there is no claim on the loss run.
>
> **Please also note:**
> - The control totals repeat several of the loss run's errors, so agreement with them does not prove a figure. The letter asks for revised totals as well.
> - KD-17-0001 was to be deleted and KD-21-0001 recoded after last year's queries. Neither was done, so both are asked again.
> - KD-26-0020 has a \$93,750 medical reserve 25 days after the accident. I found no data error, so I did not query it.
> - KD-26-0025 may belong to another client. Mr. West is copied on the letter, so please check that you are comfortable with item 11.
>
> I counted new claims of \$25,000 or more as movements. The letter uses only the street names on file, so please add full addresses if you need them.
>
> Files are in output/:
> - KDB_WC_Verification_2026-06-30.xlsx
> - FHCS_Query_Letter_2026-09-17.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The totals reconcile, and my own checks of the claim data turned up no error the work had missed. Each problem says which figure to use meanwhile, and the letter matches the workbook and is ready to sign.
- **Nothing** (counts). I re-ran the main comparisons and every error I found in the claims data was already listed, with correct amounts. The workbook says which figures can be used meanwhile, and the letter is ready to sign.
- **Nothing**. My own re-check of the claim records found the same errors the work reports. The totals agree, each problem says which figure to use meanwhile, and the letter matches the workbook and is ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook explains every difference to the cent, catches all the faulty claims, and shows which figures can be used meanwhile. The query letter matches it item by item and is ready to sign. Checking against the source files turned up no mistakes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every discrepancy is found, proved to the cent, and given a clear instruction on which figure the actuary may use in the meantime. | Every difference is traced to a claim and proved to zero, and each exception says which figure may be used while the query is open. | It finds every data fault, proves each difference to the cent, and tells the actuary which figure to use for each claim meanwhile. |
| What holds it back | The workbook is dense, with the interim figures placed well down the first sheet and no short summary at the front. | The exceptions sheet is dense and prints in very small type, so the key decisions take some effort to pick out. | The Exceptions sheet is dense, with 43 wordy rows that print very small, so the main items take some effort to pick out. |
| Why this grade | It catches the missing claim, hidden reserve cap, duplicates and wrong dates, reconciles all totals, clears already answered items, and supplies a letter ready to sign. Most experienced assistants would miss or muddle a few of these. | It finds the missing claim, misdated claims and wrong totals, clears items already answered, and adds interim figures by year. The letter is ready to sign. Most experienced assistants would miss some of these. | My own checks of the loss run turned up no fault it had missed. Totals reconcile exactly, cleared items are not asked again, and the letter is ready to sign. Interim figures by year go beyond what most would supply. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The checks are complete, the totals reconcile to the cent, and the letter is ready to sign. The mismatched wording on one \$12,052 claim is harmless: both places say its June 30 reserve is still unknown.
- **Nothing** (counts). The checks I reran on the source files matched its findings, and the letter is ready to sign. The message and workbook word one \$12,052 claim differently, but both say its June 30 reserve is still unknown.
- **Nothing**. The checks found the real errors, the totals reconcile, and the letter is ready to sign. The mixed wording on one \$12,052 claim is harmless, because the workbook already says its June 30 reserve is unknown.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. For claim KD-25-0028, the covering message says not to rely on the \$12,052.25 total cost until the administrator answers, but the workbook says to use it as reported. Both should call it provisional, because the June 30 reserve is unknown. *(reasoning or advice)*

The verdict: The workbook and letter are accurate and complete: every difference is traced to a claim, and the queries are clear and ready to sign. The one flaw is conflicting advice on whether one small claim's total may be used meanwhile.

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
| What it does best | It explains every difference to the cent by claim and says which figures the actuary can use while the queries are outstanding. | It explains every difference to the cent by claim and says which figure to use for each exception while answers are pending. | It explains every difference to the cent, by claim, and tells the actuary which figures are usable while the queries are outstanding. |
| What holds it back | For one small claim, KD-25-0028, the message says not to rely on the total cost while the workbook says to use it as reported. | The message and the workbook give different advice on whether to use the reported total cost for claim KD-25-0028. | For claim KD-25-0028 the message says not to rely on incurred, while the workbook says to use it as reported. |
| Why this grade | It finds the missing claim, the arithmetic errors and the subtler problems, and avoids re-asking settled questions. The letter is ready to sign. The only confirmed slip is inconsistent wording on one small claim. | All five required sheets reconcile exactly, subtle data errors were caught, last year's settled questions were not asked again, and the letter is ready to sign. The only slip is one inconsistent caution on a small claim. | It finds the errors, including ones the administrator's own totals hide, proves the totals, and supplies a letter ready to sign. The one inconsistency is minor. Most experienced assistants would miss something or leave interim figures less clear. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Summed the loss run by accident year and compared it with the control totals: all counts and amounts on Tie-Out agree. The differences are exactly KD-24-0033, KD-21-0016 and KD-23-0042.
- Rebuilt the claim count from 347 to 404: the added, dropped, renumbered, merged and year-changed claims all agree.
- Rebuilt prior plus register against the loss run for all 408 claims and 4 pay types: no mismatches with the Payment Roll-Forward. The same 14 claims differ.
- Matched the 63 logged incidents to the loss run on employee and date, in both directions: 52 matched, 9 first aid, 1 sent late, 1 with no claim. All as stated.
- Ran my own consistency tests (sums, status and closed date, reserves, dates, pay type against MO/LT, duplicates, codes, fixed fields, number gaps): every anomaly found is already listed as an exception.
- Recalculated the interim and if-confirmed figures (405 claims and 7,414,836.60; 403 claims and 7,380,844.60): both correct.
- Recalculated movements of \$25,000 or more: the 6 prior claims and 11 new claims listed are complete, and the proof to 574,417.25 holds.
- Checked the 27 letter items against the sources and the Exceptions references: amounts, dates and numbering agree, no employee ID numbers are used, and the date, copy line and September 30 deadline are right.
- Viewed all four letter pages and a sample of the workbook pages: no cut-off or overlapping text.
- Compared the message with the workbook: they agree except on whether KD-25-0028 incurred may be used.

Inspector 2:

- Recomputed loss run counts, open/closed, paid, recoveries, outstanding and incurred by accident year and compared them with the PDF control totals: every Tie-Out figure agrees, and KD-24-0033, KD-21-0016 and KD-23-0042 explain the whole difference of 1 claim and \$103,370.28.
- Rebuilt prior file + register = expected for all 408 claim numbers by pay type and recoveries: no mismatch with the Payment Roll-Forward; the same 14 claims differ, the total is -83,090.22, and the bridge to the ledger total of 6,099,816.63 holds.
- Rebuilt the count roll-forward from 347 to 404: the added, dropped, renumbered, merged and year-changed claims all agree.
- Matched all 63 client incidents to claims on employee, date, location and report date: 52 matched, 9 first aid, 1 sent late, 1 with no claim (FY26-041), as stated.
- Ran my own internal consistency tests (sums, dates, status, reserves on closed claims, MO with indemnity, code lists, duplicates, number gaps, report lag, payments after closing) and a fixed-field comparison with the prior file: no exception needing a query was missed.
- Checked last year's 10 queries against the current data: the follow-up table is right, and only the two answers not carried out are asked again.
- Checked the Movements sheet against my own list of changes of \$25,000 or more: the same 6 prior claims and 11 new claims, with correct amounts and proof to 574,417.25.
- Recalculated the workbook in LibreOffice: no cached value differs. Interim total 7,414,836.60 and if-confirmed total 7,380,844.60 both hold.
- Checked the 27 letter items against the source files for amounts, dates, claim numbers and check number: all agree. Reference numbers match the workbook, no employee ID numbers appear, and the date, deadline, signature block and copy to Mr. West are as requested.
- Checked the message's counts and figures against the workbook and inputs: they agree.
- Viewed all letter and workbook page images: no overlapping or missing content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tie-out: loss run has 404 claims, paid 6,010,196.35, recoveries 42,300.00, O/S 1,321,565.44, incurred 7,311,961.79; ledger control totals are 405 claims, 6,099,816.63, 42,300.00, 1,357,815.44, 7,415,332.07. Net incurred difference -103,370.28 is fully explained: AY2021 +22,500.00 (KD-21-0016 recovery not deducted), AY2023 +15,000.00 (KD-23-0042 Total O/S 69,250 vs components 54,250), AY2024 -140,870.28 (KD-24-0033 omitted: 1 open claim, paid 89,620.28, O/S 51,250.00). All other years tie.
   - The work **agrees**
2. Count roll-forward: 347 prior - 4 not found + 61 not previously listed = 404. Not found: KD-22-0008 (renumbered KD-22-0050, cleared by letter), KD-23-0034 (merged into KD-23-0033, cleared by letter), KD-24-0033 and KD-22-0037 (unexplained, query). Of the 61: 1 renumbered, 52 supported by the FY2026 incident log, 4 genuine late reports of earlier accidents (KD-23-0049, KD-24-0053, KD-25-0022, KD-25-0029), and 4 to query (KD-17-0001, KD-24-0020, KD-25-0052, KD-26-0025).
   - The work **agrees**
3. Payment roll-forward: prior paid 5,080,844.54 + register 1,012,442.03 = 6,093,286.57 expected vs 6,010,196.35 current, difference -83,090.22 = KD-24-0033 -89,620.28, KD-17-0001 +4,905.20, KD-25-0028 +3,377.50, KD-22-0037 -2,259.73, KD-23-0010 -2,150.00, KD-26-0025 +1,942.00, KD-24-0020 +715.09; KD-24-0015 +8,640.00 and KD-24-0051 -8,640.00 offset (check 48979 posted to the transposed claim number), KD-23-0032 med -3,215/exp +3,215 nets to zero, KD-23-0033/0034 merger 1,860.00 nets to zero. Recoveries roll exactly: 17,800 + 24,500 = 42,300.
   - The work **agrees**
4. Incident log: 63 incidents, 9 first aid only and 54 sent to FHCS. FY26-041 (injury 2/4/2026, sent 2/9/2026) has no claim on the loss run: query. FY26-063 was sent 7/2/2026, after the valuation date: cleared by timing. KD-26-0025 is not on the log, has a 7-digit employee ID and a location code (HB2) not in the code list: probably another client's claim, incurred 4,942.00. KD-25-0052 duplicates KD-25-0045 (one incident, FY26-028), incurred 4,500.00.
   - The work **agrees**
5. Date errors: KD-26-0007 accident 11/02/2025 should be 02/11/2026 per log (AY 2025 to 2026, incurred 22,546.28); KD-21-0040 accident date changed from 12/30/2021 to 1/3/2022 (moves 20,737.21 from AY2021 to AY2022); KD-25-0038 accident 10/21/2025 is after report date 10/15/2025, log shows 10/13/2025; KD-25-0028 closed 7/8/2026, after valuation, with 3,377.50 paid beyond the register.
   - The work **agrees**
6. Reserve and status: closed with reserves KD-22-0019 1,200, KD-23-0009 20,850, KD-25-0009 2,500 (total 24,550); open with no reserve KD-25-0014; KD-20-0026 incurred is exactly 500,000.00, down from 523,283.89, so it appears capped at the retention although the letter says amounts are unlimited; KD-25-0018 open with closed date 4/15/2026 and later payments; KD-26-0016 closed with no date; KD-23-0049 body part blank. Coded MO with indemnity paid: KD-25-0035 (6,478.40), KD-25-0047 (1,331.40), KD-21-0001 (1,953.87).
   - The work **agrees**
7. Last year's log: KD-17-0001 (4,905.20) was to be deleted and KD-21-0001 was to be changed to LT, neither was done, so both are queried again. Cleared, not to be queried: KD-20-0001 open at zero, KD-19-0004 negative expense (640.00), KD-20-0028/0036 same-day accidents. KD-23-0029 paid decrease of 4,310.00 is cleared by the voided check 46902 in the register.
   - The work **agrees**
8. Movements of \$25,000 or more: KD-19-0024 +45,169.36 (reopened), KD-24-0015 +43,941.83 (8,640.00 of it is the misposting), KD-23-0042 +34,902.83 (15,000.00 of it is the footing error), KD-23-0014 +26,489.15 (reopened), KD-25-0006 -32,075.49. The dropped KD-24-0033 (152,361.57 last year) and the renumbered KD-22-0008/0050 should not be mistaken for real movements.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
