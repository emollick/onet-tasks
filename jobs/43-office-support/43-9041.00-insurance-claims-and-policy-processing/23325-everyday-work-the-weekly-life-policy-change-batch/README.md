# Work the weekly life policy change batch

[All jobs](../../../README.md) › [Office support](../../README.md) › [Insurance Claims and Policy Processing Clerks](../README.md) › everyday assignment for O\*NET task 23325

> **O\*NET task:** Examine letters from policyholders or agents, original insurance applications, and other company documents to determine if changes are needed and effects of changes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check eight letters against original applications and policy records for nine life policies, decide which changes are needed, and work out their effects on a change worksheet. |
|:---|:---|
| Employer (invented) | Cedar Springs Administrative Services, Dallas, TX (third-party administrator for Caprock National Life Insurance Company) |
| To hand over | Completed policy change worksheet (Excel workbook) |
| Time a person needs from scratch | **6 hours** (three estimates: 5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Policy Service – Caprock team chat**  
> Monday, August 17, 2026
>
> **Grace Roberts** 8:41 AM  
> Good morning Jesse! Hope you got some rest this weekend. Thank you again for staying on top of the phones last week, it really helped.
>
> **Grace Roberts** 8:43 AM  
> I have last week's Caprock change mail for you whenever you're settled. It's eight letters on nine policies, batch CNL-0814. The letters, the original applications, the policy record extract, the change guide and the rate book are all in the folder.
>
> **Jesse Lane** 8:45 AM  
> Morning Grace! Happy to take it. Same worksheet as usual?
>
> **Grace Roberts** 8:47 AM  
> Yes please, the PS-210, one workbook for the whole batch. Go through each letter against the application and what we have on the record, and decide whether a change is needed and what it does to the policy. One line per change on the Requests tab. Then fill in Before and after for all nine, even where the premium doesn't move, plus a line for any new policy that comes out of it.
>
> **Grace Roberts** 8:50 AM  
> Keying works straight from your sheet tomorrow morning and won't have the letters in front of them, so please spell out names, shares, dates and amounts in full. A few people asked us direct questions too (what will I pay, am I owed anything). Put those answers on the line for that request and I'll use them when I write back.
>
> **Grace Roberts** 8:51 AM  
> If something can't go through yet, code it and say what we still need and from whom. The rest of that letter can go ahead.
>
> **Grace Roberts** 8:52 AM  
> Just the finished Excel file back to me by end of day is perfect. Thank you so much, I really appreciate you!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CNL\_policy\_change\_guide.pdf](inputs/CNL_policy_change_guide.pdf) · PDF, 37 KB
- [CNL\_rate\_book.xlsx](inputs/CNL_rate_book.xlsx) · Excel workbook, 19 KB
- [Caprock\_letters\_wk\_0814.pdf](inputs/Caprock_letters_wk_0814.pdf) · PDF, 590 KB · marked "simulated" for this repository
- [Original\_applications.pdf](inputs/Original_applications.pdf) · PDF, 386 KB
- [PS-210\_change\_worksheet\_blank.xlsx](inputs/PS-210_change_worksheet_blank.xlsx) · Excel workbook, 10 KB
- [Policy\_record\_extract\_0814.xlsx](inputs/Policy_record_extract_0814.xlsx) · Excel workbook, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PS-210\_change\_worksheet\_CNL-0814.xlsx](output/PS-210_change_worksheet_CNL-0814.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Grace, the PS-210 for batch CNL-0814 is finished. It has 19 request lines, and Before and after covers all nine policies plus Lucas Foster's new one. Fifteen lines are ready to key, two need no change, and two can't go through yet. Answers for your letters are in the "Effect on the policy / what to key" column, marked ANSWER FOR LETTER.
>
> **Can't go through yet**
> - **Lucas Foster, CN1120365, beneficiary (line 11, code R):** His application names his former wife, Jennifer, as irrevocable beneficiary under the divorce decree. The policy record doesn't show that. We need her signed consent or a certified court order releasing it. His change to annual billing goes ahead on 02/25/2027.
> - **Susan Powell, CN1974418, tobacco rate (line 8, code U):** This goes to Underwriting for the test and decision. If approved, she pays \$29.79 a month instead of \$55.26, with no refund. Her 2004 policy already has the nontobacco rate.
>
> **Money going out**
>
> | Owner | Amount | Why |
> |---|---|---|
> | Martha Montgomery | \$270.40 | Children's rider billed past its 10/01/2022 end date |
> | Elena Rios | \$14.72 | Accidental death rider she didn't apply for |
> | Hector Rios | \$1,047.82 | Left from \$4,460.00 cash value after paying off his \$3,412.18 loan on 10/01/2026 |
>
> **Other answers people asked for**
> - **Carol Yang:** her monthly draft will be \$22.09, starting 09/20/2026.
> - **Arthur Shaw:** his new face amount is \$46,075, and his premium stays the same.
> - **Lucas Foster's conversion:** the two drafts total \$192.81 a month from 08/28/2026. The term piece runs to 05/28/2034.
> - **Hector Rios:** he pays \$351.66 a quarter from 10/01/2026. The birth date fix doesn't affect it.
>
> **Please check before Keying starts tomorrow**
> 1. **Carol's bank numbers:** they are partly masked on our copy of the voided check. Keying will need the original.
> 2. **Lucas's new policy:** I relied on his signed conversion form, which says "Monthly PAC, same account," and did not ask for a new bank draft form (PS-120). If you want one, hold line 16, and line 15 with it, because they take effect together.
>
> Keying should have Elena's correction in before her 09/01/2026 draft. If that draft goes out at the old amount, her refund goes up by \$3.68.
>
> The file is `output/PS-210_change_worksheet_CNL-0814.xlsx`.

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

- **Nothing**. Every decision, date, premium and refund agrees with the letters, applications and rules. The one loose end, Carol Yang's bank numbers, is flagged on her line, and keying can take them from the original check well before September 20.
- **Nothing** (counts). Every decision, date, premium and refund agrees with the letters, applications and rate book. The one loose end, Carol Yang's partly hidden bank numbers, is openly flagged, and staff are told to use the original check.
- **Nothing**. Every decision, amount and date I checked against the letters, records and rates holds up, and customer questions are answered. The bank-number gap is openly flagged on its line, and that draft starts only September 20.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. For Carol Yang's monthly bank draft, the sheet sends the keying team to a scanned check whose bank numbers are partly blanked out, yet marks the line ready to key. It should say who holds the original paper check or will supply the numbers. *(reasoning or advice)*

The verdict: All eight letters are handled correctly, with the right premiums, refunds, dates and holds, and clear answers to the customers' questions. The one slip is that Carol Yang's bank draft line points to a check image whose account numbers cannot be read.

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
| What it does best | It catches every hidden problem in the letters, including the irrevocable ex-wife beneficiary and the overbilled children's rider, with correct dates, premiums and refunds. | It catches every buried issue, including the irrevocable ex-wife beneficiary and overbilled children's rider, with correct dates, premiums and refunds. | It catches the hidden problems, such as the irrevocable ex-wife beneficiary and the expired children's rider, and gets every premium and refund right. |
| What holds it back | The monthly bank draft line is marked ready to key although the bank numbers are masked, without saying who holds the original check. | Carol Yang's bank draft is marked ready to key although the bank numbers are masked, without saying who holds the original check. | Carol Yang's bank draft is marked ready to key although the bank numbers are masked and nobody is named to supply them. |
| Why this grade | All nine policies and the new one are worked correctly, with amounts and dates spelled out for keying and clear answers for the customers. Most clerks would miss at least one trap here; the only slip is minor. | All nineteen changes are decided correctly, the amounts hold up, and customers' questions are answered on the right lines. Most experienced clerks would slip on at least one trap here; this has only one harmless gap. | All 19 changes are decided correctly under the company's guide, with exact amounts, names and dates to key and ready answers for customers. Most clerks would miss at least one trap. The one slip costs a quick lookup. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every request is covered, and the premiums, refunds, dates and names match the letters, applications, rates and rules. The two items that cannot go through are held correctly, and the owners' questions are answered.
- **Nothing** (counts). Premiums, refunds, dates and decisions agree with the letters, applications, rate book and guide. The two requests that must wait are held, with what is missing spelled out, and keying staff can work straight from the sheet.
- **Nothing**. Every letter is dealt with correctly, and the premiums, refunds and dates agree with the rate book, records and guide. The two changes that must wait are clearly held, and the customers' questions are answered.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The worksheet handles every request in the eight letters correctly, with the right dates, premiums, refunds and answers for the customers. It holds back only the two changes that cannot go through yet. No mistakes were found.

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
| What it does best | Every change is decided correctly, with exact amounts, dates and names, and it catches the irrevocable beneficiary that the record does not show. | It catches every hidden issue, including the irrevocable beneficiary and the overbilled children's rider, with correct amounts and dates Keying can use directly. | It catches every trap in the files, including the irrevocable beneficiary and the overbilled children's rider, with correct dates, premiums and refunds. |
| What holds it back | The request lines are dense, with keying steps, arithmetic and letter answers packed into one small-print column. | Long blocks of small text mix keying instructions with answers for letters, so Keying must read carefully to separate them. | The effect column packs keying instructions, arithmetic and letter answers into dense blocks of small text that Keying must read carefully. |
| Why this grade | All nine policies and the new one are worked correctly, including refunds, the age correction and the conversion. The traps are caught, customer questions are answered, and keying could work from it. Most clerks would miss something here. | All nineteen changes are decided correctly, refunds and new premiums check out, held items say what is needed, and customers' questions are answered. Most experienced clerks would slip somewhere in a batch this full of traps. | All 19 changes are decided correctly, the sums match the rate book, customers' questions are answered, and the two held items say what is missing. Most experienced clerks would slip somewhere in a batch this intricate. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 19 Before and after rows (rate x face, riders, fee, mode factor) against the rate book and record: all agree to the cent
- Checked issue ages by nearest birthday: Shaw 57, Rios 41, Foster 47 at conversion on 08/28/2026: all correct
- Martha Montgomery: rider end date 10/01/2022, 8 semiannual premiums x \$33.80 = \$270.40: correct
- Elena Rios: application boxes show ADB No and WP Yes; 4 drafts x \$3.68 = \$14.72 from 05/01/2026: correct
- Arthur Shaw: \$50,000 x 27.35 / 29.68 = \$46,075, premium kept: correct under guide Section 7
- Lucas Foster conversion: \$171.94 + \$20.87 = \$192.81, effective 08/28/2026, term expiry 05/28/2034 (7 years 9 months): correct
- Lucas Foster CN1120365: irrevocable wording found on the application, so code R is right; annual billing starts 02/25/2027: correct
- Hector Rios: \$75,000 at Band 2, \$351.66 a quarter, \$4,460.00 released, \$3,412.18 to loan, \$1,047.82 check: correct
- Susan Powell: 2004 policy already nontobacco (N); term policy coded U at \$29.79 with no refund: correct
- Carol Yang: \$22.09 a month from 09/20/2026; signature, PS-120 boxes, marriage certificate and beneficiary shares checked: correct
- Compared letter images, stamps, signatures, application checkboxes, names, addresses and effective dates with every Requests line: all match
- Message counts (19 lines: 15 P, 2 N, 1 R, 1 U) and amounts match the workbook; the masked bank numbers and the missing PS-120 for the new policy are disclosed in the message
- Rendered the workbook: the Requests pages show no cut-off or overlapping text

Inspector 2:

- Recalculated every Now and After premium (rate, band, WP, ADB, CTR, fee, mode factor) from the rate book for all nine policies and the new one: all match
- Montgomery rider: Evan turned 25 on 11/09/2021, so the end date is 10/01/2022; 8 premiums x \$33.80 = \$270.40: matches
- Yang: name, beneficiary and draft checked against the certificate, PS-120 and letter; \$252.50 x 0.0875 = \$22.09 from 09/20/2026: matches
- Powell: 2004 policy is already nontobacco (N). Term policy coded U, \$29.79 if approved, no refund: matches guide section 8
- Elena Rios: application image shows ADB No and WP Yes; \$3.68 x 4 = \$14.72; name spelling correct on the application: matches
- Foster whole life: application shows an irrevocable beneficiary, so code R is right; annual billing starts 02/25/2027 at \$868.00: matches
- Shaw: true issue age is 57; \$50,000 x 27.35 / 29.68 = \$46,075; premium kept; beneficiary already correct: matches
- Foster conversion: effective 08/28/2026, age 47, \$171.94 + \$20.87 = \$192.81, term expires 05/28/2034 (7 years 9 months): matches
- Hector Rios: issue age stays 41; \$351.66 quarterly; \$4,460.00 released less \$3,412.18 loan = \$1,047.82: matches
- Letter dates, received stamps, signatures, checkboxes, addresses and names checked against the page images: no differences
- Effective dates and P/N/R/U codes checked against the change guide: all consistent
- Message counts (19 lines: 15 P, 2 N, 1 R, 1 U) and amounts checked against the workbook: agree
- Rendered the workbook and looked at the Requests pages at full size and the Before and after tab in the page image: no cut-off text seen, and every policy has its lines

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CN0418827 Montgomery: process new address (received 08/10/2026) and beneficiaries Claire Montgomery Haas 50% and Evan Dale Montgomery 50%, per stirpes (signed 08/04/2026). Children's rider should have ended 10/01/2022, the anniversary after the youngest child's 25th birthday (11/09/2021). Semiannual premium 553.80 to 520.00; refund 8 x 33.80 = \$270.40.
   - The work **agrees**
2. CN2206143 Yang: process name change from Lin, Daniel T. Yang 100% primary and Mei Lin 100% contingent (08/05/2026), and monthly draft from 09/20/2026. Annual premium stays 252.50; 66.91 quarterly becomes \$22.09 monthly.
   - The work **agrees**
3. CN0652290 and CN1974418 Powell: no change on the 2004 policy, already nontobacco (271.50 annual). The 2019 term policy goes to Underwriting; if approved, rate 3.71 to 1.77 and monthly premium 55.26 to \$29.79 from the next due date after approval. No refund for earlier premiums.
   - The work **agrees**
4. CN2610958 Elena Rios: application shows accidental death benefit 'No', so remove it from 05/01/2026 and correct the first name from Elana to Elena. Monthly premium 107.06 to \$103.38; refund 4 x 3.68 = \$14.72. Waiver of premium stays.
   - The work **agrees**
5. CN1120365 Foster whole life: beneficiary change cannot go through yet. The application names Jennifer A. Foster irrevocably, so her signed consent or a certified court order is needed. Annual billing can be processed, starting on the 02/25/2027 anniversary: 230.02 quarterly (920.08 a year) to \$868.00 annual. Quarterly continues until then.
   - The work **agrees**
6. CN0937502 Shaw: true birth date 04/11/1952 makes issue age 57, not 55. Premium stays 1,407.50; face amount becomes 50,000 x 27.35 / 29.68 = \$46,075 from 03/15/2009. Helen R. Shaw is already 100% beneficiary, so no change is needed there.
   - The work **agrees**
7. CN1408731 Foster term: conversion is allowed (before 05/28/2029), effective 08/28/2026. New WL90 of \$100,000 at age 47, rate 19.25, annual 1,965.00, monthly \$171.94. Remaining \$150,000 term moves to band 1, rate 1.19, annual 238.50, monthly \$20.87, expiring 05/28/2034. Total monthly draft \$192.81, up from 27.56.
   - The work **agrees**
8. CN1341076 Hector Rios: correct birth date to 09/08/1972 per the application; issue age stays 41, so no premium effect. Reduction to \$75,000 on 10/01/2026 uses band 2 rate 15.62, with accidental death cut to \$75,000: annual 1,327.00, quarterly 450.77 to \$351.66. Cash value released \$4,460.00 pays the \$3,412.18 loan; check to owner \$1,047.82.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
