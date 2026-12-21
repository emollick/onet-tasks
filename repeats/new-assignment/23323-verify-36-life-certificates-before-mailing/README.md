# Verify 36 life certificates before mailing

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 23323 of [Insurance Claims and Policy Processing Clerks](../../../jobs/43-office-support/43-9041.00-insurance-claims-and-policy-processing/README.md)

> **O\*NET task:** Review and verify data, such as age, name, address, and principal sum and value of property, on insurance applications and policies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/43-office-support/43-9041.00-insurance-claims-and-policy-processing/23323-everyday-verify-thirty-accident-insurance/README.md).

| What was asked | Check 36 newly printed life insurance certificates against applications, amendments, underwriting approvals and the rate book, then complete the verification log and correction request. |
|:---|:---|
| Employer (invented) | Northern Hearth Life, a fraternal benefit society, Milwaukee, WI |
| To hand over | Excel workbook (verification log and correction request) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7.5) |
| Left for a person after the AI | **1 minute**, so 99.8% of a person's time is saved (three judges: nothing, 1 minute, 1 minute) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

The AI's covering note answers one of the graders' complaints entirely, but they did not see the note. It is marked below, and the grades stayed as they were. [Why](../../../grader-tests/covering-notes.md)

## The request

> **From:** Grace Thomas, New Business Operations <grace.thomas@northernhearthlife.com>  
> **To:** Issue Verification  
> **Date:** Thursday, February 19, 2026, 8:12 AM  
> **Subject:** Fwd: Cycle 2026-08, 36 certificates waiting on you
>
> Good morning!
>
> Charlotte's note is below. Could you take the pre-mail check on cycle 2026-08, please? Imaging was down when these came in, so the whole cycle was keyed by hand from the paper applications. I'd like all 36 data pages checked line by line this time, not sampled: names, birth dates and issue ages, addresses, owners, beneficiaries, face amounts and accidental death principal sums, and the premiums.
>
> Everything is in the folder: the applications, the signed amendments, the underwriting approvals, the data pages as printed, the rate book, and NB-14 if you want it beside you.
>
> What I need back is the verification log, filled in and saved as an Excel file (.xlsx), with both tabs done:
>
> - **Verification Log:** every certificate marked, with the correct age and premiums, a disposition and the counts at the top.
> - **Correction Request:** every line that changes on the pages to be reprinted. Charlotte's team types straight from this tab, so please write each entry just as it should print.
>
> If anything has to be held, put the question in Notes and I'll get it to the agent myself.
>
> Thank you so much for picking this up. I know it's a lot of pages, and I feel much better knowing it's you looking at them.
>
> Grace
>
> ---------- Forwarded message ----------  
> **From:** Charlotte Lopez, Certificate Print & Mail <charlotte.lopez@northernhearthlife.com>  
> **To:** Grace Thomas  
> **Date:** Wednesday, February 18, 2026, 4:26 PM  
> **Subject:** Cycle 2026-08, 36 certificates waiting on you
>
> Hi Grace,
>
> Cycle 2026-08 is printed, certificates 6204417 through 6204452. They're boxed at my desk until your team clears them. The mailroom pickup is Monday morning, so if I have the log by end of day Friday, we can reprint what needs it and send everything else out together.
>
> Thanks, and stay warm!
>
> Charlotte

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_underwriting\_approvals\_cycle\_2026-08.csv](inputs/01_underwriting_approvals_cycle_2026-08.csv) · CSV table, 6 KB
- [02\_applications\_cycle\_2026-08.pdf](inputs/02_applications_cycle_2026-08.pdf) · PDF, 358 KB
- [03\_certificate\_data\_pages\_cycle\_2026-08.pdf](inputs/03_certificate_data_pages_cycle_2026-08.pdf) · PDF, 173 KB
- [04\_signed\_amendments\_cycle\_2026-08.pdf](inputs/04_signed_amendments_cycle_2026-08.pdf) · PDF, 105 KB
- [05\_rate\_book\_2021.xlsx](inputs/05_rate_book_2021.xlsx) · Excel workbook, 23 KB
- [06\_NB-14\_data\_page\_verification.docx](inputs/06_NB-14_data_page_verification.docx) · Word document, 39 KB
- [07\_issue\_verification\_log\_cycle\_2026-08.xlsx](inputs/07_issue_verification_log_cycle_2026-08.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [07\_issue\_verification\_log\_cycle\_2026-08.xlsx](output/07_issue_verification_log_cycle_2026-08.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> **Subject:** RE: Cycle 2026-08, 36 certificates waiting on you
>
> Hi Grace,
>
> The log is finished, with both tabs filled in. All 36 data pages were checked line by line, and every premium was recalculated from the rate book.
>
> **Results:** 23 release, 12 correct and reprint, 1 hold.
>
> **Hold: 6204431, Harold Fitch (agent Timothy Crawford)**
> - **Question for the agent:** Is Mr. Fitch's birth date 09/02/1964 or 09/02/1963? The application says 1964, but the driver license underwriting recorded says 1963. The application also gives his age as 62, which fits 1963.
> - **If 1964:** the page is right as printed.
> - **If 1963:** the issue age becomes 62 and the quarterly premium goes from \$401.70 to \$417.53. The other lines that would change are in Notes.
> - Please have Charlotte keep this one out of Monday's pickup until it's answered.
>
> **Reprints (36 line changes on the Correction Request tab)**
>
> | Certificate | Insured | What was wrong |
> |---|---|---|
> | 6204417 | Kowalczyk | First name should be Kathryn, as insured and owner |
> | 6204419 | Vang | Birth date has day and month reversed; age and premiums change |
> | 6204421 | Fuentes | Birth date only; age and premiums are right |
> | 6204423 | Stroik | Approved save-age date not used; age, premiums and dates change |
> | 6204427 | Ortega | Face amount should be \$150,000, not \$250,000 |
> | 6204429 | Oestreich | Amended class not used; monthly premium rises from \$102.46 to \$130.03 |
> | 6204433 | Schmitz | Owner is the grandmother, Patricia Jean Schmitz, at her own address |
> | 6204435 | Petrovic | Accidental death principal sum should be \$50,000, as amended |
> | 6204438 | Zastrow | Waiver of Premium Rider left off; monthly premium rises from \$297.68 to \$315.19 |
> | 6204439 | Escobedo | Premium mode should be quarterly |
> | 6204442 | Maddox | Street should be N 68th, not S |
> | 6204445 | Whitfield | Apt 4 missing; primary beneficiary shares should be 60/40, not 50/50 |
>
> **For Charlotte**
> - Where a benefit line has more than one change, each value is on its own row inside the cell, matched to the labels in the Line column.
> - The address block at the top of the page isn't listed separately, per NB-14. It also changes on 6204417, 6204433, 6204442 and 6204445.
>
> **For you**
> - "Checked by" and "Date checked" are blank for you to complete.
> - For Stroik and Ortega, I marked the Riders column X because a date or premium on the rider line changes. The riders themselves are right.
>
> The file is output/07_issue_verification_log_cycle_2026-08.xlsx.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked all 36 certificates against the applications, approvals and rates. Every error was caught, every figure is right, and the one hold is clearly explained. The blank checker's name and date would not change what gets reprinted or mailed.
- **1 minute** (counts). I rechecked all 36 certificates against the records: ages, premiums, the 12 corrections and the one hold are right, and the print team can type from it. Only the sign-off is missing.
  - Enter the name of the person who checked the batch and the date in the two empty boxes at the top of the log. (1 minute)
- **1 minute**. I rechecked all 36 certificates against the records; the ages, premiums, decisions and corrections are right, and the one hold is properly explained. Only the checker's name and date are missing from this sign-off record.
  - Type the name of the person who checked the batch and the date into the two empty boxes at the top of the log. (1 minute)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "Checked by" and "Date checked" boxes at the top of the log are blank, and nothing says they are left for someone to sign. A filled-in log should show who checked the batch and when, or flag the boxes as open. *(missing)* **The covering note does say this**, but the graders did not see it.

The verdict: All 36 certificates are checked correctly: the 12 reprints, the one hold and every age, premium and correction match the records, and the print team can type straight from it. The only gap is that the checker's name and date are blank.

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
| What it does best | All 36 ages, premiums and dispositions are right, and every knock-on line is listed exactly as it should reprint. | It catches every keying error across 36 certificates and carries each one through to all the ages, premiums and dates it changes. | It catches every wrong data page and carries each error through to all the ages, premiums and dates that change with it. |
| What holds it back | The "Checked by" and "Date checked" boxes are blank, with no note that they await a signature. | The "Checked by" and "Date checked" boxes are left blank, with no note that someone still has to sign. | The "Checked by" and "Date checked" boxes are blank, with nothing saying they are waiting for a signature. |
| Why this grade | I recalculated all 36 ages and premiums and every one matched. All twelve misprinted pages were caught with their follow-on changes, and the one real conflict was held with a clear question. Most clerks would miss something. | All 12 faulty pages and the one unclear birth date were found, and the corrections can be typed straight in. Most clerks would miss a knock-on line or two. Only the sign-off boxes are empty. | All 36 certificates are marked correctly, the reprint entries can be typed as written, and the one conflicting birth date is held with a clear question. Most clerks would miss something in this many hand-checked pages. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated issue age, base, rider, total and modal premiums for all 36 certificates from the rate book: every age and premium in the log matches
- Recalculated all payable-to dates and compared them with the data pages: only the lines logged as wrong differ
- Compared the names, birth dates, sex, class, owners, addresses, plan, face, riders, mode and beneficiaries on all 36 pages with applications, approvals and amendments: the same 12 errors and 1 hold, nothing missed
- Checked save-age cases 6204423 and 6204424: ages, dates and dispositions are right
- Checked the Fitch hold (6204431): the application says 1964 and the license 1963; the figures for both birth dates, the agent and the Q marks are right
- Checked all 36 Correction Request rows: the 'Printed as' text matches the data pages and the 'Should read' values are right; no changed line is missing and the held certificate is left off
- Checked the count formulas: 23 release, 12 correct and reprint, 1 hold, total 36
- Compared prefilled columns with the template and agents with the applications: unchanged and correct
- Rendered both tabs: notes and entries can be read
- Checked the header fields: Checked by and Date checked are blank

Inspector 2:

- Recalculated issue age, base and rider premiums, fee, annual total, modal premium and payable-to dates for all 36 certificates from the rate book: all 36 ages and both premium columns in the log match.
- Compared all 36 data pages with the applications, amendments and approvals (name, birth date, sex, class, owner, address, plan, face, riders, mode, beneficiaries, chapter): the 12 certificates marked Correct and reprint and the 1 Hold are the only ones with discrepancies.
- Checked application birth dates and names against the identity documents: only Fitch (6204431) conflicts, and it is on Hold as NB-14 requires.
- Recomputed the Fitch alternative for 1963: age 62, \$1,524.60, 02/18/2064, \$1,590.60 and \$417.53 all match the note.
- Checked all 36 Correction Request rows for printed value, corrected value, line number and source: all agree with the data pages and the records, and no changing line is missing.
- Checked OK/X/Q marks against the lines that change: consistent with NB-14 section 6.
- Checked the count formulas: 23 Release, 12 Correct and reprint, 1 Hold, total 36, all correct.
- Rendered both tabs: notes and multi-line entries are readable and not cut off.
- Checked the header fields on the log: Checked by and Date checked are empty.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Counts: 23 Release, 12 Correct and reprint, 1 Hold, 36 total. Reprints are 6204417, 6204419, 6204421, 6204423, 6204427, 6204429, 6204433, 6204435, 6204438, 6204439, 6204442 and 6204445. The Correction Request has 36 changed lines if benefit lines are one row each.
   - The work **agrees**
2. Identity, owner, address and beneficiary errors with no premium effect: 6204417 name should be Kathryn, not Katherine, on lines 1 and 6; 6204421 birth date should be 03/22/1990, not 03/12/1990 (age stays 36); 6204433 owner should be Patricia Jean Schmitz, 452 N MONTGOMERY ST, PORT WASHINGTON WI 53074, not Daniel Schmitz in Grafton; 6204442 address should be 2471 N 68TH ST, not S; 6204445 address is missing APT 4 and primary shares should be 60%/40%, not 50%/50%.
   - The work **agrees**
3. 6204419 Vang: birth date should be 07/11/1983, not 11/07/1983. Age nearest birthday is 43, not 42; base premium \$284.00, total annual \$405.00 (printed \$387.00), monthly \$35.44 (printed \$33.86).
   - The work **agrees**
4. 6204423 Stroik: approved save-age date 01/28/2026 was not used (printed 02/18/2026). Issue age 54, not 55; base \$3,342.00, annual \$3,504.00 (printed \$3,642.00), semiannual \$1,804.56 (printed \$1,875.63). Payable-to dates become 01/28/2072 (base) and 01/28/2042 (accidental death rider).
   - The work **agrees**
5. Amount and class errors: 6204427 Ortega face should be \$150,000, not \$250,000, so base \$270.00, waiver \$9.45, annual \$345.45, monthly \$30.23 (printed \$42.45). 6204429 Oestreich class should be Standard Non-Tobacco under the signed amendment, so base \$1,210.00, annual \$1,486.00, monthly \$130.03 (printed \$102.46).
   - The work **agrees**
6. Rider and mode errors: 6204435 Petrovic accidental death principal sum should be \$50,000 under the amendment, not \$100,000, so rider \$48.00, annual \$1,552.00, quarterly \$407.40 (printed \$420.00). 6204438 Zastrow waiver of premium rider was left off; add \$200.16 payable to 02/18/2042, annual \$3,602.16, monthly \$315.19 (printed \$297.68). 6204439 Escobedo mode should be Quarterly (direct bill), not Semiannual, modal \$100.54 (printed \$197.25).
   - The work **agrees**
7. 6204431 Fitch is the only Hold: the application says born 09/02/1964, the driver license 09/02/1963, and the stated age of 62 fits 1963. Agent Timothy Crawford must clear it with the member. The log shows age 61, annual \$1,530.30, quarterly \$401.70 from the application date. If 1963 is right: age 62, base \$1,524.60, annual \$1,590.60, quarterly \$417.53, payable to 02/18/2064.
   - The work **agrees**
8. Correctly printed although they differ from the original application or use other dates, so Release: 6204424 (save age 01/30/2026, age 47), 6204426 (PO Box mailing address), 6204432 (amended to Standard, \$26.34 monthly), 6204434 (amended to \$250,000, \$130.20 quarterly) and 6204444 (amended beneficiaries 50%/50%).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
